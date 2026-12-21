# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kettle\_Portage\_fire\_carbon\_map.png

[Open the file](output/Kettle_Portage_fire_carbon_map.png) · picture, 477 KB

Picture, 2666 x 1500 pixels (477 KB).

## Kettle\_Portage\_loss\_memo.docx

[Open the file](output/Kettle_Portage_loss_memo.docx) · Word document, 1.2 MB

**To** Diane Fowler, VP Claims

**From** Linh Ramos

**Cc** Melissa Welch

**Date** June 17, 2026

**Subject** Stony Portage fire, claim LR-2025-0417: our estimate of the carbon loss

**We put the Loss Quantity at 85,648 tCO2e, against 385,234 claimed.** The 90 percent interval is 72,110 to 99,186. After the policy’s reduction for uncertainty the Assessed Loss is 80,675, which is **20,675 tCO2e over the Retention**. The fire was real and severe, and it exceeds the Retention. But the claim also counts trees cut before the fire, ground that did not burn or burned less than mapped, carbon that was gone by 2024, and dead trees that are still standing.

| **Policy measure**             | **tCO2e**  | **How it is set**                                           |
|--------------------------------|------------|-------------------------------------------------------------|
| **Loss Quantity (4.1)**        | **85,648** | **90% interval 72,110 to 99,186, or ±15.8%**                |
| Reduction for confidence (4.4) | −4,973     | 15.8% is 5.8 points over the 10% allowed, so 5.8% comes off |
| **Assessed Loss (4.4)**        | **80,675** |                                                             |
| Retention (4.5)                | −60,000    | Each Event                                                  |
| **Over the Retention (4.5)**   | **20,675** | **Within the 250,000 Limit**                                |

The map (PNG) shows where the loss is. The workbook traces every figure here back to the plots and points.

#### From the claim to our number

| **Step**                          | **tCO2e** | **Running total** | **Why**                                                                                                                                                                                                  |
|-----------------------------------|-----------|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Proof of Loss**                 |           | **385,234**       | **We can reproduce it from the data supplied.**                                                                                                                                                          |
| 1\. Rounding                      | +487      | 385,721           | Their table uses rounded inputs.                                                                                                                                                                         |
| 2\. Forest cut before the fire    | −50,305   | 335,416           | 191 ha in the claim had been cut by February 13, 2025, three months before the fire (next section). Policy 5.2.                                                                                          |
| 3\. Burned area                   | −82,918   | 252,498           | Their own 420 photo points show the final map calls too much burn. Corrected, high-severity forest is 616 ha, not 948. Includes −708 for open wetland.                                                   |
| 4\. Stock before the fire         | −46,712   | 205,785           | The claim uses a 2021 map. The 2024 plots show spruce-fir about 30% lower since then, as budworm spread. Other forest types changed by 5% or less.                                                       |
| 5\. Standing dead trees           | −101,384  | 104,402           | The policy counts standing dead trees as Carbon Stock (1.8). The claim counts every killed tree as fully lost. More than half of the above-ground carbon in killed trees was still standing in May 2026. |
| 6\. Salvage                       | −18,221   | 86,181            | Four remeasured plots were salvaged after the fire. Policy 4.3 says to treat them as if the trees had been left.                                                                                         |
| 7\. Insects and growth since 2024 | −533      | 85,648            | Measured on plots that did not burn. Policy 5.1 and 5.3.                                                                                                                                                 |
| **Loss Quantity**                 |           | **85,648**        |                                                                                                                                                                                                          |
| 8\. Reduction for confidence      | −4,973    | 80,675            | Policy 4.4. This is the Assessed Loss.                                                                                                                                                                   |
| 9\. Retention                     | −60,000   | 20,675            | Policy 4.5. Over the Retention.                                                                                                                                                                          |

The order of the steps affects how tonnes split between them, but not where the walk starts or ends. Totals may differ by 1 from rounding.

#### The forest that was cut before the fire

Seven blocks (A to G below, 273 ha of project land) were standing forest on September 6, 2024 and bare snow on February 13, 2025. The fire began on May 14, 2025. Blocks A to E lie wholly or mostly in the burn, and the claim counts 191 ha of them as high severity.

(picture)

Landsat scenes supplied with the claim. Red: cut blocks. White: project line. Yellow: fire perimeter. The bright patch in June is cloud.

The insured’s field notes agree. Seven remeasured plots had no standing trees, and all seven were put down to salvage. Four are in the salvage units and have pale stump faces, so they were cut after the fire. The other three (KP-023, KP-070, KP-089) are in blocks A, D and E, outside every salvage unit, and their cut faces are charred, so they were cut before it. The harvest statements we have cover the year to September 30, 2024 and the time since the fire. They leave a gap from October 2024 to May 2025, and we should simply ask about it.

#### How the number is built, and how solid it is

| **Severity** | **Burned forest, ha** | **Stock before, tCO2e/ha** | **Share of stock lost** | **Loss, tCO2e** | **Plots** |
|--------------|-----------------------|----------------------------|-------------------------|-----------------|-----------|
| Low          | 469                   | 168                        | 7%                      | 5,247           | 12        |
| Moderate     | 628                   | 161                        | 22%                     | 22,237          | 13        |
| High         | 616                   | 214                        | 44%                     | 58,164          | 11        |
| **Total**    | **1,713**             |                            |                         | **85,648**      | **36**    |

**Solid.** The claim is far outside our range: the top of our interval is about a quarter of it. The cut blocks rest on satellite images, stumps and photo points that all agree. A separate check using only the plots, with no photo points, gives 82,700.

**Less solid.** The uncertainty comes mainly from the plots: only 11 to 13 in each severity class. The interval covers sampling only. It does not cover errors in reading the photos, measuring plots or converting trees to carbon.

**What could move it:**

- **A different way to estimate stock.** Scaling the 2021 map to all the 2024 forest plots gives a loss of about 91,600 with an interval of about ±10%, so almost no reduction. That would leave about 31,000 over the Retention, not 21,000. We prefer direct measurement on burned plots, but this is a fair alternative.

- **More plots.** See request 1 below. They could move the loss either way and should cut the reduction by about half.

- **Edges of the cut blocks.** Moving them by 30 m all round gives a loss of 83,500 to 89,100.

#### Calls I made

- Burned area comes from the photo points, weighted by the rapid map they were drawn from. Neither severity map is used as the answer.

- The three plots cut before the fire are out. The four salvaged plots keep their 2024 stock, and take the share lost from similar plots left standing.

- The 4.4 reduction is taken as a percentage of the Loss Quantity, with fractions of a point kept.

- The August to October 2024 plots stand for the forest just before the fire, except where it had been cut.

- The interval uses a t value because plot numbers are small. The common 1.645 would add about 800 tCO2e to the result.

- Burned open wetland is left out because no burned wetland plot was remeasured. It could add about 1,200 tCO2e at the very most.

- Dead trees that fall after the Assessment Date (May 14, 2026) are not counted. The policy fixes the loss at that date.

#### What to ask the insured for

1.  **Remeasure the 18 forest plots in the burn that were not revisited, by June 28.** Policy 1.11 accepts field work within 45 days of the Assessment Date, so this cannot wait for the 21-day reply period. Plots KP-015, 025, 035, 040, 047, 051, 056, 064, 066, 068, 072, 079, 080, 081, 082, 083, 091 and 099. On the same trip, photograph the stumps at KP-023, 033, 045, 049, 070, 071 and 089.

2.  **Harvest records, September 2024 to May 14, 2025:** contracts, block maps, cutting dates and scale tickets for blocks A to G, and the monitoring report for the year to September 30, 2025.

3.  **Salvage records:** contracts, dates and scale tickets for SU-1 to SU-3, with live and dead timber split out if recorded.

4.  **The June 18, 2025 aerial photos,** so someone who did not work on the map can re-read a sample of the points.

5.  **Plot tree lists and field sheets** for 2024 and 2026, including how standing dead trees were adjusted for breakage.

6.  **Notes on how the final map’s class breaks were chosen,** and any budworm survey records since 2022.

Under policy 7.2 the insured has 21 days to answer, and a request for records is not a denial of the claim.

## Kettle\_Portage\_loss\_workbook.xlsx

[Open the file](output/Kettle_Portage_loss_workbook.xlsx) · Excel workbook, 1.2 MB

**Sheet: Answer**

| Stony Portage fire: Loss Quantity and Assessed Loss |   |   |   |   |
|---|---|---|---|---|
| Claim LR-2025-0417, policy LCU-FCR-24-0388. All figures tCO2e. Supports the memo of June 17, 2026. |   |   |   |   |
| Result | tCO2e | Low (90%) | High (90%) | Policy clause |
| Loss Quantity | 85648.3 | 72110.3 | 99186.3 | 4.1 |
| Reduction: half-width over 10 points | -4973.18 |   |   | 4.4 |
| Assessed Loss | 80675.1 |   |   | 4.4 |
| Retention | -60000 |   |   | 4.5 |
| Assessed Loss over the Retention | 20675.1 |   |   | 4.5 |
| Half-width of the interval | 0.1581 |   |   |   |
| Claimed in the Proof of Loss | 385234 |   |   |   |
| By severity | Area, ha | Loss per ha | Loss, tCO2e | Photo key |
| Low | 468.662 | 11.1963 | 5247.3 | Under 30% of trees killed |
| Moderate | 628.298 | 35.3931 | 22237.4 | 30 to 75% killed |
| High | 615.581 | 94.4857 | 58163.6 | Over 75% killed, or no live canopy |
| Total | 1712.54 |   | 85648.3 |   |
| How to trace it |   |   |   |   |
| 1. Points | 420 photo points, flagged on or off our forest area. |   |   |   |
| 2. Cells | GIS cell counts behind every area and every 2021 stock figure. |   |   |   |
| 3. Area | Points + cells = burned hectares by class. |   |   |   |
| 4. Plots | 127 plots, how each is treated, and the fire loss on each. |   |   |   |
| 5. Background | Change on plots that did not burn. |   |   |   |
| 6. Calc | Area x stock x share lost, the interval, and the policy steps. |   |   |   |
| 7. Walk | The claim to our number, step by step. Claim rebuilds their table. |   |   |   |
| 8. Harvest | The blocks cut before the fire, with the imagery. |   |   |   |
| 9. Sensitivity, Checks, Method | What could move it, tie-outs, choices made, and work done outside Excel. |   |   |   |
| Colors: blue = supplied data or a setting; black = formula; purple = calculated outside Excel and pasted in. Yellow = key result or a setting you can change. |   |   |   |   |

**Sheet: Walk**

| From the claim to our number, one change at a time |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line changes one thing and keeps the changes above it. A different order would move tonnes between lines but not the end points. |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | What changes | Area L | Area M | Area H | Stock L | Stock M | Stock H | Share L | Share M | Share H | Running total | Step, tCO2e |
| 0 | Claim as filed | 381 | 729.7 | 1195 | 208.4 | 207.8 | 237.6 | 0.18 | 0.63 | 0.97 | 385234 |   |
| 1 | Rounding. Same method with the inputs at full precision. | 380.97 | 729.72 | 1195.02 | 208.443 | 207.751 | 237.57 | 0.1776 | 0.6349 | 0.9699 | 385721 | 486.93 |
| 2 | Take out forest cut before the fire: Harvest blocks A to E, and the three plots in them (KP-023, -070, -089). | 380.97 | 729.72 | 1004.22 | 208.443 | 207.751 | 231.899 | 0.1776 | 0.6349 | 0.9664 | 335416 | -50305.1 |
| 3 | Take out open wetland, which carries almost no tree carbon (forest cells only). | 366.03 | 680.85 | 947.88 | 216.608 | 222.068 | 245.215 | 0.1776 | 0.6349 | 0.9664 | 334708 | -707.75 |
| 4 | Burned area from the reference points instead of cell counts on map v2. | 468.662 | 628.298 | 615.581 | 216.608 | 222.068 | 245.215 | 0.1776 | 0.6349 | 0.9664 | 252498 | -82210.4 |
| 5 | Stock from the 2024 plots instead of the 2021 map (budworm loss before the fire comes out here). | 468.662 | 628.298 | 615.581 | 168.35 | 160.954 | 214.427 | 0.1776 | 0.6349 | 0.9664 | 205785 | -46712.4 |
| 6 | Count standing dead trees, a Reported Pool, before and after. Share lost is now of live + standing dead. | 468.662 | 628.298 | 615.581 | 168.35 | 160.954 | 214.427 | 0.0664 | 0.3438 | 0.4879 | 104402 | -101384 |
| 7 | Treat the four salvaged plots (KP-058, -073, -074, -102) as if the trees had been left, policy 4.3. | 468.662 | 628.298 | 615.581 | 168.35 | 160.954 | 214.427 | 0.0664 | 0.2246 | 0.4412 | 86181 | -18220.7 |
| 8 | Take non-fire change (insects, growth) out of surviving trees, policy 5.1 and 5.3.  = LOSS QUANTITY | 468.662 | 628.298 | 615.581 | 168.35 | 160.954 | 214.427 | 0.0665 | 0.2199 | 0.4406 | 85648.3 | -532.684 |
| 9 | Reduction for confidence, policy 4.4.  = ASSESSED LOSS |   |   |   |   |   |   |   |   |   | 80675.1 | -4973.18 |
| 10 | Retention, policy 4.5.  = OVER THE RETENTION |   |   |   |   |   |   |   |   |   | 20675.1 | -60000 |

**Sheet: Calc**

| Loss Quantity, confidence interval and Assessed Loss |   |   |   |   |   |
|---|---|---|---|---|---|
| Loss = burned area (Area sheet) x 2024 stock per ha x share of stock lost (both from Plots sheet), by severity class. |   |   |   |   |   |
| Settings |   |   |   |   |   |
| Confidence level, two-sided (policy 4.4) | 0.9 |   |   |   |   |
| Critical value: t (small plot numbers) or z (1.645) | t |   |   |   | Type z to see the effect of the simpler convention. |
| Take non-fire change out of survivors: 1 = yes, 0 = no | 1 |   |   |   | Policy 5.1 and 5.3. See Background sheet. |
| Retention (policy Declarations) | 60000 |   |   |   |   |
| By severity class | L | M | H | Total | How |
| Burned plots used for stock (n1) | 12 | 13 | 11 | 36 | Burned forest plots, less the three cut before the fire |
| of which salvaged after the fire | 0 | 3 | 1 | 4 | Kept for 2024 stock only (policy 4.3) |
| Burned plots used for share lost (n2) | 12 | 10 | 10 | 32 | Trees left as the fire left them |
| Mean stock 2024, all n1 plots, tCO2e/ha | 168.35 | 160.954 | 214.427 |   | Stock immediately before the Event |
| Sum of stock 2024, n2 plots | 2020.2 | 1767 | 2160.8 |   |   |
| Sum of fire loss, n2 plots | 134.356 | 388.556 | 952.14 |   | 2024 total less 2026 total, non-fire change removed. Standing dead counted both times. |
| Share of stock lost | 0.0665 | 0.2199 | 0.4406 |   | Ratio of sums, as the Proof of Loss does |
| Loss per ha | 11.1963 | 35.3931 | 94.4857 |   |   |
| Burned area, ha | 468.662 | 628.298 | 615.581 | 1712.54 | From the reference points |
| Loss, tCO2e | 5247.3 | 22237.4 | 58163.6 | 85648.3 |   |
| Uncertainty | L | M | H | Total | How |
| Variance of 2024 stock between n1 plots | 4547.92 | 6298.42 | 6595.02 |   | Sample variance |
| Variance of residuals, n2 plots | 39.6615 | 113.751 | 228.116 |   | Residual = fire loss less share x stock |
| Covariance of residual and stock, n2 plots | -156.227 | -419.796 | -285.336 |   | Residuals sum to zero |
| Stock of n1 plots relative to n2 plots | 1 | 0.9109 | 0.9924 |   |   |
| Variance of loss per ha | 3.2498 | 19.9292 | 116.19 |   | Delta method for stock x ratio (double sampling) |
| Standard error of loss per ha | 1.8027 | 4.4642 | 10.7791 |   |   |
| Variance from the plots | 713793 | 7,867,229.66 | 44,029,012.63 | 52,610,035.06 |   |
| Variance from the reference points |   |   |   | 7,518,321.20 | From the Area sheet |
| Standard error of the Loss Quantity |   |   |   | 7754.25 | Plots and points are independent samples |
| Share of variance that comes from the plots |   |   |   | 0.875 | More plots, not more points, would tighten the interval |
| Degrees of freedom |   |   |   | 16 | Satterthwaite, rounded down. Point variance treated as known. |
| Critical value |   |   |   | 1.7459 |   |
| Half-width, tCO2e |   |   |   | 13538 |   |
| Policy result |   |   |   | tCO2e | Policy clause |
| Loss Quantity |   |   |   | 85648.3 | 4.1 |
| 90% interval, lower |   |   |   | 72110.3 | 4.4 |
| 90% interval, upper |   |   |   | 99186.3 | 4.4 |
| Half-width as % of estimate |   |   |   | 0.1581 | 4.4 |
| Percentage points over 10 |   |   |   | 0.0581 | 4.4 |
| Reduction |   |   |   | -4973.18 | 4.4. The Loss Quantity is cut by this percentage. |
| Assessed Loss |   |   |   | 80675.1 | 4.4 |
| Retention |   |   |   | -60000 | 4.5 |
| Assessed Loss over the Retention |   |   |   | 20675.1 | 4.5. Under the 250,000 Limit. |

**Sheet: Area**

| Burned area from the reference points |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stratified estimate. Strata are the rapid map (v1) classes, because that is how the points were drawn. Only points on project forest still standing at the fire are used. |   |   |   |   |   |   |   |   |   |   |   |   |
| v1 stratum | Project forest standing at fire, ha | Points read | Unburned | Low | Moderate | High | Low, ha | Moderate, ha | High, ha | Mean loss per ha at points | Variance between points | Variance of loss |
| 1 unburned | 648.36 | 68 | 59 | 9 | 0 | 0 | 85.8124 | 0 | 0 | 1.4819 | 14.6105 | 90320.7 |
| 2 low | 734.85 | 74 | 35 | 27 | 12 | 0 | 268.121 | 119.165 | 0 | 9.8246 | 154.44 | 1,127,000.26 |
| 3 moderate | 750.15 | 85 | 7 | 13 | 51 | 14 | 114.729 | 450.09 | 123.554 | 38.5106 | 767.154 | 5,078,787.76 |
| 4 high | 551.07 | 84 | 0 | 0 | 9 | 75 | 0 | 59.0432 | 492.027 | 88.1543 | 338.075 | 1,222,212.51 |
| Total | 2684.43 | 311 | 101 | 49 | 72 | 89 | 468.662 | 628.298 | 615.581 |   |   |   |
| Standard error of area |   |   |   |   |   |   | Low, ha | Moderate, ha | High, ha |   |   |   |
| Variance, stratum 1 |   |   |   |   |   |   | 720.501 | 0 | 0 |   |   |   |
| Variance, stratum 2 |   |   |   |   |   |   | 1714.24 | 1005.04 | 0 |   |   |   |
| Variance, stratum 3 |   |   |   |   |   |   | 867.87 | 1607.79 | 921.649 |   |   |   |
| Variance, stratum 4 |   |   |   |   |   |   | 0 | 350.01 | 350.01 |   |   |   |
| Standard error, ha |   |   |   |   |   |   | 57.4684 | 54.432 | 35.6603 |   |   |   |
| Variance of the loss from the points, total |   |   |   |   |   |   |   |   |   |   |   | 7,518,321.20 |
| Result |   |   |   |   |   |   | Low | Moderate | High | Total |   |   |
| Burned area we use, ha |   |   |   |   |   |   | 468.662 | 628.298 | 615.581 | 1712.54 |   |   |
| Final map (v2) cell count, same land, ha |   |   |   |   |   |   | 366.03 | 680.85 | 947.88 | 1994.76 |   |   |
| Final map over the points |   |   |   |   |   |   | -0.219 | 0.0836 | 0.5398 | 0.1648 |   |   |
| Why v1 strata: the 420 points were drawn from the rapid map classes. Using them with v2 cell counts alone, or pooling them, would weight them wrongly. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cells and points that are off the project, in cut blocks, or in open wetland and water are outside this table. |   |   |   |   |   |   |   |   |   |   |   |   |
| Points under cloud in the 5 June 2025 scene are used as normal: the aerial photo was clear, so the estimate corrects the map there too. |   |   |   |   |   |   |   |   |   |   |   |   |
| Land outside the mapped extent (perimeter + 300 m) is taken as unburned. Landsat shows no burn signal there. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Plots**

| 127 permanent plots: 2024 inventory and 2026 remeasurement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = as supplied, or read from the GIS layers. Black = formula. tCO2e per ha. Shares and stocks in Calc are built from columns T to AE. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plot | Easting | Northing | Date 2024 | Cover | Live above 2024 | Live below 2024 | Standing dead 2024 | Date 2026 | Severity | Live above 2026 | Live below 2026 | Standing dead 2026 | Crew note 2026 | Inside v1 extent: v1 class | Harvest block |
| KP-001 | 632371 | 5,288,142.90 | 2024-08-19 | SF | 232.2 | 48.8 | 28.6 |   |   |   |   |   |   | outside | none |
| KP-002 | 632971 | 5,288,142.90 | 2024-08-19 | PN | 206.6 | 43.4 | 16.3 | 2026-05-04 | U | 211.1 | 44.3 | 16.3 | Not burnt | outside | none |
| KP-003 | 633571 | 5,288,142.90 | 2024-08-19 | SF | 153.6 | 32.3 | 68.9 |   |   |   |   |   |   | outside | none |
| KP-004 | 634171 | 5,288,142.90 | 2024-08-19 | SF | 129.6 | 27.2 | 47.7 |   |   |   |   |   |   | 1 | none |
| KP-005 | 634771 | 5,288,142.90 | 2024-08-20 | SF | 129 | 27.1 | 48.8 | 2026-05-04 | H | 0 | 0 | 123.2 |   | 3 | none |
| KP-006 | 628771 | 5,287,542.90 | 2024-08-20 | AB | 203.3 | 42.7 | 16.9 | 2026-05-04 | U | 208.4 | 43.8 | 16.9 |   | outside | none |
| KP-007 | 629371 | 5,287,542.90 | 2024-08-20 | SF | 48.8 | 10.2 | 57.5 |   |   |   |   |   |   | outside | none |
| KP-008 | 629971 | 5,287,542.90 | 2024-08-20 | SF | 46.4 | 9.7 | 53.2 |   |   |   |   |   |   | outside | none |
| KP-009 | 630571 | 5,287,542.90 | 2024-08-21 | SF | 50.1 | 10.5 | 62.4 |   |   |   |   |   |   | outside | none |
| KP-010 | 631171 | 5,287,542.90 | 2024-08-21 | AB | 120 | 25.2 | 8.5 | 2026-05-04 | U | 121.4 | 25.5 | 8.5 | Not burnt | outside | none |
| KP-011 | 631771 | 5,287,542.90 | 2024-08-21 | PN | 144.1 | 30.3 | 9.2 | 2026-05-05 | U | 147.9 | 31.1 | 9.2 | Not burnt | 1 | none |
| KP-012 | 632371 | 5,287,542.90 | 2024-08-21 | PN | 225 | 47.2 | 20.8 | 2026-05-05 | L | 188.9 | 39.7 | 58.4 |   | 1 | none |
| KP-013 | 632971 | 5,287,542.90 | 2024-08-22 | SF | 51.3 | 10.8 | 45.2 | 2026-05-05 | H | 3.3 | 0.7 | 43.1 | Snags | 3 | none |
| KP-014 | 633571 | 5,287,542.90 | 2024-08-22 | AB | 162.9 | 34.2 | 12.6 | 2026-05-05 | U | 166.6 | 35 | 12.6 | Not burnt | 3 | none |
| KP-015 | 634171 | 5,287,542.90 | 2024-08-22 | SF | 125.7 | 26.4 | 10.8 |   |   |   |   |   |   | 2 | none |
| KP-016 | 634771 | 5,287,542.90 | 2024-08-22 | SF | 176.4 | 37 | 15.9 | 2026-05-06 | M | 106.2 | 22.3 | 61.5 |   | 4 | none |
| KP-017 | 635371 | 5,287,542.90 | 2024-08-23 | PN | 231.3 | 48.6 | 16.9 |   |   |   |   |   |   | 1 | none |
| KP-018 | 628771 | 5,286,942.90 | 2024-08-23 | SF | 71.4 | 15 | 35.4 | 2026-05-06 | U | 68.7 | 14.4 | 35.4 |   | outside | none |
| KP-019 | 629371 | 5,286,942.90 | 2024-08-23 | SF | 48.8 | 10.2 | 65.3 |   |   |   |   |   |   | outside | F |
| KP-020 | 629971 | 5,286,942.90 | 2024-08-23 | SF | 34.8 | 7.3 | 40.2 | 2026-05-06 | U | 32.5 | 6.8 | 40.2 | Not burnt | outside | none |
| KP-021 | 630571 | 5,286,942.90 | 2024-08-26 | PN | 188.6 | 39.6 | 16.5 | 2026-05-07 | U | 188.4 | 39.6 | 16.5 |   | outside | none |
| KP-022 | 631171 | 5,286,942.90 | 2024-08-26 | PN | 201.1 | 42.2 | 13.5 | 2026-05-07 | U | 203 | 42.6 | 13.5 | Not burnt | 1 | none |
| KP-023 | 631771 | 5,286,942.90 | 2024-08-26 | SF | 70.8 | 14.9 | 91.9 | 2026-05-07 | H | 0.6 | 0.1 | 0 | No standing stems. Stumps black right across the cut face. Slash burnt to ash. | 4 | A |
| KP-024 | 632371 | 5,286,942.90 | 2024-08-26 | SF | 57.8 | 12.1 | 49.7 | 2026-05-07 | M | 24.1 | 5.1 | 65.8 | Mixed kill | 3 | none |
| KP-025 | 633571 | 5,286,942.90 | 2024-08-27 | SF | 96.8 | 20.3 | 58.1 |   |   |   |   |   |   | 2 | none |
| KP-026 | 634171 | 5,286,942.90 | 2024-08-27 | AB | 136.2 | 28.6 | 9.8 | 2026-05-08 | U | 135.2 | 28.4 | 9.8 |   | 3 | none |
| KP-027 | 634771 | 5,286,942.90 | 2024-08-27 | AB | 199.8 | 42 | 18.3 | 2026-05-08 | U | 205.1 | 43.1 | 18.3 |   | 2 | none |
| KP-028 | 635371 | 5,286,942.90 | 2024-08-27 | PN | 257.7 | 54.1 | 19.7 | 2026-05-08 | M | 97.2 | 20.4 | 153 | Fir killed, pine alive | 4 | none |
| KP-029 | 628771 | 5,286,342.90 | 2024-08-28 | SF | 76.3 | 16 | 80.8 | 2026-05-08 | U | 70.7 | 14.8 | 80.8 |   | outside | none |
| KP-030 | 629371 | 5,286,342.90 | 2024-08-28 | SF | 87.2 | 18.3 | 48.6 |   |   |   |   |   |   | outside | none |
| KP-031 | 629971 | 5,286,342.90 | 2024-08-28 | SF | 46 | 9.7 | 57.4 |   |   |   |   |   |   | outside | none |
| KP-032 | 630571 | 5,286,342.90 | 2024-08-28 | SF | 127.3 | 26.7 | 38.1 | 2026-05-11 | U | 122.8 | 25.8 | 38.1 | Not burnt | outside | none |
| KP-033 | 631171 | 5,286,342.90 | 2024-08-29 | PN | 238.1 | 50 | 13 |   |   |   |   |   |   | 4 | B |
| KP-034 | 631771 | 5,286,342.90 | 2024-08-29 | SF | 57.4 | 12.1 | 43.7 | 2026-05-11 | L | 44.3 | 9.3 | 42.9 |   | 2 | none |
| KP-035 | 632371 | 5,286,342.90 | 2024-08-29 | SF | 72 | 15.1 | 58.9 |   |   |   |   |   |   | 3 | none |
| KP-036 | 632971 | 5,286,342.90 | 2024-08-29 | SF | 71.6 | 15 | 50.9 | 2026-05-11 | M | 28.2 | 5.9 | 56.6 |   | 3 | none |
| KP-037 | 633571 | 5,286,342.90 | 2024-08-30 | SF | 126.1 | 26.5 | 83.3 | 2026-05-12 | U | 119 | 25 | 83.3 | Not burnt | 1 | none |
| KP-038 | 634171 | 5,286,342.90 | 2024-08-30 | PN | 217.8 | 45.7 | 14.4 | 2026-05-12 | L | 186.5 | 39.2 | 38.3 | Surface burn | 2 | none |
| KP-039 | 634771 | 5,286,342.90 | 2024-08-30 | LC | 92.5 | 19.4 | 17.5 | 2026-05-12 | H | 12.5 | 2.6 | 66.4 | Snags, bark sloughing | 4 | none |
| KP-040 | 635371 | 5,286,342.90 | 2024-08-30 | LC | 64.6 | 13.6 | 5.4 |   |   |   |   |   |   | 4 | none |
| KP-041 | 628771 | 5,285,742.90 | 2024-09-03 | SF | 90.6 | 19 | 106.3 |   |   |   |   |   |   | outside | none |
| KP-042 | 629371 | 5,285,742.90 | 2024-09-03 | AB | 165 | 34.6 | 14.2 |   |   |   |   |   |   | outside | none |
| KP-043 | 629971 | 5,285,742.90 | 2024-09-03 | SF | 45.8 | 9.6 | 53.4 |   |   |   |   |   |   | outside | none |
| KP-044 | 630571 | 5,285,742.90 | 2024-09-03 | PN | 303.1 | 63.7 | 22.9 |   |   |   |   |   |   | 1 | none |
| KP-045 | 631171 | 5,285,742.90 | 2024-09-04 | PN | 226.9 | 47.6 | 17.4 |   |   |   |   |   |   | 4 | B |
| KP-046 | 631771 | 5,285,742.90 | 2024-09-04 | PN | 242 | 50.8 | 18.5 | 2026-05-12 | M | 91.8 | 19.3 | 136.2 | Mixed kill | 3 | none |
| KP-047 | 632371 | 5,285,742.90 | 2024-09-04 | SF | 70.4 | 14.8 | 34.6 |   |   |   |   |   |   | 1 | none |
| KP-048 | 632971 | 5,285,742.90 | 2024-09-04 | SF | 45.7 | 9.6 | 58.2 | 2026-05-13 | M | 14.9 | 3.1 | 74.2 | Some snags windthrown | 3 | none |
| KP-049 | 633571 | 5,285,742.90 | 2024-09-05 | SF | 94.7 | 19.9 | 79.1 |   |   |   |   |   |   | 4 | C |
| KP-050 | 634171 | 5,285,742.90 | 2024-09-05 | LC | 93.8 | 19.7 | 6.7 | 2026-05-13 | M | 45.3 | 9.5 | 40 | Fir killed, pine alive | 3 | none |
| KP-051 | 634771 | 5,285,742.90 | 2024-09-05 | LC | 85.4 | 17.9 | 7.1 |   |   |   |   |   |   | 3 | none |
| KP-052 | 635371 | 5,285,742.90 | 2024-09-05 | PN | 242.8 | 51 | 23.7 | 2026-05-13 | H | 0 | 0 | 174.9 | Snags, bark sloughing | 4 | none |
| KP-053 | 628771 | 5,285,142.90 | 2024-09-06 | AB | 230.5 | 48.4 | 20 |   |   |   |   |   |   | outside | none |
| KP-054 | 629371 | 5,285,142.90 | 2024-09-06 | AB | 141.9 | 29.8 | 12.8 |   |   |   |   |   |   | 2 | none |
| KP-055 | 629971 | 5,285,142.90 | 2024-09-06 | LC | 61.1 | 12.8 | 14 | 2026-05-13 | L | 50 | 10.5 | 20.9 |   | 2 | none |
| KP-056 | 630571 | 5,285,142.90 | 2024-09-06 | PN | 283.6 | 59.6 | 22.5 |   |   |   |   |   |   | 4 | none |
| KP-057 | 631171 | 5,285,142.90 | 2024-09-09 | PN | 247.1 | 51.9 | 18.8 | 2026-05-14 | H | 12.3 | 2.6 | 165.1 | Snags, fir down | 4 | none |

… (70 more rows and more columns in the original file)

**Sheet: Points**

| 420 photo-interpreted points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = as supplied, or read from the GIS layers at the point. Black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Point | Easting | Northing | strat (v1) | v2 class | Cover | Photo severity | Confidence | Interp. | Photo date | Remark | On project | Harvest block | 2021 map stock | In our forest area | Used |
| RP001 | 629100 | 5282460 | 2 | 1 | OW | U | high | DB | 2025-07-14 |   | 1 | none | 10.2 | 0 | 0 |
| RP002 | 635250 | 5284560 | 3 | 3 | AB | L | medium | DB | 2025-07-09 |   | 1 | none | 180.3 | 1 | 1 |
| RP003 | 636000 | 5287290 | 1 | 1 | LC | U | high | DB | 2025-07-09 | wet | 0 | none |   | 0 | 0 |
| RP004 | 630480 | 5285400 | 4 | 4 | PN | H | medium | AG | 2025-07-15 |   | 1 | none | 321.5 | 1 | 1 |
| RP005 | 630060 | 5281860 | 1 | 1 | SF | U | high | AG | 2025-07-10 |   | 1 | none | 273 | 1 | 1 |
| RP006 | 632760 | 5287500 | 4 | 4 | PN | M | medium | DB | 2025-07-08 |   | 1 | none | 208.4 | 1 | 1 |
| RP007 | 635040 | 5285760 | 3 | 4 | LC | M | medium | DB | 2025-07-09 | brown crowns N half | 1 | none | 137.9 | 1 | 1 |
| RP008 | 634410 | 5284410 | 4 | 4 | SF | H | high | DB | 2025-07-10 | snags, no needles | 1 | none | 263.8 | 1 | 1 |
| RP009 | 631230 | 5282070 | 2 | 1 | OW | U | medium | DB | 2025-07-09 | wet | 1 | none | 6.1 | 0 | 0 |
| RP010 | 629850 | 5285460 | 2 | 1 | AB | U | medium | DB | 2025-07-14 | rock and scrub | 1 | none | 244.9 | 1 | 1 |
| RP011 | 631230 | 5287110 | 3 | 1 | PN | U | medium | AG | 2025-07-15 |   | 1 | A | 231.5 | 0 | 0 |
| RP012 | 630450 | 5283000 | 4 | 4 | SF | H | high | AG | 2025-07-14 |   | 1 | E | 145.1 | 0 | 0 |
| RP013 | 631770 | 5285550 | 3 | 3 | PN | L | medium | AG | 2025-07-08 |   | 1 | none | 329.9 | 1 | 1 |
| RP014 | 634050 | 5285850 | 4 | 4 | SF | H | high | DB | 2025-07-14 |   | 1 | none | 204 | 1 | 1 |
| RP015 | 632520 | 5282310 | 2 | 2 | SF | L | medium | DB | 2025-07-10 | scorch on edge | 1 | none | 226.5 | 1 | 1 |
| RP016 | 635130 | 5287470 | 1 | 1 | SF | U | high | AG | 2025-07-10 |   | 1 | none | 192.9 | 1 | 1 |
| RP017 | 632490 | 5284200 | 4 | 4 | PN | H | high | DB | 2025-07-10 |   | 1 | none | 285.4 | 1 | 1 |
| RP018 | 634650 | 5288250 | 1 | 1 | SF | U | high | AG | 2025-07-09 |   | 0 | none |   | 0 | 0 |
| RP019 | 629730 | 5284020 | 3 | 4 | AB | M | high | AG | 2025-07-08 |   | 0 | none |   | 0 | 0 |
| RP020 | 635940 | 5285130 | 1 | 1 | LC | U | medium | DB | 2025-07-09 |   | 0 | none |   | 0 | 0 |
| RP021 | 634140 | 5285460 | 3 | 3 | AB | U | high | DB | 2025-07-08 |   | 1 | none | 265 | 1 | 1 |
| RP022 | 634560 | 5288100 | 3 | 4 | SF | M | medium | AG | 2025-07-15 |   | 1 | none | 257.2 | 1 | 1 |
| RP023 | 631560 | 5286690 | 4 | 4 | SF | H | medium | DB | 2025-07-14 |   | 1 | A | 281.2 | 0 | 0 |
| RP024 | 631080 | 5285130 | 4 | 4 | PN | NI |   | AG | 2025-07-15 | smoke on frame | 1 | none | 339.7 | 1 | 0 |
| RP025 | 631440 | 5287260 | 2 | 1 | AB | U | medium | DB | 2025-07-14 | wet | 1 | none | 238.9 | 1 | 1 |
| RP026 | 631230 | 5285040 | 4 | 4 | PN | H | high | DB | 2025-07-10 |   | 1 | none | 328.2 | 1 | 1 |
| RP027 | 633690 | 5283540 | 1 | 1 | SF | U | high | DB | 2025-07-15 |   | 1 | none | 266.5 | 1 | 1 |
| RP028 | 628980 | 5283390 | 2 | 2 | AB | U | high | AG | 2025-07-09 |   | 0 | none |   | 0 | 0 |
| RP029 | 632610 | 5285220 | 4 | 4 | OW | H | medium | AG | 2025-07-10 |   | 1 | none | 6.6 | 0 | 0 |
| RP030 | 631260 | 5287110 | 3 | 1 | PN | U | high | DB | 2025-07-15 |   | 1 | A | 287.2 | 0 | 0 |
| RP031 | 631200 | 5283030 | 3 | 4 | SF | M | high | AG | 2025-07-08 |   | 1 | none | 264.3 | 1 | 1 |
| RP032 | 631200 | 5286030 | 4 | 4 | PN | H | high | DB | 2025-07-09 | no standing stems in cell | 1 | B | 348.9 | 0 | 0 |
| RP033 | 630450 | 5283720 | 4 | 4 | SF | H | high | DB | 2025-07-09 |   | 1 | E | 249 | 0 | 0 |
| RP034 | 629130 | 5282610 | 2 | 3 | OW | L | high | DB | 2025-07-08 |   | 1 | none | 7.7 | 0 | 0 |
| RP035 | 631320 | 5286600 | 4 | 4 | SF | H | high | AG | 2025-07-14 | no snags, open ground | 1 | A | 262.5 | 0 | 0 |
| RP036 | 631680 | 5284500 | 4 | 4 | PN | H | high | DB | 2025-07-10 |   | 1 | none | 179.8 | 1 | 1 |
| RP037 | 634800 | 5285820 | 3 | 4 | LC | M | medium | DB | 2025-07-08 |   | 1 | none | 132 | 1 | 1 |
| RP038 | 631170 | 5282160 | 3 | 3 | OW | M | high | DB | 2025-07-14 | brown crowns N half | 1 | none | 4.3 | 0 | 0 |
| RP039 | 633270 | 5287410 | 3 | 3 | AB | U | medium | AG | 2025-07-08 | under cloud on the Landsat, photo is clear | 1 | none | 211.2 | 1 | 1 |
| RP040 | 632310 | 5285370 | 2 | 2 | LC | L | high | AG | 2025-07-14 |   | 1 | none | 141.4 | 1 | 1 |
| RP041 | 634440 | 5285250 | 2 | 2 | AB | U | high | AG | 2025-07-15 |   | 1 | none | 200.2 | 1 | 1 |
| RP042 | 629130 | 5283420 | 1 | 1 | WA | U | high | DB | 2025-07-15 |   | 1 | none | 0 | 0 | 0 |
| RP043 | 632850 | 5283150 | 2 | 2 | AB | U | medium | AG | 2025-07-14 |   | 1 | none | 197.3 | 1 | 1 |
| RP044 | 629460 | 5283000 | 2 | 3 | LC | L | medium | AG | 2025-07-09 |   | 1 | none | 103 | 1 | 1 |
| RP045 | 632880 | 5287050 | 2 | 2 | SF | U | medium | DB | 2025-07-14 | under cloud on the Landsat, photo is clear | 0 | none |   | 0 | 0 |
| RP046 | 636540 | 5286480 | 1 | 1 | LC | U | high | DB | 2025-07-14 |   | 0 | none |   | 0 | 0 |
| RP047 | 631590 | 5284410 | 4 | 4 | PN | H | high | AG | 2025-07-15 |   | 1 | none | 265.7 | 1 | 1 |
| RP048 | 631800 | 5284200 | 4 | 4 | PN | H | high | DB | 2025-07-08 |   | 1 | none | 260.8 | 1 | 1 |
| RP049 | 630300 | 5285220 | 2 | 2 | PN | L | high | AG | 2025-07-15 |   | 1 | none | 121.2 | 1 | 1 |
| RP050 | 631620 | 5287050 | 4 | 4 | AB | NI |   | DB | 2025-07-10 | smoke on frame | 1 | A | 156.4 | 0 | 0 |
| RP051 | 633780 | 5286450 | 1 | 1 | LC | U | high | AG | 2025-07-10 |   | 1 | none | 164.8 | 1 | 1 |
| RP052 | 635580 | 5286900 | 4 | 4 | PN | H | high | AG | 2025-07-08 |   | 0 | none |   | 0 | 0 |
| RP053 | 632610 | 5287590 | 3 | 3 | PN | M | high | DB | 2025-07-14 |   | 1 | none | 248 | 1 | 1 |
| RP054 | 631920 | 5285220 | 3 | 3 | PN | M | high | DB | 2025-07-14 |   | 1 | none | 317 | 1 | 1 |
| RP055 | 631290 | 5282190 | 3 | 3 | OW | M | medium | DB | 2025-07-09 |   | 1 | none | 7.4 | 0 | 0 |
| RP056 | 632580 | 5283030 | 1 | 1 | SF | U | high | DB | 2025-07-15 |   | 1 | none | 324.9 | 1 | 1 |
| RP057 | 633060 | 5286630 | 2 | 3 | SF | L | high | AG | 2025-07-09 |   | 1 | none | 197.4 | 1 | 1 |

… (363 more rows and more columns in the original file)

**Sheet: Background**

| Change on unburned plots, 2024 to 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Insect loss and growth on plots the fire did not reach. Used to take the same change out of surviving trees on burned plots. |   |   |   |   |   |
| Cover | Unburned plots | Live 2024, sum | Live 2026, sum | Change | Note |
| SF | 16 | 1890.4 | 1814.3 | -0.0403 | spruce-fir. Budworm host. Every one of these plots lost live carbon with no fire. |
| PN | 4 | 895.9 | 908 | 0.0135 | pine. Small growth. |
| AB | 8 | 1612.9 | 1642.8 | 0.0185 | aspen-birch. Small growth. |
| LC | 0 | 0 | 0 | 0 | lowland conifer. No unburned plot was remeasured, so no change is assumed. |

**Sheet: Harvest**

| Forest cut before the fire |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Openings in the 13 February 2025 Landsat scene that were closed forest on 6 September 2024. |   |   |   |   |   |   |   |   |
| Block | On project, ha | On project and inside perimeter, ha | Mapped "High" in v2 on project, ha | NBR Sept 2024 | NBR June 2025 | Plots in block (2024 stock standing) | Points read H / points in block | What the plots and points say |
| A | 45.72 | 40.95 | 41.04 | 0.55 | -0.24 | 1 | 5 / 9 | KP-023: "Stumps black right across the cut face." |
| B | 54.09 | 42.12 | 42.21 | 0.65 | -0.19 | 2 | 9 / 10 | Not remeasured in 2026. Points: "no standing stems in cell", "no snags". |
| C | 38.34 | 38.34 | 38.34 | 0.46 | -0.27 | 1 | 8 / 8 | Not remeasured. Points: "no snags, open ground". |
| D | 32.67 | 32.67 | 32.67 | 0.62 | -0.28 | 2 | 4 / 4 | KP-070: "Stump tops charred over." KP-071 not remeasured. |
| E | 36.54 | 36.54 | 36.54 | 0.49 | -0.26 | 1 | 9 / 9 | KP-089: "Stumps, char on top of cut faces." |
| F | 33.3 | 0 | 0 | 0.47 | 0.08 | 1 | 0 / 0 | Outside the fire. Not in the claim or in our number. |
| G | 32.49 | 0 | 0 | 0.55 | 0.08 | 1 | 0 / 0 | Outside the fire. Not in the claim or in our number. |
| Total | 273.15 | 190.62 | 190.8 |   |   | 9 |   |   |
| Rule: a forest cell (cover map classes 1 to 4) is "cut" if Band 4 (red) surface reflectance on 13 February 2025 is over 0.50. Uncut forest in that scene is nearly all under 0.40; snow on open ground is nearly all over 0.65. Any cut-off from 0.45 to 0.60 gives the same blocks. |   |   |   |   |   |   |   |   |
| Dates: all blocks were closed forest on 6 September 2024. Plots in blocks D and E were measured with trees standing on 12 and 19 September 2024. The trees were gone by 13 February 2025. The fire was reported on 14 May 2025. |   |   |   |   |   |   |   |   |
| None of the blocks is in a salvage unit (SU-1 to SU-3), and salvage began in October 2025. The four salvaged plots are different: the crew found pale stump faces with char on the bark only, so those trees were cut after the fire. |   |   |   |   |   |   |   |   |
| The photo key calls a burnt cell with no live canopy "High", so points in cut blocks read High even though the trees had gone before the fire. That is why the blocks have to be taken out by location. |   |   |   |   |   |   |   |   |

**Sheet: Claim**

| Rebuild of the Proof of Loss |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Reproduces Table 1 of SSG-26-031, first from its own rounded inputs, then from the data at full precision. |   |   |   |   |   |   |   |
| Table 1 as filed | Area, ha | Stock 2021 | Share killed | Plots | Loss, filed | Loss, recomputed |   |
| Low | 381 | 208.4 | 0.18 | 12 | 14292 | 14292.1 | The claim reproduces, so every tonne of the gap can be traced. |
| Moderate | 729.7 | 207.8 | 0.63 | 13 | 95528 | 95527.9 |   |
| High | 1195 | 237.6 | 0.97 | 14 | 275414 | 275414 |   |
| Total | 2305.7 |   |   |   | 385234 | 385234 |   |
| Same method, full precision | Area v2, ha | Stock 2021 | Share of live carbon killed | Plots |   | Loss |   |
| Low | 380.97 | 208.443 | 0.1776 | 12 |   | 14103.3 |   |
| Moderate | 729.72 | 207.751 | 0.6349 | 13 |   | 96253.2 |   |
| High | 1195.02 | 237.57 | 0.9699 | 14 |   | 275365 |   |
| Total | 2305.71 |   |   |   |   | 385721 |   |
| 2024 plots against 2021 map | Plots | Plots 2024, mean | 2021 map at the plots, mean | Ratio |   |   |   |
| SF spruce-fir (budworm host) | 64 | 176.031 | 249.927 | 0.7043 | The fall since 2021 is in spruce-fir. It came before the fire. |   |   |
| PN pine | 23 | 293.335 | 282.274 | 1.0392 |   |   |   |
| AB aspen-birch | 17 | 215.741 | 224.929 | 0.9592 |   |   |   |
| LC lowland conifer | 19 | 125.247 | 130.9 | 0.9568 |   |   |   |
| OW open wetland | 4 | 8.025 | 7.65 | 1.049 |   |   |   |

**Sheet: Sensitivity**

| What could move the number |   |   |   |   |   |
|---|---|---|---|---|---|
| Black = live formula. Purple = calculated outside Excel (see Method) and pasted in. |   |   |   |   |   |
| Case | Loss Quantity | Half-width | Assessed Loss | Over the Retention | Reading |
| Our number | 85648.3 | 0.1581 | 80675.1 | 20675.1 | Headline. |
| Same, with 1.645 in place of the t value | 85648.3 | 0.1489 | 81458.5 | 21458.5 | A common convention, slightly too narrow for about ten plots a class. |
| Drop the four salvaged plots completely | 88272.1 | 0.1682 | 82251.9 | 22251.9 | Instead of keeping their 2024 stock. Little changes. |
| Leave non-fire change in | 86181 | 0.1567 | 81294.5 | 21294.5 | Budworm and growth since 2024 hardly matter. |
| Use v2 cell counts for area, all else ours | 117757 | 0.1669 | 109879 | 49878.8 | Not recommended. The insured's own photo points show v2 maps too much burn. Interval is for the plots and points only and leaves out the map bias. |
| High-confidence points only | 87414 | 0.1611 | 82073 | 22073 | Point quality is not driving the answer. |
| Points read by DB only | 85876 | 0.1634 | 80431.5 | 20431.5 |   |
| Points read by AG only | 85706 | 0.1704 | 79672.3 | 19672.3 | The two readers agree. |
| Cut blocks one cell (30 m) larger all round | 83464 | 0.1581 | 78617.6 | 18617.6 | Edge of the cut blocks. Interval assumed the same. |
| Cut blocks one cell (30 m) smaller all round | 89085 | 0.1581 | 83912.3 | 23912.3 | As above. |
| Plots only, no photo points | 82658.4 |   | n/a | n/a | Independent check on the area step. Uses the v1 class and measured loss at each plot and no photo points. |
| Second route: 2021 map scaled to the 2024 plots by cover type, read at each point | 91638.9 | 0.103 | 91363.9 | 31363.9 | Uses all 123 forest plots from 2024 and the points' cover mix for stock. Gives a higher loss and a tighter interval, so almost no reduction. A fair alternative; we prefer direct measurement on burned plots. Half-width from a bootstrap (3,000 draws). |
| Not in the number | At most |   |   |   | Why |
| Burned open wetland | 1151.27 |   |   |   | All wetland in v1 burned classes losing every tonne. No burned wetland plot was remeasured. |
| Forest in cut blocks inside the fire, 2024 stock, for scale | 43630.2 |   |   |   | Carbon that stood there in September 2024. Removed by cutting, not by fire. |
| Support: by v1 stratum | Plots only: mean fire loss per ha | Second route: mean loss per ha at points | Remeasured plots |   |   |
| v1 class 1 | 1.1308 | 1.6409 | 8 |   |   |
| v1 class 2 | 8.6572 | 9.9106 | 12 |   |   |
| v1 class 3 | 34.1118 | 42.5332 | 18 |   |   |
| v1 class 4 | 90.6863 | 93.2475 | 10 |   |   |
| Support: cover type | Plots 2024, sum | 2021 map at plots, sum | Ratio 2024 / 2021 |   |   |
| SF | 11266 | 15995.3 | 0.7043 |   |   |
| PN | 6746.7 | 6492.3 | 1.0392 |   |   |
| AB | 3667.6 | 3823.8 | 0.9592 |   |   |
| LC | 2379.7 | 2487.1 | 0.9568 |   |   |

**Sheet: Method**

| Method, choices and work done outside Excel |   |   |
|---|---|---|
| Choices made |   |   |
|   | Insured's survey data | Taken as supplied. We have not seen the aerial photos, tree lists or field sheets. |
|   | "Immediately before the Event" | August to October 2024 plots stand in for 13 May 2025. Trees do not grow over winter, and no growing season falls between them. Cutting in that gap is handled by location. |
|   | Assessment Date | 14 May 2026. The 2026 plots were measured 4 to 29 May 2026, inside the 45-day window (which closes 28 June 2026). |
|   | Project land only | Cells and points whose center is inside the project line. The two State parcels are out. Plots KP-001 to KP-005 plot 12.6 m north of the line; the insured says all plots are on project land, so KP-002 and KP-005 stay in. |
|   | Mapped extent, not perimeter | We use the mapped extent (perimeter + 300 m). One project point and plot KP-005 show burn just outside the perimeter line. |
|   | Forest cut before the fire | Removed from area and plots. Policy 4.1 (not caused by the fire) and 5.2 (harvest). See Harvest. |
|   | Salvaged plots | KP-058, -073, -074, -102. Their 2024 stock is used. The share lost is that of plots in the same class with trees left. Policy 4.3. |
|   | Standing dead trees | Counted before and after. Policy 1.8(c). Roots of killed trees count as lost, because only live roots are a Reported Pool. Down dead wood is not counted. |
|   | Budworm | Loss before the fire is out because stock is taken from 2024 plots. Loss after 2024 is taken out of surviving trees using the unburned plots. Killed trees are counted at full 2024 stock. |
|   | Unreadable points | Points marked NI are left out of the sample in their stratum. |
|   | Confidence interval | Two-sided 90%. Sampling error in points and plots only. It does not cover photo-reading error, plot measurement error or biomass-equation error. |
|   | Reduction under 4.4 | Read as: multiply the Loss Quantity by (1 - points over 10). Fractions of a point are kept. |
| Work done outside Excel (Python) |   |   |
|   | Reading the rasters | Landsat Level-2 bands scaled with 0.0000275 x DN - 0.2. All layers share one 300 x 300 grid of 30 m cells, so nothing was resampled. |
|   | Cell counts | Project cells counted by v1, v2, harvest block and cover map, with the sum of 2021 stock. Results in Cells. |
|   | Harvest blocks | Threshold on the February 2025 red band over forest. Rule and evidence in Harvest. |
|   | Values at points and plots | v1 and v2 class, project, harvest block, salvage unit and 2021 stock read at each location. v1 and v2 read from the rasters match the supplied point table at all 420 points. |
|   | Sensitivity cases in purple | Same formulas as this workbook, rerun with the stated change. Second route half-width: bootstrap of plots by class, points by stratum and stock ratios by cover, 3,000 draws. |
|   | Map picture (PNG) | For display only. No tonnage depends on it. Change in NBR, 6 September 2024 to 5 June 2025, less the normal leaf-out change for each cover type on unburned land, cut into four classes with the photo points. Under the 5 June cloud and shadow, the 31 May 2026 scene is used. Ten-fold cross-check: 83% … |
|   | Why v2 maps too much burn | Normal change between a September and a June scene looks like light burn in aspen-birch and wetland (NBR change of about 0.23 and 0.17 on unburned land). v2 starts "low" at 0.11. |

**Sheet: Cells**

| Cell counts from the GIS layers |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every project cell, grouped. One cell = 0.09 ha. Blue = counted outside Excel with the supplied rasters and the Harvest blocks. |   |   |   |   |   |   |
| v1 class | v2 class | Harvest block | Cover | Cells | Sum of 2021 stock, tCO2e/ha | 255 = outside the mapped extent (perimeter + 300 m). Cover codes as in the plot workbook; WA = water. |
| 1 | 1 | A | PN | 1 | 244.9 |   |
| 1 | 1 | B | PN | 1 | 282 |   |
| 1 | 1 | none | SF | 3656 | 917368 |   |
| 1 | 1 | none | PN | 1218 | 347113 |   |
| 1 | 1 | none | AB | 10 | 1923.1 |   |
| 1 | 1 | none | LC | 1350 | 190548 |   |
| 1 | 1 | none | OW | 166 | 1448 |   |
| 1 | 1 | none | WA | 270 | 0 |   |
| 1 | 2 | none | SF | 667 | 155500 |   |
| 1 | 2 | none | PN | 122 | 35735 |   |
| 1 | 2 | none | AB | 2 | 372.7 |   |
| 1 | 2 | none | LC | 173 | 21004.9 |   |
| 1 | 2 | none | OW | 34 | 296.5 |   |
| 1 | 3 | none | SF | 5 | 1404.2 |   |
| 1 | 3 | none | PN | 1 | 277.3 |   |
| 2 | 1 | none | SF | 56 | 14808 |   |
| 2 | 1 | none | PN | 39 | 12748 |   |
| 2 | 1 | none | AB | 1303 | 270267 |   |
| 2 | 1 | none | LC | 28 | 3669.7 |   |
| 2 | 1 | none | OW | 292 | 2433.5 |   |
| 2 | 2 | none | SF | 1310 | 311468 |   |
| 2 | 2 | none | PN | 342 | 98319.3 |   |
| 2 | 2 | none | AB | 917 | 190854 |   |
| 2 | 2 | none | LC | 530 | 66805 |   |
| 2 | 2 | none | OW | 132 | 1097.1 |   |
| 2 | 3 | none | SF | 1604 | 380366 |   |
| 2 | 3 | none | PN | 392 | 108218 |   |
| 2 | 3 | none | AB | 1110 | 229864 |   |
| 2 | 3 | none | LC | 532 | 68482.2 |   |
| 2 | 3 | none | OW | 202 | 1648.8 |   |
| 2 | 4 | A | SF | 1 | 356.8 |   |
| 2 | 4 | C | SF | 1 | 195 |   |
| 2 | 4 | none | SF | 1 | 235.7 |   |
| 2 | 4 | none | LC | 1 | 170.3 |   |
| 3 | 1 | A | PN | 17 | 4603 |   |
| 3 | 1 | B | PN | 71 | 19945.1 |   |
| 3 | 1 | none | LC | 3 | 386.6 |   |
| 3 | 1 | none | OW | 1 | 7.7 |   |
| 3 | 2 | none | SF | 2 | 476.2 |   |
| 3 | 2 | none | PN | 1 | 315.5 |   |
| 3 | 2 | none | LC | 1 | 94.8 |   |
| 3 | 3 | none | SF | 1763 | 416157 |   |
| 3 | 3 | none | PN | 761 | 221646 |   |
| 3 | 3 | none | AB | 852 | 184675 |   |
| 3 | 3 | none | LC | 545 | 68854.2 |   |
| 3 | 3 | none | OW | 341 | 2850.6 |   |
| 3 | 4 | A | SF | 3 | 904.2 |   |
| 3 | 4 | A | PN | 1 | 283.7 |   |
| 3 | 4 | A | AB | 1 | 217.4 |   |
| 3 | 4 | C | SF | 4 | 1108 |   |
| 3 | 4 | D | SF | 1 | 171.1 |   |
| 3 | 4 | E | SF | 12 | 2672.6 |   |
| 3 | 4 | E | AB | 1 | 203.9 |   |
| 3 | 4 | none | SF | 2080 | 491583 |   |
| 3 | 4 | none | PN | 896 | 268948 |   |
| 3 | 4 | none | AB | 648 | 143113 |   |
| 3 | 4 | none | LC | 783 | 97974.1 |   |

… (30 more rows in the original file)

… (1 more sheets in the original file: Checks)
