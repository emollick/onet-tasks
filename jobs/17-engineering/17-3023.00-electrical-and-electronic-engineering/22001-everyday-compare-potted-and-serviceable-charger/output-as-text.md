# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OBC-2425\_Cost\_Study\_Report.docx

[Open the file](output/OBC-2425_Cost_Study_Report.docx) · Word document, 301 KB

Production cost of the potted and serviceable designs. For the design review of March 26, 2026.  
Prepared by Alan Alvarado, Engineering Technologist, for Michelle Bowman, Product Engineering. March 20, 2026.

#### Result

**The serviceable charger costs \$2.00 more per good unit to build than the potted one, and it meets the gate.** The averages are \$133.11 and \$131.11. The 95% confidence interval on the difference runs from \$0.32 to \$3.69. Our procedure, EP-417, passes a design when the upper end of that interval is at or below the gate, here \$4.50.

**Without the first four serviceable lots, the difference is \$0.91.** The crew was learning the job on those lots. The interval is then −\$0.35 to \$2.17, well under the gate. It includes zero, so on the later lots alone we cannot say that either design costs more.

**The savings are not in oven energy.** Running the oven costs 11 cents a unit, and the new design saves 10 of them. The real savings are the potting compound (\$5.36 a unit) and scrap (\$3.83). They offset most of the \$11.49 that the serviceable design adds in parts.

Figure 1. Both comparisons end below the gate

(picture: Difference in cost per good unit with 95 percent confidence intervals, all lots and without the first four serviceable lots, against the 4.50 dollar gate. Both intervals end below the gate.)

These figures cover material, direct labor, cure energy, scrap and disposal. Die-cast tooling and warranty are not in them; Monique Collins will present those separately.

#### The two designs and the data

The potted charger (41-2425-06) sits in a finned aluminum tray filled with polyurethane compound and cured in an oven. It cannot be opened. The serviceable charger (41-2425-10) has a gasketed die-cast housing and a thin UV-cured coating on the boards. It can be opened, repaired and separated for recycling. Both use the same circuit boards.

The study uses every production lot of both designs closed on Line 3 from September 2025 to the March 13, 2026 export. Each lot gives one cost per good unit, and each counts equally.

Table 1. Lots in the study

| **Design**              | **Lots used** | **Units started** | **Good units** | **Scrapped** | **Scrap rate** |
|-------------------------|---------------|-------------------|----------------|--------------|----------------|
| Potted, 41-2425-06      | 25            | 2,920             | 2,829          | 91           | 3.1%           |
| Serviceable, 41-2425-10 | 14            | 1,160             | 1,158          | 2            | 0.2%           |

Two lots were left out because they were not production lots: 25-4276, the hand-built first article of the serviceable charger, and 25-4401, a trial of the potted charger with a compound we have since dropped. Lots with bad yield, oven trouble or heavy rework stayed in, as EP-417 requires.

All lots are costed at FY26 standard costs and rates. Setup cost is spread over the standard lot of 120 units for both designs, because the serviceable lots were smaller.

#### Cost per good unit

Figure 2. Serviceable lots cost more at first, then settled near \$132

(picture: Cost per good unit by lot in build order for each design. Potted lots scatter between 127 and 137 dollars with no run-in. Serviceable lots start at 134 to 140 dollars and settle near 132.)

Table 2. Summary by design

| **\$ per good unit**                | **Lots** | **Mean** | **Std. dev.** | **Minimum** | **Median** | **Maximum** |
|-------------------------------------|----------|----------|---------------|-------------|------------|-------------|
| Potted                              | 25       | \$131.11 | \$2.67        | \$126.65    | \$130.91   | \$137.50    |
| Serviceable, all lots               | 14       | \$133.11 | \$2.36        | \$130.97    | \$132.61   | \$139.76    |
| Serviceable, without the first four | 10       | \$132.02 | \$1.00        | \$130.97    | \$131.91   | \$133.60    |

The potted lots show no run-in. They vary mainly with the number of units scrapped. After the first four lots, the serviceable design is the steadier of the two.

#### Where the difference comes from

Figure 3. Parts add cost; compound and scrap give most of it back

(picture: Difference by cost element: fixed material plus 11.49, rework plus 0.87, cure energy minus 0.10, setup minus 0.40, run labor minus 0.66, scrap minus 3.83, bulk material minus 5.36, total plus 2.00.)

Table 3. Cost by element (serviceable minus potted; rounded figures may not add)

| **\$ per unit**                     | **Potted**   | **Serviceable** | **Difference** | **95% CI**           | **Difference without first four** |
|-------------------------------------|--------------|-----------------|----------------|----------------------|-----------------------------------|
| Fixed material (parts)              | \$98.70      | \$110.19        | \$11.49        | fixed                | \$11.49                           |
| Bulk material (compound or coating) | \$6.73       | \$1.37          | −\$5.36        | −\$5.42 to −\$5.31   | −\$5.37                           |
| Setup                               | \$0.83       | \$0.43          | −\$0.40        | −\$0.42 to −\$0.38   | −\$0.41                           |
| Run labor                           | \$20.24      | \$19.57         | −\$0.66        | −\$1.67 to \$0.34    | −\$1.30                           |
| Rework                              | \$0.47       | \$1.34          | \$0.87         | \$0.30 to \$1.44     | \$0.52                            |
| Cure energy                         | \$0.11       | \$0.01          | −\$0.10        | −\$0.11 to −\$0.10   | −\$0.11                           |
| Scrap                               | \$4.02       | \$0.20          | −\$3.83        | −\$4.87 to −\$2.79   | −\$3.91                           |
| **Total per good unit**             | **\$131.11** | **\$133.11**    | **\$2.00**     | **\$0.32 to \$3.69** | **\$0.91**                        |

- **Parts, +\$11.49.** The die-cast base and cover, gasket, vent, gap pads and captive screws cost \$24.61. The tray, cover and potting dam they replace cost \$13.12.

- **Compound, −\$5.36.** Each potted unit takes about 1.15 kg of compound, \$6.73 worth. The coating costs \$1.37.

- **Scrap, −\$3.83, and rework, +\$0.87.** We scrapped 91 of 2,920 potted units and 2 of 1,160 serviceable ones. More serviceable units go through rework (4.9% against 2.5%), which takes back part of the saving.

- **Run labor, −\$0.66.** Coating takes \$1.69 less labor than potting and the UV step \$1.06 less than the oven, but closing up and leak-checking the housing adds \$2.18. The interval includes zero. Without the first four lots the saving is \$1.30 and the interval, \$0.54 to \$2.05, is clear of zero.

- **Cure energy, −\$0.10.** This is from the meters on both machines. Even with the labor to load and unload the oven, the oven step saves \$1.16 a unit, well behind compound and scrap.

#### Checks on the result

One lot in each design stands apart from the rest: 25-4267 (potted, twelve units scrapped after the compound mix drifted) and 25-4336 (serviceable, seven units reworked, mostly pinched gaskets). Both are valid production lots. The comparison was repeated without each of them.

Table 4. The gate is met in every version

| **Comparison**                          | **Difference** | **95% CI**           | **p-value** | **Gate, \$4.50** |
|-----------------------------------------|----------------|----------------------|-------------|------------------|
| **All production lots (main result)**   | **\$2.00**     | **\$0.32 to \$3.69** | **0.022**   | **Meets**        |
| Without the first four serviceable lots | \$0.91         | −\$0.35 to \$2.17    | 0.150       | Meets            |
| All lots, less 25-4267                  | \$2.27         | \$0.64 to \$3.89     | 0.008       | Meets            |
| All lots, less 25-4336                  | \$1.49         | \$0.14 to \$2.84     | 0.031       | Meets            |
| Without the first four, less 25-4267    | \$1.18         | \$0.01 to \$2.35     | 0.049       | Meets            |
| Rank test, all lots                     | \$1.82         | \$0.29 to \$3.64     | 0.015       | Meets            |
| Rank test, without the first four       | \$0.77         | −\$0.38 to \$2.43    | 0.130       | Meets            |

The p-value tests whether the two designs cost the same; below 0.05 is usually read as a real difference. The main method is a two-sample t test that does not assume equal variances. The serviceable costs are clearly not normally distributed (Shapiro-Wilk p = 0.008) because of the early lots, so EP-417 calls for a rank test as well. Its “difference” is the median shift between lots. It agrees.

Only one finding is sensitive. Without the first four lots, the difference includes zero, but it just excludes zero if 25-4267 is dropped too. Either way it is under the gate.

#### Limits

- **Part prices.** The intervals cover lot-to-lot variation, not price changes. If the serviceable parts came in more than about \$0.81 a unit above standard cost, the main result would no longer meet the gate. Without the first four lots, that margin is \$2.33.

- **Short record.** The serviceable design has 14 lots, built from November 2025 to February 2026 on one line. Four were at the standard size of 120 and none was larger.

- **Status LED fault.** Lots 26-4641 and 26-4669 each had eight units reworked for dim LEDs from one supplier date code. The potted lots that month used another date code. Set against the other later lots, this adds about 12 cents to the serviceable average. It is a supplier fault, so the main result may slightly overstate what the design itself costs.

Every lot in the study, with its rates and formulas, is in OBC-2425_Cost_Study_Workbook.xlsx. The Lot_Trace sheet works any single lot step by step.

## OBC-2425\_Cost\_Study\_Workbook.xlsx

[Open the file](output/OBC-2425_Cost_Study_Workbook.xlsx) · Excel workbook, 108 KB

**Sheet: Summary**

| OBC-2425 production cost: potted vs. serviceable |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Workbook behind the report for the March 26, 2026 design review. EP-417 Rev D. FY26 rates. Material, labor, cure energy, scrap and disposal only. |   |   |   |   |   |   |   |   |
| \$ per good unit | Potted | Serviceable | Difference | 95% CI low | 95% CI high | p-value | Gate | Result |
| All production lots (main result) | 131.112 | 133.112 | 2.0005 | 0.3154 | 3.6855 | 0.0216 | 4.5 | MEETS GATE |
| Without the first four serviceable lots | 131.112 | 132.025 | 0.913 | -0.3484 | 2.1744 | 0.1503 | 4.5 | MEETS GATE |
| Where the difference comes from | Potted | Serviceable | Difference | 95% CI low | 95% CI high | p-value | Difference without first four |   |
| Fixed material | 98.703 | 110.191 | 11.488 | 11.488 | 11.488 | none | 11.488 |   |
| Bulk material | 6.7322 | 1.3675 | -5.3648 | -5.4179 | -5.3117 | 0 | -5.3728 |   |
| Setup | 0.8328 | 0.4319 | -0.4009 | -0.4247 | -0.3772 | 0 | -0.4088 |   |
| Run labor | 20.2356 | 19.5729 | -0.6627 | -1.6659 | 0.3406 | 0.1805 | -1.2956 |   |
| Rework | 0.4689 | 1.343 | 0.874 | 0.3048 | 1.4433 | 0.0053 | 0.5228 |   |
| Cure energy | 0.1145 | 0.0096 | -0.1049 | -0.1111 | -0.0987 | 0 | -0.1059 |   |
| Scrap | 4.0244 | 0.1961 | -3.8283 | -4.8682 | -2.7884 | 0 | -3.9146 |   |
| Total cost per good unit | 131.112 | 133.112 | 2.0005 | 0.3154 | 3.6855 | 0.0216 | 0.913 |   |
| Data and arithmetic checks | All OK |   |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |   |
| Rates | All rates, prices, the standard lot N, the gate and the meter multipliers. Change them here and everything follows. |   |   |   |   |   |   |   |
| Lot\_Cost | Every lot by cost element. The main calculation. |   |   |   |   |   |   |   |
| Stats | Means, spread, confidence intervals, gate, outlier checks. |   |   |   |   |   |   |   |
| Charts | Build-order plot and cost elements. |   |   |   |   |   |   |   |
| Lot\_Trace | Pick any lot and see its records and arithmetic step by step. |   |   |   |   |   |   |   |
| Labor\_by\_Op | Run labor split by operation, and what the oven step is worth. |   |   |   |   |   |   |   |
| Rank\_Test | The rank test that confirms the t result. |   |   |   |   |   |   |   |
| Lot\_Notes | Lots left out and why; odd lots kept. |   |   |   |   |   |   |   |
| Checks | Reconciliation to the source files. |   |   |   |   |   |   |   |
| BOM\_06, BOM\_10 | Costed BOMs. |   |   |   |   |   |   |   |
| MES\_LotOps, MES\_MatlTrans | MES exports of March 13, 2026, with a cost column added. |   |   |   |   |   |   |   |
| Energy\_OV3, Energy\_UV1 | Cure meter log, with kWh added. |   |   |   |   |   |   |   |
| Colors: blue on cream = input. Light blue = added calculation or key result. |   |   |   |   |   |   |   |   |

**Sheet: Rates**

| Rates, prices and study settings |   |   |   |   |
|---|---|---|---|---|
| Blue cells on cream are inputs. Every other sheet reads them from here. Part prices are on BOM\_06 and BOM\_10. |   |   |   |   |
| Item | Value | Unit | Source / note | Name used in formulas |
| Standard lot, N | 120 | units | M. Bowman request, March 16, 2026 (EP-417 4.1) | N\_STD |
| Cost gate | 4.5 | \$/unit | M. Bowman request, March 16, 2026 (EP-417 6.1) | GATE |
| Confidence level | 0.95 |   | EP-417 5.3 | CONF |
| Labor, L3-ASSY | 37.2 | \$/labor hour | Rates FY26, ref. CA-26-014. Includes fringe and variable overhead. | R\_ASSY |
| Labor, L3-ENCAP | 39.6 | \$/labor hour | Rates FY26, ref. CA-26-014. Potting, coating and cure. | R\_ENCAP |
| Labor, L3-TEST | 43.8 | \$/labor hour | Rates FY26, ref. CA-26-014 | R\_TEST |
| Labor, L3-RWK | 43.8 | \$/labor hour | Rates FY26, ref. CA-26-014. Rework is done by test technicians. | R\_RWK |
| Electricity, Plant 1 blended | 0.0872 | \$/kWh | Rates FY26, ref. CA-26-014. 12-month average, energy and demand. | R\_KWH |
| Compound 71-0330 | 5.85 | \$/kg | Rates FY26, ref. CA-26-014. Same as BOM\_06 line 220. | P\_CMPD |
| Coating 71-0518 | 0.148 | \$/mL | Rates FY26, ref. CA-26-014. Same as BOM\_10 line 250. | P\_COAT |
| Disposal, PU purge waste | 2.15 | \$/kg | Rates FY26, ref. CA-26-014 | D\_CMPD |
| Disposal, coating purge | 0 | \$/mL | Rates FY26, ref. CA-26-014. Cured on wipes, general trash. | D\_COAT |
| Disposal, scrapped 41-2425-06 | 3.1 | \$/unit | Rates FY26, ref. CA-26-014. Landfilled as mixed waste. | D\_06 |
| Disposal, scrapped 41-2425-10 | -1.85 | \$/unit | Rates FY26, ref. CA-26-014. Negative = credit from the recycler. | D\_10 |
| OV-3 oven meter multiplier | 40 | kWh per register kWh | Cure energy log: PM-3307, CTs 200:5, register reads secondary kWh. | M\_OV3 |
| UV-1 conveyor meter multiplier | 1 | kWh per register kWh | Cure energy log: PM-3312, direct connected. | M\_UV1 |
| Fixed material, 41-2425-06 | 98.703 | \$/unit | Sum of the FIXED lines on BOM\_06 | FIX\_06 |
| Fixed material, 41-2425-10 | 110.191 | \$/unit | Sum of the FIXED lines on BOM\_10 | FIX\_10 |

**Sheet: Lot\_Cost**

| Cost of every production lot, EP-417 section 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one lot, in build order within its design. Lot dollars on the left, dollars per unit on the right. The seven elements (W to AC) add to the cost per good unit (V). First article 25-4276 and trial 25-4401 are left out; see Lot\_Notes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot |   |   |   |   | Units |   |   | Setup, \$ per lot (S) |   |   | Other costs, \$ per lot (V) |   |   |   |   |
| Lot | Part no. | First op date | Build order | Run-in lot? | Started, n | Good, g | Scrapped, x | Setup labor | Purge + disposal | S total | Fixed material | Bulk material | Run labor | Rework labor | Rework parts |
| 25-4141 | 41-2425-06 | 2025-09-03 | 1 |   | 120 | 119 | 1 | 64.67 | 28.8 | 93.47 | 11844.4 | 796.77 | 2257.78 | 38.69 | 23.73 |
| 25-4157 | 41-2425-06 | 2025-09-10 | 2 |   | 80 | 79 | 1 | 72.36 | 36 | 108.36 | 7896.24 | 556.335 | 1459.33 | 24.82 | 8.75 |
| 25-4167 | 41-2425-06 | 2025-09-18 | 3 |   | 120 | 116 | 4 | 60.93 | 36 | 96.93 | 11844.4 | 823.095 | 2385.12 | 40.88 | 19.19 |
| 25-4174 | 41-2425-06 | 2025-09-23 | 4 |   | 160 | 158 | 2 | 64.77 | 36 | 100.77 | 15792.5 | 1093.95 | 3256.57 | 38.69 | 13.98 |
| 25-4190 | 41-2425-06 | 2025-09-29 | 5 |   | 80 | 78 | 2 | 63.01 | 34.4 | 97.41 | 7896.24 | 534.69 | 1666.21 | 0 | 0 |
| 25-4210 | 41-2425-06 | 2025-10-06 | 6 |   | 160 | 153 | 7 | 63.65 | 30.4 | 94.05 | 15792.5 | 1048.32 | 3440.64 | 44.53 | 16.14 |
| 25-4231 | 41-2425-06 | 2025-10-13 | 7 |   | 80 | 78 | 2 | 58.39 | 34.4 | 92.79 | 7896.24 | 534.105 | 1672 | 10.22 | 7.47 |
| 25-4251 | 41-2425-06 | 2025-10-21 | 8 |   | 120 | 118 | 2 | 60.89 | 33.6 | 94.49 | 11844.4 | 827.775 | 2360.15 | 35.04 | 8.78 |
| 25-4260 | 41-2425-06 | 2025-10-27 | 9 |   | 40 | 40 | 0 | 65.58 | 34.4 | 99.98 | 3948.12 | 270.855 | 801.96 | 22.63 | 9.03 |
| 25-4267 | 41-2425-06 | 2025-11-03 | 10 |   | 160 | 148 | 12 | 60.34 | 33.6 | 93.94 | 15792.5 | 1066.45 | 3272.37 | 27.74 | 10.64 |
| 25-4284 | 41-2425-06 | 2025-11-10 | 11 |   | 120 | 115 | 5 | 69.53 | 32.8 | 102.33 | 11844.4 | 778.05 | 2464.32 | 25.55 | 8.95 |
| 25-4320 | 41-2425-06 | 2025-11-17 | 12 |   | 120 | 115 | 5 | 65.69 | 35.2 | 100.89 | 11844.4 | 806.715 | 2357.89 | 15.33 | 4.64 |
| 25-4343 | 41-2425-06 | 2025-11-24 | 13 |   | 120 | 117 | 3 | 67 | 43.2 | 110.2 | 11844.4 | 803.79 | 2444.37 | 47.45 | 24.09 |
| 25-4361 | 41-2425-06 | 2025-12-02 | 14 |   | 120 | 115 | 5 | 65.52 | 28.8 | 94.32 | 11844.4 | 803.205 | 2529.36 | 57.67 | 32.08 |
| 25-4380 | 41-2425-06 | 2025-12-08 | 15 |   | 120 | 115 | 5 | 65.3 | 34.4 | 99.7 | 11844.4 | 816.66 | 2363.15 | 96.36 | 46.95 |
| 25-4436 | 41-2425-06 | 2025-12-22 | 16 |   | 160 | 155 | 5 | 63.93 | 34.4 | 98.33 | 15792.5 | 1087.52 | 3314.58 | 45.99 | 14.37 |
| 26-4464 | 41-2425-06 | 2026-01-05 | 17 |   | 120 | 116 | 4 | 62.22 | 40 | 102.22 | 11844.4 | 808.47 | 2529.37 | 70.08 | 22.48 |
| 26-4483 | 41-2425-06 | 2026-01-12 | 18 |   | 160 | 159 | 1 | 64 | 36.8 | 100.8 | 15792.5 | 1084.01 | 3200.18 | 40.88 | 19.25 |
| 26-4520 | 41-2425-06 | 2026-01-19 | 19 |   | 160 | 157 | 3 | 61.47 | 31.2 | 92.67 | 15792.5 | 1100.97 | 3427.62 | 47.45 | 22.09 |
| 26-4555 | 41-2425-06 | 2026-01-26 | 20 |   | 80 | 78 | 2 | 60.56 | 30.4 | 90.96 | 7896.24 | 538.2 | 1639.87 | 43.8 | 21.69 |
| 26-4588 | 41-2425-06 | 2026-02-02 | 21 |   | 120 | 112 | 8 | 61.49 | 41.6 | 103.09 | 11844.4 | 807.885 | 2375.4 | 36.5 | 19.66 |
| 26-4625 | 41-2425-06 | 2026-02-09 | 22 |   | 120 | 117 | 3 | 69.02 | 45.6 | 114.62 | 11844.4 | 808.47 | 2456.58 | 36.5 | 22.17 |
| 26-4649 | 41-2425-06 | 2026-02-16 | 23 |   | 120 | 117 | 3 | 69.88 | 38.4 | 108.28 | 11844.4 | 796.77 | 2346.91 | 34.31 | 9.43 |
| 26-4686 | 41-2425-06 | 2026-02-23 | 24 |   | 120 | 115 | 5 | 68.32 | 36 | 104.32 | 11844.4 | 795.015 | 2407.89 | 43.07 | 17.26 |
| 26-4708 | 41-2425-06 | 2026-03-02 | 25 |   | 40 | 39 | 1 | 69.93 | 33.6 | 103.53 | 3948.12 | 268.515 | 810.85 | 10.22 | 4.3 |
| 25-4305 | 41-2425-10 | 2025-11-12 | 1 | Yes | 40 | 40 | 0 | 43.78 | 8.88 | 52.66 | 4407.64 | 52.54 | 878.86 | 40.88 | 10.4 |
| 25-4336 | 41-2425-10 | 2025-11-20 | 2 | Yes | 40 | 40 | 0 | 48.01 | 9.62 | 57.63 | 4407.64 | 56.98 | 951.08 | 95.63 | 59.25 |
| 25-4352 | 41-2425-10 | 2025-12-01 | 3 | Yes | 80 | 79 | 1 | 43.81 | 8.88 | 52.69 | 8815.28 | 112.48 | 1535.93 | 37.23 | 26.15 |
| 25-4389 | 41-2425-10 | 2025-12-09 | 4 | Yes | 40 | 40 | 0 | 45.69 | 8.14 | 53.83 | 4407.64 | 56.24 | 786.95 | 56.94 | 60.56 |
| 25-4419 | 41-2425-10 | 2025-12-16 | 5 |   | 80 | 80 | 0 | 45.61 | 8.14 | 53.75 | 8815.28 | 113.22 | 1629.25 | 49.64 | 20.08 |
| 25-4447 | 41-2425-10 | 2025-12-22 | 6 |   | 80 | 80 | 0 | 44.18 | 8.14 | 52.32 | 8815.28 | 111 | 1502.97 | 27.01 | 17.01 |
| 26-4474 | 41-2425-10 | 2026-01-06 | 7 |   | 80 | 80 | 0 | 42.94 | 8.88 | 51.82 | 8815.28 | 111.74 | 1553.86 | 45.99 | 34.23 |
| 26-4503 | 41-2425-10 | 2026-01-13 | 8 |   | 120 | 120 | 0 | 40.75 | 9.62 | 50.37 | 13222.9 | 164.28 | 2208.65 | 56.21 | 21.65 |
| 26-4539 | 41-2425-10 | 2026-01-21 | 9 |   | 80 | 80 | 0 | 38.3 | 8.14 | 46.44 | 8815.28 | 105.82 | 1409.69 | 56.21 | 58.74 |
| 26-4574 | 41-2425-10 | 2026-01-28 | 10 |   | 120 | 120 | 0 | 43.74 | 8.14 | 51.88 | 13222.9 | 153.18 | 2174.97 | 74.46 | 48.71 |
| 26-4605 | 41-2425-10 | 2026-02-04 | 11 |   | 80 | 80 | 0 | 40.38 | 8.88 | 49.26 | 8815.28 | 116.92 | 1612.81 | 18.98 | 8.61 |
| 26-4641 | 41-2425-10 | 2026-02-10 | 12 |   | 120 | 120 | 0 | 44.22 | 8.14 | 52.36 | 13222.9 | 154.66 | 2119.11 | 97.82 | 102.29 |
| 26-4669 | 41-2425-10 | 2026-02-18 | 13 |   | 120 | 119 | 1 | 38.22 | 11.1 | 49.32 | 13222.9 | 156.88 | 2273.5 | 98.55 | 97.8 |
| 26-4701 | 41-2425-10 | 2026-02-24 | 14 |   | 80 | 80 | 0 | 43.13 | 8.14 | 51.27 | 8815.28 | 109.52 | 1592.57 | 30.66 | 27.93 |
| Mean, potted 41-2425-06 (25 lots) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean, serviceable 41-2425-10 (14 lots) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean, serviceable without the first four lots (10 lots) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Stats**

| Statistics, EP-417 section 5 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Differences are serviceable (new) minus potted (current), \$ per good unit. Each lot counts once. All cells are live except the Shapiro-Wilk figures in block G. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Cost per good unit (5.2) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Potted 41-2425-06 | Serviceable 41-2425-10 | Serviceable, without first four lots |   |   |   |   |   |   |   |   |   |
| Lots | 25 | 14 | 10 |   |   |   |   |   |   |   |   |   |
| Mean | 131.112 | 133.112 | 132.025 |   |   |   |   |   |   |   |   |   |
| Standard deviation | 2.6653 | 2.3561 | 1.001 |   |   |   |   |   |   |   |   |   |
| Minimum | 126.649 | 130.968 | 130.968 |   |   |   |   |   |   |   |   |   |
| Median | 130.909 | 132.607 | 131.908 |   |   |   |   |   |   |   |   |   |
| Maximum | 137.499 | 139.758 | 133.597 |   |   |   |   |   |   |   |   |   |
| B. All production lots (main result; 5.3, 5.5) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Mean, potted | Mean, serviceable | Difference | Var/lots, potted | Var/lots, serviceable | Std. error | Degrees of freedom | t, two-sided | 95% CI low | 95% CI high | p-value |   |
| Fixed material | 98.703 | 110.191 | 11.488 | - | - | - | - | - | 11.488 | 11.488 | none |   |
| Bulk material | 6.7322 | 1.3675 | -5.3648 | 0.0005 | 0.0002 | 0.0262 | 36.9441 | 2.0263 | -5.4179 | -5.3117 | 0 |   |
| Setup | 0.8328 | 0.4319 | -0.4009 | 0.0001 | 0 | 0.0117 | 35.2359 | 2.0296 | -0.4247 | -0.3772 | 0 |   |
| Run labor | 20.2356 | 19.5729 | -0.6627 | 0.0227 | 0.2012 | 0.4732 | 15.9862 | 2.1201 | -1.6659 | 0.3406 | 0.1805 |   |
| Rework | 0.4689 | 1.343 | 0.874 | 0.0025 | 0.0679 | 0.2653 | 13.9529 | 2.1455 | 0.3048 | 1.4433 | 0.0053 |   |
| Cure energy | 0.1145 | 0.0096 | -0.1049 | 0 | 0 | 0.003 | 25.6129 | 2.057 | -0.1111 | -0.0987 | 0 |   |
| Scrap | 4.0244 | 0.1961 | -3.8283 | 0.2388 | 0.0186 | 0.5073 | 27.5732 | 2.0498 | -4.8682 | -2.7884 | 0 |   |
| Total cost per good unit | 131.112 | 133.112 | 2.0005 | 0.2842 | 0.3965 | 0.825 | 29.9712 | 2.0424 | 0.3154 | 3.6855 | 0.0216 |   |
| C. Without the first four serviceable lots |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Mean, potted | Mean, serviceable | Difference | Var/lots, potted | Var/lots, serviceable | Std. error | Degrees of freedom | t, two-sided | 95% CI low | 95% CI high | p-value |   |
| Fixed material | 98.703 | 110.191 | 11.488 | - | - | - | - | - | 11.488 | 11.488 | none |   |
| Bulk material | 6.7322 | 1.3594 | -5.3728 | 0.0005 | 0.0004 | 0.0285 | 29.1109 | 2.0449 | -5.431 | -5.3145 | 0 |   |
| Setup | 0.8328 | 0.424 | -0.4088 | 0.0001 | 0 | 0.0116 | 32.6709 | 2.0353 | -0.4324 | -0.3853 | 0 |   |
| Run labor | 20.2356 | 18.94 | -1.2956 | 0.0227 | 0.1005 | 0.351 | 13.2692 | 2.1559 | -2.0523 | -0.539 | 0.0026 |   |
| Rework | 0.4689 | 0.9918 | 0.5228 | 0.0025 | 0.0209 | 0.153 | 11.1911 | 2.1964 | 0.1868 | 0.8589 | 0.0056 |   |
| Cure energy | 0.1145 | 0.0086 | -0.1059 | 0 | 0 | 0.003 | 24.269 | 2.0627 | -0.112 | -0.0998 | 0 |   |
| Scrap | 4.0244 | 0.1098 | -3.9146 | 0.2388 | 0.0121 | 0.5008 | 26.3056 | 2.0544 | -4.9435 | -2.8858 | 0 |   |
| Total cost per good unit | 131.112 | 132.025 | 0.913 | 0.2842 | 0.1002 | 0.62 | 32.9759 | 2.0346 | -0.3484 | 2.1744 | 0.1503 |   |
| D. Cost gate (6.1): met when the upper end of the 95% CI is at or below the gate |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Gate | 95% CI high | Room under the gate | Result |   |   |   |   |   |   |   |   |
| All production lots (main result) | 4.5 | 3.6855 | 0.8145 | MEETS GATE |   |   |   |   |   |   |   |   |
| Without the first four serviceable lots | 4.5 | 2.1744 | 2.3256 | MEETS GATE |   |   |   |   |   |   |   |   |
| E. Lots that stand apart (5.6): outside the box-plot fences, Q1 - 1.5 IQR to Q3 + 1.5 IQR |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Q1 | Q3 | Low fence | High fence | Lots outside | Largest outlier | Its cost |   |   |   |   |   |
| Potted | 129.602 | 132.626 | 125.066 | 137.162 | 1 | 25-4267 | 137.499 |   |   |   |   |   |
| Serviceable | 131.278 | 133.663 | 127.702 | 137.239 | 1 | 25-4336 | 139.758 |   |   |   |   |   |
| Serviceable, without first four | 131.107 | 132.621 | 128.836 | 134.892 | 0 | none |   |   |   |   |   |   |
| F. Total cost comparison repeated without those lots |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Mean, potted | Mean, serviceable | Difference | Var/lots, potted | Var/lots, serviceable | Std. error | Degrees of freedom | t, two-sided | 95% CI low | 95% CI high | p-value | Against gate |
| All lots, less 25-4267 (potted) | 130.845 | 133.112 | 2.2666 | 0.2319 | 0.3965 | 0.7927 | 27.3609 | 2.0506 | 0.6411 | 3.8921 | 0.008 | MEETS |
| All lots, less 25-4336 (serviceable) | 131.112 | 132.601 | 1.4892 | 0.2842 | 0.1577 | 0.6647 | 35.91 | 2.0283 | 0.141 | 2.8375 | 0.0313 | MEETS |
| All lots, less both | 130.845 | 132.601 | 1.7554 | 0.2319 | 0.1577 | 0.6242 | 34.4134 | 2.0313 | 0.4875 | 3.0233 | 0.0081 | MEETS |
| Less first four serviceable lots and 25-4267 | 130.845 | 132.025 | 1.1792 | 0.2319 | 0.1002 | 0.5763 | 31.9336 | 2.0371 | 0.0053 | 2.3531 | 0.049 | MEETS |
| G. Shape of the samples (5.4) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Skewness | Shapiro-Wilk W (pasted) | Shapiro-Wilk p (pasted) |   |   |   |   |   |   |   |   |   |
| Potted | 0.3504 | 0.9691 | 0.6212 |   |   |   |   |   |   |   |   |   |
| Serviceable | 1.8327 | 0.8141 | 0.0075 |   |   |   |   |   |   |   |   |   |
| Serviceable, without first four | 0.3679 | 0.8669 | 0.092 |   |   |   |   |   |   |   |   |   |
| Excel has no Shapiro-Wilk function. The W and p values were calculated in SciPy from Lot\_Cost column V at N = 120 and pasted. Below 0.05 means clearly not normal, so the rank test on Rank\_Test applies. |   |   |   |   |   |   |   |   |   |   |   |   |
| Excel's T.INV.2T cuts the Welch degrees of freedom to a whole number. The t value here comes from BETAINV, which does not. For the p-value of the total, TTEST type 3 gives the same figure (see Checks). |   |   |   |   |   |   |   |   |   |   |   |   |
| Fixed material is a standard cost, the same for every lot of a design, so its difference has no lot-to-lot interval. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Charts**

- Cost per good unit in build order (EP-417 5.1), and where the difference comes from
- The charts read Lot\_Cost and Stats.

(2 charts on this sheet)

**Sheet: Lot\_Trace**

| Trace one lot |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Pick a lot number in the cream cell. The sheet pulls its records and works EP-417 4.2 step by step. |   |   |   |   |   |   |
| Lot | 25-4267 |   |   |   |   |   |
| Part no. | 41-2425-06 |   |   |   |   |   |
| Units started, n | 160 |   |   |   |   |   |
| Good units, g (out of op 50) | 148 |   |   |   |   |   |
| Scrapped units, x | 12 |   |   |   |   |   |
| Labor (MES\_LotOps) |   |   |   |   |   |   |
| Operation | Setup min | Run min | Rate, \$/h | Setup \$ | Run \$ | Charged to |
| 20 Final assembly | 15 | 2358 | 37.2 | 9.3 | 1461.96 | Setup; run labor |
| 25 Functional test | 11 | 407 | 43.8 | 8.03 | 297.11 | Setup; run labor |
| 30 Pot / mask + UV coat | 47 | 1023 | 39.6 | 31.02 | 675.18 | Setup; run labor |
| 40 Oven load-unload / UV cure + inspect | 6 | 416 | 39.6 | 3.96 | 274.56 | Setup; run labor |
| 45 Close up + leak check | 0 | 0 | 0 | 0 | 0 | Setup; run labor |
| 50 Final test + hipot | 11 | 772 | 43.8 | 8.03 | 563.56 | Setup; run labor |
| 60 Rework | 0 | 38 | 43.8 | 0 | 27.74 | Rework |
| Material (MES\_MatlTrans) and energy (meter log) |   |   |   |   |   |   |
| Item | Quantity | Price | Disposal | \$ per lot |   | Charged to |
| Compound or coating in product (kg or mL) | 182.3 | 5.85 | 0 | 1066.45 |   | Bulk material |
| Compound or coating purged (kg or mL) | 4.2 | 5.85 | 2.15 | 33.6 |   | Setup |
| Rework parts |   |   |   | 10.64 |   | Rework |
| Fixed material: units started × BOM | 160 | 98.703 |   | 15792.5 |   | Fixed material |
| Meter start reading | 3363.66 |   |   |   |   |   |
| Meter end reading | 3368.75 |   |   |   |   |   |
| Multiplier | 40 |   |   |   |   |   |
| kWh | 203.6 |   |   |   |   |   |
| Cure energy, \$ per lot | 17.7539 |   |   |   |   |   |
| Cost per good unit (EP-417 4.2) |   |   |   |   |   |   |
| Element | \$ per lot | Divided by | \$ per unit | Lot\_Cost says | Agrees? |   |
| Fixed material | 15792.5 | 160 | 98.703 | 98.703 | OK |   |
| Bulk material | 1066.45 | 160 | 6.6653 | 6.6653 | OK |   |
| Setup, S | 93.94 | 120 | 0.7828 | 0.7828 | OK |   |
| Run labor | 3272.37 | 160 | 20.4523 | 20.4523 | OK |   |
| Rework | 38.38 | 160 | 0.2399 | 0.2399 | OK |   |
| Cure energy | 17.7539 | 160 | 0.111 | 0.111 | OK |   |
| Scrap: C less the six above |   |   | 10.5449 | 10.5449 | OK |   |
| C = (S/N + V/n + x·d/n) × n/g |   |   | 137.499 | 137.499 | OK |   |

**Sheet: Labor\_by\_Op**

| Run labor by operation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Per unit started, from MES\_LotOps. Op 60 (rework) is shown for completeness; its labor is charged to Rework, not Run labor. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | \$ per unit started |   |   |   |   |   |   |   | Labor minutes per unit started |   |   |   |   |
| Lot | Part no. | Units started | 20 Final assembly | 25 Functional test | 30 Pot / mask + UV coat | 40 Oven load-unload / UV cure + inspect | 45 Close up + leak check | 50 Final test + hipot | 60 Rework | Run labor (ops 20-50) | 20 Final assembly | 25 Functional test | 30 Pot / mask + UV coat | 40 Oven load-unload / UV cure + inspect | 45 Close up + leak check |
| 25-4141 | 41-2425-06 | 120 | 7.8223 | 1.9527 | 3.9105 | 1.826 | 0 | 3.3032 | 0.3224 | 18.8148 | 12.6167 | 2.675 | 5.925 | 2.7667 | 0 |
| 25-4157 | 41-2425-06 | 80 | 7.7035 | 1.9163 | 3.7868 | 1.5593 | 0 | 3.2759 | 0.3103 | 18.2416 | 12.425 | 2.625 | 5.7375 | 2.3625 | 0 |
| 25-4167 | 41-2425-06 | 120 | 8.525 | 1.898 | 3.982 | 1.9305 | 0 | 3.5405 | 0.3407 | 19.876 | 13.75 | 2.6 | 6.0333 | 2.925 | 0 |
| 25-4174 | 41-2425-06 | 160 | 8.7149 | 1.8798 | 4.2157 | 1.8521 | 0 | 3.6911 | 0.2418 | 20.3536 | 14.0563 | 2.575 | 6.3875 | 2.8062 | 0 |
| 25-4190 | 41-2425-06 | 80 | 8.3622 | 2.3999 | 4.653 | 1.7078 | 0 | 3.7048 | 0 | 20.8276 | 13.4875 | 3.2875 | 7.05 | 2.5875 | 0 |
| 25-4210 | 41-2425-06 | 160 | 9.021 | 2.3269 | 4.6159 | 1.7078 | 0 | 3.8325 | 0.2783 | 21.504 | 14.55 | 3.1875 | 6.9938 | 2.5875 | 0 |
| 25-4231 | 41-2425-06 | 80 | 8.9047 | 2.1353 | 4.62 | 1.6995 | 0 | 3.5405 | 0.1278 | 20.9 | 14.3625 | 2.925 | 7 | 2.575 | 0 |
| 25-4251 | 41-2425-06 | 120 | 8.215 | 2.0623 | 4.268 | 1.716 | 0 | 3.4067 | 0.292 | 19.6679 | 13.25 | 2.825 | 6.4667 | 2.6 | 0 |
| 25-4260 | 41-2425-06 | 40 | 8.401 | 2.117 | 4.0425 | 1.7655 | 0 | 3.723 | 0.5657 | 20.049 | 13.55 | 2.9 | 6.125 | 2.675 | 0 |
| 25-4267 | 41-2425-06 | 160 | 9.1372 | 1.8569 | 4.2199 | 1.716 | 0 | 3.5223 | 0.1734 | 20.4523 | 14.7375 | 2.5438 | 6.3937 | 2.6 | 0 |
| 25-4284 | 41-2425-06 | 120 | 8.68 | 2.2387 | 4.422 | 1.7765 | 0 | 3.4188 | 0.2129 | 20.536 | 14 | 3.0667 | 6.7 | 2.6917 | 0 |
| 25-4320 | 41-2425-06 | 120 | 8.2925 | 2.0379 | 4.1635 | 1.639 | 0 | 3.5162 | 0.1278 | 19.6491 | 13.375 | 2.7917 | 6.3083 | 2.4833 | 0 |
| 25-4343 | 41-2425-06 | 120 | 8.3287 | 2.1474 | 4.499 | 1.7325 | 0 | 3.6622 | 0.3954 | 20.3697 | 13.4333 | 2.9417 | 6.8167 | 2.625 | 0 |
| 25-4361 | 41-2425-06 | 120 | 8.6335 | 2.3786 | 4.5045 | 1.881 | 0 | 3.6804 | 0.4806 | 21.078 | 13.925 | 3.2583 | 6.825 | 2.85 | 0 |
| 25-4380 | 41-2425-06 | 120 | 8.5302 | 1.9041 | 4.048 | 1.804 | 0 | 3.4067 | 0.803 | 19.6929 | 13.7583 | 2.6083 | 6.1333 | 2.7333 | 0 |
| 25-4436 | 41-2425-06 | 160 | 8.3274 | 2.0851 | 4.3684 | 1.8975 | 0 | 4.0378 | 0.2874 | 20.7161 | 13.4313 | 2.8563 | 6.6188 | 2.875 | 0 |
| 26-4464 | 41-2425-06 | 120 | 9.0313 | 2.0379 | 4.598 | 1.8095 | 0 | 3.6013 | 0.584 | 21.0781 | 14.5667 | 2.7917 | 6.9667 | 2.7417 | 0 |
| 26-4483 | 41-2425-06 | 160 | 8.4552 | 2.1444 | 3.993 | 1.8315 | 0 | 3.577 | 0.2555 | 20.0011 | 13.6375 | 2.9375 | 6.05 | 2.775 | 0 |
| 26-4520 | 41-2425-06 | 160 | 9.1876 | 2.0668 | 4.2488 | 2.5204 | 0 | 3.3991 | 0.2966 | 21.4226 | 14.8187 | 2.8312 | 6.4375 | 3.8188 | 0 |
| 26-4555 | 41-2425-06 | 80 | 8.6955 | 2.0987 | 4.4467 | 1.7078 | 0 | 3.5496 | 0.5475 | 20.4984 | 14.025 | 2.875 | 6.7375 | 2.5875 | 0 |
| 26-4588 | 41-2425-06 | 120 | 8.0548 | 2.0379 | 4.334 | 1.8095 | 0 | 3.5587 | 0.3042 | 19.795 | 12.9917 | 2.7917 | 6.5667 | 2.7417 | 0 |
| 26-4625 | 41-2425-06 | 120 | 8.6645 | 2.0318 | 4.433 | 1.826 | 0 | 3.5162 | 0.3042 | 20.4715 | 13.975 | 2.7833 | 6.7167 | 2.7667 | 0 |
| 26-4649 | 41-2425-06 | 120 | 8.3648 | 1.9771 | 3.982 | 1.6445 | 0 | 3.5892 | 0.2859 | 19.5576 | 13.4917 | 2.7083 | 6.0333 | 2.4917 | 0 |
| 26-4686 | 41-2425-06 | 120 | 8.215 | 2.0623 | 4.455 | 1.793 | 0 | 3.5405 | 0.3589 | 20.0658 | 13.25 | 2.825 | 6.75 | 2.7167 | 0 |
| 26-4708 | 41-2425-06 | 40 | 7.9825 | 2.336 | 4.752 | 1.8975 | 0 | 3.3032 | 0.2555 | 20.2712 | 12.875 | 3.2 | 7.2 | 2.875 | 0 |
| 25-4305 | 41-2425-10 | 40 | 9.858 | 2.0623 | 2.97 | 0.7425 | 2.7435 | 3.5953 | 1.022 | 21.9715 | 15.9 | 2.825 | 4.5 | 1.125 | 4.425 |
| 25-4336 | 41-2425-10 | 40 | 10.292 | 2.482 | 3.0525 | 0.8745 | 2.8055 | 4.2705 | 2.3908 | 23.777 | 16.6 | 3.4 | 4.625 | 1.325 | 4.525 |
| 25-4352 | 41-2425-10 | 80 | 8.184 | 1.9801 | 2.706 | 0.6765 | 2.2397 | 3.4127 | 0.4654 | 19.1991 | 13.2 | 2.7125 | 4.1 | 1.025 | 3.6125 |
| 25-4389 | 41-2425-10 | 40 | 8.37 | 2.19 | 2.64 | 0.693 | 2.1855 | 3.5953 | 1.4235 | 19.6737 | 13.5 | 3 | 4 | 1.05 | 3.525 |
| 25-4419 | 41-2425-10 | 80 | 8.525 | 2.2083 | 2.7308 | 0.7837 | 2.2397 | 3.8781 | 0.6205 | 20.3656 | 13.75 | 3.025 | 4.1375 | 1.1875 | 3.6125 |
| 25-4447 | 41-2425-10 | 80 | 8.0988 | 2.1809 | 2.5575 | 0.7425 | 1.8678 | 3.3397 | 0.3376 | 18.7871 | 13.0625 | 2.9875 | 3.875 | 1.125 | 3.0125 |
| 26-4474 | 41-2425-10 | 80 | 8.3855 | 2.1626 | 2.442 | 0.7755 | 2.108 | 3.5496 | 0.5749 | 19.4232 | 13.525 | 2.9625 | 3.7 | 1.175 | 3.4 |
| 26-4503 | 41-2425-10 | 120 | 7.5898 | 2.1778 | 2.299 | 0.748 | 2.0563 | 3.5344 | 0.4684 | 18.4054 | 12.2417 | 2.9833 | 3.4833 | 1.1333 | 3.3167 |
| 26-4539 | 41-2425-10 | 80 | 7.068 | 2.0349 | 2.5328 | 0.726 | 1.8833 | 3.3763 | 0.7026 | 17.6211 | 11.4 | 2.7875 | 3.8375 | 1.1 | 3.0375 |
| 26-4574 | 41-2425-10 | 120 | 7.6467 | 2.2569 | 2.3485 | 0.7645 | 1.8962 | 3.212 | 0.6205 | 18.1247 | 12.3333 | 3.0917 | 3.5583 | 1.1583 | 3.0583 |
| 26-4605 | 41-2425-10 | 80 | 8.1065 | 2.3999 | 2.7555 | 0.7837 | 2.4645 | 3.65 | 0.2372 | 20.1601 | 13.075 | 3.2875 | 4.175 | 1.1875 | 3.975 |
| 26-4641 | 41-2425-10 | 120 | 7.2075 | 2.1413 | 2.277 | 0.726 | 1.8703 | 3.4371 | 0.8152 | 17.6593 | 11.625 | 2.9333 | 3.45 | 1.1 | 3.0167 |
| 26-4669 | 41-2425-10 | 120 | 8.0548 | 2.117 | 2.453 | 0.671 | 2.1338 | 3.5162 | 0.8213 | 18.9458 | 12.9917 | 2.9 | 3.7167 | 1.0167 | 3.4417 |
| 26-4701 | 41-2425-10 | 80 | 8.401 | 2.3634 | 2.7473 | 0.7177 | 2.046 | 3.6317 | 0.3832 | 19.9071 | 13.55 | 3.2375 | 4.1625 | 1.0875 | 3.3 |
| Mean, potted |   |   | 8.49 | 2.0852 | 4.3025 | 1.802 | 0 | 3.5559 | 0.3261 | 20.2356 | 13.6936 | 2.8564 | 6.5189 | 2.7303 | 0 |
| Mean, serviceable |   |   | 8.2705 | 2.197 | 2.608 | 0.7447 | 2.1814 | 3.5714 | 0.7774 | 19.5729 | 13.3396 | 3.0095 | 3.9515 | 1.1283 | 3.5185 |
| Mean, serviceable, without first four |   |   | 7.9084 | 2.2043 | 2.5143 | 0.7439 | 2.0566 | 3.5125 | 0.5581 | 18.94 | 12.7554 | 3.0196 | 3.8096 | 1.1271 | 3.3171 |
| Difference, all lots |   |   | -0.2195 | 0.1118 | -1.6945 | -1.0574 | 2.1814 | 0.0155 | 0.4513 | -0.6627 | -0.354 | 0.1531 | -2.5674 | -1.6021 | 3.5185 |
| Difference, without first four |   |   | -0.5817 | 0.1191 | -1.7882 | -1.0581 | 2.0566 | -0.0434 | 0.2321 | -1.2956 | -0.9382 | 0.1632 | -2.7093 | -1.6033 | 3.3171 |
| What the oven step is worth, all lots (\$ per unit) |   |   |   |   |   |   |   |   |   |   |   |   | Units reworked, share of units started |   |   |
| Oven energy, potted |   |   |   |   |   |   | 0.1145 |   |   |   |   |   | Potted |   | 73 |
| Cure energy saved |   |   |   |   |   |   | 0.1049 |   |   |   |   |   | Serviceable |   | 57 |
| Cure handling labor saved (op 40) |   |   |   |   |   |   | 1.0574 |   |   |   |   |   |   |   |   |
| Energy and handling together |   |   |   |   |   |   | 1.1623 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Rank\_Test**

| Rank test on total cost per good unit (Mann-Whitney), EP-417 5.4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each cell is one serviceable lot minus one potted lot. U counts the negative cells. The median of all cells estimates the shift (Hodges-Lehmann). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | C, \$ | 25-4141 | 25-4157 | 25-4167 | 25-4174 | 25-4190 | 25-4210 | 25-4231 | 25-4251 | 25-4260 | 25-4267 | 25-4284 | 25-4320 | 25-4343 | 25-4361 |
|   |   | 126.649 | 126.953 | 131.34 | 128.817 | 130.476 | 134.032 | 130.726 | 128.727 | 127.26 | 137.499 | 132.626 | 131.816 | 130.75 | 133.83 |
| 25-4305 | 135.21 | 8.5617 | 8.2577 | 3.8707 | 6.3936 | 4.7342 | 1.1779 | 4.4846 | 6.4835 | 7.9498 | -2.2889 | 2.5843 | 3.3945 | 4.4603 | 1.3807 |
| 25-4336 | 139.758 | 13.1092 | 12.8052 | 8.4181 | 10.9411 | 9.2817 | 5.7254 | 9.0321 | 11.031 | 12.4973 | 2.2586 | 7.1317 | 7.942 | 9.0078 | 5.9282 |
| 25-4352 | 133.685 | 7.0359 | 6.7319 | 2.3449 | 4.8678 | 3.2084 | -0.3479 | 2.9588 | 4.9577 | 6.424 | -3.8147 | 1.0585 | 1.8687 | 2.9345 | -0.1451 |
| 25-4389 | 134.67 | 8.0213 | 7.7173 | 3.3302 | 5.8532 | 4.1938 | 0.6375 | 3.9442 | 5.943 | 7.4094 | -2.8294 | 2.0438 | 2.8541 | 3.9199 | 0.8402 |
| 25-4419 | 133.3 | 6.6516 | 6.3476 | 1.9605 | 4.4835 | 2.8241 | -0.7322 | 2.5745 | 4.5734 | 6.0397 | -4.199 | 0.6741 | 1.4844 | 2.5502 | -0.5294 |
| 25-4447 | 131.361 | 4.7123 | 4.4083 | 0.0212 | 2.5442 | 0.8848 | -2.6715 | 0.6352 | 2.6341 | 4.1004 | -6.1383 | -1.2652 | -0.4549 | 0.6109 | -2.4687 |
| 26-4474 | 132.455 | 5.8062 | 5.5022 | 1.1152 | 3.6381 | 1.9787 | -1.5776 | 1.7291 | 3.728 | 5.1943 | -5.0444 | -0.1712 | 0.639 | 1.7048 | -1.3748 |
| 26-4503 | 131.041 | 4.3928 | 4.0888 | -0.2983 | 2.2247 | 0.5653 | -2.991 | 0.3157 | 2.3145 | 3.7809 | -6.4579 | -1.5847 | -0.7744 | 0.2914 | -2.7883 |
| 26-4539 | 130.968 | 4.3194 | 4.0154 | -0.3717 | 2.1513 | 0.4919 | -3.0644 | 0.2423 | 2.2411 | 3.7075 | -6.5313 | -1.6581 | -0.8478 | 0.218 | -2.8617 |
| 26-4574 | 131.059 | 4.4105 | 4.1065 | -0.2805 | 2.2424 | 0.583 | -2.9733 | 0.3334 | 2.3323 | 3.7986 | -6.4401 | -1.567 | -0.7567 | 0.3091 | -2.7705 |
| 26-4605 | 132.577 | 5.9286 | 5.6247 | 1.2376 | 3.7605 | 2.1011 | -1.4552 | 1.8516 | 3.8504 | 5.3167 | -4.922 | -0.0488 | 0.7614 | 1.8272 | -1.2524 |
| 26-4641 | 131.251 | 4.6023 | 4.2983 | -0.0888 | 2.4342 | 0.7748 | -2.7815 | 0.5252 | 2.5241 | 3.9904 | -6.2484 | -1.3752 | -0.5649 | 0.5009 | -2.5787 |
| 26-4669 | 133.597 | 6.9485 | 6.6446 | 2.2575 | 4.7804 | 3.121 | -0.4353 | 2.8714 | 4.8703 | 6.3366 | -3.9021 | 0.9711 | 1.7813 | 2.8471 | -0.2325 |
| 26-4701 | 132.636 | 5.987 | 5.6831 | 1.296 | 3.819 | 2.1595 | -1.3968 | 1.91 | 3.9088 | 5.3752 | -4.8636 | 0.0096 | 0.8198 | 1.8856 | -1.194 |
|   |   | All lots |   | Without first four |   |   |   |   |   |   |   |   |   |   |   |
| Potted lots, m |   | 25 |   | 25 |   |   |   |   |   |   |   |   |   |   |   |
| Serviceable lots, k |   | 14 |   | 10 |   |   |   |   |   |   |   |   |   |   |   |
| U |   | 91 |   | 83 |   |   |   |   |   |   |   |   |   |   |   |
| Expected U |   | 175 |   | 125 |   |   |   |   |   |   |   |   |   |   |   |
| Std. dev. of U |   | 34.1565 |   | 27.3861 |   |   |   |   |   |   |   |   |   |   |   |
| z, continuity corrected |   | 2.4446 |   | 1.5154 |   |   |   |   |   |   |   |   |   |   |   |
| p-value, two-sided (normal approximation) |   | 0.0145 |   | 0.1297 |   |   |   |   |   |   |   |   |   |   |   |
| Median shift, \$ per unit |   | 1.821 |   | 0.7661 |   |   |   |   |   |   |   |   |   |   |   |
| Rank of CI limits |   | 108 |   | 71 |   |   |   |   |   |   |   |   |   |   |   |
| 95% CI low |   | 0.287 |   | -0.3794 |   |   |   |   |   |   |   |   |   |   |   |
| 95% CI high |   | 3.6381 |   | 2.4342 |   |   |   |   |   |   |   |   |   |   |   |
| Against gate |   | MEETS |   | MEETS |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lot\_Notes**

| Lots left out, and odd lots kept |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: A. Hussain email to M. Bowman, March 13, 2026, and MES remarks. Treatment follows EP-417 2.2. |   |   |   |   |   |
| Left out |   |   |   |   |   |
| Lot | Part no. | Started | Good | Reason |   |
| 25-4276 | 41-2425-10 | 20 | 19 | First article. 20 units built by hand with engineering present. Not a production lot. |   |
| 25-4401 | 41-2425-06 | 40 | 35 | Engineering trial of bio-based compound 71-0344, since dropped. Not a production lot. There is no standard cost for 71-0344, so it is not costed. |   |
| Kept |   |   |   |   |   |
| Lot | Part no. | Started | Good | What happened |   |
| 25-4267 | 41-2425-06 | 160 | 148 | Twelve units scrapped. The A/B ratio drifted on the meter-mix and was found at final test. Happens once or twice a year. Highest-cost potted lot. |   |
| 26-4520 | 41-2425-06 | 160 | 157 | Oven tripped on overtemperature in load 3. Loads 3 and 4 went through a full cure again. Extra energy and load-unload labor are in the lot. |   |
| 25-4336 | 41-2425-10 | 40 | 40 | Seven units reworked, nearly all pinched gaskets. Locating pins were added to the close-up fixture the week after. Highest-cost serviceable lot. One of the first four. |   |
| 26-4641 | 41-2425-10 | 120 | 120 | Eight units reworked for dim status LEDs, one supplier date code. Potted lots that month used a different date code. |   |
| 26-4669 | 41-2425-10 | 120 | 119 | Eight units reworked for the same LED fault. |   |
| 25-4305 | 41-2425-10 | 40 | 40 | First of the four learning lots. The others are 25-4336, 25-4352 and 25-4389. Kept in the main result, left out of the second comparison. |   |
| Effect of the LED lots on the result |   |   |   |   |   |
| Rework per unit, mean of 26-4641 and 26-4669 |   |   |   |   | 1.6519 |
| Rework per unit, mean of the other eight lots after the first four |   |   |   |   | 0.8267 |
| Share of the serviceable mean, spread over 14 lots, \$ per unit |   |   |   |   | 0.1179 |

**Sheet: Checks**

| Data and arithmetic checks |   |   |   |
|---|---|---|---|
| Each line should read OK. |   |   |   |
| Check | Value | Should be | Result |
| Lots in MES\_LotOps (one op 20 row each) | 41 | 41 | OK |
| Units started in study + left out = MES op 20 quantity in | 4140 | 4140 | OK |
| Units scrapped in study (n - g) = MES scrap quantity, less left-out lots | 93 | 93 | OK |
| Lots where started less good does not equal MES scrap | 0 | 0 | OK |
| Lots where the energy log quantity differs from MES | 0 | 0 | OK |
| Lots with no cure energy reading | 0 | 0 | OK |
| Setup + run + rework labor \$ in study = MES labor \$, less left-out lots | 85412.5 | 85412.5 | OK |
| Purge + bulk + rework parts \$ in study = MES material \$, less left-out lots | 23235.4 | 23235.4 | OK |
| kWh in study = meter log kWh, less left-out lots | 3995.9 | 3995.9 | OK |
| Seven elements add to C, largest gap over all lots | 0 | 0 | OK |
| Scrap worked directly agrees with C less six elements | 0 | 0 | OK |
| Element differences add to the total difference, all lots | 2.0005 | 2.0005 | OK |
| p-value, all lots: BETADIST against TTEST type 3 | 0.0216 | 0.0216 | OK |
| p-value, without first four: BETADIST against TTEST type 3 | 0.1503 | 0.1503 | OK |
| Run labor on Labor\_by\_Op = run labor on Lot\_Cost | 779.911 | 779.911 | OK |
| Compound price on Rates = BOM\_06 | 5.85 | 5.85 | OK |
| Coating price on Rates = BOM\_10 | 0.148 | 0.148 | OK |

**Sheet: BOM\_06**

| Costed bill of material, 41-2425-06 Rev F |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Charger, on-board, 24 V 25 A, potted. FY26 standard costs, effective 2026-01-05. Ref. CA-26-014. Cost Accounting, J. Austin. Copied from OBC-2425\_Costed\_BOMs\_FY26.xlsx. |   |   |   |   |   |   |   |
| Line | Part no. | Description | UOM | Qty per | Unit cost, \$ | Extended, \$ | Cost type |
| 10 | 24-1180 | Cord, AC input, 14/3 SJTW, 6 ft, 5-15P | EA | 1 | 3.72 | 3.72 | FIXED |
| 20 | 24-1216 | Cable assy, DC output, 8 AWG, ring term. | EA | 1 | 5.28 | 5.28 | FIXED |
| 30 | 24-1240 | Sensor lead, battery temp, NTC 10K | EA | 1 | 1.14 | 1.14 | FIXED |
| 40 | 27-0220 | Ground stud kit, M5 | KT | 1 | 0.245 | 0.245 | FIXED |
| 50 | 27-0306 | Mounting hardware kit, 1/4-20 | KT | 1 | 0.62 | 0.62 | FIXED |
| 60 | 28-0409 | Strain relief, AC, PG11 | EA | 1 | 0.38 | 0.38 | FIXED |
| 70 | 28-0412 | Strain relief, DC, PG16 | EA | 1 | 0.46 | 0.46 | FIXED |
| 80 | 29-0033 | Screw, PCB mount, M3x8 SEMS | EA | 8 | 0.0215 | 0.172 | FIXED |
| 90 | 33-0071 | Insulator, Kapton/alumina, TO-247 | EA | 4 | 0.215 | 0.86 | FIXED |
| 100 | 33-0115 | Clip, spring, semiconductor | EA | 4 | 0.094 | 0.376 | FIXED |
| 110 | 41-2425-101 | PCBA, power stage, 24V/25A | EA | 1 | 56.4 | 56.4 | FIXED |
| 120 | 41-2425-102 | PCBA, control/display, prog. FW 3.12 | EA | 1 | 13.85 | 13.85 | FIXED |
| 130 | 52-0611 | Light pipe, 3-position, status LED | EA | 1 | 0.31 | 0.31 | FIXED |
| 140 | 55-0017 | Label, serial/lot bar code | EA | 1 | 0.04 | 0.04 | FIXED |
| 150 | 55-0902 | Label, warning, hydrogen/ventilation | EA | 1 | 0.09 | 0.09 | FIXED |
| 160 | 55-2425 | Label, rating, UL/cUL, poly | EA | 1 | 0.17 | 0.17 | FIXED |
| 170 | 58-0140 | Carton, single pack, w/ insert | EA | 1 | 1.36 | 1.36 | FIXED |
| 180 | 58-0211 | Quick-start card, EN/ES/FR | EA | 1 | 0.11 | 0.11 | FIXED |
| 190 | 62-1406 | Tray, finned, extruded/milled, AL 6063 | EA | 1 | 11.6 | 11.6 | FIXED |
| 200 | 62-1411 | Dam, potting, foam PE | EA | 1 | 0.64 | 0.64 | FIXED |
| 210 | 62-1420 | Cover, snap-on, ABS | EA | 1 | 0.88 | 0.88 | FIXED |
| 220 | 71-0330 | Compound, PU 2-part, black, A+B mixed | KG | 1.15 | 5.85 | 6.7275 | BULK |
|   |   | Total, FIXED lines |   |   |   | 98.703 |   |
|   |   | BULK line at standard usage (reference only; actual usage is charged by lot) |   |   |   | 6.7275 |   |
| PCBAs -101 and -102 are bought in complete from the SMT cell at standard cost. No SMT labor is on these routings. |   |   |   |   |   |   |   |

**Sheet: BOM\_10**

| Costed bill of material, 41-2425-10 Rev A |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Charger, on-board, 24 V 25 A, serviceable. FY26 standard costs, effective 2026-01-05. Ref. CA-26-014. Cost Accounting, J. Austin. Copied from OBC-2425\_Costed\_BOMs\_FY26.xlsx. |   |   |   |   |   |   |   |
| Line | Part no. | Description | UOM | Qty per | Unit cost, \$ | Extended, \$ | Cost type |
| 10 | 24-1180 | Cord, AC input, 14/3 SJTW, 6 ft, 5-15P | EA | 1 | 3.72 | 3.72 | FIXED |
| 20 | 24-1216 | Cable assy, DC output, 8 AWG, ring term. | EA | 1 | 5.28 | 5.28 | FIXED |
| 30 | 24-1240 | Sensor lead, battery temp, NTC 10K | EA | 1 | 1.14 | 1.14 | FIXED |
| 40 | 27-0220 | Ground stud kit, M5 | KT | 1 | 0.245 | 0.245 | FIXED |
| 50 | 27-0306 | Mounting hardware kit, 1/4-20 | KT | 1 | 0.62 | 0.62 | FIXED |
| 60 | 28-0409 | Strain relief, AC, PG11 | EA | 1 | 0.38 | 0.38 | FIXED |
| 70 | 28-0412 | Strain relief, DC, PG16 | EA | 1 | 0.46 | 0.46 | FIXED |
| 80 | 29-0033 | Screw, PCB mount, M3x8 SEMS | EA | 8 | 0.0215 | 0.172 | FIXED |
| 90 | 29-0061 | Screw, captive, M4x12 Torx | EA | 8 | 0.076 | 0.608 | FIXED |
| 100 | 33-0071 | Insulator, Kapton/alumina, TO-247 | EA | 4 | 0.215 | 0.86 | FIXED |
| 110 | 33-0115 | Clip, spring, semiconductor | EA | 4 | 0.094 | 0.376 | FIXED |
| 120 | 33-0208 | Gap pad, 3 W/m-K, 2.0 mm, die-cut | EA | 3 | 0.84 | 2.52 | FIXED |
| 130 | 41-2425-101 | PCBA, power stage, 24V/25A | EA | 1 | 56.4 | 56.4 | FIXED |
| 140 | 41-2425-102 | PCBA, control/display, prog. FW 3.12 | EA | 1 | 13.85 | 13.85 | FIXED |
| 150 | 52-0611 | Light pipe, 3-position, status LED | EA | 1 | 0.31 | 0.31 | FIXED |
| 160 | 55-0017 | Label, serial/lot bar code | EA | 1 | 0.04 | 0.04 | FIXED |
| 170 | 55-0902 | Label, warning, hydrogen/ventilation | EA | 1 | 0.09 | 0.09 | FIXED |
| 180 | 55-2425 | Label, rating, UL/cUL, poly | EA | 1 | 0.17 | 0.17 | FIXED |
| 190 | 58-0140 | Carton, single pack, w/ insert | EA | 1 | 1.36 | 1.36 | FIXED |
| 200 | 58-0211 | Quick-start card, EN/ES/FR | EA | 1 | 0.11 | 0.11 | FIXED |
| 210 | 62-1510 | Housing, base, die-cast A380, finned | EA | 1 | 14.9 | 14.9 | FIXED |
| 220 | 62-1514 | Cover, gasketed, die-cast A380 | EA | 1 | 4.75 | 4.75 | FIXED |
| 230 | 62-1520 | Gasket, perimeter, EPDM, molded | EA | 1 | 1.12 | 1.12 | FIXED |
| 240 | 62-1533 | Vent, membrane, M12 | EA | 1 | 0.71 | 0.71 | FIXED |
| 250 | 71-0518 | Coating, conformal, UV-cure acrylate | ML | 9 | 0.148 | 1.332 | BULK |
|   |   | Total, FIXED lines |   |   |   | 110.191 |   |
|   |   | BULK line at standard usage (reference only; actual usage is charged by lot) |   |   |   | 1.332 |   |
| PCBAs -101 and -102 are bought in complete from the SMT cell at standard cost. No SMT labor is on these routings. |   |   |   |   |   |   |   |

… (4 more sheets in the original file: MES\_LotOps, MES\_MatlTrans, Energy\_OV3, Energy\_UV1)
