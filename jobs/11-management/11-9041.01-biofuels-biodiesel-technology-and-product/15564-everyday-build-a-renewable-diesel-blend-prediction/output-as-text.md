# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PS-014\_blend\_calculator.xlsx

[Open the file](output/PS-014_blend_calculator.xlsx) · Excel workbook, 1.4 MB

**Sheet: How to**

| Hand blend calculator: how to |   |
|---|---|
| Check one blend (Blend tab) |   |
| 1 | Pick the product, the B100 lot, the R99 lot and, if there is one, the CARB ULSD lot. Choose None when there is no ULSD. |
| 2 | Type the biodiesel and ULSD vol %. R99 makes up the balance. Fleet 50 always needs 50% ULSD; the other products need 0%. |
| 3 | Read PASS or FAIL, then the table under it for each limit. "Beyond past blends" means the lots are outside what the fit has seen, so hand blend to confirm. |
| 4 | Weigh out the grams shown. They use each lot's density at 15 °C, so weigh rather than measure by volume. They are for a 1 L blend unless you change B6. |
| See how high biodiesel can go (Max biodiesel tab) |   |
| 1 | The yellow cells are the lots in the tanks. Pick a new lot there when a tank changes. |
| 2 | The first table is the highest whole % that passes. The second says what fails at 1% more. The detail table below has the cloud points. |
| Add a new lot (Lots tab) |   |
| 1 | Paste or type the LIMS row in the first empty row under the list, same column order. Leave "&lt;1.0" or "&gt;130" as they are. |
| 2 | Column R must say OK. If not, it names the result to fix. |
| 3 | The lot is now in the drop-downs. Lots marked "In tank" come first. To see it on the Max biodiesel tab, pick it there. |
| Add a measured hand blend (Hand blends tab) |   |
| 1 | Add the row under the list. It appears on Pred vs measured straight away. |
| 2 | Every few months look at the Cloud fit tab. If it says the best k has moved, type the new value in B5. |
| Good to know |   |
| • | The cushion under the cloud point limit is cell B5 on the Blend tab. It drives the Max biodiesel tab too. |
| • | Pass or fail uses the unrounded number. A cloud point of -12.98 fails a limit of -13.00. |
| • | Limits are PS-014 Rev 7, winter, good to March 31. Type the new numbers on the Limits tab when the next revision comes out. |
| • | Water and sediment, oxidation stability and appearance are not predicted. Test them on the finished blend. Every commercial batch still needs a full lab certificate. |
| • | No macros. The calculated tabs are protected so formulas do not get typed over. There is no password: Review, Unprotect Sheet. Four working sheets are hidden: right-click any tab, Unhide. |
| How each number is calculated |   |
| • | Cloud point: index fitted to our own hand blends, see Cloud fit. Flash point: Wickey-Chittenden index by volume. |
| • | Viscosity: log average by volume. Cetane: average by volume. Density: average by volume. Sulfur and acid number: average by weight. |
| • | Net heat: Btu/lb of each lot times its pounds per gallon, averaged by volume. 1 kg/m³ = 0.0083454 lb/gal. The 15 °C to 60 °F difference is ignored, under 0.1%. |

**Sheet: Blend**

| Blend calculator |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change the yellow cells. Everything else calculates. |   |   |   |   |   |   |   |
| Product | Fleet 50 | Road fleets, Bay Area and Sacramento Valley |   |   |   |   |   |
| Cushion under the cloud point limit, °C | 1 | Also used on the Max biodiesel tab |   |   |   |   |   |
| Hand blend size, mL | 1000 | 1 L = 1,000 mL |   |   |   |   |   |
| Component | Lot | Vol % | Weigh out, g | mL at 15 °C | Feedstock | Status | Tip |
| B100 | B-26-118 | 13 | 114.361 | 130 | Used cooking oil | In tank |   |
| R99 (makes up the balance) | R-26-041 | 37 | 288.341 | 370 | Mixed waste fats | In tank | 100 minus the other two |
| CARB ULSD | D-26-063 | 50 | 416.45 | 500 | Petroleum | In tank | Choose None and 0% if there is no ULSD |
| Total |   | 100 | 819.152 | 1000 |   |   |   |
| Result |   |   |   |   |   |   |   |
| PASS |   | Meets every limit calculated here. Worth a hand blend. |   |   |   |   |   |
| Predicted blend against the limits |   |   |   |   |   |   |   |
| Property | Predicted | Unit | Product limit | Limit used | Room to limit | Result | Note |
| Cloud point | -9.9532 | °C | -8 | -9 | 0.9532 | PASS | Within past blends |
| Flash point | 66.0835 | °C | 52 | 52 | 14.0835 | PASS |   |
| Viscosity at 40 °C | 2.9024 | mm²/s | 1.9 to 4.1 | 1.9 to 4.1 | 1.0024 | PASS |   |
| Derived cetane number | 62.398 |   | 47 | 47 | 15.398 | PASS |   |
| Sulfur | 3.8483 | mg/kg | 15 | 15 | 11.1517 | PASS | "&lt;1.0" in a lot is counted as 1.0 |
| Acid number | 0.0542 | mg KOH/g | 0.3 | 0.3 | 0.2458 | PASS |   |
| Density at 15 °C | 819.152 | kg/m³ | Report | Report |   | Report | Report only, no limit |
| Net heat of combustion | 124808 | Btu/gal | Report | Report |   | Report | Report only, no limit |
| Composition rules | This blend | Unit | Rule |   | Room to limit | Result | Note |
| Biodiesel max | 13 | vol % | 20 |   | 7 | PASS |   |
| CARB ULSD, fixed | 50 | vol % | 50 |   |   | PASS |   |
| NOx rule: R99 ÷ biodiesel | 2.8462 | ratio | min 2.75 |   | 0.0962 | PASS | Road products above 5% biodiesel |
| Water and sediment, oxidation stability, appearance |   |   |   |   |   | Test | Checked on the finished blend |
| Highest biodiesel % for these lots in this product |   |   |   |   |   |   |   |
| Highest whole % | 13 |   |   |   |   |   |   |
| What stops it going higher | NOx rule |   |   |   |   |   |   |
| Lot results used above |   |   |   |   |   |   |   |
| Component | B100 | R99 | CARB ULSD |   |   |   |   |
| Lot | B-26-118 | R-26-041 | D-26-063 |   |   |   |   |
| Viscosity at 40 °C, mm²/s | 4.53 | 2.88 | 2.6 |   |   |   |   |
| Density at 15 °C, kg/m³ | 879.7 | 779.3 | 832.9 |   |   |   |   |
| Cloud point, °C | 5.7 | -15.2 | -12.3 |   |   |   |   |
| Flash point, °C | 163 | 67 | 62 |   |   |   |   |
| Derived cetane number | 56.4 | 76.8 | 53.3 |   |   |   |   |
| Sulfur, mg/kg | 7.2 | 1 | 4.9 |   |   |   |   |
| Acid number, mg KOH/g | 0.29 | 0.01 | 0.02 |   |   |   |   |
| Net heat of combustion, Btu/lb | 16085 | 18905 | 18405 |   |   |   |   |
| Input problems |   |   |   |   |   |   |   |

**Sheet: Max biodiesel**

| Highest biodiesel % that still makes each product |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Whole percents. Cloud point is held 1.0 °C under the product limit (cell B5 on the Blend tab). |   |   |   |   |   |   |   |   |   |   |   |   |
| Lots in the tanks, morning gauge of 2026-12-10. When a tank changes, pick the new lot in the yellow cell and everything below updates. |   |   |   |   |   |   |   |   |   |   |   |   |
| Tank | Lot | Component | Feedstock |   | Cloud, °C | Status | Lot check |   |   |   |   |   |
| T-11 | B-26-118 | B100 | Used cooking oil |   | 5.7 | In tank | OK |   |   |   |   |   |
| T-12 | B-26-121 | B100 | Distillers corn oil |   | -2.1 | In tank | OK |   |   |   |   |   |
| T-13 | B-26-124 | B100 | Tallow/UCO 60:40 |   | 10.2 | In tank | OK |   |   |   |   |   |
| T-14 | B-26-125 | B100 | Canola |   | -3.4 | In tank | OK |   |   |   |   |   |
| T-15 | B-26-127 | B100 | Beef tallow |   | 14.1 | In tank | OK |   |   |   |   |   |
| T-03 | R-26-041 | R99 | Mixed waste fats |   | -15.2 | In tank | OK |   |   |   |   |   |
| T-04 | R-26-044 | R99 | Mixed waste fats |   | -23.6 | In tank | OK |   |   |   |   |   |
| T-06 | D-26-063 | CARB ULSD | Petroleum |   | -12.3 | In tank | OK |   |   |   |   |   |
| Highest biodiesel, vol % |   | Blue: product maximum.   Grey: NOx rule.   Orange: a predicted property. \*: beyond past blends, confirm by hand blend. |   |   |   |   |   |   |   |   |   |   |
| B100 lot | Feedstock | Harbor 20 |   | Harbor Trial |   | Fleet 50 |   | Sierra Winter |   |   |   |   |
|   |   | R-26-041 | R-26-044 | R-26-041 | R-26-044 | R-26-041 | R-26-044 | R-26-041 | R-26-044 |   |   |   |
| B-26-118 | Used cooking oil | 20 | 20 | 50 | 50 | 13 | 13 | 6 | 10 |   |   |   |
| B-26-121 | Distillers corn oil | 20 | 20 | 50 | 50 | 13 | 13 | 10 | 10 |   |   |   |
| B-26-124 | Tallow/UCO 60:40 | 20 | 20 | 42 | 50 | 12 | 13 | 5 | 10 |   |   |   |
| B-26-125 | Canola | 20 | 20 | 50 | 50 | 13 | 13 | 10 | 10 |   |   |   |
| B-26-127 | Beef tallow | 20 | 20 | 33 | 41 | 9 | 13 | 4 | 10 |   |   |   |
| What stops it going higher |   |   |   |   |   |   |   |   |   |   |   |   |
| B100 lot | Feedstock | Harbor 20 |   | Harbor Trial |   | Fleet 50 |   | Sierra Winter |   |   |   |   |
|   |   | R-26-041 | R-26-044 | R-26-041 | R-26-044 | R-26-041 | R-26-044 | R-26-041 | R-26-044 |   |   |   |
| B-26-118 | Used cooking oil | Product max 20% | Product max 20% | Product max 50% | Product max 50% | NOx rule | NOx rule | Cloud point | Product max 10% |   |   |   |
| B-26-121 | Distillers corn oil | Product max 20% | Product max 20% | Product max 50% | Product max 50% | NOx rule | NOx rule | Product max 10% | Product max 10% |   |   |   |
| B-26-124 | Tallow/UCO 60:40 | Product max 20% | Product max 20% | Cloud point | Product max 50%; Cloud point | Cloud point | NOx rule | Cloud point | Product max 10% |   |   |   |
| B-26-125 | Canola | Product max 20% | Product max 20% | Product max 50% | Product max 50% | NOx rule | NOx rule | Product max 10% | Product max 10% |   |   |   |
| B-26-127 | Beef tallow | Product max 20% | Product max 20% | Cloud point | Cloud point | Cloud point | NOx rule | Cloud point | Product max 10% |   |   |   |
| Detail |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | B100 lot | R99 lot | ULSD lot | Highest biodiesel % | R99 % | ULSD % | What stops it going higher | Cloud at that %, °C | Cloud limit used, °C | Cloud at 1% more, °C | Highest % on cloud point alone | Past blends cover it? |
| Harbor 20 | B-26-118  Used cooking oil | R-26-041 |   | 20 | 80 | 0 | Product max 20% | -9.3294 | -4 | -9.0702 | 42 | Yes |
| Harbor 20 | B-26-121  Distillers corn oil | R-26-041 |   | 20 | 80 | 0 | Product max 20% | -11.9503 | -4 | -11.7988 | 81 | Yes |
| Harbor 20 | B-26-124  Tallow/UCO 60:40 | R-26-041 |   | 20 | 80 | 0 | Product max 20% | -7.5532 | -4 | -7.2277 | 31 | Yes |
| Harbor 20 | B-26-125  Canola | R-26-041 |   | 20 | 80 | 0 | Product max 20% | -12.334 | -4 | -12.1992 | 93 | Yes |
| Harbor 20 | B-26-127  Beef tallow | R-26-041 |   | 20 | 80 | 0 | Product max 20% | -5.8494 | -4 | -5.4648 | 24 | No, confirm |
| Harbor 20 | B-26-118  Used cooking oil | R-26-044 |   | 20 | 80 | 0 | Product max 20% | -14.2494 | -4 | -13.8648 | 52 | No, confirm |
| Harbor 20 | B-26-121  Distillers corn oil | R-26-044 |   | 20 | 80 | 0 | Product max 20% | -17.5041 | -4 | -17.2362 | 87 | No, confirm |
| Harbor 20 | B-26-124  Tallow/UCO 60:40 | R-26-044 |   | 20 | 80 | 0 | Product max 20% | -12.0894 | -4 | -11.6359 | 40 | No, confirm |
| Harbor 20 | B-26-125  Canola | R-26-044 |   | 20 | 80 | 0 | Product max 20% | -17.9878 | -4 | -17.7387 | 95 | No, confirm |
| Harbor 20 | B-26-127  Beef tallow | R-26-044 |   | 20 | 80 | 0 | Product max 20% | -10.0481 | -4 | -9.535 | 33 | No, confirm |
| Harbor Trial | B-26-118  Used cooking oil | R-26-041 |   | 50 | 50 | 0 | Product max 50% | -2.5567 | -1 | -2.3606 | 58 | Yes |
| Harbor Trial | B-26-121  Distillers corn oil | R-26-041 |   | 50 | 50 | 0 | Product max 50% | -7.7726 | -1 | -7.645 | 100 | Yes |
| Harbor Trial | B-26-124  Tallow/UCO 60:40 | R-26-041 |   | 42 | 58 | 0 | Cloud point | -1.2438 | -1 | -0.9928 | 42 | Yes |
| Harbor Trial | B-26-125  Canola | R-26-041 |   | 50 | 50 | 0 | Product max 50% | -8.5865 | -1 | -8.4711 | 100 | Yes |
| Harbor Trial | B-26-127  Beef tallow | R-26-041 |   | 33 | 67 | 0 | Cloud point | -1.2722 | -1 | -0.9535 | 33 | No, confirm |
| Harbor Trial | B-26-118  Used cooking oil | R-26-044 |   | 50 | 50 | 0 | Product max 50% | -4.7556 | -1 | -4.4954 | 65 | No, confirm |
| Harbor Trial | B-26-121  Distillers corn oil | R-26-044 |   | 50 | 50 | 0 | Product max 50% | -10.5329 | -1 | -10.3319 | 100 | No, confirm |
| Harbor Trial | B-26-124  Tallow/UCO 60:40 | R-26-044 |   | 50 | 50 | 0 | Product max 50%; Cloud point | -1.2153 | -1 | -0.9252 | 50 | No, confirm |
| Harbor Trial | B-26-125  Canola | R-26-044 |   | 50 | 50 | 0 | Product max 50% | -11.4472 | -1 | -11.257 | 100 | No, confirm |
| Harbor Trial | B-26-127  Beef tallow | R-26-044 |   | 41 | 59 | 0 | Cloud point | -1.0589 | -1 | -0.7041 | 41 | No, confirm |
| Fleet 50 | B-26-118  Used cooking oil | R-26-041 | D-26-063 | 13 | 37 | 50 | NOx rule | -9.9532 | -9 | -9.6873 | 16 | Yes |
| Fleet 50 | B-26-121  Distillers corn oil | R-26-041 | D-26-063 | 13 | 37 | 50 | NOx rule | -11.6695 | -9 | -11.5197 | 31 | Yes |
| Fleet 50 | B-26-124  Tallow/UCO 60:40 | R-26-041 | D-26-063 | 12 | 38 | 50 | Cloud point | -9.101 | -9 | -8.7541 | 12 | Yes |
| Fleet 50 | B-26-125  Canola | R-26-041 | D-26-063 | 13 | 37 | 50 | NOx rule | -11.9152 | -9 | -11.7828 | 36 | Yes |
| Fleet 50 | B-26-127  Beef tallow | R-26-041 | D-26-063 | 9 | 41 | 50 | Cloud point | -9.3032 | -9 | -8.86 | 9 | No, confirm |
| Fleet 50 | B-26-118  Used cooking oil | R-26-044 | D-26-063 | 13 | 37 | 50 | NOx rule | -12.164 | -9 | -11.811 | 22 | No, confirm |
| Fleet 50 | B-26-121  Distillers corn oil | R-26-044 | D-26-063 | 13 | 37 | 50 | NOx rule | -14.0513 | -9 | -13.8189 | 37 | No, confirm |
| Fleet 50 | B-26-124  Tallow/UCO 60:40 | R-26-044 | D-26-063 | 13 | 37 | 50 | NOx rule | -10.853 | -9 | -10.4219 | 17 | No, confirm |
| Fleet 50 | B-26-125  Canola | R-26-044 | D-26-063 | 13 | 37 | 50 | NOx rule | -14.3227 | -9 | -14.1085 | 40 | No, confirm |
| Fleet 50 | B-26-127  Beef tallow | R-26-044 | D-26-063 | 13 | 37 | 50 | NOx rule | -9.5721 | -9 | -9.069 | 14 | No, confirm |

… (10 more rows in the original file)

**Sheet: Pred vs measured**

| Predicted vs measured, all hand blends |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Miss = predicted minus measured. Plus means the tool predicted high. New rows on the Hand blends tab show up here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Property | Blends compared | Average miss | Typical miss (RMS) | Largest miss | Within 1 °C |   |   |   |   |   |   |   |   |   |   |
| Cloud point, our fit, °C | 48 | 0.0074 | 0.478 | 0.9366 | 48 |   |   |   |   |   |   |   |   |   |   |
| Cloud point, textbook, °C | 48 | 1.0172 | 1.2666 | 2.9031 | 27 |   |   |   |   |   |   |   |   |   |   |
| Flash point, °C | 42 | -0.0734 | 0.7511 | 1.5604 | 35 |   |   |   |   |   |   |   |   |   |   |
| Density, kg/m³ | 48 | -0.0014 | 0.2858 | 0.965 |   |   |   |   |   |   |   |   |   |   |   |
| Viscosity, mm²/s | 48 | -0.0075 | 0.0196 | 0.0525 |   |   |   |   |   |   |   |   |   |   |   |
| Derived cetane number | 18 | 0.2356 | 0.6912 | 1.58 |   |   |   |   |   |   |   |   |   |   |   |
| Sulfur, mg/kg | 40 | 0.3028 | 0.3425 | 0.5147 |   |   |   |   |   |   |   |   |   |   |   |
| Acid number, mg KOH/g | 48 | 0.0006 | 0.0063 | 0.0151 |   |   |   |   |   |   |   |   |   |   |   |
| Textbook = cloud point index on absolute temperature, exponent 0.05. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The other properties use standard mixing rules, not fitted to these blends. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sulfur runs a little high on purpose: "&lt;1.0" in an R99 lot is counted as 1.0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measured "&lt;1.0" sulfur is shown but not scored. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flash for lot B-26-006 was reported as &gt;130, so its three blends predict low. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net heat was not measured on the hand blends, so it can't be checked here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hand blend |   |   |   |   |   |   |   | Cloud point, our fit, °C |   |   | Textbook cloud, °C |   | Density, kg/m³ |   |   |
| Blend | Date | B100 lot | B100 % | R99 lot | R99 % | ULSD lot | ULSD % | Measured | Predicted | Miss | Predicted | Miss | Measured | Predicted | Miss |
| HB-25-001 | 2025-08-26 | B-25-071 | 5 | R-25-022 | 95 |   | 0 | -10.5 | -10.4727 | 0.0273 | -10.157 | 0.343 | 784.9 | 784.78 | -0.12 |
| HB-25-002 | 2025-08-26 | B-25-071 | 10 | R-25-022 | 90 |   | 0 | -8.6 | -9.3956 | -0.7956 | -8.8503 | -0.2503 | 790.2 | 789.76 | -0.44 |
| HB-25-003 | 2025-08-26 | B-25-071 | 20 | R-25-022 | 80 |   | 0 | -7.9 | -7.3756 | 0.5244 | -6.5556 | 1.3444 | 799.6 | 799.72 | 0.12 |
| HB-25-004 | 2025-08-26 | B-25-071 | 30 | R-25-022 | 70 |   | 0 | -5.3 | -5.5117 | -0.2117 | -4.5841 | 0.7159 | 809.7 | 809.68 | -0.02 |
| HB-25-005 | 2025-09-16 | B-25-077 | 10 | R-25-022 | 90 |   | 0 | -10 | -10.0937 | -0.0937 | -9.8202 | 0.1798 | 790.2 | 790.28 | 0.08 |
| HB-25-006 | 2025-09-16 | B-25-077 | 20 | R-25-022 | 80 |   | 0 | -8.5 | -8.6759 | -0.1759 | -8.2431 | 0.2569 | 801 | 800.76 | -0.24 |
| HB-25-007 | 2025-09-16 | B-25-077 | 5 |   | 0 | D-25-040 | 95 | -8.4 | -7.8749 | 0.5251 | -7.802 | 0.598 | 836.1 | 836.72 | 0.62 |
| HB-25-008 | 2025-09-16 | B-25-077 | 20 |   | 0 | D-25-040 | 80 | -6.5 | -6.3648 | 0.1352 | -6.1476 | 0.3524 | 844.5 | 844.28 | -0.22 |
| HB-25-009 | 2025-10-14 | B-25-083 | 5 | R-25-022 | 95 |   | 0 | -9.6 | -9.4758 | 0.1242 | -8.5105 | 1.0895 | 784.7 | 784.54 | -0.16 |
| HB-25-010 | 2025-10-14 | B-25-083 | 10 | R-25-022 | 90 |   | 0 | -7.2 | -7.5234 | -0.3234 | -5.9837 | 1.2163 | 789.4 | 789.28 | -0.12 |
| HB-25-011 | 2025-10-14 | B-25-083 | 20 | R-25-022 | 80 |   | 0 | -3.8 | -4.0364 | -0.2364 | -1.983 | 1.817 | 798.7 | 798.76 | 0.06 |
| HB-25-012 | 2025-10-14 | B-25-083 | 50 | R-25-022 | 50 |   | 0 | 4.9 | 4.1473 | -0.7527 | 5.8817 | 0.9817 | 826.8 | 827.2 | 0.4 |
| HB-25-013 | 2025-11-25 | B-25-090 | 10 | R-25-031 | 90 |   | 0 | -17.8 | -17.7832 | 0.0168 | -17.0329 | 0.7671 | 789 | 789.03 | 0.03 |
| HB-25-014 | 2025-11-25 | B-25-090 | 20 | R-25-031 | 80 |   | 0 | -15.8 | -15.5041 | 0.2959 | -14.4055 | 1.3945 | 799.5 | 799.46 | -0.04 |
| HB-25-015 | 2025-11-25 | B-25-090 | 40 | R-25-031 | 60 |   | 0 | -10.9 | -11.5046 | -0.6046 | -10.3074 | 0.5926 | 820.5 | 820.32 | -0.18 |
| HB-25-016 | 2025-11-25 | B-25-090 | 10 | R-25-031 | 40 | D-25-040 | 50 | -11.8 | -11.6918 | 0.1082 | -11.0783 | 0.7217 | 817 | 816.83 | -0.17 |
| HB-26-001 | 2026-01-20 | B-26-006 | 5 | R-25-031 | 95 |   | 0 | -17.2 | -18.1366 | -0.9366 | -17.0441 | 0.1559 | 782.7 | 783.665 | 0.965 |
| HB-26-002 | 2026-01-20 | B-26-006 | 10 | R-25-031 | 90 |   | 0 | -15.4 | -16.1511 | -0.7511 | -14.424 | 0.976 | 788.8 | 788.73 | -0.07 |
| HB-26-003 | 2026-01-20 | B-26-006 | 20 | R-25-031 | 80 |   | 0 | -12.3 | -12.6114 | -0.3114 | -10.3348 | 1.9652 | 799 | 798.86 | -0.14 |
| HB-26-004 | 2026-01-20 | B-26-006 | 13 | R-25-031 | 37 | D-25-040 | 50 | -9.1 | -9.5286 | -0.4286 | -8.3799 | 0.7201 | 819.6 | 819.569 | -0.031 |
| HB-26-005 | 2026-03-03 | B-26-019 | 20 | R-25-031 | 80 |   | 0 | -15.3 | -15.7427 | -0.4427 | -14.7328 | 0.5672 | 799.2 | 799.5 | 0.3 |
| HB-26-006 | 2026-03-03 | B-26-019 | 50 | R-25-031 | 50 |   | 0 | -9.9 | -10.2003 | -0.3003 | -9.1821 | 0.7179 | 830.8 | 830.85 | 0.05 |
| HB-26-007 | 2026-03-03 | B-26-019 | 10 | R-25-031 | 40 | D-26-012 | 50 | -14.2 | -13.745 | 0.455 | -13.2432 | 0.9568 | 816.1 | 816.05 | -0.05 |
| HB-26-008 | 2026-03-03 | B-26-019 | 20 |   | 0 | D-26-012 | 80 | -9 | -9.8648 | -0.8648 | -9.6404 | -0.6404 | 842.8 | 842.7 | -0.1 |
| HB-26-009 | 2026-04-14 | B-26-033 | 5 | R-26-009 | 95 |   | 0 | -11 | -11.4101 | -0.4101 | -10.6777 | 0.3223 | 784.2 | 784.375 | 0.175 |
| HB-26-010 | 2026-04-14 | B-26-033 | 10 | R-26-009 | 90 |   | 0 | -10.6 | -9.7438 | 0.8562 | -8.5458 | 2.0542 | 789.7 | 789.25 | -0.45 |
| HB-26-011 | 2026-04-14 | B-26-033 | 20 | R-26-009 | 80 |   | 0 | -6.4 | -6.7207 | -0.3207 | -5.0645 | 1.3355 | 798.6 | 799 | 0.4 |
| HB-26-012 | 2026-04-14 | B-26-033 | 30 | R-26-009 | 70 |   | 0 | -4.6 | -4.0343 | 0.5657 | -2.2748 | 2.3252 | 808.1 | 808.75 | 0.65 |
| HB-26-013 | 2026-04-14 | B-26-033 | 10 | R-26-009 | 40 | D-26-012 | 50 |   |   |   |   |   |   |   |   |
| HB-26-013R | 2026-04-15 | B-26-033 | 10 | R-26-009 | 40 | D-26-012 | 50 | -9.6 | -9.1718 | 0.4282 | -8.0674 | 1.5326 | 815.9 | 815.8 | -0.1 |
| HB-26-014 | 2026-06-02 | B-26-052 | 10 | R-26-009 | 90 |   | 0 | -10.8 | -10.8508 | -0.0508 | -10.231 | 0.569 | 789.5 | 789.58 | 0.08 |
| HB-26-015 | 2026-06-02 | B-26-052 | 20 | R-26-009 | 80 |   | 0 | -8 | -8.71 | -0.71 | -7.788 | 0.212 | 799.8 | 799.66 | -0.14 |
| HB-26-016 | 2026-06-02 | B-26-052 | 40 | R-26-009 | 60 |   | 0 | -5.8 | -4.9253 | 0.8747 | -3.8989 | 1.9011 | 819.9 | 819.82 | -0.08 |
| HB-26-017 | 2026-06-02 | B-26-052 | 50 | R-26-009 | 50 |   | 0 | -4 | -3.2343 | 0.7657 | -2.2937 | 1.7063 | 829.5 | 829.9 | 0.4 |
| HB-26-018 | 2026-07-28 | B-26-078 | 10 | R-26-027 | 90 |   | 0 | -9.4 | -8.8563 | 0.5437 | -8.7445 | 0.6555 | 791.7 | 791.4 | -0.3 |
| HB-26-019 | 2026-07-28 | B-26-078 | 20 | R-26-027 | 80 |   | 0 | -8.4 | -7.9481 | 0.4519 | -7.7634 | 0.6366 | 801.2 | 801.6 | 0.4 |
| HB-26-020 | 2026-07-28 | B-26-078 | 30 | R-26-027 | 70 |   | 0 | -7 | -7.0728 | -0.0728 | -6.8468 | 0.1532 | 811.9 | 811.8 | -0.1 |
| HB-26-021 | 2026-07-28 | B-26-078 | 10 | R-26-027 | 40 | D-26-038 | 50 | -7.7 | -7.8237 | -0.1237 | -7.7317 | -0.0317 | 818.1 | 818.35 | 0.25 |
| HB-26-022 | 2026-07-28 | B-26-078 | 20 |   | 0 | D-26-038 | 80 | -6.7 | -6.3748 | 0.3252 | -6.2785 | 0.4215 | 844.6 | 844.72 | 0.12 |
| HB-26-023 | 2026-09-22 | B-26-096 | 5 | R-26-027 | 95 |   | 0 | -7.3 | -7.8034 | -0.5034 | -6.951 | 0.349 | 785.9 | 785.885 | -0.015 |
| HB-26-024 | 2026-09-22 | B-26-096 | 10 | R-26-027 | 90 |   | 0 | -6.3 | -5.9594 | 0.3406 | -4.5848 | 1.7152 | 790.9 | 790.57 | -0.33 |

… (211 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Lots**

| Component lots |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LIMS export of 2026-12-10 08:41. Add new lots in the first empty row below the list, same columns. Read down to row 506. Column R shows whether the tool can use the lot. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Component | Feedstock / source | Supplier | Received | Density @ 15 C | Viscosity @ 40 C | Cloud point | Flash point | Derived cetane no. | Sulfur | Acid number | Oxidation stability | Water | Net heat of combustion | Status |
|   |   |   |   |   | D4052 | D445 | D5773 | D93 | D6890 | D5453 | D664 | EN 15751 | D6304 | D240 |   |
|   |   |   |   |   | kg/m3 | mm2/s | C | C |   | mg/kg | mg KOH/g | h | mg/kg | Btu/lb |   |
| B-25-071 | B100 | Used cooking oil | Calaveras Biodiesel | 2025-08-19 | 879.4 | 4.52 | 4.6 | 164 | 56.1 | 6.8 | 0.28 | 9.6 | 212 | 16090 | Consumed |
| B-25-077 | B100 | Soybean | Three Rivers Methyl Esters | 2025-09-11 | 884.6 | 4.08 | 0.4 | 168 | 50.2 | 1.6 | 0.17 | 8.3 | 186 | 16045 | Consumed |
| B-25-083 | B100 | Beef tallow | Tulare Protein &amp; Fats | 2025-10-07 | 874.6 | 4.86 | 13.6 | 158 | 60.4 | 8.2 | 0.31 | 10.4 | 168 | 16130 | Consumed |
| B-25-090 | B100 | Distillers corn oil | Three Rivers Methyl Esters | 2025-11-18 | 882.9 | 4.21 | -2.4 | 170 | 51.8 | 4.9 | 0.33 | 8.1 | 231 | 16060 | Consumed |
| B-26-006 | B100 | Used cooking oil | Calaveras Biodiesel | 2026-01-13 | 879.9 | 4.49 | 5.2 | &gt;130 | 56.5 | 7.4 | 0.3 | 9.1 | 244 | 16085 | Consumed |
| B-26-019 | B100 | Canola | Palouse Oilseed Fuels | 2026-02-24 | 883.1 | 4.46 | -3.1 | 172 | 54.3 | 1.9 | 0.15 | 9.9 | 174 | 16070 | Consumed |
| B-26-033 | B100 | Tallow/UCO 50:50 | Tulare Protein &amp; Fats | 2026-04-08 | 877 | 4.7 | 9.3 | 161 | 58.6 | 7.9 | 0.29 | 9.8 | 190 | 16110 | Consumed |
| B-26-052 | B100 | Used cooking oil | Calaveras Biodiesel | 2026-05-27 | 880.3 | 4.55 | 3.8 | 166 | 55.7 | 7.1 | 0.34 | 8.7 | 258 | 16080 | Consumed |
| B-26-078 | B100 | Distillers corn oil | Three Rivers Methyl Esters | 2026-07-21 | 883.2 | 4.18 | -1.7 | 169 | 52.3 | 5.3 | 0.35 | 8.4 | 226 | 16055 | Consumed |
| B-26-096 | B100 | Beef tallow | Tulare Protein &amp; Fats | 2026-09-15 | 874.9 | 4.83 | 14.4 | 157 | 60.9 | 8.8 | 0.33 | 10.1 | 171 | 16125 | Consumed |
| B-26-118 | B100 | Used cooking oil | Calaveras Biodiesel | 2026-11-03 | 879.7 | 4.53 | 5.7 | 163 | 56.4 | 7.2 | 0.29 | 9.3 | 221 | 16085 | In tank |
| B-26-121 | B100 | Distillers corn oil | Three Rivers Methyl Esters | 2026-11-12 | 883 | 4.2 | -2.1 | 170 | 52 | 5.1 | 0.32 | 8.5 | 219 | 16060 | In tank |
| B-26-124 | B100 | Tallow/UCO 60:40 | Tulare Protein &amp; Fats | 2026-11-19 | 876.7 | 4.73 | 10.2 | 160 | 58.9 | 8.1 | 0.31 | 9.7 | 187 | 16110 | In tank |
| B-26-125 | B100 | Canola | Palouse Oilseed Fuels | 2026-11-24 | 883.3 | 4.44 | -3.4 | 171 | 54 | 1.8 | 0.16 | 10.2 | 169 | 16070 | In tank |
| B-26-127 | B100 | Beef tallow | Tulare Protein &amp; Fats | 2026-12-03 | 874.8 | 4.84 | 14.1 | 158 | 60.6 | 8.5 | 0.32 | 10.3 | 166 | 16130 | In tank |
| R-25-022 | R99 | Mixed waste fats | Carquinez Renewable Fuels | 2025-08-12 | 779.8 | 2.94 | -11.6 | 68 | 77.2 | &lt;1.0 | 0.01 |   | 28 | 18905 | Consumed |
| R-25-031 | R99 | Mixed waste fats | Carquinez Renewable Fuels | 2025-11-04 | 778.6 | 2.79 | -20.3 | 66 | 76.4 | &lt;1.0 | 0.01 |   | 31 | 18910 | Consumed |
| R-26-009 | R99 | Mixed waste fats | Carquinez Renewable Fuels | 2026-03-17 | 779.5 | 2.9 | -13.2 | 67 | 77 | &lt;1.0 | 0.01 |   | 26 | 18900 | Consumed |
| R-26-027 | R99 | Soybean/DCO | Gulf Meridian Trading | 2026-07-09 | 781.2 | 3.02 | -9.8 | 71 | 78.1 | &lt;1.0 | 0.01 |   | 33 | 18895 | Consumed |
| R-26-041 | R99 | Mixed waste fats | Carquinez Renewable Fuels | 2026-11-06 | 779.3 | 2.88 | -15.2 | 67 | 76.8 | &lt;1.0 | 0.01 |   | 29 | 18905 | In tank |
| R-26-044 | R99 | Mixed waste fats | Carquinez Renewable Fuels | 2026-12-01 | 777.9 | 2.71 | -23.6 | 65 | 75.9 | &lt;1.0 | 0.01 |   | 30 | 18915 | In tank |
| D-25-040 | CARB ULSD | Petroleum | Richmond rack | 2025-09-03 | 834.2 | 2.71 | -8.4 | 64 | 53.6 | 5.2 | 0.02 |   | 41 | 18395 | Consumed |
| D-26-012 | CARB ULSD | Petroleum | Richmond rack | 2026-02-10 | 832.6 | 2.58 | -11.9 | 62 | 53.1 | 4.7 | 0.02 |   | 38 | 18410 | Consumed |
| D-26-038 | CARB ULSD | Petroleum | Richmond rack | 2026-06-30 | 835.1 | 2.76 | -7.7 | 65 | 53.9 | 5.6 | 0.02 |   | 44 | 18390 | Consumed |
| D-26-063 | CARB ULSD | Petroleum | Richmond rack | 2026-11-25 | 832.9 | 2.6 | -12.3 | 62 | 53.3 | 4.9 | 0.02 |   | 39 | 18405 | In tank |

… (356 more rows and more columns in the original file)

**Sheet: Hand blends**

| Hand blends, as recorded |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Add new hand blends in the first empty row below the list, same columns. Read down to row 304. Put VOID at the start of the remark to leave a blend out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blend ID | Date | B100 Lot | B100 vol pct | R99 Lot | R99 vol pct | ULSD Lot | ULSD vol pct | Density 15C kg m3 | KV40 mm2 s | Cloud C | Flash C | DCN | Sulfur mg kg | Acid No mgKOH g | Tech |
| HB-25-001 | 2025-08-26 | B-25-071 | 5 | R-25-022 | 95 |   | 0 | 784.9 | 3.01 | -10.5 |   |   | &lt;1.0 | 0.01 | EM |
| HB-25-002 | 2025-08-26 | B-25-071 | 10 | R-25-022 | 90 |   | 0 | 790.2 | 3.08 | -8.6 | 70.5 |   | 1.2 | 0.04 | EM |
| HB-25-003 | 2025-08-26 | B-25-071 | 20 | R-25-022 | 80 |   | 0 | 799.6 | 3.2 | -7.9 | 71.5 | 73 | 1.8 | 0.07 | EM |
| HB-25-004 | 2025-08-26 | B-25-071 | 30 | R-25-022 | 70 |   | 0 | 809.7 | 3.38 | -5.3 | 73 |   | 2.7 | 0.11 | EM |
| HB-25-005 | 2025-09-16 | B-25-077 | 10 | R-25-022 | 90 |   | 0 | 790.2 | 3.09 | -10 | 69 |   | &lt;1.0 | 0.03 | EM |
| HB-25-006 | 2025-09-16 | B-25-077 | 20 | R-25-022 | 80 |   | 0 | 801 | 3.15 | -8.5 | 72 | 70.6 | &lt;1.0 | 0.04 | EM |
| HB-25-007 | 2025-09-16 | B-25-077 | 5 |   | 0 | D-25-040 | 95 | 836.1 | 2.76 | -8.4 |   |   | 4.8 | 0.03 | EM |
| HB-25-008 | 2025-09-16 | B-25-077 | 20 |   | 0 | D-25-040 | 80 | 844.5 | 2.96 | -6.5 | 66.5 | 52.2 | 4.3 | 0.05 | EM |
| HB-25-009 | 2025-10-14 | B-25-083 | 5 | R-25-022 | 95 |   | 0 | 784.7 | 3.02 | -9.6 |   |   | &lt;1.0 | 0.02 | TJ |
| HB-25-010 | 2025-10-14 | B-25-083 | 10 | R-25-022 | 90 |   | 0 | 789.4 | 3.12 | -7.2 | 71 |   | 1.3 | 0.04 | TJ |
| HB-25-011 | 2025-10-14 | B-25-083 | 20 | R-25-022 | 80 |   | 0 | 798.7 | 3.27 | -3.8 | 72.5 | 73.6 | 2.2 | 0.07 | TJ |
| HB-25-012 | 2025-10-14 | B-25-083 | 50 | R-25-022 | 50 |   | 0 | 826.8 | 3.77 | 4.9 | 78.5 | 68.6 | 4.4 | 0.17 | TJ |
| HB-25-013 | 2025-11-25 | B-25-090 | 10 | R-25-031 | 90 |   | 0 | 789 | 2.89 | -17.8 | 67 |   | 1 | 0.05 | EM |
| HB-25-014 | 2025-11-25 | B-25-090 | 20 | R-25-031 | 80 |   | 0 | 799.5 | 3.04 | -15.8 | 70.5 | 71.6 | 1.6 | 0.08 | EM |
| HB-25-015 | 2025-11-25 | B-25-090 | 40 | R-25-031 | 60 |   | 0 | 820.5 | 3.29 | -10.9 | 75 |   | 2.5 | 0.15 | EM |
| HB-25-016 | 2025-11-25 | B-25-090 | 10 | R-25-031 | 40 | D-25-040 | 50 | 817 | 2.86 | -11.8 | 66.5 |   | 3.3 | 0.05 | EM |
| HB-26-001 | 2026-01-20 | B-26-006 | 5 | R-25-031 | 95 |   | 0 | 782.7 | 2.87 | -17.2 |   |   | &lt;1.0 | 0.03 | TJ |
| HB-26-002 | 2026-01-20 | B-26-006 | 10 | R-25-031 | 90 |   | 0 | 788.8 | 2.94 | -15.4 | 69 |   | 1.2 | 0.05 | TJ |
| HB-26-003 | 2026-01-20 | B-26-006 | 20 | R-25-031 | 80 |   | 0 | 799 | 3.09 | -12.3 | 70.5 | 72.9 | 2.1 | 0.08 | TJ |
| HB-26-004 | 2026-01-20 | B-26-006 | 13 | R-25-031 | 37 | D-25-040 | 50 | 819.6 | 2.94 | -9.1 | 68.5 |   | 4 | 0.06 | TJ |
| HB-26-005 | 2026-03-03 | B-26-019 | 20 | R-25-031 | 80 |   | 0 | 799.2 | 3.07 | -15.3 | 69 | 70.4 | &lt;1.0 | 0.04 | EM |
| HB-26-006 | 2026-03-03 | B-26-019 | 50 | R-25-031 | 50 |   | 0 | 830.8 | 3.58 | -9.9 | 77.5 | 65 | 1.2 | 0.09 | EM |
| HB-26-007 | 2026-03-03 | B-26-019 | 10 | R-25-031 | 40 | D-26-012 | 50 | 816.1 | 2.83 | -14.2 | 65 |   | 2.7 | 0.03 | EM |
| HB-26-008 | 2026-03-03 | B-26-019 | 20 |   | 0 | D-26-012 | 80 | 842.8 | 2.85 | -9 | 65.5 | 53.9 | 4.2 | 0.04 | EM |
| HB-26-009 | 2026-04-14 | B-26-033 | 5 | R-26-009 | 95 |   | 0 | 784.2 | 2.94 | -11 |   |   | &lt;1.0 | 0.03 | TJ |
| HB-26-010 | 2026-04-14 | B-26-033 | 10 | R-26-009 | 90 |   | 0 | 789.7 | 3.04 | -10.6 | 68.5 |   | 1.3 | 0.05 | TJ |
| HB-26-011 | 2026-04-14 | B-26-033 | 20 | R-26-009 | 80 |   | 0 | 798.6 | 3.2 | -6.4 | 69.5 | 72.8 | 2 | 0.07 | TJ |
| HB-26-012 | 2026-04-14 | B-26-033 | 30 | R-26-009 | 70 |   | 0 | 808.1 | 3.35 | -4.6 | 72 |   | 2.9 | 0.1 | TJ |
| HB-26-013 | 2026-04-14 | B-26-033 | 10 | R-26-009 | 40 | D-26-012 | 50 |   |   |   |   |   |   |   | TJ |
| HB-26-013R | 2026-04-15 | B-26-033 | 10 | R-26-009 | 40 | D-26-012 | 50 | 815.9 | 2.87 | -9.6 | 66 |   | 3.3 | 0.05 | TJ |
| HB-26-014 | 2026-06-02 | B-26-052 | 10 | R-26-009 | 90 |   | 0 | 789.5 | 3.03 | -10.8 | 69 |   | 1.2 | 0.05 | EM |
| HB-26-015 | 2026-06-02 | B-26-052 | 20 | R-26-009 | 80 |   | 0 | 799.8 | 3.17 | -8 | 70 | 73.8 | 1.9 | 0.08 | EM |
| HB-26-016 | 2026-06-02 | B-26-052 | 40 | R-26-009 | 60 |   | 0 | 819.9 | 3.48 | -5.8 | 76 |   | 3.6 | 0.15 | EM |
| HB-26-017 | 2026-06-02 | B-26-052 | 50 | R-26-009 | 50 |   | 0 | 829.5 | 3.65 | -4 | 78.5 | 66.2 | 4.2 | 0.18 | EM |
| HB-26-018 | 2026-07-28 | B-26-078 | 10 | R-26-027 | 90 |   | 0 | 791.7 | 3.12 | -9.4 | 73.5 |   | 1 | 0.04 | EM |
| HB-26-019 | 2026-07-28 | B-26-078 | 20 | R-26-027 | 80 |   | 0 | 801.2 | 3.22 | -8.4 | 74 | 73.1 | 1.6 | 0.09 | EM |
| HB-26-020 | 2026-07-28 | B-26-078 | 30 | R-26-027 | 70 |   | 0 | 811.9 | 3.37 | -7 | 77.5 |   | 2.1 | 0.11 | EM |
| HB-26-021 | 2026-07-28 | B-26-078 | 10 | R-26-027 | 40 | D-26-038 | 50 | 818.1 | 2.98 | -7.7 | 69 |   | 3.5 | 0.04 | EM |
| HB-26-022 | 2026-07-28 | B-26-078 | 20 |   | 0 | D-26-038 | 80 | 844.6 | 2.99 | -6.7 | 69.5 | 52.8 | 5.4 | 0.08 | EM |
| HB-26-023 | 2026-09-22 | B-26-096 | 5 | R-26-027 | 95 |   | 0 | 785.9 | 3.11 | -7.3 |   |   | &lt;1.0 | 0.03 | TJ |
| HB-26-024 | 2026-09-22 | B-26-096 | 10 | R-26-027 | 90 |   | 0 | 790.9 | 3.19 | -6.3 | 72 |   | 1.4 | 0.04 | TJ |
| HB-26-025 | 2026-09-22 | B-26-096 | 20 | R-26-027 | 80 |   | 0 | 800 | 3.31 | -3 | 74 | 73.6 | 2.4 | 0.08 | TJ |
| HB-26-026 | 2026-09-22 | B-26-096 | 30 | R-26-027 | 70 |   | 0 | 809.6 | 3.51 | 0.4 | 78 |   | 3.2 | 0.1 | TJ |
| HB-26-027 | 2026-11-10 | B-26-118 | 10 | R-26-041 | 90 |   | 0 | 789.6 | 3 | -12.5 | 68.5 |   | 1.3 | 0.05 | EM |
| HB-26-028 | 2026-11-10 | B-26-118 | 20 | R-26-041 | 80 |   | 0 | 799.6 | 3.17 | -9.6 | 70 | 73.1 | 2 | 0.06 | EM |
| HB-26-029 | 2026-11-10 | B-26-118 | 30 | R-26-041 | 70 |   | 0 | 809.4 | 3.3 | -7.2 | 73 |   | 2.9 | 0.11 | EM |
| HB-26-030 | 2026-11-30 | B-26-124 | 10 | R-26-041 | 90 |   | 0 | 789.4 | 3.06 | -11.3 | 67.5 |   | 1.3 | 0.04 | TJ |
| HB-26-031 | 2026-11-30 | B-26-124 | 20 | R-26-041 | 80 |   | 0 | 799 | 3.17 | -8.3 | 70.5 | 73 | 2.3 | 0.08 | TJ |
| HB-26-032 | 2026-11-30 | B-26-124 | 10 | R-26-041 | 40 | D-26-063 | 50 | 816 | 2.86 | -10 | 65 |   | 3.8 | 0.05 | TJ |

… (176 more rows and more columns in the original file)

**Sheet: Limits**

| Product limits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From product sheet PS-014 Rev 7, effective November 1, 2026 (winter, Nov 1 to Mar 31). When a new revision comes out, type over the yellow cells. |   |   |   |   |   |   |
| Item | Method | Unit | Harbor 20 | Harbor Trial | Fleet 50 | Sierra Winter |
| Sold to |   |   | Ferries and harbor craft | One ferry, test program Jan to Mar 2027 | Road fleets, Bay Area and Sacramento Valley | Road fleets and snow equipment, above 4,000 ft |
| Biodiesel (B100), max |   | vol % | 20 | 50 | 20 | 10 |
| CARB ULSD, fixed (0 = none) |   | vol % | 0 | 0 | 50 | 0 |
| NOx rule applies (road product) |   | Yes / No | No | No | Yes | Yes |
| Cloud point, max | D5773 | °C | -3 | 0 | -8 | -12 |
| Flash point, min | D93 | °C | 60 | 60 | 52 | 52 |
| Viscosity at 40 °C, min | D445 | mm²/s | 1.9 | 1.9 | 1.9 | 1.9 |
| Viscosity at 40 °C, max | D445 | mm²/s | 4.1 | 4.1 | 4.1 | 4.1 |
| Derived cetane number, min | D6890 |   | 47 | 47 | 47 | 47 |
| Sulfur, max | D5453 | mg/kg | 15 | 15 | 15 | 15 |
| Acid number, max | D664 | mg KOH/g | 0.3 | 0.3 | 0.3 | 0.3 |
| Density at 15 °C | D4052 | kg/m³ | Report | Report | Report | Report |
| Net heat of combustion | D240 | Btu/gal | Report | Report | Report | Report |
| NOx rule (PS-014, 3.1) |   |   |   |   |   |   |
| Applies above this biodiesel level | 5 | vol % |   |   |   |   |
| R99 must be at least this many times the biodiesel | 2.75 | × vol |   |   |   |   |
| How components are counted (PS-014, 3.2) |   |   |   |   |   |   |
| B99.9 counts as B100. R99 counts as 100% renewable diesel. The small petroleum share in both is ignored. |   |   |   |   |   |   |
| Not calculated here (PS-014, 3.3 and 3.4) |   |   |   |   |   |   |
| Water and sediment, oxidation stability and appearance are checked on the finished blend. |   |   |   |   |   |   |
| Every commercial batch is still released on a full lab certificate. |   |   |   |   |   |   |

**Sheet: Cloud fit**

| Cloud point fit |   |   |   |   |
|---|---|---|---|---|
| One constant, fitted to our own hand blends. It only changes when you change the yellow cell. |   |   |   |   |
| Fit | Value | Note | Fit search |   |
| k in use | 0.0414 | Fitted to the 48 usable blends, Aug 2025 to Nov 2026 | Finds the k in cell B6 |   |
| k that fits the blends on the Hand blends tab best | 0.0414 | Close to k in use. No need to change. | k tried | Mean squared error |
| Typical error with k in use, °C (root mean square) | 0.478 | Cushion on the Blend tab is meant to cover this | 0.02 | 0.8414 |
| Typical error with the textbook index, °C | 1.2666 | Index on absolute temperature, exponent 0.05 | 0.0205 | 0.8146 |
| Blends used | 48 | Void and incomplete rows are left out | 0.021 | 0.7883 |
|   |   |   | 0.0215 | 0.7625 |
| How it works |   |   | 0.022 | 0.7373 |
| Each component gets an index: exp(k × its cloud point in °C). |   |   | 0.0225 | 0.7126 |
| The blend index is the vol % weighted average of those. |   |   | 0.023 | 0.6884 |
| Blend cloud point = ln(blend index) ÷ k. |   |   | 0.0235 | 0.6649 |
| A higher k lets the warm component (biodiesel) pull the blend up harder. |   |   | 0.024 | 0.6418 |
|   |   |   | 0.0245 | 0.6194 |
| Range the fit has seen |   |   | 0.025 | 0.5975 |
| Cloud point, °C | Lowest | Highest | 0.0255 | 0.5762 |
| B100 lots | -3.1 | 14.4 | 0.026 | 0.5554 |
| R99 lots | -20.3 | -9.8 | 0.0265 | 0.5353 |
| CARB ULSD lots | -12.3 | -7.7 | 0.027 | 0.5157 |
| B100 minus R99 | 8.1 | 25.5 | 0.0275 | 0.4967 |
| Biodiesel in the blend, vol % | 5 | 50 | 0.028 | 0.4784 |
| Slack before a blend is flagged, °C | 0.5 |   | 0.0285 | 0.4606 |
| A blend outside this range is marked "Beyond past blends". Hand blend it before trusting the number. |   |   | 0.029 | 0.4435 |
|   |   |   | 0.0295 | 0.427 |
| Check with each B100 lot held out |   |   | 0.03 | 0.4111 |
| The fit was redone 12 times, each time without one B100 lot, then used to predict that lot. One-time check on the 48 blends to Nov 30, 2026. It does not update. |   |   | 0.0305 | 0.3958 |
| B100 lot held out | k without it | Largest miss on that lot, °C | 0.031 | 0.3811 |
| B-25-071  Used cooking oil | 0.0413 | 0.7971 | 0.0315 | 0.3671 |
| B-25-077  Soybean | 0.0414 | 0.525 | 0.032 | 0.3537 |
| B-25-083  Beef tallow | 0.04 | 0.8519 | 0.0325 | 0.341 |
| B-25-090  Distillers corn oil | 0.0412 | 0.6118 | 0.033 | 0.329 |
| B-26-006  Used cooking oil | 0.0397 | 0.9838 | 0.0335 | 0.3176 |
| B-26-019  Canola | 0.0411 | 0.8673 | 0.034 | 0.3068 |
| B-26-033  Tallow/UCO 50:50 | 0.0423 | 0.8878 | 0.0345 | 0.2967 |
| B-26-052  Used cooking oil | 0.0419 | 0.8932 | 0.035 | 0.2873 |
| B-26-078  Distillers corn oil | 0.0415 | 0.5439 | 0.0355 | 0.2786 |
| B-26-096  Beef tallow | 0.0416 | 0.4973 | 0.036 | 0.2706 |
| B-26-118  Used cooking oil | 0.0421 | 0.4331 | 0.0365 | 0.2632 |
| B-26-124  Tallow/UCO 60:40 | 0.0426 | 0.8292 | 0.037 | 0.2565 |
| All 48 held-out predictions | 48 within 1 °C | 0.9838 | 0.0375 | 0.2506 |
|   |   |   | 0.038 | 0.2453 |
|   |   |   | 0.0385 | 0.2407 |
|   |   |   | 0.039 | 0.2369 |
|   |   |   | 0.0395 | 0.2338 |
|   |   |   | 0.04 | 0.2314 |
|   |   |   | 0.0405 | 0.2297 |
|   |   |   | 0.041 | 0.2288 |
|   |   |   | 0.0415 | 0.2285 |
|   |   |   | 0.042 | 0.2291 |
|   |   |   | 0.0425 | 0.2304 |
|   |   |   | 0.043 | 0.2324 |
|   |   |   | 0.0435 | 0.2352 |
|   |   |   | 0.044 | 0.2387 |
|   |   |   | 0.0445 | 0.243 |
|   |   |   | 0.045 | 0.2481 |
|   |   |   | 0.0455 | 0.2539 |
|   |   |   | 0.046 | 0.2606 |
|   |   |   | 0.0465 | 0.268 |
|   |   |   | 0.047 | 0.2762 |

… (46 more rows in the original file)

**Sheet: Calc lots** (hidden)

| Working sheet: lot results turned into numbers. Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "&lt;1.0" is counted as 1.0 (worst case). "&gt;130" is counted as 130 (worst case). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lots row | Lot | Type | In tank | Density | Viscosity | Cloud | Flash | DCN | Sulfur | Acid no. | Btu/lb | Blocking problem | Duplicate | Order key | Shown on Lots |
| 7 | B-25-071 | B | 0 | 879.4 | 4.52 | 4.6 | 164 | 56.1 | 6.8 | 0.28 | 16090 |   | 1 | B-6 | OK |
| 8 | B-25-077 | B | 0 | 884.6 | 4.08 | 0.4 | 168 | 50.2 | 1.6 | 0.17 | 16045 |   | 1 | B-7 | OK |
| 9 | B-25-083 | B | 0 | 874.6 | 4.86 | 13.6 | 158 | 60.4 | 8.2 | 0.31 | 16130 |   | 1 | B-8 | OK |
| 10 | B-25-090 | B | 0 | 882.9 | 4.21 | -2.4 | 170 | 51.8 | 4.9 | 0.33 | 16060 |   | 1 | B-9 | OK |
| 11 | B-26-006 | B | 0 | 879.9 | 4.49 | 5.2 | 130 | 56.5 | 7.4 | 0.3 | 16085 |   | 1 | B-10 | OK |
| 12 | B-26-019 | B | 0 | 883.1 | 4.46 | -3.1 | 172 | 54.3 | 1.9 | 0.15 | 16070 |   | 1 | B-11 | OK |
| 13 | B-26-033 | B | 0 | 877 | 4.7 | 9.3 | 161 | 58.6 | 7.9 | 0.29 | 16110 |   | 1 | B-12 | OK |
| 14 | B-26-052 | B | 0 | 880.3 | 4.55 | 3.8 | 166 | 55.7 | 7.1 | 0.34 | 16080 |   | 1 | B-13 | OK |
| 15 | B-26-078 | B | 0 | 883.2 | 4.18 | -1.7 | 169 | 52.3 | 5.3 | 0.35 | 16055 |   | 1 | B-14 | OK |
| 16 | B-26-096 | B | 0 | 874.9 | 4.83 | 14.4 | 157 | 60.9 | 8.8 | 0.33 | 16125 |   | 1 | B-15 | OK |
| 17 | B-26-118 | B | 1 | 879.7 | 4.53 | 5.7 | 163 | 56.4 | 7.2 | 0.29 | 16085 |   | 1 | B-1 | OK |
| 18 | B-26-121 | B | 1 | 883 | 4.2 | -2.1 | 170 | 52 | 5.1 | 0.32 | 16060 |   | 1 | B-2 | OK |
| 19 | B-26-124 | B | 1 | 876.7 | 4.73 | 10.2 | 160 | 58.9 | 8.1 | 0.31 | 16110 |   | 1 | B-3 | OK |
| 20 | B-26-125 | B | 1 | 883.3 | 4.44 | -3.4 | 171 | 54 | 1.8 | 0.16 | 16070 |   | 1 | B-4 | OK |
| 21 | B-26-127 | B | 1 | 874.8 | 4.84 | 14.1 | 158 | 60.6 | 8.5 | 0.32 | 16130 |   | 1 | B-5 | OK |
| 22 | R-25-022 | R | 0 | 779.8 | 2.94 | -11.6 | 68 | 77.2 | 1 | 0.01 | 18905 |   | 1 | R-3 | OK |
| 23 | R-25-031 | R | 0 | 778.6 | 2.79 | -20.3 | 66 | 76.4 | 1 | 0.01 | 18910 |   | 1 | R-4 | OK |
| 24 | R-26-009 | R | 0 | 779.5 | 2.9 | -13.2 | 67 | 77 | 1 | 0.01 | 18900 |   | 1 | R-5 | OK |
| 25 | R-26-027 | R | 0 | 781.2 | 3.02 | -9.8 | 71 | 78.1 | 1 | 0.01 | 18895 |   | 1 | R-6 | OK |
| 26 | R-26-041 | R | 1 | 779.3 | 2.88 | -15.2 | 67 | 76.8 | 1 | 0.01 | 18905 |   | 1 | R-1 | OK |
| 27 | R-26-044 | R | 1 | 777.9 | 2.71 | -23.6 | 65 | 75.9 | 1 | 0.01 | 18915 |   | 1 | R-2 | OK |
| 28 | D-25-040 | D | 0 | 834.2 | 2.71 | -8.4 | 64 | 53.6 | 5.2 | 0.02 | 18395 |   | 1 | D-2 | OK |
| 29 | D-26-012 | D | 0 | 832.6 | 2.58 | -11.9 | 62 | 53.1 | 4.7 | 0.02 | 18410 |   | 1 | D-3 | OK |
| 30 | D-26-038 | D | 0 | 835.1 | 2.76 | -7.7 | 65 | 53.9 | 5.6 | 0.02 | 18390 |   | 1 | D-4 | OK |
| 31 | D-26-063 | D | 1 | 832.9 | 2.6 | -12.3 | 62 | 53.3 | 4.9 | 0.02 | 18405 |   | 1 | D-1 | OK |
| 32 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 36 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 37 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 38 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 39 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 40 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 41 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 42 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 43 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 44 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 45 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 46 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 47 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 48 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 49 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 50 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 51 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 52 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 53 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 54 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 55 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 56 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 57 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 58 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 59 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 60 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 61 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 62 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 63 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |

… (444 more rows and more columns in the original file)

**Sheet: Calc blends** (hidden)

| Working sheet: predicted results for each hand blend. Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rows not used repeat the first blend in the two chart columns so the chart has no stray points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Blend | Check | In fit | B100 frac | R99 frac | ULSD frac | B100 idx | R99 idx | ULSD idx | cloud B100 | cloud R99 | cloud ULSD | density B100 | density R99 | density ULSD |
| 5 | HB-25-001 | Used | 1 | 0.05 | 0.95 | 0 | 1 | 16 | 0 | 4.6 | -11.6 |   | 879.4 | 779.8 |   |
| 6 | HB-25-002 | Used | 1 | 0.1 | 0.9 | 0 | 1 | 16 | 0 | 4.6 | -11.6 |   | 879.4 | 779.8 |   |
| 7 | HB-25-003 | Used | 1 | 0.2 | 0.8 | 0 | 1 | 16 | 0 | 4.6 | -11.6 |   | 879.4 | 779.8 |   |
| 8 | HB-25-004 | Used | 1 | 0.3 | 0.7 | 0 | 1 | 16 | 0 | 4.6 | -11.6 |   | 879.4 | 779.8 |   |
| 9 | HB-25-005 | Used | 1 | 0.1 | 0.9 | 0 | 2 | 16 | 0 | 0.4 | -11.6 |   | 884.6 | 779.8 |   |
| 10 | HB-25-006 | Used | 1 | 0.2 | 0.8 | 0 | 2 | 16 | 0 | 0.4 | -11.6 |   | 884.6 | 779.8 |   |
| 11 | HB-25-007 | Used | 1 | 0.05 | 0 | 0.95 | 2 | 0 | 22 | 0.4 |   | -8.4 | 884.6 |   | 834.2 |
| 12 | HB-25-008 | Used | 1 | 0.2 | 0 | 0.8 | 2 | 0 | 22 | 0.4 |   | -8.4 | 884.6 |   | 834.2 |
| 13 | HB-25-009 | Used | 1 | 0.05 | 0.95 | 0 | 3 | 16 | 0 | 13.6 | -11.6 |   | 874.6 | 779.8 |   |
| 14 | HB-25-010 | Used | 1 | 0.1 | 0.9 | 0 | 3 | 16 | 0 | 13.6 | -11.6 |   | 874.6 | 779.8 |   |
| 15 | HB-25-011 | Used | 1 | 0.2 | 0.8 | 0 | 3 | 16 | 0 | 13.6 | -11.6 |   | 874.6 | 779.8 |   |
| 16 | HB-25-012 | Used | 1 | 0.5 | 0.5 | 0 | 3 | 16 | 0 | 13.6 | -11.6 |   | 874.6 | 779.8 |   |
| 17 | HB-25-013 | Used | 1 | 0.1 | 0.9 | 0 | 4 | 17 | 0 | -2.4 | -20.3 |   | 882.9 | 778.6 |   |
| 18 | HB-25-014 | Used | 1 | 0.2 | 0.8 | 0 | 4 | 17 | 0 | -2.4 | -20.3 |   | 882.9 | 778.6 |   |
| 19 | HB-25-015 | Used | 1 | 0.4 | 0.6 | 0 | 4 | 17 | 0 | -2.4 | -20.3 |   | 882.9 | 778.6 |   |
| 20 | HB-25-016 | Used | 1 | 0.1 | 0.4 | 0.5 | 4 | 17 | 22 | -2.4 | -20.3 | -8.4 | 882.9 | 778.6 | 834.2 |
| 21 | HB-26-001 | Used | 1 | 0.05 | 0.95 | 0 | 5 | 17 | 0 | 5.2 | -20.3 |   | 879.9 | 778.6 |   |
| 22 | HB-26-002 | Used | 1 | 0.1 | 0.9 | 0 | 5 | 17 | 0 | 5.2 | -20.3 |   | 879.9 | 778.6 |   |
| 23 | HB-26-003 | Used | 1 | 0.2 | 0.8 | 0 | 5 | 17 | 0 | 5.2 | -20.3 |   | 879.9 | 778.6 |   |
| 24 | HB-26-004 | Used | 1 | 0.13 | 0.37 | 0.5 | 5 | 17 | 22 | 5.2 | -20.3 | -8.4 | 879.9 | 778.6 | 834.2 |
| 25 | HB-26-005 | Used | 1 | 0.2 | 0.8 | 0 | 6 | 17 | 0 | -3.1 | -20.3 |   | 883.1 | 778.6 |   |
| 26 | HB-26-006 | Used | 1 | 0.5 | 0.5 | 0 | 6 | 17 | 0 | -3.1 | -20.3 |   | 883.1 | 778.6 |   |
| 27 | HB-26-007 | Used | 1 | 0.1 | 0.4 | 0.5 | 6 | 17 | 23 | -3.1 | -20.3 | -11.9 | 883.1 | 778.6 | 832.6 |
| 28 | HB-26-008 | Used | 1 | 0.2 | 0 | 0.8 | 6 | 0 | 23 | -3.1 |   | -11.9 | 883.1 |   | 832.6 |
| 29 | HB-26-009 | Used | 1 | 0.05 | 0.95 | 0 | 7 | 18 | 0 | 9.3 | -13.2 |   | 877 | 779.5 |   |
| 30 | HB-26-010 | Used | 1 | 0.1 | 0.9 | 0 | 7 | 18 | 0 | 9.3 | -13.2 |   | 877 | 779.5 |   |
| 31 | HB-26-011 | Used | 1 | 0.2 | 0.8 | 0 | 7 | 18 | 0 | 9.3 | -13.2 |   | 877 | 779.5 |   |
| 32 | HB-26-012 | Used | 1 | 0.3 | 0.7 | 0 | 7 | 18 | 0 | 9.3 | -13.2 |   | 877 | 779.5 |   |
| 33 | HB-26-013 | Void, left out | 0 | 0.1 | 0.4 | 0.5 | 7 | 18 | 23 | 9.3 | -13.2 | -11.9 | 877 | 779.5 | 832.6 |
| 34 | HB-26-013R | Used | 1 | 0.1 | 0.4 | 0.5 | 7 | 18 | 23 | 9.3 | -13.2 | -11.9 | 877 | 779.5 | 832.6 |
| 35 | HB-26-014 | Used | 1 | 0.1 | 0.9 | 0 | 8 | 18 | 0 | 3.8 | -13.2 |   | 880.3 | 779.5 |   |
| 36 | HB-26-015 | Used | 1 | 0.2 | 0.8 | 0 | 8 | 18 | 0 | 3.8 | -13.2 |   | 880.3 | 779.5 |   |
| 37 | HB-26-016 | Used | 1 | 0.4 | 0.6 | 0 | 8 | 18 | 0 | 3.8 | -13.2 |   | 880.3 | 779.5 |   |
| 38 | HB-26-017 | Used | 1 | 0.5 | 0.5 | 0 | 8 | 18 | 0 | 3.8 | -13.2 |   | 880.3 | 779.5 |   |
| 39 | HB-26-018 | Used | 1 | 0.1 | 0.9 | 0 | 9 | 19 | 0 | -1.7 | -9.8 |   | 883.2 | 781.2 |   |
| 40 | HB-26-019 | Used | 1 | 0.2 | 0.8 | 0 | 9 | 19 | 0 | -1.7 | -9.8 |   | 883.2 | 781.2 |   |
| 41 | HB-26-020 | Used | 1 | 0.3 | 0.7 | 0 | 9 | 19 | 0 | -1.7 | -9.8 |   | 883.2 | 781.2 |   |
| 42 | HB-26-021 | Used | 1 | 0.1 | 0.4 | 0.5 | 9 | 19 | 24 | -1.7 | -9.8 | -7.7 | 883.2 | 781.2 | 835.1 |
| 43 | HB-26-022 | Used | 1 | 0.2 | 0 | 0.8 | 9 | 0 | 24 | -1.7 |   | -7.7 | 883.2 |   | 835.1 |
| 44 | HB-26-023 | Used | 1 | 0.05 | 0.95 | 0 | 10 | 19 | 0 | 14.4 | -9.8 |   | 874.9 | 781.2 |   |
| 45 | HB-26-024 | Used | 1 | 0.1 | 0.9 | 0 | 10 | 19 | 0 | 14.4 | -9.8 |   | 874.9 | 781.2 |   |
| 46 | HB-26-025 | Used | 1 | 0.2 | 0.8 | 0 | 10 | 19 | 0 | 14.4 | -9.8 |   | 874.9 | 781.2 |   |
| 47 | HB-26-026 | Used | 1 | 0.3 | 0.7 | 0 | 10 | 19 | 0 | 14.4 | -9.8 |   | 874.9 | 781.2 |   |
| 48 | HB-26-027 | Used | 1 | 0.1 | 0.9 | 0 | 11 | 20 | 0 | 5.7 | -15.2 |   | 879.7 | 779.3 |   |
| 49 | HB-26-028 | Used | 1 | 0.2 | 0.8 | 0 | 11 | 20 | 0 | 5.7 | -15.2 |   | 879.7 | 779.3 |   |
| 50 | HB-26-029 | Used | 1 | 0.3 | 0.7 | 0 | 11 | 20 | 0 | 5.7 | -15.2 |   | 879.7 | 779.3 |   |
| 51 | HB-26-030 | Used | 1 | 0.1 | 0.9 | 0 | 13 | 20 | 0 | 10.2 | -15.2 |   | 876.7 | 779.3 |   |
| 52 | HB-26-031 | Used | 1 | 0.2 | 0.8 | 0 | 13 | 20 | 0 | 10.2 | -15.2 |   | 876.7 | 779.3 |   |
| 53 | HB-26-032 | Used | 1 | 0.1 | 0.4 | 0.5 | 13 | 20 | 25 | 10.2 | -15.2 | -12.3 | 876.7 | 779.3 | 832.9 |
| 54 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 55 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 56 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 57 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 58 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 59 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 60 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 61 |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |

… (244 more rows and more columns in the original file)

**Sheet: Calc max** (hidden)

| Working sheet: one line per lot and product combination. Nothing to type here. Line 41 is the blend on the Blend tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Product | B100 lot | R99 lot | ULSD lot | Limits col | ULSD % | B100 max | NOx 1/0 | Cloud limit used | Flash min | Visc min | Visc max | DCN min | Sulfur max | Acid max |
| 1 | Harbor 20 | B-26-118 | R-26-041 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 2 | Harbor 20 | B-26-121 | R-26-041 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 3 | Harbor 20 | B-26-124 | R-26-041 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 4 | Harbor 20 | B-26-125 | R-26-041 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 5 | Harbor 20 | B-26-127 | R-26-041 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 6 | Harbor 20 | B-26-118 | R-26-044 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 7 | Harbor 20 | B-26-121 | R-26-044 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 8 | Harbor 20 | B-26-124 | R-26-044 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 9 | Harbor 20 | B-26-125 | R-26-044 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 10 | Harbor 20 | B-26-127 | R-26-044 | D-26-063 | 1 | 0 | 20 | 0 | -4 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 11 | Harbor Trial | B-26-118 | R-26-041 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 12 | Harbor Trial | B-26-121 | R-26-041 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 13 | Harbor Trial | B-26-124 | R-26-041 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 14 | Harbor Trial | B-26-125 | R-26-041 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 15 | Harbor Trial | B-26-127 | R-26-041 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 16 | Harbor Trial | B-26-118 | R-26-044 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 17 | Harbor Trial | B-26-121 | R-26-044 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 18 | Harbor Trial | B-26-124 | R-26-044 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 19 | Harbor Trial | B-26-125 | R-26-044 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 20 | Harbor Trial | B-26-127 | R-26-044 | D-26-063 | 2 | 0 | 50 | 0 | -1 | 60 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 21 | Fleet 50 | B-26-118 | R-26-041 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 22 | Fleet 50 | B-26-121 | R-26-041 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 23 | Fleet 50 | B-26-124 | R-26-041 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 24 | Fleet 50 | B-26-125 | R-26-041 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 25 | Fleet 50 | B-26-127 | R-26-041 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 26 | Fleet 50 | B-26-118 | R-26-044 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 27 | Fleet 50 | B-26-121 | R-26-044 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 28 | Fleet 50 | B-26-124 | R-26-044 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 29 | Fleet 50 | B-26-125 | R-26-044 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 30 | Fleet 50 | B-26-127 | R-26-044 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 31 | Sierra Winter | B-26-118 | R-26-041 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 32 | Sierra Winter | B-26-121 | R-26-041 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 33 | Sierra Winter | B-26-124 | R-26-041 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 34 | Sierra Winter | B-26-125 | R-26-041 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 35 | Sierra Winter | B-26-127 | R-26-041 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 36 | Sierra Winter | B-26-118 | R-26-044 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 37 | Sierra Winter | B-26-121 | R-26-044 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 38 | Sierra Winter | B-26-124 | R-26-044 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 39 | Sierra Winter | B-26-125 | R-26-044 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 40 | Sierra Winter | B-26-127 | R-26-044 | D-26-063 | 4 | 0 | 10 | 1 | -13 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |
| 41 | Fleet 50 | B-26-118 | R-26-041 | D-26-063 | 3 | 50 | 20 | 1 | -9 | 52 | 1.9 | 4.1 | 47 | 15 | 0.3 |

… (more columns in the original file)

**Sheet: Calc grid** (hidden)

| Working sheet: every whole percent from 0 to 100 for each combination. Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Line | B100 % | R99 % | Density | Viscosity | Cloud | Flash | DCN | Sulfur | Acid no. | What fails | Pass 1/0 |
| 1 | 0 | 100 | 779.3 | 2.88 | -15.2 | 67 | 76.8 | 1 | 0.01 |   | 1 |
| 1 | 1 | 99 | 780.304 | 2.8931 | -14.87 | 67.1585 | 76.596 | 1.0699 | 0.0132 |   | 1 |
| 1 | 2 | 98 | 781.308 | 2.9062 | -14.5444 | 67.3187 | 76.392 | 1.1396 | 0.0163 |   | 1 |
| 1 | 3 | 97 | 782.312 | 2.9194 | -14.2232 | 67.4808 | 76.188 | 1.2092 | 0.0194 |   | 1 |
| 1 | 4 | 96 | 783.316 | 2.9327 | -13.9062 | 67.6447 | 75.984 | 1.2785 | 0.0226 |   | 1 |
| 1 | 5 | 95 | 784.32 | 2.946 | -13.5933 | 67.8105 | 75.78 | 1.3477 | 0.0257 |   | 1 |
| 1 | 6 | 94 | 785.324 | 2.9593 | -13.2844 | 67.9782 | 75.576 | 1.4167 | 0.0288 |   | 1 |
| 1 | 7 | 93 | 786.328 | 2.9728 | -12.9793 | 68.1478 | 75.372 | 1.4855 | 0.0319 |   | 1 |
| 1 | 8 | 92 | 787.332 | 2.9863 | -12.6781 | 68.3195 | 75.168 | 1.5542 | 0.035 |   | 1 |
| 1 | 9 | 91 | 788.336 | 2.9998 | -12.3806 | 68.4932 | 74.964 | 1.6227 | 0.0381 |   | 1 |
| 1 | 10 | 90 | 789.34 | 3.0134 | -12.0868 | 68.6691 | 74.76 | 1.691 | 0.0412 |   | 1 |
| 1 | 11 | 89 | 790.344 | 3.0271 | -11.7964 | 68.847 | 74.556 | 1.7591 | 0.0443 |   | 1 |
| 1 | 12 | 88 | 791.348 | 3.0409 | -11.5095 | 69.0272 | 74.352 | 1.8271 | 0.0474 |   | 1 |
| 1 | 13 | 87 | 792.352 | 3.0547 | -11.226 | 69.2097 | 74.148 | 1.8949 | 0.0504 |   | 1 |
| 1 | 14 | 86 | 793.356 | 3.0685 | -10.9458 | 69.3944 | 73.944 | 1.9625 | 0.0535 |   | 1 |
| 1 | 15 | 85 | 794.36 | 3.0825 | -10.6687 | 69.5815 | 73.74 | 2.0299 | 0.0565 |   | 1 |
| 1 | 16 | 84 | 795.364 | 3.0965 | -10.3949 | 69.7711 | 73.536 | 2.0972 | 0.0596 |   | 1 |
| 1 | 17 | 83 | 796.368 | 3.1105 | -10.1241 | 69.9631 | 73.332 | 2.1643 | 0.0626 |   | 1 |
| 1 | 18 | 82 | 797.372 | 3.1246 | -9.8562 | 70.1577 | 73.128 | 2.2312 | 0.0656 |   | 1 |
| 1 | 19 | 81 | 798.376 | 3.1388 | -9.5914 | 70.3549 | 72.924 | 2.298 | 0.0686 |   | 1 |
| 1 | 20 | 80 | 799.38 | 3.1531 | -9.3294 | 70.5547 | 72.72 | 2.3646 | 0.0716 |   | 1 |
| 1 | 21 | 79 | 800.384 | 3.1674 | -9.0702 | 70.7574 | 72.516 | 2.431 | 0.0746 | Product max 20%; | 0 |
| 1 | 22 | 78 | 801.388 | 3.1818 | -8.8137 | 70.9628 | 72.312 | 2.4973 | 0.0776 | Product max 20%; | 0 |
| 1 | 23 | 77 | 802.392 | 3.1962 | -8.56 | 71.1711 | 72.108 | 2.5634 | 0.0806 | Product max 20%; | 0 |
| 1 | 24 | 76 | 803.396 | 3.2107 | -8.3089 | 71.3825 | 71.904 | 2.6293 | 0.0836 | Product max 20%; | 0 |
| 1 | 25 | 75 | 804.4 | 3.2253 | -8.0604 | 71.5969 | 71.7 | 2.6951 | 0.0866 | Product max 20%; | 0 |
| 1 | 26 | 74 | 805.404 | 3.2399 | -7.8144 | 71.8144 | 71.496 | 2.7607 | 0.0895 | Product max 20%; | 0 |
| 1 | 27 | 73 | 806.408 | 3.2546 | -7.5709 | 72.0352 | 71.292 | 2.8261 | 0.0925 | Product max 20%; | 0 |
| 1 | 28 | 72 | 807.412 | 3.2694 | -7.3298 | 72.2593 | 71.088 | 2.8914 | 0.0954 | Product max 20%; | 0 |
| 1 | 29 | 71 | 808.416 | 3.2843 | -7.0911 | 72.4868 | 70.884 | 2.9565 | 0.0984 | Product max 20%; | 0 |
| 1 | 30 | 70 | 809.42 | 3.2992 | -6.8547 | 72.7179 | 70.68 | 3.0215 | 0.1013 | Product max 20%; | 0 |
| 1 | 31 | 69 | 810.424 | 3.3141 | -6.6207 | 72.9526 | 70.476 | 3.0863 | 0.1042 | Product max 20%; | 0 |
| 1 | 32 | 68 | 811.428 | 3.3292 | -6.3888 | 73.191 | 70.272 | 3.1509 | 0.1071 | Product max 20%; | 0 |
| 1 | 33 | 67 | 812.432 | 3.3443 | -6.1592 | 73.4333 | 70.068 | 3.2154 | 0.1101 | Product max 20%; | 0 |
| 1 | 34 | 66 | 813.436 | 3.3595 | -5.9318 | 73.6796 | 69.864 | 3.2797 | 0.113 | Product max 20%; | 0 |
| 1 | 35 | 65 | 814.44 | 3.3747 | -5.7064 | 73.93 | 69.66 | 3.3439 | 0.1159 | Product max 20%; | 0 |
| 1 | 36 | 64 | 815.444 | 3.3901 | -5.4832 | 74.1846 | 69.456 | 3.4079 | 0.1187 | Product max 20%; | 0 |
| 1 | 37 | 63 | 816.448 | 3.4054 | -5.262 | 74.4436 | 69.252 | 3.4717 | 0.1216 | Product max 20%; | 0 |
| 1 | 38 | 62 | 817.452 | 3.4209 | -5.0428 | 74.7072 | 69.048 | 3.5354 | 0.1245 | Product max 20%; | 0 |
| 1 | 39 | 61 | 818.456 | 3.4364 | -4.8255 | 74.9754 | 68.844 | 3.5989 | 0.1274 | Product max 20%; | 0 |
| 1 | 40 | 60 | 819.46 | 3.452 | -4.6102 | 75.2485 | 68.64 | 3.6623 | 0.1302 | Product max 20%; | 0 |
| 1 | 41 | 59 | 820.464 | 3.4677 | -4.3969 | 75.5265 | 68.436 | 3.7255 | 0.1331 | Product max 20%; | 0 |
| 1 | 42 | 58 | 821.468 | 3.4834 | -4.1853 | 75.8098 | 68.232 | 3.7886 | 0.1359 | Product max 20%; | 0 |
| 1 | 43 | 57 | 822.472 | 3.4993 | -3.9756 | 76.0984 | 68.028 | 3.8515 | 0.1388 | Product max 20%; Cloud point; | 0 |
| 1 | 44 | 56 | 823.476 | 3.5151 | -3.7678 | 76.3927 | 67.824 | 3.9143 | 0.1416 | Product max 20%; Cloud point; | 0 |
| 1 | 45 | 55 | 824.48 | 3.5311 | -3.5617 | 76.6926 | 67.62 | 3.9769 | 0.1444 | Product max 20%; Cloud point; | 0 |
| 1 | 46 | 54 | 825.484 | 3.5471 | -3.3573 | 76.9986 | 67.416 | 4.0393 | 0.1473 | Product max 20%; Cloud point; | 0 |
| 1 | 47 | 53 | 826.488 | 3.5632 | -3.1546 | 77.3109 | 67.212 | 4.1016 | 0.1501 | Product max 20%; Cloud point; | 0 |
| 1 | 48 | 52 | 827.492 | 3.5794 | -2.9537 | 77.6296 | 67.008 | 4.1638 | 0.1529 | Product max 20%; Cloud point; | 0 |
| 1 | 49 | 51 | 828.496 | 3.5957 | -2.7544 | 77.955 | 66.804 | 4.2258 | 0.1557 | Product max 20%; Cloud point; | 0 |
| 1 | 50 | 50 | 829.5 | 3.612 | -2.5567 | 78.2875 | 66.6 | 4.2876 | 0.1585 | Product max 20%; Cloud point; | 0 |
| 1 | 51 | 49 | 830.504 | 3.6284 | -2.3606 | 78.6273 | 66.396 | 4.3493 | 0.1613 | Product max 20%; Cloud point; | 0 |
| 1 | 52 | 48 | 831.508 | 3.6448 | -2.1661 | 78.9747 | 66.192 | 4.4109 | 0.164 | Product max 20%; Cloud point; | 0 |
| 1 | 53 | 47 | 832.512 | 3.6614 | -1.9732 | 79.3301 | 65.988 | 4.4723 | 0.1668 | Product max 20%; Cloud point; | 0 |
| 1 | 54 | 46 | 833.516 | 3.678 | -1.7818 | 79.6938 | 65.784 | 4.5335 | 0.1696 | Product max 20%; Cloud point; | 0 |
| 1 | 55 | 45 | 834.52 | 3.6947 | -1.5919 | 80.0662 | 65.58 | 4.5946 | 0.1723 | Product max 20%; Cloud point; | 0 |
| 1 | 56 | 44 | 835.524 | 3.7115 | -1.4035 | 80.4477 | 65.376 | 4.6556 | 0.1751 | Product max 20%; Cloud point; | 0 |
| 1 | 57 | 43 | 836.528 | 3.7283 | -1.2165 | 80.8387 | 65.172 | 4.7164 | 0.1778 | Product max 20%; Cloud point; | 0 |

… (4,083 more rows in the original file)
