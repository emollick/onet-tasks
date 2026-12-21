# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Pier\_wastewater\_calculations.xlsx

[Open the file](output/Pier_wastewater_calculations.xlsx) · Excel workbook, 366 KB

**Sheet: Read me**

| Machigonne Fish Pier: wastewater treatment method, calculations |   |
|---|---|
| Goes with the Word report of July 2026. Draft permit IDP-0417, Renewal No. 3. |   |
| How to use it |   |
| 1. | Go to Inputs. Change a yellow cell. Look at Results. Nothing else needs touching. |
| 2. | Good ones to try: a catch multiplier; the descaler (switch it back to AC-36); the full-scale allowance (type 10); outlet A (type 0 to see the digester lost); M-5 (switch to Treat and look at float chloride on Hauling and float). |
| 3. | Put it back to the report case when you finish. The report values are written next to each input. |
| What is where |   |
| Inputs | Catch, where each drain goes, strengths, outlets, chemistry, descaler, limits |
| Results | Every month against the draft limits, today and under the plan, with charts |
| How sure | Chance of meeting the nitrogen limit, and a table of what-ifs |
| Options | The seven ways considered, and the lab report's table corrected |
| Hauling and float | Truck volumes week by week, float against the Medomak terms, chemical use |
| Condenser | Linda's question |
| Before start-up | 2027 before the plant is running, and the interim nitrogen limit to ask for |
| Descaler | Nitrogen in the kettle acid |
| Bench corrected | Lab flotation runs with the tap-water dilution taken out |
| BOD check | Why the reported BOD5 is low |
| Reactor | What the lab's biological reactor did to total nitrogen |
| Factors, Daily | The working: 365 days, one row each |
| Meter log, Samples | Source data, unchanged |
| Main assumptions |   |
| a. | Next year's catch and water use equal FY26 (July 2025 to June 2026). |
| b. | Each drain is given its average strength over 24 samples. Strength did not move much with season. |
| c. | Bench removals hold at full scale. Use the full-scale allowance on Inputs to test that. |
| d. | Nitrate and nitrite come only from the descaler. The March scan (0.4 mg/L) shows almost none otherwise. |
| e. | Surplus cook water is fed evenly over the week. Outlet A takes part loads in slack months. |
| f. | 8.34 converts gallons and mg/L to pounds. No costs anywhere in this workbook. |

**Sheet: Inputs**

| Inputs: change a yellow cell and every sheet updates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue text on yellow = yours to change. White cells are calculated. To get back to the report case, put back the value in the "Report case" column or delete the override. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Next year's catch, as a multiple of last year (1.00 = same as FY26) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lobster | Moves M-1 and M-2 | 1 | Report case: 1.00 |   |   |   |   |   |   |   |   |   |   |   |
| Groundfish | Moves M-3 | 1 | Report case: 1.00 |   |   |   |   |   |   |   |   |   |   |   |
| Bait | Moves the brine and M-4 | 1 | Report case: 1.00 |   |   |   |   |   |   |   |   |   |   |   |
| Night sanitation water | Moves M-6 | 1 | Report case: 1.00 |   |   |   |   |   |   |   |   |   |   |   |
| 2. Where each drain goes, and how strong it is (mg/L) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drain | What it is | Where it goes | TKN: average of 24 samples | TKN: override | TKN used | BOD5: average | BOD5: override | BOD5 used | TSS: average | TSS: override | TSS used | Chloride: average | Chloride: override | Chloride used |
| M-1 | Lobster cook line | Haul | 1400.42 |   | 1400.42 | 9004.58 |   | 9004.58 | 1500 |   | 1500 | 8999.17 |   | 8999.17 |
| M-2 | Lobster picking and packing floor | Treat | 219.958 |   | 219.958 | 1497.08 |   | 1497.08 | 720.042 |   | 720.042 | 1499.58 |   | 1499.58 |
| M-3 | Groundfish fillet line | Treat | 190.083 |   | 190.083 | 1395.42 |   | 1395.42 | 799.833 |   | 799.833 | 799.917 |   | 799.917 |
| BR | Bait brine (totes) | Haul | 5200.83 |   | 5200.83 | 30008.3 |   | 30008.3 | 8505.42 |   | 8505.42 | 109971 |   | 109971 |
| M-4 | Bait shed floor | Treat | 480 |   | 480 | 2999.17 |   | 2999.17 | 1900.83 |   | 1900.83 | 5999.58 |   | 5999.58 |
| M-5 | Live-holding seawater | Bypass | 12.0096 |   | 12.0096 | 60.25 |   | 60.25 | 140.033 |   | 140.033 | 17504.2 |   | 17504.2 |
| M-6 | Night sanitation | Treat | 110.004 |   | 110.004 | 405.125 | 870 | 870 | 350.042 |   | 350.042 | 299.958 |   | 299.958 |
| M-7 | Ice plant defrost melt | Condenser | 0.4 |   | 0.4 | 0 |   | 0 | 2.0004 |   | 2.0004 | 8 |   | 8 |
| M-8 | Truck wash pad | Bypass | 5.9992 |   | 5.9992 | 110.092 |   | 110.092 | 180.042 |   | 180.042 | 60.0042 |   | 60.0042 |
| Haul = trucked to the outlets below, with any surplus going to treatment. Treat = to the herring tank and flotation. Bypass = straight to the flume. M-6 BOD5 is overridden because sanitizer suppresses the test (see BOD check). Catch changes assume water use moves in step with catch. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Hauling outlets (Stroudwater quote Q-2291) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outlet A, farm digester: most it will take, gal per week |   | 20000 | Report case: 20,000. Cook water only. 48 hours old at most, under 110 F |   |   |   |   |   |   |   |   |   |   |   |
| Outlet B, Kennebec Mouth: most it will take, gal per day |   | 2000 | Report case: 2,000. Brine goes first, cook water fills the rest |   |   |   |   |   |   |   |   |   |   |   |
| 4. Treatment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flotation chemistry |   | Chitosan acetate | Report case: Chitosan acetate. Others do not give a float anyone will take (see Hauling and float) |   |   |   |   |   |   |   |   |   |   |   |
| Is the flotation plant running? |   | Yes | Report case: Yes |   |   |   |   |   |   |   |   |   |   |   |
| Full-scale allowance: points taken off bench removal |   | 0 | Report case: 0. Try 10 for a plant that does worse than the jars |   |   |   |   |   |   |   |   |   |   |   |
| True removal, dilution corrected |   | TKN | BOD5 | TSS |   |   |   |   |   |   |   |   |   |   |
| Floor drains and sanitation (bench feed F4) |   | 0.5389 | 0.5727 | 0.8799 |   |   |   |   |   |   |   |   |   |   |
| Surplus cook water (bench feed F5) |   | 0.159 | 0.1297 | 0.783 |   |   |   |   |   |   |   |   |   |   |
| Brine, if treated (from F1 less F2) |   | 0.2743 | 0 | 0.7585 |   |   |   |   |   |   |   |   |   |   |
| 5. Kettle descaler (every Wednesday night, Bold Point) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product |   | Citra-Lift 50 (citric) | Report case: Citra-Lift 50 (citric). Today: AC-36 (nitric) |   |   |   |   |   |   |   |   |   |   |   |
| Nitrogen it adds, lb per descale |   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |
| BOD5 it adds, lb per descale |   | 95.7032 |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. Draft permit limits (IDP-0417, Tables 1 and 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter |   | Monthly average, lb/day | Daily maximum, lb/day |   |   |   |   |   |   |   |   |   |   |   |
| Total nitrogen, May to October |   | 85 | 110 |   |   |   |   |   |   |   |   |   |   |   |
| BOD5 |   | 650 | 950 |   |   |   |   |   |   |   |   |   |   |   |
| Total suspended solids |   | 350 | 600 |   |   |   |   |   |   |   |   |   |   |   |
| Chloride |   |   | 4200 |   |   |   |   |   |   |   |   |   |   |   |
| Flow, gal/day |   |   | 130000 |   |   |   |   |   |   |   |   |   |   |   |
| 7. How much could be off (one standard deviation, used on How sure) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flotation removal, points |   | 5 | Judgment. No pilot has been run |   |   |   |   |   |   |   |   |   |   |   |
| Drain strength and metering |   | 0.04 | 24 samples per drain; model matches 41 weekly outfall TKN loads to 1% |   |   |   |   |   |   |   |   |   |   |   |
| Cook water volume left over |   | 0.2 | Judgment |   |   |   |   |   |   |   |   |   |   |   |
| One day against another |   | 0.08 | Scatter of weekly outfall TKN loads about the model is 7% |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Results**

| Results: what the District would see each month, against the draft limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monthly average is worked out the permit's way: half the samples on Wednesdays, half on other working days. Fish-handling days only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Working days | TN today, monthly avg | TN plan, monthly avg | TN limit | TN plan, highest day | TN daily limit | BOD5 today\*, monthly avg | BOD5 plan, monthly avg | BOD5 plan, highest day | TSS today, monthly avg | TSS plan, monthly avg | TSS plan, highest day | Chloride today, highest day | Chloride plan, highest day | Flow plan, highest day, gal |
| 2025-07-01 | 26 | 227.978 | 56.3439 | 85 | 68.3754 | 110 | 1410.55 | 416.001 | 518.816 | 547.551 | 69.9426 | 83.4867 | 4965.84 | 3545.19 | 92181.7 |
| 2025-08-01 | 26 | 244.377 | 70.3833 | 85 | 81.6686 | 110 | 1521.23 | 508.215 | 579.19 | 581.872 | 76.4693 | 86.5863 | 5264.65 | 3828.42 | 97243.3 |
| 2025-09-01 | 25 | 248.098 | 68.6431 | 85 | 79.9338 | 110 | 1544.44 | 496.93 | 587.532 | 594.716 | 76.4274 | 83.768 | 5202.99 | 3867.62 | 92071.7 |
| 2025-10-01 | 27 | 230.546 | 61.6057 | 85 | 71.9415 | 110 | 1435.09 | 451.17 | 519.493 | 555.618 | 71.9962 | 82.1621 | 4712.42 | 3488.42 | 93298.3 |
| 2025-11-01 | 24 | 190.439 | 45.5168 | report | 53.4574 | report | 1186.89 | 347.562 | 425.409 | 482.651 | 63.7464 | 78.2882 | 4403.1 | 3416.03 | 90200 |
| 2025-12-01 | 26 | 154.3 | 40.016 | report | 46.3024 | report | 959.959 | 313.71 | 397.877 | 410.356 | 57.5089 | 67.2477 | 3658.88 | 3040.73 | 77670 |
| 2026-01-01 | 26 | 104.617 | 32.3476 | report | 40.1215 | report | 643.388 | 266.511 | 350.235 | 314.588 | 48.9346 | 59.9255 | 2905.03 | 2532.72 | 70040 |
| 2026-02-01 | 24 | 95.5397 | 31.8778 | report | 37.4195 | report | 588.491 | 264.409 | 349.758 | 303.531 | 48.5946 | 54.2486 | 2576.95 | 2357.45 | 64100 |
| 2026-03-01 | 26 | 102.102 | 33.6112 | report | 42.0882 | report | 631.463 | 275.825 | 352.584 | 323.348 | 50.9914 | 68.4215 | 3259.98 | 3011.48 | 78840 |
| 2026-04-01 | 26 | 130.594 | 34.5539 | report | 44.1348 | report | 797.342 | 278.58 | 360.195 | 361.554 | 51.6135 | 61.2401 | 3522.66 | 2803.62 | 70290 |
| 2026-05-01 | 25 | 169.136 | 39.512 | 85 | 49.4897 | 110 | 1037.74 | 308.031 | 354.76 | 431.684 | 57.7218 | 66.3789 | 4040.44 | 2880.78 | 77250 |
| 2026-06-01 | 26 | 205.647 | 45.7694 | 85 | 51.2074 | 110 | 1270.06 | 347.224 | 408.906 | 509.32 | 64.3663 | 72.0386 | 4583.58 | 3293.02 | 80140 |
| Limit |   |   | 85 |   | 110 |   |   | 650 | 950 |   | 350 | 600 |   | 4200 | 130000 |
| \* BOD5 today is worked out from the drains and is about 1.5 times what has been reported, because sanitizer suppresses the outfall test. See BOD check. Nitrogen limit runs May to October only. Highest day is for even feeding of surplus cook water; allow about 6 lb more for an uneven week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(2 charts on this sheet)

**Sheet: How sure**

| How sure: the chance of meeting the nitrogen limit, and what would break it |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Chance of meeting the monthly nitrogen limit, if the plant runs and the trucks come |   |   |   |   |   |   |   |   |   |   |
| Month | Into plant, floors and sanitation, lb/day | Into plant, cook water, lb/day | Bypass and descaler, lb/day | Leaves, lb/day | Spread (1 s.d.), lb/day | Low to high range (9 in 10), low | high | Limit | Chance of meeting it | Removal needed on floor drains to just meet limit |
| 2026-05-01 | 82.6319 | 0 | 1.4091 | 39.512 | 4.5515 | 32.0247 | 46.9993 | 85 | over 99% | 0 |
| 2026-06-01 | 95.8608 | 0.1077 | 1.4758 | 45.7694 | 5.2789 | 37.0856 | 54.4531 | 85 | over 99% | 0.1296 |
| 2025-07-01 | 101.515 | 9.4816 | 1.5597 | 56.3439 | 5.9767 | 46.5122 | 66.1757 | 85 | over 99% | 0.2566 |
| 2025-08-01 | 109.074 | 21.9404 | 1.6354 | 70.3833 | 7.4116 | 58.1912 | 82.5754 | 85 | 0.9757 | 0.4049 |
| 2025-09-01 | 110.985 | 18.8606 | 1.6043 | 68.6431 | 7.2016 | 56.7965 | 80.4898 | 85 | 0.9884 | 0.3915 |
| 2025-10-01 | 104.979 | 13.8227 | 1.5733 | 61.6057 | 6.4669 | 50.9676 | 72.2438 | 85 | over 99% | 0.316 |
| The removal spread is judgment, not measurement, because nothing larger than a jar has been run. Treat the chance as "very likely" or "a coin toss", not as a precise number. |   |   |   |   |   |   |   |   |   |   |
| 2. What if? Nitrogen in the month picked here |   |   |   |   |   |   |   |   |   |   |
| Month | 2025-08-01 | Pick May to October |   |   |   |   |   |   |   |   |
| Cook water made, gal/day | 6022.69 |   |   |   |   |   |   |   |   |   |
| Surplus to treatment, gal/day | 1858.21 |   |   |   |   |   |   |   |   |   |
| Brine made, gal/day | 1135 |   |   |   |   |   |   |   |   |   |
| Highest day under plan, lb | 81.6686 |   |   |   |   |   |   |   |   |   |
| Cook water to outlet A, gal/day | 3333.33 | per working day, on a six-day week |   |   |   |   |   |   |   |   |
| What if | Monthly average, lb/day | Limit | Inside? | Rough chance of meeting it | How it is worked out |   |   |   |   |   |
| Report plan, everything working | 70.3833 | 85 | Yes | 0.9757 | As the Inputs sheet stands |   |   |   |   |   |
| The nitric acid descaler stays | 82.9876 | 85 | Yes | 0.607 | Adds its nitrogen to Wednesdays, which are half the samples |   |   |   |   |   |
| Flotation removes 10 points less than the jars | 83.4848 | 85 | Yes | 0.581 | Same flows |   |   |   |   |   |
| Flotation removes 20 points less | 95.6867 | 85 | NO | 0.0747 | Same flows |   |   |   |   |   |
| Catch is 10% higher (all species) | 81.7422 | 85 | Yes | 0.6699 | Outlets are full, so all the extra cook water comes to treatment |   |   |   |   |   |
| Outlet A (the digester) is lost for the month | 102.925 | 85 | NO | under 1% | Its cook water goes to treatment |   |   |   |   |   |
| Outlet B is lost for the month | 114.073 | 85 | NO | under 1% | Brine and cook water both go to treatment |   |   |   |   |   |
| Nitric acid stays and flotation is 10 points worse | 96.0891 | 85 | NO | 0.0673 | Two things at once |   |   |   |   |   |
| Plant not running, trucks still coming | 132.65 | 85 | NO | under 1% | Hauling and the descaler change only |   |   |   |   |   |
| 3. One bad day |   |   |   |   |   |   |   |   |   |   |
| Highest day under plan, lb | 81.6686 |   |   |   |   |   |   |   |   |   |
| Add one missed 5,000 gal cook load, treated the same day, lb | 49.1122 |   |   |   |   |   |   |   |   |   |
| That day, lb | 130.781 |   |   |   |   |   |   |   |   |   |
| Daily limit, lb | 110 |   |   |   |   |   |   |   |   |   |
| So a missed load must be bled in over several days, never dumped into the herring tank at once. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Options compared, at the flows of the month picked below |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Bench removals are dilution corrected. Each blend uses the bench feed closest to it. |   |   |   |   |   |   |   |   |   |
| Month | 2025-08-01 |   |   |   |   |   |   |   |   |
| Average gal/day | M-1 | M-2 | M-3 | BR | M-4 | M-5 | M-6 | M-7 | M-8 |
| Flow | 6022.69 | 24166.2 | 23201.2 | 1135 | 4380.77 | 14261.2 | 11855.8 | 3589.62 | 4490.77 |
| TKN, lb/day | 70.3419 | 44.3317 | 36.7807 | 49.2306 | 17.5371 | 1.4284 | 10.8769 | 0.012 | 0.2247 |
| BOD5, lb/day | 452.293 | 301.731 | 270.01 | 284.056 | 109.576 | 7.166 | 86.0231 | 0 | 4.1233 |
| TSS, lb/day | 75.3439 | 145.121 | 154.766 | 80.5114 | 69.4481 | 16.6553 | 34.6111 | 0.0599 | 6.7431 |
| Option | TN, lb/day | BOD5, lb/day | Meets 85 TN? | Meets 650 BOD5? | Will anyone take the float? | Why or why not |   |   |   |
| 1. As today | 243.368 | 1514.98 | NO | NO | n/a | No treatment |   |   |   |
| 2. Lab report recommendation: haul brine, float the rest with ferric and PAM | 116.217 | 698.492 | NO | NO | No | Iron about 3,800 mg/kg against 300, and acrylamide polymer. The only other home is a landfill, and neither is taking new customers before 2029 |   |   |   |
| 3. The same, with chitosan | 127.977 | 757.869 | NO | NO | No | Seawater in the mix puts float chloride over 3,500 mg/kg once recycled water replaces the lab's tap water |   |   |   |
| 4. Option 3 plus the lab's nitrifying reactor | 104.947 | 26.7356 | NO | Yes | No | Turns ammonia into nitrate, which still counts. No room, no deck strength, and no outlet for its sludge |   |   |   |
| 5. Haul brine, seawater direct, float everything else including all cook water (chitosan) | 109.574 | 769.096 | NO | NO | Yes | Cook water is boiled and dissolved. Flotation barely touches it |   |   |   |
| 6. Haul brine and cook water, new descaler, no treatment | 132.882 | 966.029 | NO | NO | n/a | Not enough alone |   |   |   |
| 7. RECOMMENDED: haul brine and most cook water, new descaler, float floors and sanitation with chitosan, seawater and truck wash direct | 70.4096 | 508.472 | Yes | Yes | Yes | Meets every term of the Medomak letter |   |   |   |
| Averages here are plain working-day averages plus half a descale. The Results sheet splits Wednesdays from other days and can differ by about 1 lb. |   |   |   |   |   |   |   |   |   |
| The lab report's own table, reproduced and corrected (PBP-2603, Table 2) |   |   |   |   |   |   |   |   |   |
| Case | Flow, gal/day | TN as printed | TN, tap water taken out | Limit | BOD5 as printed | BOD5, tap water taken out | Limit |   |   |
| Ferric + PAM, all streams (F1) | 85700 | 93.2733 | 130.583 | 85 | 647.195 | 906.073 | 650 |   |   |
| Chitosan, all streams (F1) | 85700 | 109.712 | 153.597 | 85 | 764.77 | 1070.68 | 650 |   |   |
| Ferric + PAM, brine removed (F2) | 84500 | 74.349 | 104.089 | 85 | 498.596 | 698.035 | 650 |   |   |
| Chitosan, brine removed (F2) | 84500 | 82.8058 | 115.928 | 85 | 541.233 | 757.726 | 650 |   |   |
| None of the four includes the nitric acid, which adds about 25 lb on Wednesdays. |   |   |   |   |   |   |   |   |   |

**Sheet: Hauling and float**

| Where the leftovers go: trucks and float |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Float against the Medomak terms, for the chemistry picked on Inputs |   |   |   |   |   |   |   |   |   |   |   |
| Term | Requirement | Projected, highest month | Met? | Basis |   |   |   |   |   |   |   |
| Total solids | 5.0% minimum | 0.0675 | Yes | Bench, feed F4 |   |   |   |   |   |   |   |
| Chloride | 3,500 mg/kg maximum | 1440.79 | Yes | Plant feed chloride x bench ratio of float to water. Set M-5 to Treat and watch this |   |   |   |   |   |   |   |
| Iron | 300 mg/kg maximum | 13.85 | Yes | Bench, feed F4 |   |   |   |   |   |   |   |
| Polymer | No acrylamide | None | Yes | Chemistry name |   |   |   |   |   |   |   |
| pH | 4.0 to 8.0 | 5 | Yes | Float comes off before the caustic goes in |   |   |   |   |   |   |   |
| Aluminum | 100 mg/kg maximum | None added | Yes | No aluminum in chitosan |   |   |   |   |   |   |   |
| Quantity | 40 wet tons/week maximum | 20.7958 | Yes | Six working days |   |   |   |   |   |   |   |
| Age | 48 hours from skimming | 36 hours or less | Yes | Collections late on Tuesday, Thursday and Saturday |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Doses are the bench settings: 45, 260 and 100 mg/L (chitosan case) |   |   |   |
| Month | Treated flow, gal/day | Treated flow, highest day | Chloride in plant feed, mg/L | Float chloride, mg/kg | Dry solids, lb/day | Wet float, tons/day | Wet float, tons/week | Chitosan, lb/day | Sulfuric acid, lb/day | Caustic soda to pH 6.5, lb/day | Hours to treat an average day at 140 gal/min |
| 2025-07-01 | 60393.2 | 69581.7 | 1429.6 | 1330.27 | 424.345 | 3.1433 | 18.8598 | 22.6656 | 130.957 | 50.3679 | 7.1897 |
| 2025-08-01 | 65462.1 | 78953.3 | 1548.37 | 1440.79 | 465.56 | 3.4486 | 20.6916 | 24.5679 | 141.948 | 54.5954 | 7.7931 |
| 2025-09-01 | 65997.7 | 75891.7 | 1504.69 | 1400.14 | 467.906 | 3.466 | 20.7958 | 24.7689 | 143.109 | 55.0421 | 7.8569 |
| 2025-10-01 | 63478.1 | 74708.3 | 1406.35 | 1308.63 | 447.851 | 3.3174 | 19.9045 | 23.8233 | 137.646 | 52.9408 | 7.5569 |
| 2025-11-01 | 57637.8 | 67330 | 1162.03 | 1081.29 | 400.684 | 2.968 | 17.8082 | 21.6315 | 124.982 | 48.0699 | 6.8616 |
| 2025-12-01 | 52009.2 | 60950 | 1039.83 | 967.58 | 361.363 | 2.6768 | 16.0606 | 19.5191 | 112.777 | 43.3757 | 6.1916 |
| 2026-01-01 | 45589.6 | 54770 | 862.182 | 802.277 | 316.759 | 2.3464 | 14.0782 | 17.1098 | 98.8565 | 38.0217 | 5.4273 |
| 2026-02-01 | 44592.5 | 52110 | 804.979 | 749.048 | 309.831 | 2.295 | 13.7703 | 16.7356 | 96.6944 | 37.1901 | 5.3086 |
| 2026-03-01 | 46489.2 | 57440 | 828.16 | 770.618 | 323.01 | 2.3927 | 14.356 | 17.4474 | 100.807 | 38.772 | 5.5344 |
| 2026-04-01 | 45487.7 | 57830 | 1036.01 | 964.03 | 316.051 | 2.3411 | 14.0467 | 17.0715 | 98.6355 | 37.9367 | 5.4152 |
| 2026-05-01 | 50709.2 | 62480 | 1195.91 | 1112.82 | 352.33 | 2.6099 | 15.6591 | 19.0312 | 109.958 | 42.2915 | 6.0368 |
| 2026-06-01 | 56062.1 | 63840 | 1279.43 | 1190.54 | 389.613 | 2.886 | 17.3161 | 21.0401 | 121.565 | 46.7558 | 6.6741 |
| 2. Trucks, week by week |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Cook water made, gal | To outlet A, gal | To outlet B, gal | Surplus to treatment, gal | Brine to outlet B, gal | Outlet A full? | Outlet B, share of weekly room used |   |   |   |   |
| 2025-06-30 | 20780 | 17142.9 | 3320 | 317.143 | 4680 |   | 1 |   |   |   |   |
| 2025-07-07 | 28620 | 20000 | 5110 | 3510 | 6890 | full | 1 |   |   |   |   |
| 2025-07-14 | 30410 | 20000 | 4810 | 5600 | 7190 | full | 1 |   |   |   |   |
| 2025-07-21 | 31580 | 20000 | 4750 | 6830 | 7250 | full | 1 |   |   |   |   |
| 2025-07-28 | 32370 | 20000 | 4800 | 7570 | 7200 | full | 1 |   |   |   |   |
| 2025-08-04 | 38190 | 20000 | 5480 | 12710 | 6520 | full | 1 |   |   |   |   |
| 2025-08-11 | 36980 | 20000 | 5020 | 11960 | 6980 | full | 1 |   |   |   |   |
| 2025-08-18 | 34210 | 20000 | 4930 | 9280 | 7070 | full | 1 |   |   |   |   |
| 2025-08-25 | 37130 | 20000 | 5290 | 11840 | 6710 | full | 1 |   |   |   |   |
| 2025-09-01 | 30420 | 20000 | 4650 | 5770 | 5350 | full | 1 |   |   |   |   |
| 2025-09-08 | 36550 | 20000 | 4320 | 12230 | 7680 | full | 1 |   |   |   |   |
| 2025-09-15 | 33210 | 20000 | 5010 | 8200 | 6990 | full | 1 |   |   |   |   |
| 2025-09-22 | 36270 | 20000 | 5040 | 11230 | 6960 | full | 1 |   |   |   |   |
| 2025-09-29 | 34470 | 20000 | 5280 | 9190 | 6720 | full | 1 |   |   |   |   |
| 2025-10-06 | 34030 | 20000 | 6420 | 7610 | 5580 | full | 1 |   |   |   |   |
| 2025-10-13 | 33900 | 20000 | 5870 | 8030 | 6130 | full | 1 |   |   |   |   |
| 2025-10-20 | 31570 | 20000 | 5960 | 5610 | 6040 | full | 1 |   |   |   |   |
| 2025-10-27 | 31440 | 20000 | 6120 | 5320 | 5880 | full | 1 |   |   |   |   |
| 2025-11-03 | 24280 | 20000 | 4280 | 0 | 4600 | full | 0.74 |   |   |   |   |
| 2025-11-10 | 26020 | 20000 | 6020 | 0 | 4160 | full | 0.8483 |   |   |   |   |
| 2025-11-17 | 24880 | 20000 | 4880 | 0 | 4360 | full | 0.77 |   |   |   |   |
| 2025-11-24 | 20760 | 20000 | 760 | 0 | 3600 | full | 0.436 |   |   |   |   |
| 2025-12-01 | 16870 | 16870 | 0 | 0 | 2980 |   | 0.2483 |   |   |   |   |
| 2025-12-08 | 18530 | 18530 | 0 | 0 | 2750 |   | 0.2292 |   |   |   |   |
| 2025-12-15 | 18510 | 18510 | 0 | 0 | 2750 |   | 0.2292 |   |   |   |   |
| 2025-12-22 | 15840 | 15840 | 0 | 0 | 2360 |   | 0.236 |   |   |   |   |
| 2025-12-29 | 11220 | 11220 | 0 | 0 | 1840 |   | 0.184 |   |   |   |   |
| 2026-01-05 | 6670 | 6670 | 0 | 0 | 1470 |   | 0.1225 |   |   |   |   |
| 2026-01-12 | 6180 | 6180 | 0 | 0 | 1380 |   | 0.115 |   |   |   |   |
| 2026-01-19 | 6670 | 6670 | 0 | 0 | 1630 |   | 0.1358 |   |   |   |   |
| 2026-01-26 | 6690 | 6690 | 0 | 0 | 1560 |   | 0.13 |   |   |   |   |
| 2026-02-02 | 3450 | 3450 | 0 | 0 | 1160 |   | 0.0967 |   |   |   |   |
| 2026-02-09 | 3760 | 3760 | 0 | 0 | 1060 |   | 0.0883 |   |   |   |   |

… (47 more rows in the original file)

**Sheet: Condenser**

| Ice plant condenser: treated water no, defrost melt yes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Condenser specification from Linda Aguilar's email of 8 July 2026 (make-up water column). |   |   |   |   |   |   |   |
| Parameter | Condenser needs | Treated pier water (projected, August) | Fits? | Defrost melt M-7, average of 24 | Defrost melt, worst of 24 | Fits? | Note |
| Chloride, mg/L | 60 max | 1548.37 | NO | 8 | 8.63 | Yes | Treatment does nothing for salt. At 4 cycles the basin would reach four times this |
| Total dissolved solids, mg/L | 400 max | 3243.23 | NO | 27.005 | 29.52 | Yes | Estimated as 0.6 x conductivity. Not measured directly on M-7 |
| Suspended solids, mg/L | 5 max | 98.1045 | NO | 2.0004 | 2.51 | Yes |   |
| BOD5, mg/L | 5 max | 849.99 | NO | below 2 | below 2 | Yes |   |
| Ammonia-N, mg/L | 1 max | 15.68 | NO | 0.1 | 0.127 | Yes | If the ice plant runs on ammonia, a coil leak would show here. Worth an alarm |
| pH | 6.5 to 9.0 | 6.5 (set point) | Yes | 6.625 | 6.3 | Nearly | One of 24 samples was 6.3. Blending with city water covers it; the treatment rep should confirm |
| Oil and grease | none visible | 29 mg/L | NO | below 5 | below 5 | Yes |   |
| Biological | Legionella plan | Protein and quat residue | NO | Not tested | Not tested | Plan needed | Add this source to the plan and test before first use |
| How much of the condenser's water could it replace? |   |   |   |   |   |   |   |
| Season | Condenser uses, gal/day | Defrost melt, average gal/day | Lowest day, gal | Share of condenser need | City water still needed, gal/day |   |   |
| May to October | 6000 | 3502.55 | 2970 | 0.5838 | 2497.45 |   |   |
| November to April | 4000 | 2969.17 | 2350 | 0.7423 | 1030.83 |   |   |
| Whole year | 5008.22 | 3238.05 |   | 0.6465 | 1770.16 |   |   |
| Defrost melt runs seven days a week, so Sundays count. Taking it out of the sewer changes the flow there but not the pounds, and it is too clean to have been diluting anything that matters. |   |   |   |   |   |   |   |
| A second saving: more cycles |   |   |   |   |   |   |   |
| Cycles of concentration | Make-up as a multiple of evaporation | Make-up against today |   |   |   |   |   |
| 4 | 1.3333 | 0 |   |   |   |   |   |
| 5 | 1.25 | -0.0625 |   |   |   |   |   |
| 6 | 1.2 | -0.1 |   |   |   |   |   |
| The blend is softer and lower in salt than the specification allows for, so the treatment rep may be able to raise the cycles. Rep's decision. |   |   |   |   |   |   |   |

**Sheet: Before start-up**

| 2027 before the plant runs: what the sewer sees if trucks run but the plant does not |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOD5, solids and chloride limits start 1 January 2027, up to four months before the plant can be running. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month (FY26 flows) | BOD5: nothing changed | BOD5: hauling only | BOD5 limit | TSS: nothing changed | TSS: hauling only | TSS limit | TN: nothing changed | TN: hauling only | TN limit | TN hauling only, highest day | BOD5 hauling only, highest day | TSS hauling only, highest day | Inside limits with hauling only? |
| 2026-01-01 | 643.388 | 548.732 | 650 | 314.588 | 283.53 | 350 | 104.617 | 68.7331 | report | 85.4038 | 680.948 | 355.318 | Yes |
| 2026-02-01 | 588.491 | 543.983 | 650 | 303.531 | 282.684 | 350 | 95.5397 | 67.7376 | report | 79.9033 | 680.705 | 332.998 | Yes |
| 2026-03-01 | 631.463 | 570.306 | 650 | 323.348 | 297.94 | 350 | 102.102 | 71.4386 | report | 88.9724 | 686.552 | 378.125 | Yes |
| 2026-04-01 | 797.342 | 576.266 | 650 | 361.554 | 299.076 | 350 | 130.594 | 73.4708 | report | 94.4331 | 704.303 | 383.909 | Yes |
| 2026-05-01 | 1037.74 | 643.707 | 650 | 431.684 | 333.344 | 350 | 169.136 | 84.041 | 85 | 105.83 | 750.43 | 416.573 | Yes |
| 2026-06-01 | 1270.06 | 733.97 | 650 | 509.32 | 380.655 | 350 | 205.647 | 97.4443 | 85 | 109.465 | 814.914 | 429.161 | NO |
| 2025-07-01 | 1410.55 | 831.4 | 650 | 547.551 | 408.282 | 350 | 227.978 | 112.556 | 85 | 133.753 | 972.467 | 478.358 | NO |
| 2025-08-01 | 1521.23 | 964.003 | 650 | 581.872 | 448.124 | 350 | 244.377 | 132.65 | 85 | 156.022 | 1082.79 | 534.635 | NO |
| 2025-09-01 | 1544.44 | 958.365 | 650 | 594.716 | 453.313 | 350 | 248.098 | 131.45 | 85 | 151.927 | 1074.87 | 519.02 | NO |
| 2025-10-01 | 1435.09 | 885.367 | 650 | 555.618 | 425.673 | 350 | 230.546 | 120.375 | 85 | 141.278 | 1004.09 | 503.755 | NO |
| Reading: with nothing changed, January and March sit just under the BOD5 limit and April goes over on BOD5 and solids. Hauling from 1 January gives room through April. May is inside by a whisker. By June the plant has to be working, with or without nitrogen relief, because BOD5 and solids go over … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What to ask for: an interim nitrogen limit for the 2027 season (draft permit 7.4) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Full plan | Plant at half its bench performance | Plant not running, trucks coming | Interim monthly average requested | Highest day, half performance | Highest day, not running | Interim daily maximum requested |   |   |   |   |   |   |
| 2026-05-01 | 39.512 | 61.7765 | 84.041 | 110 | 77.3764 | 105.83 | 140 |   |   |   |   |   |   |
| 2026-06-01 | 45.7694 | 71.6068 | 97.4443 | 110 | 80.1147 | 109.465 | 140 |   |   |   |   |   |   |
| 2025-07-01 | 56.3439 | 84.4501 | 112.556 | 110 | 102.483 | 133.753 | 140 |   |   |   |   |   |   |
| 2025-08-01 | 70.3833 | 101.517 | 132.65 | 110 | 117.794 | 156.022 | 140 |   |   |   |   |   |   |
| 2025-09-01 | 68.6431 | 100.047 | 131.45 | 110 | 116.503 | 151.927 | 140 |   |   |   |   |   |   |
| 2025-10-01 | 61.6057 | 90.9903 | 120.375 | 110 | 106.256 | 141.278 | 140 |   |   |   |   |   |   |
| 110 and 140 lb/day would cover a plant running at half its bench performance all season, or one that is not running until the end of June. They would not cover July to October with no plant. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Descaler**

| Kettle descaler: the nitrogen nobody was counting |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 30 gallons of AC-36 goes down the trench every Wednesday night. It is 36% nitric acid. The draft limit counts nitrate, and flotation cannot remove it. |   |   |   |   |   |   |   |   |   |
| Product | Density, lb/gal | Active acid, share by weight | Acid used, gal or lb per descale | Acid, lb | Acid strength, lb-equivalents | Nitrogen share of the acid | Nitrogen added, lb per descale | BOD5 added, lb per descale | Comment |
| AC-36 (nitric) | 10.5 | 0.36 | 30 | 113.4 | 1.9926 | 0.2223 | 25.2086 | 0 | Two 15 gal carboys (SSOP-12). Also 4% phosphoric acid |
| Scale-Go S (sulfamic) | dry | 0.92 | 210.281 | 193.459 | 1.9926 | 0.1443 | 27.9099 | 0 | Same acid strength. Sulfamic acid carries nitrogen too, so it does not help |
| Citra-Lift 50 (citric) | 10.3 | 0.5 | 24.7775 | 127.604 | 1.9926 | 0 | 0 | 95.7032 | No nitrogen. Adds BOD5 (taken at 0.75 lb per lb, the full oxygen demand, so on the high side) and none is assumed removed |
| Does the outfall show it? |   |   |   |   |   |   |   |   |   |
|   | Wed 10 Sep 2025 (descale day) | Mon 9 Mar 2026 |   |   |   |   |   |   |   |
| Nitrate + nitrite at the flume, mg/L as N | 31.6 | 0.4 | District semi-annual scans |   |   |   |   |   |   |
| Flume flow, gal/day | 96700 | 84300 |   |   |   |   |   |   |   |
| Load, lb/day | 25.4847 | 0.2812 | Compare with the calculated nitrogen per descale above |   |   |   |   |   |   |
| The weekly compliance sample measures TKN only, which leaves nitrate out, so this load has not appeared in any report to the District. The sanitation drain also drops from about pH 10.4 to about pH 5 on every Wednesday sampled. |   |   |   |   |   |   |   |   |   |
| The Citra-Lift quantity is matched on acid strength only. SSOP-12 notes that it is rated for kettle scale but slower, so the supplier should confirm the dose and the crew should try it before January. |   |   |   |   |   |   |   |   |   |

**Sheet: Bench corrected**

| Bench flotation, with the tap-water dilution taken out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each jar held 1,000 mL of wastewater and got 400 mL of tap-water white water. The lab report compares concentrations before and after, so part of its "removal" is dilution. True removal = 1 - (after x 1,400) / (before x 1,000). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: chloride is not removed by flotation, yet the lab method would show about 28% "removal" of it. That is the dilution. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feed |   | What was in it | Chemistry | True TKN removal | Lab report TKN removal | True BOD5 removal | True TSS removal | Float solids, % TS | Float chloride, mg/kg, as measured | Float chloride, full scale (recycled white water) | Float iron, mg/kg | Float solids made, mg per L | O&amp;G after, mg/L, undiluted | Ammonia-N after, mg/L, undiluted | Float Cl / water Cl |
| F1 |   | Everything but ice plant and truck wash | Chitosan acetate | 0.3448 | 0.532 | 0.3033 | 0.8401 | 6.5 | 4025 | 5635 | 10.9 | 825.2 | 30.24 | 29.26 | 0.9306 |
| F1 |   | Everything but ice plant and truck wash | Ferric chloride + anionic PAM | 0.443 | 0.6021 | 0.4104 | 0.9018 | 5.7 | 4060 | 5684 | 3130 | 1128.6 | 26.18 | 29.19 | 0.9248 |
| F1 |   | Everything but ice plant and truck wash | Polyaluminum chloride + anionic PAM | 0.364 | 0.5457 | 0.3508 | 0.8722 | 5.55 | 4065 | 5691 | 14.75 | 918.9 | 30.52 | 29.47 | 0.9356 |
| F1 |   | Everything but ice plant and truck wash | Sodium lignosulfonate | 0.4067 | 0.5762 | 0.3847 | 0.8383 | 4.2 | 3990 | 5586 | 17.3 | 1005.8 | 32.06 | 29.19 | 0.9322 |
| F1 |   | Everything but ice plant and truck wash | None (air only) | 0.0311 | 0.3079 | 0.0493 | 0.2573 | 2.65 | 3940 | 5516 | 12.35 | 210.65 | 96.25 | 29.82 | 0.9206 |
| F2 |   | F1 less brine | Chitosan acetate | 0.3649 | 0.5463 | 0.3856 | 0.8541 | 6.7 | 3005 | 4207 | 11.95 | 716.6 | 26.74 | 17.36 | 0.926 |
| F2 |   | F1 less brine | Ferric chloride + anionic PAM | 0.4297 | 0.5927 | 0.434 | 0.9065 | 5.7 | 3110 | 4354 | 3840 | 920.1 | 20.09 | 16.94 | 0.9367 |
| F2 |   | F1 less brine | Polyaluminum chloride + anionic PAM | 0.3297 | 0.5212 | 0.362 | 0.8771 | 5.55 | 3040 | 4256 | 13.65 | 710.2 | 22.96 | 17.22 | 0.9198 |
| F2 |   | F1 less brine | Sodium lignosulfonate | 0.3838 | 0.5598 | 0.4068 | 0.8335 | 4.2 | 3040 | 4256 | 18.95 | 801.9 | 25.41 | 18.2 | 0.9397 |
| F2 |   | F1 less brine | None (air only) | 0.0405 | 0.3147 | 0.04 | 0.2556 | 2.6 | 3035 | 4249 | 15.05 | 183.3 | 79.45 | 17.57 | 0.9367 |
| F3 |   | F2 less seawater | Chitosan acetate | 0.4 | 0.5714 | 0.4179 | 0.8648 | 6.65 | 1305 | 1827 | 15.35 | 901 | 30.03 | 19.67 | 0.9223 |
| F3 |   | F2 less seawater | Ferric chloride + anionic PAM | 0.4295 | 0.5925 | 0.4387 | 0.9089 | 5.9 | 1400 | 1960 | 3470 | 1052.7 | 23.38 | 19.39 | 0.9396 |
| F3 |   | F2 less seawater | Polyaluminum chloride + anionic PAM | 0.3273 | 0.5195 | 0.3667 | 0.8772 | 5.25 | 1340 | 1876 | 13.75 | 803.75 | 30.03 | 19.25 | 0.9306 |
| F3 |   | F2 less seawater | Sodium lignosulfonate | 0.3932 | 0.5666 | 0.4095 | 0.8376 | 4 | 1315 | 1841 | 15.55 | 935.2 | 28.28 | 20.02 | 0.9293 |
| F3 |   | F2 less seawater | None (air only) | 0.0182 | 0.2987 | 0.0287 | 0.2651 | 2.65 | 1305 | 1827 | 16.6 | 220.05 | 90.09 | 19.32 | 0.9288 |
| F4 |   | F3 less cook water | Chitosan acetate | 0.5389 | 0.6706 | 0.5727 | 0.8799 | 6.75 | 870.5 | 1218.7 | 13.85 | 833.1 | 29.4 | 15.68 | 0.9305 |
| F4 |   | F3 less cook water | Ferric chloride + anionic PAM | 0.5824 | 0.7017 | 0.6087 | 0.9202 | 5.85 | 955.5 | 1337.7 | 3685 | 982.2 | 23.17 | 16.03 | 0.9368 |
| F4 |   | F3 less cook water | Polyaluminum chloride + anionic PAM | 0.4662 | 0.6187 | 0.5299 | 0.8913 | 5.5 | 896 | 1254.4 | 17.9 | 780.4 | 28.35 | 15.68 | 0.9338 |
| F4 |   | F3 less cook water | Sodium lignosulfonate | 0.5273 | 0.6624 | 0.5722 | 0.8483 | 4.15 | 879 | 1230.6 | 14.2 | 856.85 | 29.82 | 15.89 | 0.9307 |
| F4 |   | F3 less cook water | None (air only) | 0.0451 | 0.318 | 0.0589 | 0.2788 | 2.6 | 878.5 | 1229.9 | 11.75 | 210.4 | 88.9 | 15.4 | 0.9296 |
| F5 |   | Cook water alone | Chitosan acetate | 0.159 | 0.3993 | 0.1297 | 0.783 | 6.65 | 6095 | 8533 | 12.45 | 1525.25 | 42.84 | 60.34 | 0.937 |
| F5 |   | Cook water alone | Ferric chloride + anionic PAM | 0.179 | 0.4136 | 0.1631 | 0.839 | 5.95 | 6120 | 8568 | 2020 | 1830.4 | 35.91 | 60.83 | 0.9273 |
| F5 |   | Cook water alone | Polyaluminum chloride + anionic PAM | 0.102 | 0.3586 | 0.0877 | 0.7993 | 5.5 | 5930 | 8302 | 11.05 | 1273.25 | 45.15 | 60.83 | 0.9208 |
| F5 |   | Cook water alone | Sodium lignosulfonate | 0.1745 | 0.4104 | 0.1351 | 0.7513 | 4.1 | 5910 | 8274 | 15.25 | 1669.2 | 46.06 | 57.47 | 0.9285 |
| F5 |   | Cook water alone | None (air only) | 0.001 | 0.2864 | -0.0142 | 0.0891 | 2.6 | 5860 | 8204 | 12.7 | 132.6 | 128.8 | 63.42 | 0.9214 |
| Individual runs (source: 06\_PBP-2603\_bench\_data.xlsx; last six columns calculated here) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Series | Feed | Chemistry | Dose mg/L | H2SO4 mg/L | Sample mL | White water mL | pH | Feed TSS | Feed BOD5 | Feed TKN | Feed NH3-N | Feed O&amp;G | Feed Cl | After TSS |
| J-001 | screen | F1 | None (air only) |   |   | 1000 | 400 | 7.1 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 433 |
| J-002 | screen | F1 | None (air only) |   |   | 1000 | 400 | 6.9 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 436 |
| J-003 | screen | F1 | Ferric chloride + anionic PAM | 180 | 60 | 1000 | 400 | 5.5 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 57.3 |
| J-004 | screen | F1 | Ferric chloride + anionic PAM | 180 | 60 | 1000 | 400 | 5.5 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 57.6 |
| J-005 | screen | F1 | Polyaluminum chloride + anionic PAM | 150 |   | 1000 | 400 | 6.8 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 74.3 |
| J-006 | screen | F1 | Polyaluminum chloride + anionic PAM | 150 |   | 1000 | 400 | 6.8 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 75.2 |
| J-007 | screen | F1 | Chitosan acetate | 45 | 260 | 1000 | 400 | 5 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 94.2 |
| J-008 | screen | F1 | Chitosan acetate | 45 | 260 | 1000 | 400 | 5 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 92.9 |
| J-009 | screen | F1 | Sodium lignosulfonate | 220 | 360 | 1000 | 400 | 3.8 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 94.5 |
| J-010 | screen | F1 | Sodium lignosulfonate | 220 | 360 | 1000 | 400 | 3.8 | 819 | 2150 | 328 | 29.8 | 159 | 6030 | 94.7 |
| J-011 | screen | F2 | None (air only) |   |   | 1000 | 400 | 7.2 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 375 |
| J-012 | screen | F2 | None (air only) |   |   | 1000 | 400 | 7.1 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 379 |
| J-013 | screen | F2 | Ferric chloride + anionic PAM | 180 | 60 | 1000 | 400 | 5.5 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 47.1 |
| J-014 | screen | F2 | Ferric chloride + anionic PAM | 180 | 60 | 1000 | 400 | 5.5 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 47.6 |
| J-015 | screen | F2 | Polyaluminum chloride + anionic PAM | 150 |   | 1000 | 400 | 6.8 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 62.8 |
| J-016 | screen | F2 | Polyaluminum chloride + anionic PAM | 150 |   | 1000 | 400 | 6.8 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 61.7 |
| J-017 | screen | F2 | Chitosan acetate | 45 | 260 | 1000 | 400 | 5 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 74.8 |
| J-018 | screen | F2 | Chitosan acetate | 45 | 260 | 1000 | 400 | 5 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 73 |
| J-019 | screen | F2 | Sodium lignosulfonate | 220 | 360 | 1000 | 400 | 3.8 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 85.1 |
| J-020 | screen | F2 | Sodium lignosulfonate | 220 | 360 | 1000 | 400 | 3.8 | 709 | 1750 | 259 | 17.4 | 125 | 4550 | 83.5 |
| J-021 | screen | F3 | None (air only) |   |   | 1000 | 400 | 7 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 426 |
| J-022 | screen | F3 | None (air only) |   |   | 1000 | 400 | 7 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 438 |
| J-023 | screen | F3 | Ferric chloride + anionic PAM | 180 | 60 | 1000 | 400 | 5.5 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 53 |
| J-024 | screen | F3 | Ferric chloride + anionic PAM | 180 | 60 | 1000 | 400 | 5.5 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 54.1 |
| J-025 | screen | F3 | Polyaluminum chloride + anionic PAM | 150 |   | 1000 | 400 | 6.8 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 71.4 |
| J-026 | screen | F3 | Polyaluminum chloride + anionic PAM | 150 |   | 1000 | 400 | 6.8 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 73 |
| J-027 | screen | F3 | Chitosan acetate | 45 | 260 | 1000 | 400 | 5 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 78.7 |
| J-028 | screen | F3 | Chitosan acetate | 45 | 260 | 1000 | 400 | 5 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 80.2 |
| J-029 | screen | F3 | Sodium lignosulfonate | 220 | 360 | 1000 | 400 | 3.8 | 823 | 2090 | 308 | 19.6 | 149 | 1970 | 95.4 |

… (45 more rows and more columns in the original file)

**Sheet: BOD check**

| Why the reported BOD5 is too low, and what was used instead |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The BOD test relies on live bacteria. Sanitizer (quat) in the sample poisons them. The tell-tale: the more the sample is diluted, the higher the answer. Clean samples give the same answer at every dilution. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| mL of sample in bottle |   | M-6 sanitation, mean BOD5 mg/L | 1 / BOD5 |   | mL of sample in bottle | Outfall M-10, mean BOD5 mg/L |   | mL of sample in bottle | M-2 packing floor, mean BOD5 mg/L |   |   |   |   |   |   |
| 1 |   | 607.2 | 0.0016 |   | 0.3 | 1525.4 |   | 0.5 | 1493.3 |   |   |   |   |   |   |
| 2 |   | 474.5 | 0.0021 |   | 0.5 | 1423.2 |   | 0.8 | 1501.2 |   |   |   |   |   |   |
| 4 |   | 324.6 | 0.0031 |   | 1 | 1161.4 |   | 1 | 1500.4 |   |   |   |   |   |   |
| 8 |   | 200.5 | 0.005 |   | 2 | 756 |   | 2 | 1182.1 |   |   |   |   |   |   |
|   |   |   |   |   | 3 | 521.1 |   | 2 mL bottles ran out of oxygen, so they read low. Not used. |   |   |   |   |   |   |   |
| Sanitation drain BOD5 with the sanitizer effect removed, three ways |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Extend the bottle trend to zero sample |   | 860.463 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. From organic carbon, at the ratio of drains M-2 to M-4 |   | 870.26 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Back-figured from the lab's feed F4 (1,440 mg/L, neutralized) |   | 912.974 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Used in this workbook (rounded) |   | 870 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same-day check: do the drains add up to the outfall? (24 paired days, lb/day) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Flume flow, gal/day | TKN: sum of drains | TKN: outfall | Outfall / drains | BOD5: sum of drains, as tested | BOD5: outfall, as tested | Outfall / drains |   | Weekly sample date | BOD5 load reported, lb/day | TKN load reported, lb/day | BOD5 from drains | TKN from drains | Month |
| 2025-08-05 | Tue | 101300 | 238.854 | 243.315 | 1.0187 | 1479.69 | 1064.5 | 0.7194 |   | 2025-07-02 | 1178 | 201 | 1407.42 | 215.041 | 2025-07-01 |
| 2025-08-06 | Wed | 91000 | 243.001 | 229.959 | 0.9463 | 1556.05 | 1009.39 | 0.6487 |   | 2025-07-09 | 810 | 205 | 1316.33 | 200.661 | 2025-07-01 |
| 2025-08-12 | Tue | 106200 | 276.317 | 283.427 | 1.0257 | 1725.33 | 1133.71 | 0.6571 |   | 2025-07-16 | 917 | 193 | 1364.42 | 208.878 | 2025-07-01 |
| 2025-08-13 | Wed | 94800 | 266.836 | 265.652 | 0.9956 | 1626.82 | 1106.88 | 0.6804 |   | 2025-07-23 | 962 | 215 | 1343.98 | 204.726 | 2025-07-01 |
| 2025-08-19 | Tue | 94300 | 250.976 | 254.027 | 1.0122 | 1620.8 | 1077.45 | 0.6648 |   | 2025-07-30 | 1042 | 226 | 1602.51 | 245.777 | 2025-07-01 |
| 2025-08-21 | Thu | 86000 | 217.206 | 208 | 0.9576 | 1334.11 | 903.722 | 0.6774 |   | 2025-08-20 | 1164 | 217 | 1395.61 | 212.082 | 2025-08-01 |
| 2025-11-04 | Tue | 78600 | 150.81 | 144.871 | 0.9606 | 996.039 | 668.635 | 0.6713 |   | 2025-08-27 | 1541 | 265 | 1641.85 | 250.506 | 2025-08-01 |
| 2025-11-05 | Wed | 88600 | 191.664 | 180.298 | 0.9407 | 1164.57 | 798.038 | 0.6853 |   | 2025-09-03 | 1059 | 244 | 1546.54 | 235.438 | 2025-09-01 |
| 2025-11-12 | Wed | 76600 | 150.678 | 150.767 | 1.0006 | 998.913 | 658.009 | 0.6587 |   | 2025-09-10 | 1032 | 273 | 1668.86 | 255.632 | 2025-09-01 |
| 2025-11-13 | Thu | 88500 | 195.362 | 196.332 | 1.005 | 1260.02 | 870.946 | 0.6912 |   | 2025-09-17 | 989 | 257 | 1535.71 | 233.396 | 2025-09-01 |
| 2025-11-18 | Tue | 82500 | 162.917 | 165.132 | 1.0136 | 1040.58 | 701.811 | 0.6744 |   | 2025-09-24 | 980 | 233 | 1518.38 | 232.823 | 2025-09-01 |
| 2025-11-19 | Wed | 86300 | 174.169 | 182.095 | 1.0455 | 1118.53 | 813.308 | 0.7271 |   | 2025-10-01 | 820 | 225 | 1385.73 | 210.392 | 2025-10-01 |
| 2026-02-03 | Tue | 59500 | 75.5715 | 78.9006 | 1.0441 | 521.374 | 327.016 | 0.6272 |   | 2025-10-08 | 1392 | 254 | 1472.55 | 223.924 | 2025-10-01 |
| 2026-02-04 | Wed | 56200 | 76.0626 | 74.5246 | 0.9798 | 483.127 | 302.785 | 0.6267 |   | 2025-10-15 | 865 | 170 | 1265.82 | 192.739 | 2025-10-01 |
| 2026-02-10 | Tue | 66500 | 85.8741 | 90.4014 | 1.0527 | 590.694 | 378.244 | 0.6403 |   | 2025-10-22 | 1065 | 251 | 1559.76 | 238.713 | 2025-10-01 |
| 2026-02-11 | Wed | 61000 | 90.6418 | 90.047 | 0.9934 | 542.061 | 338.312 | 0.6241 |   | 2025-10-29 | 1044 | 279 | 1627 | 247.851 | 2025-10-01 |
| 2026-02-18 | Wed | 68800 | 98.7636 | 103.856 | 1.0516 | 686.397 | 433.787 | 0.632 |   | 2025-11-26 | 760 | 160 | 1171.58 | 174.504 | 2025-11-01 |
| 2026-02-19 | Thu | 59700 | 77.7483 | 75.6805 | 0.9734 | 487.228 | 326.123 | 0.6693 |   | 2025-12-03 | 655 | 157 | 1045.86 | 153.552 | 2025-12-01 |
| 2026-05-05 | Tue | 87700 | 186.196 | 192.363 | 1.0331 | 1405.49 | 987.414 | 0.7025 |   | 2025-12-10 | 647 | 157 | 940.219 | 139.386 | 2025-12-01 |
| 2026-05-06 | Wed | 73600 | 153.625 | 147.318 | 0.9589 | 942.184 | 650.653 | 0.6906 |   | 2025-12-17 | 658 | 140 | 974.419 | 143.778 | 2025-12-01 |
| 2026-05-12 | Tue | 78300 | 161.606 | 167.174 | 1.0345 | 1038.82 | 731.385 | 0.7041 |   | 2025-12-24 | 547 | 139 | 984.657 | 144.998 | 2025-12-01 |
| 2026-05-13 | Wed | 69900 | 138.234 | 132.916 | 0.9615 | 934.561 | 629.603 | 0.6737 |   | 2025-12-31 | 634 | 129 | 964.947 | 142.923 | 2025-12-01 |
| 2026-05-19 | Tue | 74300 | 153.988 | 156.155 | 1.0141 | 1061.35 | 687.825 | 0.6481 |   | 2026-01-07 | 368 | 93 | 568.362 | 81.4344 | 2026-01-01 |
| 2026-05-20 | Wed | 68700 | 168.064 | 168.45 | 1.0023 | 1048.22 | 699.009 | 0.6669 |   | 2026-01-14 | 351 | 72 | 563.639 | 80.7569 | 2026-01-01 |
| Average |   |   |   |   | 1.0009 |   |   | 0.6692 |   | 2026-01-21 | 408 | 117 | 746.688 | 106.84 | 2026-01-01 |
| TKN, solids and chloride add up to within 1%. BOD5 does not: the outfall reads about one third low. |   |   |   |   |   |   |   |   |   | 2026-01-28 | 365 | 97 | 616.682 | 87.7148 | 2026-01-01 |
|   |   |   |   |   |   |   |   |   |   | 2026-02-25 | 331 | 84 | 573.473 | 81.066 | 2026-02-01 |
| What was reported each month, and what it probably was (current limit: 1,600 lb/day monthly average) |   |   |   |   |   |   |   |   |   | 2026-03-04 | 330 | 88 | 603.677 | 85.6418 | 2026-03-01 |
| Month |   | Wednesdays sampled | BOD5 reported, lb/day | BOD5 from the drains on the same Wednesdays, lb/day | Reported / drains |   |   |   |   | 2026-03-11 | 435 | 96 | 648.685 | 91.9487 | 2026-03-01 |
| 2025-07-01 |   | 5 | 981.8 | 1406.93 | 0.6978 |   |   |   |   | 2026-03-18 | 378 | 84 | 607.171 | 86.5958 | 2026-03-01 |
| 2025-08-01 |   | 2 | 1352.5 | 1518.73 | 0.8905 |   |   |   |   | 2026-03-25 | 361 | 91 | 693.219 | 97.6639 | 2026-03-01 |
| 2025-09-01 |   | 4 | 1015 | 1567.37 | 0.6476 |   |   |   |   | 2026-04-01 | 422 | 99 | 728.602 | 107.183 | 2026-04-01 |
| 2025-10-01 |   | 5 | 1037.2 | 1462.17 | 0.7094 |   |   |   |   | 2026-04-08 | 538 | 102 | 726.767 | 107.702 | 2026-04-01 |
| 2025-11-01 |   | 1 | 760 | 1171.58 | 0.6487 |   |   |   |   | 2026-04-15 | 610 | 128 | 932.478 | 138.779 | 2026-04-01 |
| 2025-12-01 |   | 5 | 628.2 | 982.021 | 0.6397 |   |   |   |   | 2026-04-22 | 592 | 119 | 853.318 | 125.683 | 2026-04-01 |
| 2026-01-01 |   | 4 | 373 | 623.843 | 0.5979 |   |   |   |   | 2026-04-29 | 551 | 118 | 753.841 | 111.614 | 2026-04-01 |
| 2026-02-01 |   | 1 | 331 | 573.473 | 0.5772 |   |   |   |   | 2026-05-27 | 686 | 157 | 1013.73 | 152.201 | 2026-05-01 |
| 2026-03-01 |   | 4 | 376 | 638.188 | 0.5892 |   |   |   |   | 2026-06-03 | 787 | 192 | 1190.62 | 180.803 | 2026-06-01 |
| 2026-04-01 |   | 5 | 542.6 | 799.001 | 0.6791 |   |   |   |   | 2026-06-10 | 831 | 194 | 1320.91 | 201.04 | 2026-06-01 |
| 2026-05-01 |   | 1 | 686 | 1013.73 | 0.6767 |   |   |   |   | 2026-06-17 | 764 | 211 | 1301.42 | 197.002 | 2026-06-01 |
| 2026-06-01 |   | 4 | 820 | 1287.29 | 0.637 |   |   |   |   | 2026-06-24 | 898 | 195 | 1336.19 | 203.855 | 2026-06-01 |
|   |   |   |   |   |   |   |   |   |   | Average |   |   |   |   |   |
| On the corrected basis September 2025 comes closest to the current 1,600 lb/day limit. It stays under it, but not by much. |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Std dev |

… (more columns in the original file)

**Sheet: Reactor**

| Bench biological reactor: ammonia went down, nitrogen did not |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Source: 06\_PBP-2603\_bench\_data.xlsx, SBR log. The reactor turned ammonia into nitrate. The draft limit counts both. |   |   |   |   |   |   |   |   |   |   |
| Run day | Feed TKN | Effluent NH3-N | Effluent NO2-N | Effluent NO3-N | Effluent organic N | Effluent total N | Total N removed | Feed BOD5 | Effluent BOD5 | Operator note |
| Days 37-46 | 133.7 | 4.02 | 2.07 | 92.97 | 7.9 | 106.96 | 0.2 | 875.3 | 21.9 |   |
| "96%" in the lab report is the fall in ammonia from its own peak. Total nitrogen fell by the figure in H5. Day 47: one day with 15% sanitation water stopped it for about two weeks. |   |   |   |   |   |   |   |   |   |   |
| Share of sanitation water in the treated mix, August |   |   |   |   |   | 0.1811 |   |   |   |   |
| Room needed for the bench 36 hours, gal (August average flow) |   |   |   |   |   | 98193.1 |   |   |   |   |
| Most water bay 6 could carry if it were one tank wall to wall, gal (250 lb/sq ft, less nothing for steel) |   |   |   |   |   | 44964 |   |   |   |   |
| 1 | 126 | 93.2 | 0 | 0 | 7.7 | 100.9 | 0.1992 | 823 | 74 | Seeded with District RAS |
| 2 | 138 | 102 | 0 | 0 | 8.6 | 110.6 | 0.1986 | 902 | 77 |   |
| 3 | 131 | 95.6 | 0 | 0 | 9.2 | 104.8 | 0.2 | 889 | 68 |   |
| 4 | 135 | 100.3 | 0 | 0 | 7.9 | 108.2 | 0.1985 | 813 | 63 |   |
| 5 | 126 | 94.4 | 0 | 0 | 6.2 | 100.6 | 0.2016 | 924 | 55 |   |
| 6 | 141 | 105.5 | 0.6 | 1.1 | 6 | 113.2 | 0.1972 | 924 | 50 |   |
| 7 | 127 | 93.7 | 0 | 0 | 8 | 101.7 | 0.1992 | 823 | 44 |   |
| 8 | 133 | 99.5 | 0 | 0 | 7.1 | 106.6 | 0.1985 | 830 | 44 | pH sliding, started bicarbonate |
| 9 | 146 | 109.1 | 0 | 0 | 8 | 117.1 | 0.1979 | 896 | 42 |   |
| 10 | 132 | 97.4 | 0 | 0 | 8.5 | 105.9 | 0.1977 | 856 | 33 |   |
| 11 | 143 | 90.6 | 5.3 | 9.5 | 9.3 | 114.7 | 0.1979 | 860 | 34 |   |
| 12 | 136 | 78.8 | 7.4 | 13.2 | 9.5 | 108.9 | 0.1993 | 913 | 23 |   |
| 13 | 132 | 67 | 11.1 | 19.7 | 7.6 | 105.4 | 0.2015 | 860 | 24 |   |
| 14 | 133 | 51.9 | 16.3 | 29 | 8.8 | 106 | 0.203 | 847 | 22 | Bicarbonate up to 900 mg/L, pH holding |
| 15 | 134 | 46 | 16.8 | 36 | 8.1 | 106.9 | 0.2022 | 830 | 24 |   |
| 16 | 128 | 46.9 | 13.6 | 34.4 | 7.4 | 102.3 | 0.2008 | 893 | 21 |   |
| 17 | 140 | 41.6 | 15.6 | 46.7 | 8.2 | 112.1 | 0.1993 | 832 | 24 |   |
| 18 | 129 | 33.1 | 13.9 | 48.8 | 7.3 | 103.1 | 0.2008 | 897 | 21 |   |
| 19 | 137 | 31.8 | 14 | 57 | 7.2 | 110 | 0.1971 | 903 | 19 |   |
| 20 | 135 | 27 | 13 | 61.1 | 6.6 | 107.7 | 0.2022 | 822 | 26 |   |
| 21 | 132 | 24.4 | 11.6 | 62.9 | 7 | 105.9 | 0.1977 | 858 | 28 |   |
| 22 | 135 | 20.2 | 11.2 | 69.3 | 7.6 | 108.3 | 0.1978 | 842 | 25 |   |
| 23 | 142 | 19.3 | 10.7 | 75.6 | 7.9 | 113.5 | 0.2007 | 895 | 23 |   |
| 24 | 125 | 16.3 | 8.4 | 67.4 | 8 | 100.1 | 0.1992 | 883 | 19 |   |
| 25 | 133 | 15.4 | 8.3 | 75.6 | 7.5 | 106.8 | 0.197 | 862 | 28 |   |
| 26 | 141 | 13.4 | 8.1 | 83.8 | 7.7 | 113 | 0.1986 | 852 | 27 |   |
| 27 | 132 | 10.6 | 6.9 | 81.1 | 7 | 105.6 | 0.2 | 903 | 23 |   |
| 28 | 141 | 10.7 | 6.6 | 86.5 | 9.2 | 113 | 0.1986 | 828 | 25 |   |
| 29 | 136 | 9.9 | 5.9 | 86.8 | 5.9 | 108.5 | 0.2022 | 831 | 24 |   |
| 30 | 128 | 8.3 | 5 | 82 | 7.3 | 102.6 | 0.1984 | 878 | 19 |   |
| 31 | 139 | 8.1 | 5 | 91.3 | 6.8 | 111.2 | 0.2 | 875 | 23 |   |
| 32 | 141 | 6.6 | 4.5 | 92.2 | 9.6 | 112.9 | 0.1993 | 879 | 26 |   |
| 33 | 130 | 6.8 | 3.8 | 85.5 | 8.3 | 104.4 | 0.1969 | 858 | 23 |   |
| 34 | 130 | 6 | 3.4 | 85.5 | 9 | 103.9 | 0.2008 | 852 | 20 |   |
| 35 | 131 | 6 | 3.2 | 88.2 | 7.1 | 104.5 | 0.2023 | 862 | 20 |   |
| 36 | 133 | 5.8 | 3 | 89.1 | 8.2 | 106.1 | 0.2023 | 854 | 27 |   |
| 37 | 126 | 4.8 | 2.6 | 84.3 | 9.4 | 101.1 | 0.1976 | 837 | 21 |   |
| 38 | 133 | 5.1 | 2.6 | 91.7 | 7.1 | 106.5 | 0.1992 | 927 | 24 |   |
| 39 | 126 | 4.9 | 2.2 | 86.1 | 7.4 | 100.6 | 0.2016 | 877 | 20 |   |
| 40 | 138 | 3.9 | 2.3 | 96.5 | 7.4 | 110.1 | 0.2022 | 815 | 21 |   |
| 41 | 135 | 3.9 | 2.1 | 94.9 | 7.2 | 108.1 | 0.1993 | 836 | 22 |   |
| 42 | 130 | 3.6 | 1.9 | 90 | 8.3 | 103.8 | 0.2015 | 988 | 22 |   |
| 43 | 140 | 3.6 | 1.9 | 98.6 | 8.1 | 112.2 | 0.1986 | 861 | 25 |   |
| 44 | 139 | 3.6 | 1.8 | 99.1 | 6.8 | 111.3 | 0.1993 | 886 | 25 |   |
| 45 | 136 | 3.6 | 1.7 | 94.6 | 9.1 | 109 | 0.1985 | 841 | 22 |   |
| 46 | 134 | 3.2 | 1.6 | 93.9 | 8.2 | 106.9 | 0.2022 | 885 | 17 |   |
| 47 | 136 | 49.9 | 0.8 | 50.9 | 7.4 | 109 | 0.1985 | 879 | 53 | Sanitation drain water (M-6) at 15% of feed for 24 h |
| 48 | 133 | 93.2 | 0.1 | 4.8 | 8.3 | 106.4 | 0.2 | 847 | 56 |   |
| 49 | 139 | 83.8 | 0.3 | 19.1 | 8.5 | 111.7 | 0.1964 | 896 | 58 |   |
| 50 | 133 | 75 | 6.3 | 17.5 | 7.9 | 106.7 | 0.1977 | 848 | 56 |   |
| 51 | 128 | 63.2 | 8.1 | 22.6 | 8.8 | 102.7 | 0.1977 | 865 | 52 |   |
| 52 | 137 | 56.5 | 12.4 | 34.8 | 5.9 | 109.6 | 0.2 | 863 | 60 |   |

… (32 more rows in the original file)

… (4 more sheets in the original file: Factors, Daily, Meter log, Samples)

## Pier\_wastewater\_report.docx

[Open the file](output/Pier_wastewater_report.docx) · Word document, 298 KB

**Machigonne Fish Pier: how to treat the wastewater**

Summary for the board meeting of August 5, 2026. Draft sewer permit IDP-0417.

**The pier can meet the new limits, but only by doing three things together.** Any one of them alone falls short.

1.  **Truck away the strong liquids.** Bait brine and most of the lobster cook water leave by tanker. In August those two drains are about 8% of the water and half of the nitrogen.

2.  **Change the acid used on Bold Point's kettles.** The current product is nitric acid. It puts 25 pounds of nitrogen down the drain every Wednesday, and treatment cannot take it out.

3.  **Treat the floor drains and night wash-down on bay 6.** The method is flotation: a natural polymer made from shellfish shell (chitosan) clumps the protein, and fine air bubbles lift it off. The skimmings go to Medomak for animal and fish feed.

Holding-tank seawater and truck wash keep going straight to the sewer. They carry almost no nitrogen.

**Nitrogen sent to the District, pounds per day, monthly average**

(picture: Nitrogen by month, last year and with the plan, against the limit of 85 pounds per day)

The other limits are met with more room. In August, oxygen demand (BOD5) would average 508 pounds a day against a limit of 650, and solids 76 against 350. The saltiest day of the year would be 3,868 pounds of chloride against 4,200.

**How sure is this?** Very likely, about 19 chances in 20 in August, which is the hardest month. That holds only if the trucks keep coming and the full-size unit does about as well as the lab jars. Nothing bigger than a jar has been tried. If the digester that takes the cook water dropped out for a month, August would go over the limit.

**Why not the lab's recommendation?** It would miss the nitrogen limit once the tap water added in the lab test is taken out of the results. Its skimmings would also contain iron and a plastic polymer, which Medomak refuses, and neither of the hauler's landfills is taking new customers before 2029.

**The ice plant condenser** cannot use the treated water, which is far too salty. It can use the ice plant's own defrost melt, which would cover more than half of what it needs.

**What the board is asked to do on August 5**

- Agree to this method, so that design can start.

- Agree to send comments to the District **by 4:30 pm on Friday, August 21**, asking for a looser nitrogen limit for the first season only. The District will not consider a request that arrives later.

- Note that the other new limits start **January 1, 2027**, before anything can be built. The trucks and the new kettle acid need to start that day.

#### 1. Drain by drain

Flows and loads are averages for an August working day last year. Meter tags are in brackets.

| **Drain**                               | **Gal/day** | **Nitrogen, lb/day** | **BOD5, lb/day** | **Where it goes**                                                                                                                                | **Why**                                                                               |
|-----------------------------------------|-------------|----------------------|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| Bait brine, in totes (BR)               | 1,135       | 49                   | 284              | **Truck** to Kennebec Mouth (outlet B), all of it                                                                                                | Strongest liquid on the pier and a quarter of its chloride. Only outlet B takes salt. |
| Lobster cook water (M‑1)                | 6,023       | 70                   | 452              | **Truck** to the Sabattus Ridge digester (outlet A) first, then fill the space left on the outlet B truck. Surplus to treatment, July to October | Boiled, so its protein is dissolved. Flotation takes out only 16% of its nitrogen.    |
| Lobster picking and packing floor (M‑2) | 24,166      | 44                   | 302              | **Treat**                                                                                                                                        | Protein is in a form that flotation can lift.                                         |
| Groundfish fillet line (M‑3)            | 23,201      | 37                   | 270              | **Treat**                                                                                                                                        | Same.                                                                                 |
| Bait shed floor (M‑4)                   | 4,381       | 18                   | 110              | **Treat**                                                                                                                                        | Same.                                                                                 |
| Night sanitation (M‑6)                  | 11,856      | 11                   | 86               | **Treat**, blended with day water                                                                                                                | Too strong to leave alone. Sanitizer has to be diluted first.                         |
| Holding-tank seawater (M‑5)             | 14,261      | 1                    | 7                | **Leave alone**, straight to the flume. No more than 18,000 gal in a day                                                                         | Almost no nitrogen. Its salt would spoil the skimmings for Medomak.                   |
| Truck wash pad (M‑8)                    | 4,491       | under 1              | 4                | **Leave alone**                                                                                                                                  | Weak, and the permit allows it.                                                       |
| Ice plant defrost melt (M‑7)            | 3,590       | under 1              | none             | **Reuse** in the condenser                                                                                                                       | Close to pure water (section 8).                                                      |

In August, about 3,330 of the 6,020 gallons of cook water a day would go to the digester, 830 to Kennebec Mouth, and 1,860 to treatment. Both outlets are full from July to October. From November to June there is almost no surplus.

**The kettle descaler.** Bold Point's kettles are cleaned every Wednesday night with 30 gallons of AC-36, which is 36% nitric acid. That is 25 lb of nitrogen, all nitrate. The District's own scan on Wednesday, September 10 found 25 lb of nitrate at the flume, and its Monday scan in March found almost none. It has never shown in your reports because the weekly test does not measure nitrate. The new limit counts it, and Wednesday is a compulsory sampling day.

- **Switch to Citra-Lift 50**, the citric acid already on the product list. It has no nitrogen. Matching the acid strength takes about 25 gallons, and it adds about 96 lb of BOD5 on Wednesdays, which is counted in this report. It works more slowly, so the crew should try it this fall and the supplier should confirm the dose.

- **Do not switch to Scale-Go S**, which the crew liked in January. Sulfamic acid carries as much nitrogen as the nitric acid (about 28 lb per cleaning).

- **Do not move the cleaning to another night instead.** The nitrogen would still reach the sewer, and the second weekly sample and the daily limit apply on every working day.

#### 2. The treatment method

The answer is **chemical treatment on the pier, and biological treatment somewhere else**. The digester and Kennebec Mouth do the biological part on the liquids that flotation cannot handle.

(picture: Flow diagram: where each drain goes under the plan)

**How it should be run** (chemical amounts are for an average August day)

| **Step**  | **Setting**                                                                           | **Why**                                                                                                                                       |
|-----------|---------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Blend     | Herring tank, covered, mixed and gently aerated. Keep at least 20,000 gal in it       | Night wash-down is strongly alkaline and carries sanitizer. Blending tames both. Air prevents the smell that brought last August's complaints |
| Acid      | Sulfuric acid to pH 5.0 (hold 4.5 to 5.2). About 140 lb a day                         | Chitosan works best there. Removal drops off quickly above 5.5                                                                                |
| Chitosan  | 45 mg/L, in proportion to flow. About 25 lb a day. Gentle mixing for 8 minutes        | More is not better. At 90 mg/L it did worse than at 45                                                                                        |
| Flotation | Air bubbles made with recycled treated water, not city water. Up to about 140 gal/min | City water would add flow, and the permit bans dilution                                                                                       |
| Skim      | Take the float off before the pH is raised                                            | Medomak accepts pH 4 to 8                                                                                                                     |
| Caustic   | Caustic soda to pH 6.5. About 55 lb a day                                             | Permit range after treatment is 5.5 to 10 at all times. Water leaving flotation at pH 5 would break it                                        |
| Safeguard | If pH drifts outside 6 to 9, send the water back to the herring tank                  | The permit requires a continuous record, so a few bad minutes count                                                                           |

- **Hours.** Monday to Saturday, 06:00 to 16:30, when your two maintenance people are there. An average August day takes about 8 hours of pumping. Night water waits in the herring tank.

- **Sundays.** Nothing is treated. Saturday night's wash-down sits until Monday with the air on.

- **People.** Someone must be trained and named as operator, with a backup. Neither of your two has a wastewater license, and whether Maine requires one for this plant should be checked with the state.

- **Gas.** Acid meeting the chlorinated foam cleaner makes chlorine, and acid meeting stale wash-down releases hydrogen sulfide. Store them apart, blend and aerate before any acid goes in, and have the designer include ventilation and gas alarms.

- **Weight.** Bay 6 carries 250 lb per sq ft, which is about 4 feet of water with nothing else. The flotation unit and the float box must be shallow or sit on a frame that spreads the load. The harbor engineer should see the weights before anything is ordered.

##### Why not biological treatment on the pier?

The lab's reactor turned ammonia into nitrate, and the new limit counts both. Ammonia fell 96%, but total nitrogen fell only 20%. A larger design could turn the nitrate into harmless gas, but it does not fit this pier:

- At the lab's 36-hour holding time it needs about 98,000 gallons of tank. Bay 6 could carry 45,000 gallons at the very most.

- One day of wash-down at 15% of the feed knocked the reactor out for about two weeks. On the pier it would be 18% every day.

- Neither outlet takes its sludge, and neither landfill is open to new customers before 2029.

#### 3. Where the leftovers go

| **Leftover**           | **Goes to**                       | **How much**                     | **Their terms**                                                                            | **Does it fit?**                                                                            |
|------------------------|-----------------------------------|----------------------------------|--------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Float (skimmings)      | Medomak, Thomaston                | About 21 wet tons a week at peak | 5% solids; chloride 3,500 mg/kg; iron 300 mg/kg; no acrylamide; 48 hours; 40 tons a week   | Yes. About 6.8% solids, chloride 1,400, iron 14, chitosan accepted by name                  |
| Cook water             | Outlet A, Sabattus Ridge digester | Up to 20,000 gal a week          | COD at least 8,000 mg/L; chloride 12,000 mg/L; under 110 F; 48 hours; no brine or cleaners | Yes. COD about 14,200, chloride 9,000. It leaves the kettles at 150 F, so it must be cooled |
| Brine, then cook water | Outlet B, Kennebec Mouth          | Up to 2,000 gal a day            | pH 5 to 11; no float, sludge or oil; one truck a day, Monday to Saturday                   | Yes. pH about 6. Brine carries some fish oil, so get their yes in writing                   |

- **Float pickups:** late on Tuesday, Thursday and Saturday. Nothing is then older than about 36 hours. Check solids and chloride before each pickup, because a rejected load has nowhere else to go.

- **Cook water trucks at peak:** digester tanker on Monday, Tuesday, Thursday and Friday mornings, and the outlet B truck every day. The one 6,000-gallon tank that fits by the gate is enough (worked example in the workbook).

- **Surplus cook water:** bleed it into the herring tank at no more than about 2,500 gallons a day. A missed 5,000-gallon load treated in one day adds 49 lb of nitrogen and would break the daily limit. Spread it over several days.

- **Descaling nights:** the kettle valve must be turned to the trench first, as SSOP-12 says. Cleaner in the cook water would get a load refused.

#### 4. What the District would see each month

These are last year's daily flows with the plan in place. Averages follow the permit's rule: working days only, with Wednesdays counting for half the samples. The workbook shows every day.

| **lb/day** | **TN last year** | **TN, plan** | **Highest day** | **BOD5 last year** | **BOD5, plan** | **Highest day** | **Solids last year** | **Solids, plan** | **Highest day** | **Chloride, highest day** |
|------------|------------------|--------------|-----------------|--------------------|----------------|-----------------|----------------------|------------------|-----------------|---------------------------|
| May        | 169              | 40           | 49              | 1,038              | 308            | 355             | 432                  | 58               | 66              | 2,881                     |
| June       | 206              | 46           | 51              | 1,270              | 347            | 409             | 509                  | 64               | 72              | 3,293                     |
| July       | 228              | 56           | 68              | 1,411              | 416            | 519             | 548                  | 70               | 83              | 3,545                     |
| August     | 244              | 70           | 82              | 1,521              | 508            | 579             | 582                  | 76               | 87              | 3,828                     |
| September  | 248              | 69           | 80              | 1,544              | 497            | 588             | 595                  | 76               | 84              | 3,868                     |
| October    | 231              | 62           | 72              | 1,435              | 451            | 519             | 556                  | 72               | 82              | 3,488                     |
| November   | 190              | 46           | 53              | 1,187              | 348            | 425             | 483                  | 64               | 78              | 3,416                     |
| December   | 154              | 40           | 46              | 960                | 314            | 398             | 410                  | 58               | 67              | 3,041                     |
| January    | 105              | 32           | 40              | 643                | 267            | 350             | 315                  | 49               | 60              | 2,533                     |
| February   | 96               | 32           | 37              | 588                | 264            | 350             | 304                  | 49               | 54              | 2,357                     |
| March      | 102              | 34           | 42              | 631                | 276            | 353             | 323                  | 51               | 68              | 3,011                     |
| April      | 131              | 35           | 44              | 797                | 279            | 360             | 362                  | 52               | 61              | 2,804                     |
| **Limit**  |                  | **85**\*     | **110**\*       |                    | **650**        | **950**         |                      | **350**          | **600**         | **4,200**                 |

\* Nitrogen limits apply May to October only. TN is total nitrogen, nitrate included. BOD5 is with the sanitizer effect removed (section 7). Flow peaks at about 97,000 gal/day against 130,000. An uneven week could add about 6 lb to the highest nitrogen day.

**After treatment, before it joins the other drains (Point 01A):** pH set at 6.5 (limit 5.5 to 10), oil and grease about 30 mg/L (limit 100), and temperature well under 140 F. Dissolved sulfide has not been measured in this blend. The limit is 1.0 mg/L, and keeping air in the herring tank is what protects it.

**Chloride.** Last year 50 days were over the new 4,200 lb daily limit, 21 of them Mondays, when holding tanks are dumped. Trucking the brine fixes that. Keep it fixed by splitting the two-bay tank dumps over two days.

##### January to May 2027

The BOD5, solids and chloride limits apply from January 1. If nothing changed, January and March would sit just under the BOD5 limit and April would go over it (797 lb against 650), and over on solids too. With trucking from January 1, April drops to 576. May would only just pass on trucking alone (644), and June would not (734). **The treatment plant has to be working by the end of May, whatever the District decides about nitrogen.**

#### 5. How sure, and what would break it

With everything working, August nitrogen would most likely average 70 lb, and 9 times in 10 it would fall between 58 and 83. The flotation unit can lose some performance and still pass: it needs to take out 40% of the nitrogen from the floor drains, and the jars took out 54%. The chance quoted on page 1 rests partly on judgment, because no one has run a larger test.

**August nitrogen, pounds per day, if one thing changes**

(picture: August nitrogen under nine what-if cases against the limit of 85)

- **The two outlets matter as much as the treatment plant.** The hauler's quote runs out on March 31, 2027, before the first nitrogen season. Barbara should get both outlets committed in writing for the full season, and ask Stroudwater for a third.

- **More trucking is the best spare margin.** Every extra 1,000 gallons a day of cook water hauled in August takes about 10 lb off the average.

- **What supports the numbers:** drain-by-drain loads add up to the outfall within 1% for nitrogen, solids and chloride on 24 days, and match 41 weekly nitrogen reports to 1% on average.

#### 6. Why this differs from the lab report

Larry's bench data are sound and this plan rests on them. Four conclusions in the report do not hold. He should be shown this section and asked to check it.

- **The removals include dilution.** Each liter of sample got 400 mL of tap water with the air bubbles, and the report compared before and after without allowing for it. Chloride, which flotation cannot remove, "fell" by 28% the same way. True nitrogen removal by ferric with the brine out is 43%, not 59%.

- **The limit counts nitrate.** The report treats TKN (protein and ammonia nitrogen) as the total. It misses the Wednesday acid and the nitrate the reactor makes.

- **The float matters as much as the water.** Ferric float has about 3,800 mg/kg of iron against Medomak's 300. Chitosan float also fails if seawater is treated, because recycled water will be saltier than the lab's tap water (about 4,200 mg/kg of chloride against 3,500).

- **The waste is not slow to break down.** Seawater salt inflates the COD test and sanitizer holds down the BOD5 test, so the ratio looks low. The reactor removed 97% of BOD5. Chemical oxidation is not needed.

**August, pounds per day, all with the dilution taken out**

| **Option**                                                       | **Nitrogen (85)** | **BOD5 (650)** | **Float has a home?** |
|------------------------------------------------------------------|-------------------|----------------|-----------------------|
| Lab report: truck brine, treat the rest with ferric and PAM      | 116               | 698            | No                    |
| Same, with chitosan                                              | 128               | 758            | No                    |
| Same, with chitosan and the lab's reactor                        | 105               | 27             | No                    |
| Truck brine, seawater direct, treat all cook water with chitosan | 110               | 769            | Yes                   |
| Truck brine and cook water, change the acid, no treatment        | 133               | 966            | None made             |
| **Recommended plan**                                             | **70**            | **508**        | **Yes**               |

The first three keep the nitric acid, as the lab report does. Changing it would take 13 lb off each, and none would pass. PACl also needs the banned polymer. Lignosulfonate float is too wet (4.2% solids) and too acid (pH 3.8).

#### 7. What to say to the District by August 21

Do not fight the limits or ask for a hearing. The plan meets them, and you need goodwill for the first season. Call Austin before the letter goes. The comments should do five things.

**1. Ask for an interim nitrogen limit for 2027 (draft section 7.4).** Ask even though the plan should pass. April start-up will see mostly groundfish, so the plant meets its first real lobster load in June with the limit already running. The request must name the method, give monthly loads and set dates. Suggested wording:

[TABLE]

Limits of 110 and 140 would cover a plant running at half its bench performance all season, or one not running until the end of June. They would not cover having no plant from July on. The dates need checking with whoever does the design.

**2. Tell them the BOD5 reports have been reading low.** Sanitizer in the sample kills the bacteria the test depends on. The outfall has read about one third below the sum of the drains. On the corrected basis, the September 2025 sampling days averaged about 1,570 lb/day against today's limit of 1,600, so it appears you stayed within the permit, but narrowly. The fact sheet relies on the reported figures, and the District can split samples and use its own result, so it is better that they hear it from you. Ask that the permit name a BOD5 method that neutralizes sanitizer, and have your own lab start using it now. Have your attorney read this paragraph of the letter first.

**3. Tell them about the nitric acid**, with the date it stops. This letter can also give the 60 days' written notice that section 7.2 will require for the new descaler, chitosan, sulfuric acid and caustic soda.

**4. Ask how BOD5 and solids will be treated during start-up.** Section 7.4 gives relief on nitrogen only. If start-up slips past May, those two are what you would exceed.

**5. Ask them to confirm four points in writing:**

- Holding-tank seawater and truck wash may go to the flume untreated, as the "Dilute Stream" definition says.

- Night wash-down held in the herring tank counts on the day it leaves, not the day it was made.

- Reusing defrost melt in the condenser is acceptable.

- The second weekly sample can rotate through the week, which gives a fairer average than always picking the same day.

#### 8. For Linda: the condenser

**The treated water: no.** The plant takes out protein, not salt, and it fails your manual on nearly every line. At 4 cycles the basin would reach about 6,000 mg/L of chloride on stainless and galvanized steel. It would also feed bacteria in a unit that needs a Legionella plan.

| **Make-up water**      | **Condenser needs** | **Treated pier water** | **Defrost melt (M-7)** |
|------------------------|---------------------|------------------------|------------------------|
| Chloride, mg/L         | 60 max              | about 1,550            | 8 (highest 9)          |
| Dissolved solids, mg/L | 400 max             | about 3,200            | about 27, estimated    |
| Suspended solids, mg/L | 5 max               | about 98               | 2 (highest 2.5)        |
| BOD5, mg/L             | 5 max               | about 850              | under 2                |
| Ammonia, mg/L          | 1 max               | about 16               | 0.1                    |
| pH                     | 6.5 to 9.0          | 6.5                    | 6.3 to 7.0             |
| Oil and grease         | none visible        | about 30 mg/L          | under 5 mg/L           |

**Your own defrost melt: yes.** It is as clean as city water, cold, and its sump is about 40 feet from the condenser. It averages 3,500 gallons a day from May to October, which is **58% of the condenser's water**, and about 3,000 a day in winter, which is 74%. City water makes up the rest. Before you connect it:

- Have your water treatment rep approve the blend and reset the inhibitor. The melt is very soft, and one sample in 24 was at pH 6.3, just under the minimum.

- Add it to the Legionella plan. Keep storage small, covered and cold, and test for bacteria, metals and total dissolved solids first.

- Send the melt to the drain on coil-cleaning Sundays until it rinses clear. If the plant's refrigerant is ammonia, add an alarm for a coil leak.

- Keep a backflow preventer on the city line. Ice stays on city water, as you say.

Also ask the rep whether the softer blend lets you run more than 4 cycles. Going from 4 to 6 would cut the condenser's water use by another 10%.

#### 9. What has to happen next, and what is still open

| **By**               | **What**                                                                                                                                                                                                                                                  | **Who**               |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
| Aug 5                | Board agrees the method and the comments                                                                                                                                                                                                                  | Kathryn, board        |
| Aug 21, 4:30 pm      | Comments and the section 7.4 request reach the District                                                                                                                                                                                                   | Kathryn               |
| August and September | **Repeat the jar tests on the real blend, in lobster season.** Use recycled treated water for the bubbles, include the citric acid and surplus cook water, and measure nitrate, float chloride and sulfide. The next chance at these flows is a year away | Barbara, Larry        |
| November 1           | Citric acid proven on the kettles. Formal notice to the District if the August letter did not give it                                                                                                                                                     | Barbara, Bold Point   |
| December 1           | Contracts with Stroudwater and both outlets through October 2027. Chemicals named in writing to Medomak                                                                                                                                                   | Barbara               |
| January 1            | Trucks and citric acid start. BOD5, solids and chloride limits begin                                                                                                                                                                                      | Barbara               |
| April 1 to May 1     | Start-up, then full operation                                                                                                                                                                                                                             | Design team, operator |

**Assumed or not yet known:**

- Next year's catch and water use match last year's, as you asked. Outlets are full in summer, so a 10% bigger catch would use up most of the nitrogen margin.

- Full-size flotation matches the jars. The jars covered one week in September, and recommended blend F4 was run only at the standard dose, without surplus cook water or citric acid.

- The digester takes part-loads in slack months, and the outlet B truck can carry brine and cook water together. The quote does not say.

- Medomak's truck can reach the float box. Stroudwater says the gate end is the only place for its tanker. If the same is true for Medomak, the box has to be moved or the float pumped.

- Cooling the cook water from 150 F to under 110 F is possible without new wastewater, for example by warming the kettles' fill water.

Costs, equipment and drawings are left out, as you asked. The design itself will need a licensed engineer.
