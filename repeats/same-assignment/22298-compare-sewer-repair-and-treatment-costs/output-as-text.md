# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Marlbrook\_Task\_4\_Cost\_Effectiveness.xlsx

[Open the file](output/Marlbrook_Task_4_Cost_Effectiveness.xlsx) · Excel workbook, 112 KB

**Sheet: Basis and notes**

| Marlbrook Task 4: cost-effectiveness analysis |   |
|---|---|
| Town of Marlbrook, Virginia, Department of Utilities. Fall Line Sewer Services, Inc. Contract 2024-118, Task Order 7. September 2026. |   |
| Where things are |   |
| Inputs | Discount rate, unit prices, percentages, operating cost and basin data. Change the yellow cells; all four tables follow, including the ranking and the sentences on Table 4-4. |
| Tables 4-1 to 4-4 | The scope deliverables. Table 4-4 prints on one letter page. |
| Storm results, Dry days, Dry-day hydrographs | Results brought in from the hourly record. Metered volumes, dry-day volumes, hourly peaks, nightly minimums and daily means are fixed values. Everything built on them is live. |
| Rehab list | Rev 2 as issued. Table 4-2 counts from it. |
| Choices made where the scope leaves room |   |
| Dry days | 34 days qualify. March 10 and 11 are also left out for SB-03 and SB-05, because FM-05 was down for part or all of them, which leaves 32. Keeping the nine good hours of March 10 would change GWI by less than 0.2 percent. |
| Storm 3 | Not used for SB-05 (metered by FM-05) or SB-03 (FM-03 less FM-04 and FM-05). All other sub-basins use nine storms. |
| Storm window | The hour of first rain through the 24th hour after the hour of last rain. Hours where storm flow dips below the dry-day average are kept as negatives. |
| Average dry-day flow | Mean of all dry days used, 28 weekdays and 6 weekend days (26 and 6 for SB-03 and SB-05). |
| Peak line | Ordinary least squares with an intercept. The largest storm measured was 2.28 in, so the 3.3 in design value is an extrapolation. |
| Unit prices | Piedmont Pipe Renewal, the awarded contractor, on every item, including the few where another bidder was lower. |
| Manhole grouting | Priced per manhole, as bid. The depth shown on the list is not used. |
| Present worth | Savings counted at the end of each year. |
| Read these before relying on the results |   |
| Capacity savings | Most of the avoided cost is WW-14 capacity, valued at \$7.9 million for 3.0 MGD as the scope directs. The Town saves that money only if WW-14 is built smaller by the peak removed. The cost-effective packages together remove less than 3.0 MGD, so WW-14 shrinks but does not go away. |
| Closest calls | As delivered: SB-03 Depot infiltration (ratio 1.16) would drop out if its cost of removal rose about 17 percent, or if the discount rate passed about 9 percent. SB-04 Quarry Hill inflow (0.89) would qualify if its cost fell about 11 percent. No discount rate from 0 to 9 percent changes any of the … |
| Items already fixed | Eight cleanouts are marked DONE and not priced. They were fixed in August, after metering ended, so their small share of the inflow is still in the measured flows and in the removal percentages. |
| Both packages in one sub-basin | Removal percentages add, as scope 4.3 states, so the running totals on Table 4-4 can be summed. |
| Peaks at the plant | In the eight storms with every meter working, the sum of sub-basin peaks is within 4 percent of the peak at the plant, so adding them does not overstate the total by much. |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells with blue figures are inputs. Change them here and every table recalculates. White cells are calculated. |   |   |   |   |   |   |   |
| Economics |   |   |   |   |   |   |   |
| Discount rate, real |   | 0.03 | per year | Scope 4.5a |   |   |   |
| Analysis period |   | 20 | years | Scope 4.5a |   |   |   |
| Present worth factor, uniform annual amount |   | 14.8775 |   | Calculated, year-end amounts |   |   |   |
| WW-14 Stony Run Wet-Weather Improvements, cost |   | 7900000 | \$ | Scope 4.5b |   |   |   |
| WW-14 added peak-hour capacity |   | 3 | MGD | Scope 4.5b |   |   |   |
| Unit cost of peak capacity |   | 2.6333 | \$ per gpd | Calculated |   |   |   |
| Cost-effective at benefit-cost ratio of at least |   | 1 |   | Scope 4.5 |   |   |   |
| I/I quantities |   |   |   |   |   |   |   |
| GWI share of average dry-day nightly minimum |   | 0.88 |   | Scope 4.2c |   |   |   |
| Annual average GWI as share of seasonal high |   | 0.7 |   | Scope 4.2c |   |   |   |
| Average yearly rain in storms of 0.5 in or more |   | 30.2 | in | Scope 4.2e |   |   |   |
| Design storm, 2-year, 24-hour |   | 3.3 | in | Scope 4.2f |   |   |   |
| Gallons per acre-inch of rain |   | 27154.3 | gal | 43,560 sq ft, 7.48052 gal/cu ft |   |   |   |
| Share of I/I removed (Scope 4.3) |   |   |   |   |   |   |   |
| Package |   | GWI removed | RDII removed |   |   |   |   |
| A. Infiltration |   | 0.5 | 0.2 |   |   |   |   |
| B. Inflow |   | 0 | 0.35 |   |   |   |   |
| Additions to bid prices, each applied to the running total (Scope 4.4) |   |   |   |   |   |   |   |
| Increase to 2026 dollars |   | 0.04 |   | Scope 4.4 |   |   |   |
| Mobilization and traffic control |   | 0.08 |   | Scope 4.4 |   |   |   |
| Contingency |   | 0.2 |   | Scope 4.4 |   |   |   |
| Engineering and inspection |   | 0.15 |   | Scope 4.4 |   |   |   |
| Unit prices, IFB 25-07, awarded contractor (Piedmont Pipe Renewal, LLC), 2025 dollars |   |   |   |   |   |   |   |
| Bid item | Description | Unit | Unit price (\$) | Package |   |   |   |
| 1 | CIPP lining, 8-in | LF | 41 | A |   |   |   |
| 2 | CIPP lining, 10-in | LF | 49.5 | A |   |   |   |
| 3 | CIPP lining, 12-in | LF | 63 | A |   |   |   |
| 4 | CIPP lining, 15-in | LF | 82 | A |   |   |   |
| 5 | Reinstate active lateral after lining | EA | 145 | A |   |   |   |
| 6 | Heavy cleaning and root removal, any dia. | LF | 5.75 | A |   |   |   |
| 7 | Point repair, open cut, 8- and 10-in | EA | 8200 | A |   |   |   |
| 8 | Point repair, open cut, 12- and 15-in | EA | 11800 | A |   |   |   |
| 9 | Manhole lining, cementitious | VF | 172 | A |   |   |   |
| 10 | Manhole chemical grout | EA | 890 | A |   |   |   |
| 11 | Manhole frame and cover, replace | EA | 1180 | B |   |   |   |
| 12 | Manhole inflow insert | EA | 115 | B |   |   |   |
| 13 | Manhole chimney seal | EA | 495 | B |   |   |   |
| 14 | Lateral liner with T connection | EA | 4650 | A |   |   |   |
| 15 | Cleanout cap/riser, replace | EA | 180 | B |   |   |   |
| 16 | Downspout disconnect, with splash block | EA | 390 | B |   |   |   |
| 17 | Area drain disconnect, reroute to daylight | EA | 4250 | B |   |   |   |
| 18 | Sump pump discharge, redirect outside | EA | 2350 | B |   |   |   |
| 19 | Storm cross-connection, remove and tie to storm | EA | 21500 | B |   |   |   |
| Stony Run operating cost that moves with flow, FY2026 actuals |   |   |   |   |   |   |   |
| Account | Description | FY26 actual (\$) | Share that moves with flow | Moves with flow (\$) |   |   |   |
| 5110 | Salaries and wages, plant (9 FTE) | 612480 | 0 | 0 |   |   |   |
| 5120 | Benefits | 238867 | 0 | 0 |   |   |   |
| 5310 | Electric power, WWTP | 268914 | 0.7 | 188240 |   |   |   |
| 5312 | Electric power, pump stations (4) | 71356 | 0.95 | 67788.2 |   |   |   |
| 5410 | Chemicals: alum, hypo, bisulfite, caustic | 203740 | 0.9 | 183366 |   |   |   |
| 5415 | Supplemental carbon | 64205 | 0.5 | 32102.5 |   |   |   |
| 5520 | Biosolids hauling and land application | 221980 | 0.15 | 33297 |   |   |   |
| 5530 | Laboratory, outside | 48310 | 0 | 0 |   |   |   |
| 5610 | Nutrient credit purchase | 38650 | 1 | 38650 |   |   |   |
| 5620 | VPDES permit fees | 11425 | 0 | 0 |   |   |   |
| 5710 | Repair and maintenance | 187432 | 0.1 | 18743.2 |   |   |   |
| 5810 | Insurance, vehicles, other | 96218 | 0 | 0 |   |   |   |

… (14 more rows in the original file)

**Sheet: Table 4-1**

| Table 4-1. I/I quantities by sub-basin |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net flow of each sub-basin, meter less meters directly upstream. Record 2/15/2026 to 5/16/2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Sub-basin | Name | Sewered area (ac) | Inch-diameter-miles | Average dry-day flow (gpd) | Average nightly minimum (gpm) | GWI, seasonal high (gpd) | GWI (gpd per in-dia-mi) | R (RDII / rain volume) | Annual RDII volume (MG) | Design peak RDII (gpm) | Design peak RDII (gpd) | Storms used |
| SB-01 | Mill Street | 212 | 44.7405 | 261384 | 93.6912 | 118725 | 2653.64 | 0.0302 | 5.2588 | 826.837 | 1,190,645.01 | 9 |
| SB-02 | Carver Heights | 166 | 30.8598 | 130230 | 38.1029 | 48284 | 1564.62 | 0.0127 | 1.7331 | 246.66 | 355191 | 9 |
| SB-03 | Depot | 188 | 36.875 | 182180 | 68.7719 | 87147.7 | 2363.33 | 0.0188 | 2.8914 | 367.444 | 529120 | 8 |
| SB-04 | Quarry Hill | 241 | 42.7727 | 140209 | 27.5088 | 34859.2 | 814.986 | 0.0071 | 1.4067 | 225.215 | 324309 | 9 |
| SB-05 | Creekside | 153 | 29.3295 | 169215 | 75.2969 | 95416.2 | 3253.25 | 0.0163 | 2.0481 | 233.432 | 336142 | 8 |
| SB-06 | School Street | 176 | 33.8864 | 149840 | 44.0618 | 55835.1 | 1647.71 | 0.0267 | 3.857 | 676.816 | 974616 | 9 |
| SB-07 | Westover Farms | 263 | 38.7083 | 146614 | 26.7353 | 33879 | 875.237 | 0.0049 | 1.0573 | 154.75 | 222840 | 9 |
| SB-08 | Tannery Branch | 131 | 24.0644 | 122074 | 47.4029 | 60069 | 2496.18 | 0.025 | 2.688 | 382.154 | 550302 | 9 |
| Total |   | 1530 | 281.237 | 1,301,746.24 | 421.572 | 534216 | 1899.52 | 0.0167 | 20.9404 | 3113.31 | 4,483,164.45 |   |
| GWI = groundwater infiltration. RDII = rainfall-derived infiltration and inflow. MG = million gallons. |   |   |   |   |   |   |   |   |   |   |   |   |
| Storm 3 (March 12) is not used for SB-03 or SB-05. Both need meter FM-05, which was out of service. SB-01 keeps all nine storms because its net flow uses FM-01, FM-02 and FM-03 only. |   |   |   |   |   |   |   |   |   |   |   |   |
| R and annual RDII in the total row are area-weighted. The total design peak adds sub-basin peaks, which fall within about two hours of each other. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Table 4-2**

| Table 4-2. Cost of removal by sub-basin and package |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantities are counted from the Rehab list sheet, DONE rows excluded. Unit prices and percentages are on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | QUANTITIES | Unit | Unit price (\$) | SB-01 Mill Street | SB-02 Carver Heights | SB-03 Depot | SB-04 Quarry Hill | SB-05 Creekside | SB-06 School Street | SB-07 Westover Farms | SB-08 Tannery Branch | Total | Counted from the rehab list as |
| A. Infiltration package |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | CIPP lining, 8-in | LF | 41 | 5438.7 | 6118.6 | 3509.5 | 3469.7 | 2212.6 | 7762.5 | 2535 | 2617 | 33663.6 | Main, 8-in, length |
| 2 | CIPP lining, 10-in | LF | 49.5 | 820.8 | 920.2 | 514.8 | 339.9 | 997.2 | 985.1 | 180.9 | 705.2 | 5464.1 | Main, 10-in, length |
| 3 | CIPP lining, 12-in | LF | 63 | 516 | 0 | 887.3 | 0 | 0 | 982.1 | 0 | 0 | 2385.4 | Main, 12-in, length |
| 4 | CIPP lining, 15-in | LF | 82 | 592 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 592 | Main, 15-in, length |
| 5 | Reinstate active lateral after lining | EA | 145 | 120 | 98 | 90 | 76 | 64 | 156 | 49 | 70 | 723 | Taps on lined mains |
| 6 | Heavy cleaning and root removal, any dia. | LF | 5.75 | 2949.1 | 2269.8 | 1613.3 | 0 | 1590.9 | 2140.8 | 0 | 1213.8 | 11777.7 | Length of mains marked Heavy clean = Y |
| 7 | Point repair, open cut, 8- and 10-in | EA | 8200 | 5 | 5 | 2 | 5 | 2 | 7 | 4 | 3 | 33 | Point repairs on 8- and 10-in mains |
| 8 | Point repair, open cut, 12- and 15-in | EA | 11800 | 1 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 5 | Point repairs on 12- and 15-in mains |
| 9 | Manhole lining, cementitious | VF | 172 | 164.4 | 88.8 | 103.2 | 63.5 | 60.7 | 109.1 | 25.4 | 66.7 | 681.8 | Depth of manholes to be lined |
| 10 | Manhole chemical grout | EA | 890 | 6 | 4 | 5 | 8 | 3 | 6 | 8 | 4 | 44 | Qty, "Chemical grout" |
| 14 | Lateral liner with T connection | EA | 4650 | 14 | 9 | 6 | 12 | 3 | 18 | 14 | 6 | 82 | Qty, "Lateral liner with T connection" |
| B. Inflow package |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Manhole frame and cover, replace | EA | 1180 | 9 | 5 | 6 | 2 | 6 | 7 | 1 | 4 | 40 | Qty, "Replace frame and cover" |
| 12 | Manhole inflow insert | EA | 115 | 12 | 7 | 8 | 6 | 9 | 9 | 5 | 5 | 61 | Qty, "Inflow insert" |
| 13 | Manhole chimney seal | EA | 495 | 8 | 6 | 5 | 4 | 4 | 7 | 3 | 4 | 41 | Qty, "Chimney seal" |
| 15 | Cleanout cap/riser, replace | EA | 180 | 9 | 8 | 6 | 7 | 5 | 11 | 6 | 5 | 57 | Qty, "Replace cleanout cap/riser" |
| 16 | Downspout disconnect, with splash block | EA | 390 | 35 | 22 | 15 | 0 | 10 | 20 | 0 | 15 | 117 | Qty, "Disconnect downspout" |
| 17 | Area drain disconnect, reroute to daylight | EA | 4250 | 9 | 9 | 6 | 17 | 5 | 10 | 4 | 7 | 67 | Qty, "Disconnect area drain" |
| 18 | Sump pump discharge, redirect outside | EA | 2350 | 0 | 2 | 0 | 62 | 2 | 0 | 26 | 0 | 92 | Qty, "Redirect sump pump" |
| 19 | Storm cross-connection, remove and tie to storm | EA | 21500 | 2 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 4 | Qty, "Remove storm cross-connection" |
| Item | COST (\$) | Unit | Unit price (\$) | SB-01 Mill Street | SB-02 Carver Heights | SB-03 Depot | SB-04 Quarry Hill | SB-05 Creekside | SB-06 School Street | SB-07 Westover Farms | SB-08 Tannery Branch | Total |   |
| A. Infiltration package |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | CIPP lining, 8-in |   |   | 222987 | 250863 | 143890 | 142258 | 90716.6 | 318262 | 103935 | 107297 | 1,380,207.60 |   |
| 2 | CIPP lining, 10-in |   |   | 40629.6 | 45549.9 | 25482.6 | 16825 | 49361.4 | 48762.4 | 8954.55 | 34907.4 | 270473 |   |
| 3 | CIPP lining, 12-in |   |   | 32508 | 0 | 55899.9 | 0 | 0 | 61872.3 | 0 | 0 | 150280 |   |
| 4 | CIPP lining, 15-in |   |   | 48544 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 48544 |   |
| 5 | Reinstate active lateral after lining |   |   | 17400 | 14210 | 13050 | 11020 | 9280 | 22620 | 7105 | 10150 | 104835 |   |
| 6 | Heavy cleaning and root removal, any dia. |   |   | 16957.3 | 13051.4 | 9276.48 | 0 | 9147.67 | 12309.6 | 0 | 6979.35 | 67721.8 |   |
| 7 | Point repair, open cut, 8- and 10-in |   |   | 41000 | 41000 | 16400 | 41000 | 16400 | 57400 | 32800 | 24600 | 270600 |   |
| 8 | Point repair, open cut, 12- and 15-in |   |   | 11800 | 0 | 23600 | 0 | 0 | 23600 | 0 | 0 | 59000 |   |
| 9 | Manhole lining, cementitious |   |   | 28276.8 | 15273.6 | 17750.4 | 10922 | 10440.4 | 18765.2 | 4368.8 | 11472.4 | 117270 |   |
| 10 | Manhole chemical grout |   |   | 5340 | 3560 | 4450 | 7120 | 2670 | 5340 | 7120 | 3560 | 39160 |   |
| 14 | Lateral liner with T connection |   |   | 65100 | 41850 | 27900 | 55800 | 13950 | 83700 | 65100 | 27900 | 381300 |   |
|   | Subtotal at 2025 bid prices |   |   | 530542 | 425357 | 337699 | 284945 | 201966 | 652632 | 229383 | 226866 | 2,889,391.12 |   |
|   | Increase to 2026 dollars |   | 0.04 | 21221.7 | 17014.3 | 13508 | 11397.8 | 8078.64 | 26105.3 | 9175.33 | 9074.65 | 115576 |   |
|   | Mobilization and traffic control |   | 0.08 | 44141.1 | 35389.7 | 28096.5 | 23707.4 | 16803.6 | 54299 | 19084.7 | 18875.3 | 240397 |   |
|   | Contingency |   | 0.2 | 119181 | 95552.3 | 75860.7 | 64010 | 45369.7 | 146607 | 51528.7 | 50963.2 | 649073 |   |
|   | Engineering and inspection |   | 0.15 | 107263 | 85997.1 | 68274.6 | 57609 | 40832.7 | 131947 | 46375.8 | 45866.9 | 584166 |   |
|   | Total project cost, 2026 dollars |   |   | 822349 | 659311 | 523439 | 441669 | 313051 | 1,011,590.12 | 355548 | 351646 | 4,478,602.47 |   |
| B. Inflow package |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Manhole frame and cover, replace |   |   | 10620 | 5900 | 7080 | 2360 | 7080 | 8260 | 1180 | 4720 | 47200 |   |
| 12 | Manhole inflow insert |   |   | 1380 | 805 | 920 | 690 | 1035 | 1035 | 575 | 575 | 7015 |   |
| 13 | Manhole chimney seal |   |   | 3960 | 2970 | 2475 | 1980 | 1980 | 3465 | 1485 | 1980 | 20295 |   |
| 15 | Cleanout cap/riser, replace |   |   | 1620 | 1440 | 1080 | 1260 | 900 | 1980 | 1080 | 900 | 10260 |   |
| 16 | Downspout disconnect, with splash block |   |   | 13650 | 8580 | 5850 | 0 | 3900 | 7800 | 0 | 5850 | 45630 |   |
| 17 | Area drain disconnect, reroute to daylight |   |   | 38250 | 38250 | 25500 | 72250 | 21250 | 42500 | 17000 | 29750 | 284750 |   |
| 18 | Sump pump discharge, redirect outside |   |   | 0 | 4700 | 0 | 145700 | 4700 | 0 | 61100 | 0 | 216200 |   |
| 19 | Storm cross-connection, remove and tie to storm |   |   | 43000 | 0 | 21500 | 0 | 0 | 21500 | 0 | 0 | 86000 |   |
|   | Subtotal at 2025 bid prices |   |   | 112480 | 62645 | 64405 | 224240 | 40845 | 86540 | 82420 | 43775 | 717350 |   |
|   | Increase to 2026 dollars |   | 0.04 | 4499.2 | 2505.8 | 2576.2 | 8969.6 | 1633.8 | 3461.6 | 3296.8 | 1751 | 28694 |   |
|   | Mobilization and traffic control |   | 0.08 | 9358.34 | 5212.06 | 5358.5 | 18656.8 | 3398.3 | 7200.13 | 6857.34 | 3642.08 | 59683.5 |   |
|   | Contingency |   | 0.2 | 25267.5 | 14072.6 | 14467.9 | 50373.3 | 9175.42 | 19440.3 | 18514.8 | 9833.62 | 161146 |   |
|   | Engineering and inspection |   | 0.15 | 22740.8 | 12665.3 | 13021.1 | 45335.9 | 8257.88 | 17496.3 | 16663.3 | 8850.25 | 145031 |   |
|   | Total project cost, 2026 dollars |   |   | 174346 | 97100.8 | 99828.8 | 347576 | 63310.4 | 134138 | 127752 | 67852 | 1,111,903.98 |   |
| Both packages |   |   |   | 996695 | 756412 | 623267 | 789245 | 376361 | 1,145,728.50 | 483300 | 419498 | 5,590,506.45 |   |

**Sheet: Table 4-3**

| Table 4-3. Cost-effectiveness, all 16 packages |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each package judged on its own. Avoided cost is present worth. 2026 dollars; FY2026 operating cost held constant. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Annual volume removed (MG) |   |   | Peak removed (gpd) |   |   | Avoided cost (\$) |   |   |   |   |   |   |
| Sub-basin | Name | Package | GWI | RDII | Total | GWI | RDII | Total | Operating, per year | Operating, present worth | Capacity | Total avoided | Cost of removal (\$) | Net benefit (\$) | Benefit-cost ratio |
| SB-01 | Mill Street | Infiltration | 15.1672 | 1.0518 | 16.2189 | 59362.7 | 238129 | 297492 | 20141.5 | 299655 | 783395 | 1,083,050.12 | 822349 | 260701 | 1.317 |
| SB-01 | Mill Street | Inflow | 0 | 1.8406 | 1.8406 | 0 | 416726 | 416726 | 2285.74 | 34006.1 | 1,097,377.81 | 1,131,383.89 | 174346 | 957038 | 6.4893 |
| SB-02 | Carver Heights | Infiltration | 6.1683 | 0.3466 | 6.5149 | 24142 | 71038.2 | 95180.2 | 8090.55 | 120367 | 250641 | 371008 | 659311 | -288303 | 0.5627 |
| SB-02 | Carver Heights | Inflow | 0 | 0.6066 | 0.6066 | 0 | 124317 | 124317 | 753.276 | 11206.8 | 327367 | 338574 | 97100.8 | 241474 | 3.4868 |
| SB-03 | Depot | Infiltration | 11.1331 | 0.5783 | 11.7114 | 43573.9 | 105824 | 149398 | 14543.8 | 216376 | 393414 | 609790 | 523439 | 86351.3 | 1.165 |
| SB-03 | Depot | Inflow | 0 | 1.012 | 1.012 | 0 | 185192 | 185192 | 1256.75 | 18697.3 | 487672 | 506370 | 99828.8 | 406541 | 5.0724 |
| SB-04 | Quarry Hill | Infiltration | 4.4533 | 0.2813 | 4.7346 | 17429.6 | 64861.8 | 82291.4 | 5879.68 | 87474.8 | 216701 | 304176 | 441669 | -137493 | 0.6887 |
| SB-04 | Quarry Hill | Inflow | 0 | 0.4924 | 0.4924 | 0 | 113508 | 113508 | 611.427 | 9096.49 | 298905 | 308001 | 347576 | -39574.2 | 0.8861 |
| SB-05 | Creekside | Infiltration | 12.1894 | 0.4096 | 12.599 | 47708.1 | 67228.4 | 114936 | 15646.1 | 232775 | 302666 | 535441 | 313051 | 222391 | 1.7104 |
| SB-05 | Creekside | Inflow | 0 | 0.7168 | 0.7168 | 0 | 117650 | 117650 | 890.191 | 13243.8 | 309811 | 323055 | 63310.4 | 259744 | 5.1027 |
| SB-06 | School Street | Infiltration | 7.1329 | 0.7714 | 7.9043 | 27917.5 | 194923 | 222841 | 9816 | 146037 | 586814 | 732851 | 1,011,590.12 | -278739 | 0.7245 |
| SB-06 | School Street | Inflow | 0 | 1.3499 | 1.3499 | 0 | 341115 | 341115 | 1676.42 | 24940.9 | 898271 | 923212 | 134138 | 789073 | 6.8825 |
| SB-07 | Westover Farms | Infiltration | 4.328 | 0.2115 | 4.5395 | 16939.5 | 44568 | 61507.5 | 5637.39 | 83870.1 | 161970 | 245840 | 355548 | -109708 | 0.6914 |
| SB-07 | Westover Farms | Inflow | 0 | 0.3701 | 0.3701 | 0 | 77994.1 | 77994.1 | 459.554 | 6837 | 205384 | 212221 | 127752 | 84469 | 1.6612 |
| SB-08 | Tannery Branch | Infiltration | 7.6738 | 0.5376 | 8.2114 | 30034.5 | 110060 | 140095 | 10197.4 | 151711 | 368917 | 520628 | 351646 | 168982 | 1.4805 |
| SB-08 | Tannery Branch | Inflow | 0 | 0.9408 | 0.9408 | 0 | 192606 | 192606 | 1168.35 | 17382 | 507195 | 524577 | 67852 | 456725 | 7.7312 |
| Cost-effective packages |   |   | 46.1635 | 9.4141 | 55.5776 | 180679 | 1,976,841.14 | 2,157,520.33 | 69019.2 | 1,026,831.01 | 5,681,470.21 | 6,708,301.21 | 2,774,813.11 | 3,933,488.11 | 2.4176 |
| Other packages |   |   | 22.0825 | 2.1032 | 24.1857 | 86428.6 | 488899 | 575328 | 30035 | 446846 | 1,515,030.23 | 1,961,875.83 | 2,815,693.34 | -853818 | 0.6968 |

… (more columns in the original file)

**Sheet: Table 4-4**

| Marlbrook sewers: where fixing costs less than pumping and treating |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Table 4-4. Work packages ranked by benefit-cost ratio. Town of Marlbrook, Virginia, September 2026 |   |   |   |   |   |   |   |   |   |
| What to do |   | Do the inflow work (keeping rainwater out) in Mill Street, Carver Heights, Depot, Creekside, School Street, Westover Farms and Tannery Branch, and the infiltration work (sealing out groundwater) in Mill Street, Depot, Creekside and Tannery Branch. |   |   |   |   |   |   |   |
| What it costs |   | This work costs about \$2.77 million in 2026 dollars. Over 20 years it should save the Town about \$6.71 million: \$5.68 million from a smaller treatment plant expansion and \$1.03 million in pumping and treatment. |   |   |   |   |   |   |   |
| What to leave alone |   | Leave alone the infiltration work in Carver Heights, Quarry Hill, School Street and Westover Farms, and the inflow work in Quarry Hill. There, fixing the sewers costs more than handling the extra water. |   |   |   |   |   |   |   |
| Rank | Sub-basin | Work package | Project cost (\$) | Avoided cost (\$) | Benefit-cost ratio | Net benefit (\$) | Peak I/I removed (gal/day) | Running total, project cost (\$) | Running total, peak I/I removed (gal/day) |
| 1 | SB-08 Tannery Branch | Inflow | 67852 | 524577 | 7.7312 | 456725 | 192606 | 67852 | 192606 |
| 2 | SB-06 School Street | Inflow | 134138 | 923212 | 6.8825 | 789073 | 341115 | 201990 | 533721 |
| 3 | SB-01 Mill Street | Inflow | 174346 | 1,131,383.89 | 6.4893 | 957038 | 416726 | 376336 | 950447 |
| 4 | SB-05 Creekside | Inflow | 63310.4 | 323055 | 5.1027 | 259744 | 117650 | 439647 | 1,068,096.54 |
| 5 | SB-03 Depot | Inflow | 99828.8 | 506370 | 5.0724 | 406541 | 185192 | 539475 | 1,253,288.54 |
| 6 | SB-02 Carver Heights | Inflow | 97100.8 | 338574 | 3.4868 | 241474 | 124317 | 636576 | 1,377,605.31 |
| 7 | SB-05 Creekside | Infiltration | 313051 | 535441 | 1.7104 | 222391 | 114936 | 949627 | 1,492,541.80 |
| 8 | SB-07 Westover Farms | Inflow | 127752 | 212221 | 1.6612 | 84469 | 77994.1 | 1,077,379.04 | 1,570,535.86 |
| 9 | SB-08 Tannery Branch | Infiltration | 351646 | 520628 | 1.4805 | 168982 | 140095 | 1,429,025.20 | 1,710,630.74 |
| 10 | SB-01 Mill Street | Infiltration | 822349 | 1,083,050.12 | 1.317 | 260701 | 297492 | 2,251,374.45 | 2,008,122.47 |
| 11 | SB-03 Depot | Infiltration | 523439 | 609790 | 1.165 | 86351.3 | 149398 | 2,774,813.11 | 2,157,520.33 |
| 0 | Below this line: | leave alone | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | SB-04 Quarry Hill | Inflow | 347576 | 308001 | 0.8861 | -39574.2 | 113508 | 0 | 0 |
| 13 | SB-06 School Street | Infiltration | 1,011,590.12 | 732851 | 0.7245 | -278739 | 222841 | 0 | 0 |
| 14 | SB-07 Westover Farms | Infiltration | 355548 | 245840 | 0.6914 | -109708 | 61507.5 | 0 | 0 |
| 15 | SB-04 Quarry Hill | Infiltration | 441669 | 304176 | 0.6887 | -137493 | 82291.4 | 0 | 0 |
| 16 | SB-02 Carver Heights | Infiltration | 659311 | 371008 | 0.5627 | -288303 | 95180.2 | 0 | 0 |
| Inflow work: manhole covers and seals, cleanouts, and disconnecting downspouts, yard drains, sump pumps and storm drains. Infiltration work: lining and repairing leaking mains, manholes and house laterals. |   |   |   |   |   |   |   |   |   |
| Benefit-cost ratio: dollars avoided for each dollar spent; 1.0 is break-even. I/I: infiltration and inflow, the extra water. Costs are 2026 dollars and include work on private property, whoever pays for it. |   |   |   |   |   |   |   |   |   |
| The plant savings depend on building the Stony Run expansion (project WW-14) smaller to match the peak flow removed. |   |   |   |   |   |   |   |   |   |

**Sheet: Storm results**

| Storm-by-storm results |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Net sub-basin flow, hour by hour. Storm window runs from the first hour of rain to 24 hours after the last. "No data" = FM-05 out of service, storm not used for that sub-basin. |   |   |   |   |   |   |   |   |   |   |
| Storm | Storm 1 | Storm 2 | Storm 3 | Storm 4 | Storm 5 | Storm 6 | Storm 7 | Storm 8 | Storm 9 |   |
| First hour of rain | 2026-02-20 05:00 | 2026-02-27 21:00 | 2026-03-12 14:00 | 2026-03-20 18:00 | 2026-03-30 03:00 | 2026-04-09 16:00 | 2026-04-17 11:00 | 2026-04-28 20:00 | 2026-05-08 15:00 |   |
| Last hour of rain | 2026-02-20 14:00 | 2026-02-28 08:00 | 2026-03-12 20:00 | 2026-03-21 08:00 | 2026-03-30 10:00 | 2026-04-10 01:00 | 2026-04-17 16:00 | 2026-04-29 08:00 | 2026-05-08 20:00 |   |
| Total rain (in) | 0.92 | 1.34 | 0.61 | 2.28 | 0.78 | 1.12 | 0.55 | 1.71 | 0.66 |   |
| Peak hour (in) | 0.19 | 0.24 | 0.17 | 0.38 | 0.2 | 0.24 | 0.18 | 0.3 | 0.21 |   |
| Hours in storm window | 34 | 36 | 31 | 39 | 32 | 34 | 30 | 37 | 30 |   |
| Metered flow in storm window (gal) | Storm 1 | Storm 2 | Storm 3 | Storm 4 | Storm 5 | Storm 6 | Storm 7 | Storm 8 | Storm 9 |   |
| SB-01 Mill Street | 562890 | 599172 | 452160 | 815322 | 481494 | 555942 | 413796 | 682314 | 434268 |   |
| SB-02 Carver Heights | 248910 | 268164 | 209052 | 345660 | 214272 | 249492 | 196500 | 285282 | 209472 |   |
| SB-03 Depot | 365136 | 397788 | No data | 514938 | 313170 | 359550 | 281058 | 429606 | 302310 |   |
| SB-04 Quarry Hill | 256674 | 261948 | 215400 | 335838 | 220074 | 248874 | 205674 | 284574 | 218640 |   |
| SB-05 Creekside | 319668 | 343626 | No data | 428328 | 272406 | 309210 | 248112 | 371802 | 259332 |   |
| SB-06 School Street | 339036 | 379956 | 280260 | 525312 | 295722 | 357066 | 251046 | 442014 | 271560 |   |
| SB-07 Westover Farms | 257106 | 254736 | 219798 | 314394 | 216600 | 247554 | 211722 | 272196 | 220656 |   |
| SB-08 Tannery Branch | 267726 | 302220 | 214812 | 406668 | 230658 | 267756 | 198978 | 335334 | 211794 |   |
| Average dry-day flow, same hours (gal) | Storm 1 | Storm 2 | Storm 3 | Storm 4 | Storm 5 | Storm 6 | Storm 7 | Storm 8 | Storm 9 |   |
| SB-01 Mill Street | 379220 | 353078 | 353947 | 395242 | 349721 | 379415 | 328055 | 391402 | 331166 |   |
| SB-02 Carver Heights | 194125 | 185957 | 174580 | 207491 | 171013 | 186846 | 169799 | 190211 | 174640 |   |
| SB-03 Depot | 268600 | 262386 | No data | 290853 | 240096 | 260773 | 235145 | 269542 | 240013 |   |
| SB-04 Quarry Hill | 211377 | 197436 | 189699 | 221972 | 183476 | 201823 | 184560 | 202034 | 190917 |   |
| SB-05 Creekside | 247185 | 245141 | No data | 270506 | 223722 | 241702 | 216668 | 252433 | 220361 |   |
| SB-06 School Street | 218965 | 198870 | 204762 | 224253 | 200279 | 218594 | 188941 | 222802 | 191201 |   |
| SB-07 Westover Farms | 221615 | 206122 | 198555 | 231953 | 191832 | 211112 | 193398 | 210921 | 200206 |   |
| SB-08 Tannery Branch | 179790 | 176277 | 162264 | 195311 | 160945 | 174697 | 157487 | 180760 | 161011 |   |
| RDII volume (gal) | Storm 1 | Storm 2 | Storm 3 | Storm 4 | Storm 5 | Storm 6 | Storm 7 | Storm 8 | Storm 9 | Total, usable storms |
| SB-01 Mill Street | 183670 | 246094 | 98213.1 | 420080 | 131773 | 176527 | 85741.2 | 290912 | 103102 | 1,736,110.60 |
| SB-02 Carver Heights | 54785.4 | 82207.3 | 34472.1 | 138169 | 43258.7 | 62645.6 | 26700.8 | 95071.1 | 34832.2 | 572142 |
| SB-03 Depot | 96535.9 | 135402 | No data | 224085 | 73074 | 98776.7 | 45913.1 | 160064 | 62296.9 | 896148 |
| SB-04 Quarry Hill | 45296.8 | 64512.5 | 25700.6 | 113866 | 36598.1 | 47051.1 | 21114.2 | 82540.5 | 27722.8 | 464403 |
| SB-05 Creekside | 72483 | 98485.2 | No data | 157822 | 48684.2 | 67507.9 | 31444.4 | 119369 | 38970.6 | 634766 |
| SB-06 School Street | 120071 | 181086 | 75497.8 | 301059 | 95442.9 | 138472 | 62105.2 | 219212 | 80358.9 | 1,273,305.60 |
| SB-07 Westover Farms | 35491.1 | 48614.3 | 21243.4 | 82441.2 | 24767.8 | 36441.9 | 18324.5 | 61275 | 20449.8 | 349049 |
| SB-08 Tannery Branch | 87935.7 | 125943 | 52548.2 | 211357 | 69713.1 | 93059.2 | 41491.1 | 154574 | 50782.6 | 887405 |
| Share of rain entering the sewer (RDII volume / rain volume) | Storm 1 | Storm 2 | Storm 3 | Storm 4 | Storm 5 | Storm 6 | Storm 7 | Storm 8 | Storm 9 | R, all usable storms |
| SB-01 Mill Street | 0.0347 | 0.0319 | 0.028 | 0.032 | 0.0293 | 0.0274 | 0.0271 | 0.0296 | 0.0271 | 0.0302 |
| SB-02 Carver Heights | 0.0132 | 0.0136 | 0.0125 | 0.0134 | 0.0123 | 0.0124 | 0.0108 | 0.0123 | 0.0117 | 0.0127 |
| SB-03 Depot | 0.0206 | 0.0198 | No data | 0.0193 | 0.0184 | 0.0173 | 0.0164 | 0.0183 | 0.0185 | 0.0188 |
| SB-04 Quarry Hill | 0.0075 | 0.0074 | 0.0064 | 0.0076 | 0.0072 | 0.0064 | 0.0059 | 0.0074 | 0.0064 | 0.0071 |
| SB-05 Creekside | 0.019 | 0.0177 | No data | 0.0167 | 0.015 | 0.0145 | 0.0138 | 0.0168 | 0.0142 | 0.0163 |
| SB-06 School Street | 0.0273 | 0.0283 | 0.0259 | 0.0276 | 0.0256 | 0.0259 | 0.0236 | 0.0268 | 0.0255 | 0.0267 |
| SB-07 Westover Farms | 0.0054 | 0.0051 | 0.0049 | 0.0051 | 0.0044 | 0.0046 | 0.0047 | 0.005 | 0.0043 | 0.0049 |
| SB-08 Tannery Branch | 0.0269 | 0.0264 | 0.0242 | 0.0261 | 0.0251 | 0.0234 | 0.0212 | 0.0254 | 0.0216 | 0.025 |
| Peak-hour RDII (gpm) | Storm 1 | Storm 2 | Storm 3 | Storm 4 | Storm 5 | Storm 6 | Storm 7 | Storm 8 | Storm 9 |   |
| SB-01 Mill Street | 315.139 | 374.25 | 206.254 | 608.58 | 265.118 | 313.082 | 199.518 | 451.286 | 235.254 |   |
| SB-02 Carver Heights | 81.461 | 111.7 | 61.529 | 177.88 | 76.114 | 97.664 | 52.289 | 131.211 | 62.429 |   |
| SB-03 Depot | 132.396 | 173.2 | No data | 263.58 | 120.915 | 137.827 | 81.508 | 207.485 | 103.573 |   |
| SB-04 Quarry Hill | 73.154 | 99.45 | 54.379 | 164.16 | 77.45 | 80.518 | 48.321 | 124.4 | 64.729 |   |
| SB-05 Creekside | 78.338 | 104.883 | No data | 161.217 | 63.946 | 79.696 | 43.392 | 127.677 | 51.923 |   |
| SB-06 School Street | 230.871 | 311.617 | 184.036 | 489.98 | 213.561 | 276.268 | 162.654 | 389.179 | 210.736 |   |
| SB-07 Westover Farms | 53.829 | 70.783 | 37.225 | 109.833 | 45.614 | 58.421 | 37.254 | 87.264 | 39.393 |   |
| SB-08 Tannery Branch | 131.493 | 168.983 | 92.725 | 270.82 | 119.386 | 142.761 | 82.761 | 214.014 | 92.089 |   |
| Hour of peak RDII (hour beginning) | Storm 1 | Storm 2 | Storm 3 | Storm 4 | Storm 5 | Storm 6 | Storm 7 | Storm 8 | Storm 9 |   |
| SB-01 Mill Street | 2026-02-20 11:00 | 2026-02-28 04:00 | 2026-03-12 18:00 | 2026-03-21 02:00 | 2026-03-30 09:00 | 2026-04-09 22:00 | 2026-04-17 15:00 | 2026-04-29 03:00 | 2026-05-08 18:00 |   |
| SB-02 Carver Heights | 2026-02-20 11:00 | 2026-02-28 04:00 | 2026-03-12 19:00 | 2026-03-21 02:00 | 2026-03-30 08:00 | 2026-04-09 22:00 | 2026-04-17 15:00 | 2026-04-29 03:00 | 2026-05-08 19:00 |   |
| SB-03 Depot | 2026-02-20 12:00 | 2026-02-28 05:00 | No data | 2026-03-21 02:00 | 2026-03-30 08:00 | 2026-04-09 22:00 | 2026-04-17 15:00 | 2026-04-29 04:00 | 2026-05-08 18:00 |   |
| SB-04 Quarry Hill | 2026-02-20 10:00 | 2026-02-28 04:00 | 2026-03-12 19:00 | 2026-03-21 02:00 | 2026-03-30 08:00 | 2026-04-09 21:00 | 2026-04-17 15:00 | 2026-04-29 03:00 | 2026-05-08 18:00 |   |
| SB-05 Creekside | 2026-02-20 11:00 | 2026-02-28 06:00 | No data | 2026-03-21 04:00 | 2026-03-30 09:00 | 2026-04-09 22:00 | 2026-04-17 15:00 | 2026-04-29 05:00 | 2026-05-08 19:00 |   |
| SB-06 School Street | 2026-02-20 10:00 | 2026-02-28 04:00 | 2026-03-12 18:00 | 2026-03-21 02:00 | 2026-03-30 08:00 | 2026-04-09 21:00 | 2026-04-17 15:00 | 2026-04-29 03:00 | 2026-05-08 18:00 |   |

… (11 more rows in the original file)

**Sheet: Dry days**

| Dry days: nightly minimum and daily mean, net sub-basin flow (gpm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dry day = no more than 0.05 in that day and no more than 0.10 in over the three days before; first three days of record not used. Nightly minimum = lowest hour beginning 00:00 through 05:00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Nightly minimum (gpm) |   |   |   |   |   |   |   | Daily mean (gpm) |   |   |   |   |   |
| Date | Day type | SB-01 | SB-02 | SB-03 | SB-04 | SB-05 | SB-06 | SB-07 | SB-08 | SB-01 | SB-02 | SB-03 | SB-04 | SB-05 | SB-06 |
| 2026-02-18 | Weekday | 98.3 | 38.6 | 71.3 | 27.9 | 78.2 | 46 | 26.4 | 49 | 186.929 | 90.9083 | 128.062 | 96.9917 | 119.125 | 106.117 |
| 2026-02-19 | Weekday | 96.5 | 37.9 | 67.7 | 26.9 | 76.9 | 44.1 | 25.8 | 47.7 | 183.229 | 90.275 | 127.171 | 96.5375 | 119.271 | 105.479 |
| 2026-02-24 | Weekday | 95.3 | 38.4 | 68 | 27.2 | 77.4 | 44.2 | 26.4 | 48.3 | 186.642 | 90.6708 | 127.817 | 95.7875 | 119.033 | 106.358 |
| 2026-02-25 | Weekday | 93.9 | 38.7 | 70.7 | 27.3 | 76.3 | 44.7 | 26.9 | 47.9 | 184.804 | 90.1208 | 127.696 | 97.5167 | 118.929 | 104.829 |
| 2026-02-26 | Weekday | 97.2 | 38.3 | 69.6 | 27.4 | 76.3 | 45.1 | 26.7 | 48.1 | 185.354 | 90.2333 | 127.017 | 97.0792 | 118.796 | 106.767 |
| 2026-03-04 | Weekday | 97.8 | 38.6 | 70.4 | 27.1 | 76.6 | 44.6 | 26.8 | 47.8 | 184.279 | 90.4542 | 126.929 | 96.2208 | 118.338 | 105.513 |
| 2026-03-06 | Weekday | 96.9 | 39.1 | 70.8 | 28.1 | 78.3 | 45 | 26.9 | 49.9 | 185.329 | 90.3333 | 128.396 | 96.9875 | 119.375 | 106.292 |
| 2026-03-07 | Weekend | 96.7 | 39.9 | 71.4 | 29.8 | 77.4 | 44 | 29.2 | 48.7 | 174.004 | 94.1042 | 129.938 | 101.283 | 120.942 | 98.9542 |
| 2026-03-08 | Weekend | 95.2 | 39.6 | 70.8 | 30.3 | 77.5 | 44.2 | 29.8 | 48.8 | 178.674 | 95.5696 | 132.661 | 105.178 | 122.478 | 101.196 |
| 2026-03-09 | Weekday | 95.2 | 38.2 | 68.7 | 27.2 | 76.5 | 43.9 | 27 | 47.6 | 185.029 | 89.8125 | 126.433 | 96.6208 | 118.45 | 105 |
| 2026-03-10 | Weekday | 94.1 | 38.2 | No data | 27.2 | No data | 44.2 | 26 | 47.1 | 183.579 | 90.0583 | No data | 96.6333 | No data | 105.787 |
| 2026-03-11 | Weekday | 91.5 | 37.9 | No data | 27.3 | No data | 45 | 26.2 | 47.4 | 184.846 | 89.8625 | No data | 97.0958 | No data | 106.067 |
| 2026-03-16 | Weekday | 94.4 | 37.7 | 69.5 | 27.1 | 75.7 | 44.4 | 25.9 | 47.1 | 186.425 | 90.1083 | 126.921 | 96.8083 | 118.096 | 106.75 |
| 2026-03-17 | Weekday | 93.9 | 40 | 71.3 | 28.3 | 77 | 45.3 | 26.8 | 50.3 | 187.067 | 90.8125 | 126.946 | 96.7542 | 118.342 | 106.383 |
| 2026-03-18 | Weekday | 94.2 | 37.7 | 68.1 | 26.7 | 74.8 | 43.7 | 26.4 | 47 | 182.692 | 89.7917 | 127.271 | 95.5167 | 116.946 | 104.029 |
| 2026-03-19 | Weekday | 94.2 | 37.6 | 68.9 | 27.1 | 74.4 | 43 | 26.8 | 47.1 | 182.825 | 89.0833 | 125.575 | 96.4042 | 116.254 | 104.754 |
| 2026-03-29 | Weekend | 94.1 | 39 | 68.7 | 29.3 | 74.6 | 43.6 | 28.8 | 47.6 | 171.604 | 93.4542 | 128.954 | 100.796 | 118.892 | 98.1792 |
| 2026-04-04 | Weekend | 98.9 | 41.3 | 71.6 | 30.4 | 77.4 | 46.9 | 29.9 | 50.9 | 172.971 | 93.4458 | 130.162 | 101.842 | 119.833 | 99.4833 |
| 2026-04-05 | Weekend | 92 | 38.4 | 69.9 | 29.5 | 74.4 | 43.4 | 28.1 | 47.5 | 172.192 | 93.4458 | 128.179 | 100.667 | 117.779 | 97.7583 |
| 2026-04-06 | Weekday | 90.2 | 36.9 | 65.8 | 26 | 72.8 | 43.4 | 26.6 | 45.9 | 180.179 | 89.1833 | 124.213 | 96.8333 | 115.192 | 104.225 |
| 2026-04-07 | Weekday | 89.9 | 36.6 | 67.2 | 26.3 | 73.7 | 43.5 | 25.7 | 46.6 | 181.508 | 88.4167 | 123.921 | 95.8125 | 114.6 | 104.496 |
| 2026-04-08 | Weekday | 92.9 | 36.9 | 65.1 | 26.9 | 73 | 42.6 | 26 | 46 | 180.887 | 88.3333 | 124.675 | 96.2542 | 115 | 105.204 |
| 2026-04-13 | Weekday | 92 | 36.7 | 66.6 | 26.7 | 72 | 42.3 | 25.3 | 45.7 | 179.017 | 89.4583 | 124.1 | 96.7417 | 115.183 | 103.696 |
| 2026-04-14 | Weekday | 93 | 36.6 | 65.6 | 27 | 73.1 | 43.4 | 25.4 | 45.9 | 180.196 | 88.9375 | 123.958 | 95.8417 | 115.1 | 104.65 |
| 2026-04-15 | Weekday | 85.5 | 37 | 67.7 | 26.5 | 73.7 | 43.3 | 25.6 | 45.4 | 181.667 | 88.8833 | 124.371 | 96.2292 | 114.767 | 103.612 |
| 2026-04-16 | Weekday | 91.1 | 36.9 | 67.5 | 26.7 | 72.7 | 43.4 | 25.7 | 45.7 | 180.729 | 88.6208 | 123.717 | 95.9625 | 115.412 | 104.221 |
| 2026-04-21 | Weekday | 89 | 36.2 | 66.8 | 27.3 | 73.5 | 43 | 25.6 | 46.8 | 181.9 | 88.25 | 123.3 | 95.9333 | 115.037 | 104.254 |
| 2026-04-26 | Weekend | 91.9 | 39.2 | 70.3 | 30 | 73.9 | 43.8 | 28.6 | 47.1 | 171.625 | 93.0125 | 128.767 | 100.525 | 117.946 | 98.4542 |
| 2026-04-27 | Weekday | 91.2 | 37.5 | 67.2 | 26 | 74.6 | 43.6 | 26.1 | 45.6 | 180.904 | 88.8458 | 124.175 | 95.775 | 116.346 | 104.25 |
| 2026-05-04 | Weekday | 94.3 | 39.1 | 70.4 | 27.6 | 77.5 | 45.9 | 27 | 48.2 | 183.083 | 90.1083 | 126.729 | 95.9833 | 117.621 | 106.383 |
| 2026-05-05 | Weekday | 95.9 | 37.4 | 67.3 | 26.3 | 74.2 | 43.2 | 25.7 | 46.6 | 183.604 | 89.9583 | 123.704 | 96.7042 | 116.892 | 104.675 |
| 2026-05-06 | Weekday | 90.4 | 37.5 | 69.3 | 26.8 | 74.8 | 42.8 | 26.6 | 46.6 | 183.008 | 89.975 | 124.921 | 96.2958 | 116.458 | 103.975 |
| 2026-05-07 | Weekday | 93.4 | 37.6 | 67.5 | 26.3 | 74.9 | 44.2 | 25.8 | 46.9 | 181.917 | 89.9667 | 126.412 | 96.675 | 116.571 | 104.717 |
| 2026-05-12 | Weekday | 94.5 | 38.3 | 69 | 26.8 | 75.4 | 44.4 | 26.5 | 46.9 | 182.867 | 90.3792 | 125.358 | 96.2125 | 117.321 | 105.388 |
| Average |   | 93.6912 | 38.1029 | 68.7719 | 27.5088 | 75.2969 | 44.0618 | 26.7353 | 47.4029 | 181.517 | 90.4375 | 126.514 | 97.3676 | 117.51 | 104.056 |
| Days used |   | 34 | 34 | 32 | 34 | 32 | 34 | 34 | 34 | 34 | 34 | 32 | 34 | 32 | 34 |

… (more columns in the original file)

**Sheet: Dry-day hydrographs**

| Average dry-day hydrographs, net sub-basin flow (gpm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weekdays and weekends averaged separately. This is the flow subtracted from storm flow to get RDII. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Weekday |   |   |   |   |   |   |   | Weekend |   |   |   |   |   |   |
| Hour beginning | SB-01 | SB-02 | SB-03 | SB-04 | SB-05 | SB-06 | SB-07 | SB-08 | SB-01 | SB-02 | SB-03 | SB-04 | SB-05 | SB-06 | SB-07 |
| 00:00 | 118.686 | 52.286 | 84.869 | 46.807 | 86.673 | 60.971 | 46.993 | 57.543 | 132.167 | 63.683 | 96.883 | 60.867 | 95.7 | 69.167 | 63.383 |
| 01:00 | 104.639 | 43.879 | 75.092 | 34.675 | 79.731 | 50.664 | 34.775 | 51.518 | 111.767 | 51.383 | 83.75 | 45.517 | 86.283 | 55.967 | 45.467 |
| 02:00 | 96.421 | 39.179 | 70.358 | 28.757 | 76.112 | 45.354 | 28.361 | 48.175 | 100.32 | 43.72 | 75.92 | 34.74 | 79.7 | 48.32 | 35.2 |
| 03:00 | 93.714 | 37.789 | 68.615 | 27 | 75.254 | 44.021 | 26.236 | 47.186 | 95.383 | 39.667 | 70.983 | 29.883 | 76.067 | 44.417 | 29.067 |
| 04:00 | 100.071 | 41.036 | 72.415 | 31.229 | 77.85 | 47.714 | 31.05 | 49.496 | 96.35 | 40.4 | 71.283 | 30.75 | 76.583 | 44.783 | 30.417 |
| 05:00 | 135.379 | 61.286 | 93.835 | 58.432 | 94.023 | 71.621 | 60.204 | 63.882 | 106.017 | 47.633 | 79.5 | 40.7 | 83.05 | 52.9 | 41.35 |
| 06:00 | 203.039 | 101.632 | 138.735 | 112.946 | 126.662 | 119.336 | 117.893 | 93.2 | 147.017 | 75.817 | 109.5 | 77.617 | 104.617 | 80.583 | 80.983 |
| 07:00 | 243.911 | 125.843 | 165.219 | 143.389 | 145.862 | 146.311 | 150.586 | 110 | 175.733 | 98.967 | 134.9 | 107.017 | 123.083 | 104.2 | 110.483 |
| 08:00 | 239.521 | 120.986 | 160.385 | 137.65 | 142.223 | 141.639 | 146.811 | 106.414 | 208.817 | 118.95 | 157.983 | 136.15 | 140.4 | 123.533 | 144.483 |
| 09:00 | 214.682 | 108.075 | 146.442 | 120.975 | 132.954 | 126.896 | 127.693 | 97.9 | 230.417 | 128.8 | 174.617 | 151.167 | 151.233 | 138.117 | 162.133 |
| 10:00 | 200.793 | 100.568 | 137.688 | 111.846 | 125.45 | 117.129 | 117.054 | 91.593 | 224.333 | 130.5 | 167.983 | 150.483 | 148.033 | 133.033 | 157.567 |
| 11:00 | 196.861 | 96.739 | 133.446 | 106.286 | 123.462 | 114.254 | 111.071 | 89.307 | 216.433 | 124.35 | 160.617 | 140.083 | 142.717 | 131.883 | 147.833 |
| 12:00 | 196.357 | 96.814 | 133.104 | 106.136 | 123.004 | 113.682 | 111.468 | 89.211 | 204.617 | 116.133 | 153.917 | 131.15 | 137.533 | 121.783 | 139.567 |
| 13:00 | 192.1 | 94.668 | 131.65 | 103.214 | 121.615 | 111.004 | 108.193 | 87.714 | 198.75 | 111.333 | 148.767 | 123.833 | 132.983 | 116.883 | 129.517 |
| 14:00 | 188.221 | 92.286 | 128.496 | 99.975 | 119.173 | 107.789 | 104.339 | 86.061 | 188.183 | 105.233 | 143.15 | 117 | 128.967 | 109.25 | 123.867 |
| 15:00 | 191.082 | 93.911 | 130.592 | 102.279 | 120.408 | 110.146 | 106.946 | 86.939 | 189.867 | 105 | 141.167 | 117.25 | 127.9 | 109.133 | 122.95 |
| 16:00 | 200.661 | 100.364 | 137.046 | 111.336 | 125.2 | 117.525 | 116.004 | 91.854 | 194.7 | 107.967 | 143.55 | 121.033 | 130.65 | 113.4 | 127 |
| 17:00 | 218.843 | 111.193 | 148.619 | 124.664 | 134.165 | 130.871 | 131.757 | 99.561 | 204.467 | 112.833 | 148.933 | 128.883 | 135.817 | 120.067 | 133.783 |
| 18:00 | 234.646 | 120.043 | 158.327 | 136.571 | 141.612 | 142.364 | 144.975 | 105.975 | 213.233 | 120.45 | 154.233 | 134.65 | 140.317 | 124.683 | 141.5 |
| 19:00 | 237.521 | 121.171 | 158.754 | 138.421 | 142.577 | 141.611 | 144.507 | 106.711 | 208.1 | 116.1 | 154.45 | 132.2 | 138.417 | 121.767 | 140.383 |
| 20:00 | 230.571 | 117.689 | 157.365 | 133.946 | 138.565 | 139.079 | 141.036 | 104.554 | 199.6 | 111.8 | 150.217 | 125.833 | 134.267 | 117.883 | 132.883 |
| 21:00 | 214.846 | 108.007 | 147.381 | 120.782 | 131.65 | 126.532 | 127.604 | 98.139 | 185.533 | 103.233 | 141.85 | 113.833 | 125.55 | 106.633 | 118.617 |
| 22:00 | 188.318 | 92.536 | 129.673 | 100.436 | 119.204 | 109.114 | 104.679 | 86.407 | 169.083 | 90.25 | 127.017 | 98.167 | 117.05 | 96.367 | 100.8 |
| 23:00 | 156.682 | 75.029 | 110.158 | 76.711 | 104.992 | 87.689 | 79.446 | 73.404 | 150.333 | 79.283 | 114.017 | 80.617 | 107.433 | 82.533 | 83.567 |

… (more columns in the original file)

**Sheet: Rehab list**

| Task 2 rehab list, rev 2, 9/4/2026 (T. Tucker), as issued |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Table 4-2 counts its quantities from this sheet. Rows marked DONE were fixed by the Town crew in August and are not priced. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Sub-basin | Type | Asset or address | To DS MH | Dia (in) | Length (LF) | MH depth (VF) | Taps | Heavy clean | Point repairs (ea) | Qty (ea) | Found by | Date | Observation | Recommended fix |
| 1 | SB-01 | Main | MH-1003 | MH-1002 | 8 | 312.5 |   | 7 |   | 1 |   | CCTV | 2026-06-23 | IR at tap, RBJ; DFB 15%, IR | Point repair, then CIPP |
| 2 | SB-01 | Main | MH-1005 | MH-1004 | 8 | 277.5 |   | 6 | Y |   |   | CCTV | 2026-08-12 | RMJ at taps, IS; heavy roots | CIPP |
| 3 | SB-01 | Main | MH-1008 | MH-1007 | 8 | 173.4 |   | 7 |   |   |   | CCTV | 2026-07-13 | IR at tap, RBJ | CIPP |
| 4 | SB-01 | Main | MH-1011 | MH-1010 | 8 | 282.9 |   | 4 |   |   |   | CCTV | 2026-08-04 | ID several jts, RFJ | CIPP |
| 5 | SB-01 | Main | MH-1015 | MH-1014 | 12 | 347.2 |   | 3 |   |   |   | CCTV | 2026-06-17 | IR at jts, cracks long. | CIPP |
| 6 | SB-01 | Main | MH-1017 | MH-1016 | 15 | 242.4 |   | 0 |   |   |   | CCTV | 2026-06-17 | CM 3-9 o'clock, IR | CIPP |
| 7 | SB-01 | Main | MH-1018 | MH-1017 | 8 | 265.7 |   | 7 |   |   |   | CCTV | 2026-08-06 | IR at jts, cracks long. | CIPP |
| 8 | SB-01 | Main | MH-1038 | MH-1037 | 15 | 349.6 |   | 1 |   |   |   | CCTV | 2026-07-23 | FL, IW below crown | CIPP |
| 9 | SB-01 | Main | MH-1042 | MH-1041 | 8 | 221.6 |   | 5 | Y |   |   | CCTV | 2026-06-29 | FL, IW below crown; heavy roots | CIPP |
| 10 | SB-01 | Main | MH-1045 | MH-1044 | 10 | 378.6 |   | 6 | Y | 1 |   | CCTV | 2026-07-23 | FL, IW below crown; DFB 15%, IR; heavy roots | Point repair, then CIPP |
| 11 | SB-01 | Main | MH-1058 | MH-1057 | 10 | 255.9 |   | 4 |   |   |   | CCTV | 2026-08-11 | RMJ at taps, IS | CIPP |
| 12 | SB-01 | Main | MH-1059 | MH-1058 | 8 | 240.4 |   | 8 | Y | 2 |   | CCTV | 2026-07-06 | FL, IW below crown; HSV w/ IG; heavy roots | Point repair, then CIPP |
| 13 | SB-01 | Main | MH-1061 | MH-1060 | 8 | 205.6 |   | 5 | Y |   |   | CCTV | 2026-06-17 | IR at jts, cracks long.; heavy roots | CIPP |
| 14 | SB-01 | Main | MH-1062 | MH-1061 | 8 | 397.6 |   | 5 |   |   |   | CCTV | 2026-06-15 | ID several jts, RFJ | CIPP |
| 15 | SB-01 | Main | MH-1065 | MH-1064 | 8 | 280.3 |   | 6 | Y | 1 |   | CCTV | 2026-06-16 | IW/IS at jts, CL; Offset jt &gt; 1.5 in, IR; heavy roots | Point repair, then CIPP |
| 16 | SB-01 | Main | MH-1067 | MH-1066 | 8 | 244.7 |   | 2 |   |   |   | CCTV | 2026-06-15 | FL, IW below crown | CIPP |
| 17 | SB-01 | Main | MH-1068 | MH-1067 | 12 | 168.8 |   | 1 | Y | 1 |   | CCTV | 2026-07-06 | IR at jts, cracks long.; DFB 15%, IR; heavy roots | Point repair, then CIPP |
| 18 | SB-01 | Main | MH-1069 | MH-1068 | 8 | 217.6 |   | 8 | Y |   |   | CCTV | 2026-07-06 | ID several jts, RFJ; heavy roots | CIPP |
| 19 | SB-01 | Main | MH-1070 | MH-1069 | 8 | 396.9 |   | 3 |   |   |   | CCTV | 2026-07-28 | CM 3-9 o'clock, IR | CIPP |
| 20 | SB-01 | Main | MH-1071 | MH-1070 | 8 | 386.5 |   | 2 |   |   |   | CCTV | 2026-06-17 | CM 3-9 o'clock, IR | CIPP |
| 21 | SB-01 | Main | MH-1073 | MH-1072 | 8 | 318.2 |   | 5 |   |   |   | CCTV | 2026-06-29 | RMJ at taps, IS | CIPP |
| 22 | SB-01 | Main | MH-1074 | MH-1073 | 8 | 258.6 |   | 5 |   |   |   | CCTV | 2026-07-10 | FL, IW below crown | CIPP |
| 23 | SB-01 | Main | MH-1080 | MH-1079 | 10 | 186.3 |   | 5 |   |   |   | CCTV | 2026-06-15 | IW/IS at jts, CL | CIPP |
| 24 | SB-01 | Main | MH-1081 | MH-1080 | 8 | 249.1 |   | 6 | Y |   |   | CCTV | 2026-06-15 | IW/IS at jts, CL; heavy roots | CIPP |
| 25 | SB-01 | Main | MH-1083 | MH-1082 | 8 | 361.9 |   | 5 | Y |   |   | CCTV | 2026-08-05 | IR at jts, cracks long.; heavy roots | CIPP |
| 26 | SB-01 | Main | MH-1084 | MH-1083 | 8 | 347.7 |   | 4 | Y |   |   | CCTV | 2026-07-16 | IR at jts, cracks long.; heavy roots | CIPP |
| 27 | SB-01 | Manhole | MH-1011 |   |   |   | 10.7 |   |   |   |   | MH insp | 2026-06-11 | Pipe seal leaking, wall IS | Cementitious lining |
| 28 | SB-01 | Manhole | MH-1025 |   |   |   | 8.1 |   |   |   |   | MH insp | 2026-06-24 | Brick, mortar gone, active IR | Cementitious lining |
| 29 | SB-01 | Manhole | MH-1029 |   |   |   | 8.2 |   |   |   |   | MH insp | 2026-06-16 | Bench and wall seepage | Cementitious lining |
| 30 | SB-01 | Manhole | MH-1033 |   |   |   | 11.5 |   |   |   |   | MH insp | 2026-07-13 | Pipe seal leaking, wall IS | Cementitious lining |
| 31 | SB-01 | Manhole | MH-1039 |   |   |   | 9.5 |   |   |   |   | MH insp | 2026-07-13 | Bench and wall seepage | Cementitious lining |
| 32 | SB-01 | Manhole | MH-1046 |   |   |   | 11.7 |   |   |   |   | MH insp | 2026-07-06 | Pipe seal leaking, wall IS | Cementitious lining |
| 33 | SB-01 | Manhole | MH-1048 |   |   |   | 7.2 |   |   |   |   | MH insp | 2026-07-06 | Bench and wall seepage | Cementitious lining |
| 34 | SB-01 | Manhole | MH-1056 |   |   |   | 7.6 |   |   |   |   | MH insp | 2026-06-09 | Pipe seal leaking, wall IS | Cementitious lining |
| 35 | SB-01 | Manhole | MH-1060 |   |   |   | 14.3 |   |   |   |   | MH insp | 2026-06-11 | Brick, mortar gone, active IR | Cementitious lining |
| 36 | SB-01 | Manhole | MH-1061 |   |   |   | 7.7 |   |   |   |   | MH insp | 2026-06-18 | Bench and wall seepage | Cementitious lining |
| 37 | SB-01 | Manhole | MH-1071 |   |   |   | 12.1 |   |   |   |   | MH insp | 2026-07-17 | Wall staining, IW at 3 lifts | Cementitious lining |
| 38 | SB-01 | Manhole | MH-1077 |   |   |   | 14.2 |   |   |   |   | MH insp | 2026-06-29 | Bench and wall seepage | Cementitious lining |
| 39 | SB-01 | Manhole | MH-1078 |   |   |   | 12.8 |   |   |   |   | MH insp | 2026-06-18 | Pipe seal leaking, wall IS | Cementitious lining |
| 40 | SB-01 | Manhole | MH-1086 |   |   |   | 10 |   |   |   |   | MH insp | 2026-07-07 | Pipe seal leaking, wall IS | Cementitious lining |
| 41 | SB-01 | Manhole | MH-1089 |   |   |   | 6.9 |   |   |   |   | MH insp | 2026-07-15 | Bench and wall seepage | Cementitious lining |
| 42 | SB-01 | Manhole | MH-1090 |   |   |   | 11.9 |   |   |   |   | MH insp | 2026-07-07 | Bench and wall seepage | Cementitious lining |
| 43 | SB-01 | Manhole | MH-1005 |   |   |   | 11.6 |   |   |   | 1 | MH insp | 2026-07-10 | Runner at invert seal | Chemical grout |
| 44 | SB-01 | Manhole | MH-1008 |   |   |   | 9.3 |   |   |   | 1 | MH insp | 2026-07-14 | Runner at invert seal | Chemical grout |
| 45 | SB-01 | Manhole | MH-1013 |   |   |   | 5.7 |   |   |   | 1 | MH insp | 2026-06-29 | Single leak at barrel jt | Chemical grout |
| 46 | SB-01 | Manhole | MH-1044 |   |   |   | 12.2 |   |   |   | 1 | MH insp | 2026-06-16 | Leak at pipe seal | Chemical grout |
| 47 | SB-01 | Manhole | MH-1076 |   |   |   | 6.5 |   |   |   | 1 | MH insp | 2026-07-10 | Single leak at barrel jt | Chemical grout |
| 48 | SB-01 | Manhole | MH-1080 |   |   |   | 10.6 |   |   |   | 1 | MH insp | 2026-06-29 | Single leak at barrel jt | Chemical grout |
| 49 | SB-01 | Lateral | 138 Tobacco Aly |   | 4 |   |   |   |   |   | 1 | CCTV | 2026-06-17 | Roots and IR at tap | Lateral liner with T connection |
| 50 | SB-01 | Lateral | 729 Water St |   | 6 |   |   |   |   |   | 1 | CCTV | 2026-06-18 | Roots and IR at tap | Lateral liner with T connection |
| 51 | SB-01 | Lateral | 712 Tobacco Aly |   | 6 |   |   |   |   |   | 1 | CCTV | 2026-06-19 | Roots and IR at tap | Lateral liner with T connection |
| 52 | SB-01 | Lateral | 525 2nd St |   | 6 |   |   |   |   |   | 1 | CCTV | 2026-07-22 | Tap leaking, IS | Lateral liner with T connection |
| 53 | SB-01 | Lateral | 206 Tobacco Aly |   | 6 |   |   |   |   |   | 1 | CCTV | 2026-07-21 | Tap leaking, IS | Lateral liner with T connection |
| 54 | SB-01 | Lateral | 629 Tobacco Aly |   | 6 |   |   |   |   |   | 1 | CCTV | 2026-08-14 | Tap leaking, IS | Lateral liner with T connection |
| 55 | SB-01 | Lateral | 434 N Main St |   | 6 |   |   |   |   |   | 1 | CCTV | 2026-06-19 | IR from lateral, clear | Lateral liner with T connection |
| 56 | SB-01 | Lateral | 230 N Main St |   | 6 |   |   |   |   |   | 1 | CCTV | 2026-07-06 | Roots and IR at tap | Lateral liner with T connection |
| 57 | SB-01 | Lateral | 206 Water St |   | 4 |   |   |   |   |   | 1 | CCTV | 2026-07-28 | Roots and IR at tap | Lateral liner with T connection |

… (702 more rows and more columns in the original file)

**Sheet: Checks**

| Checks |   |   |   |
|---|---|---|---|
| Workbook totals against the source files and against each other. |   |   |   |
| Check | Workbook | Compare to | Result |
| Rehab list: rows priced plus rows marked DONE = rows issued | 759 | 759 | OK |
| Table 4-2 each-counted items = all open Qty on the rehab list | 605 | 605 | OK |
| Table 4-2 lining footage = all open main length on the rehab list | 42105.1 | 42105.1 | OK |
| Table 4-2 point repairs = all open point repairs on the rehab list | 38 | 38 | OK |
| Main length by diameter = GIS total (LF) | 174820 | 174820 | OK |
| Operating cost accounts = Finance total, as issued (\$) | 2063577 | 2063577 | OK |
| Table 4-4 last running cost = Table 4-3 cost-effective total (\$) | 2,774,813.11 | 2,774,813.11 | OK |
| Table 4-4 last running peak = Table 4-3 cost-effective total (gpd) | 2,157,520.33 | 2,157,520.33 | OK |
| Peak removed stays within WW-14 capacity (gpd, must not exceed) | 2,157,520.33 | 3000000 | OK |
| March 2026, meters FM-01+06+08 against plant DMR (MG, within 3%) | 43.23 | 43.7 | OK |
| April 2026, meters FM-01+06+08 against plant DMR (MG, within 3%) | 41.18 | 40.8 | OK |
| The Finance total, GIS total and row count are as issued, so those checks will read CHECK if you change those inputs. |   |   |   |

**Sheet: Table 4-4 working**

| Working for Table 4-4 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Places the dividing line and builds the name lists used in the sentences. Nothing to enter here. |   |   |   |   |   |   |   |   |   |
| Cost-effective packages |   |   | 11 |   |   |   |   |   |   |
| Sub-basin | Name | Infiltration, do (count) | Infiltration, do (list) | Inflow, do (count) | Inflow, do (list) | Infiltration, leave (count) | Infiltration, leave (list) | Inflow, leave (count) | Inflow, leave (list) |
| SB-01 | Mill Street | 1 | Mill Street | 1 | Mill Street | 0 | 0 | 0 | 0 |
| SB-02 | Carver Heights | 1 | Mill Street | 2 | Mill Street, Carver Heights | 1 | Carver Heights | 0 | 0 |
| SB-03 | Depot | 2 | Mill Street, Depot | 3 | Mill Street, Carver Heights, Depot | 1 | Carver Heights | 0 | 0 |
| SB-04 | Quarry Hill | 2 | Mill Street, Depot | 3 | Mill Street, Carver Heights, Depot | 2 | Carver Heights, Quarry Hill | 1 | Quarry Hill |
| SB-05 | Creekside | 3 | Mill Street, Depot, Creekside | 4 | Mill Street, Carver Heights, Depot, Creekside | 2 | Carver Heights, Quarry Hill | 1 | Quarry Hill |
| SB-06 | School Street | 3 | Mill Street, Depot, Creekside | 5 | Mill Street, Carver Heights, Depot, Creekside, School Street | 3 | Carver Heights, Quarry Hill, School Street | 1 | Quarry Hill |
| SB-07 | Westover Farms | 3 | Mill Street, Depot, Creekside | 6 | Mill Street, Carver Heights, Depot, Creekside, School Street, Westover Farms | 4 | Carver Heights, Quarry Hill, School Street and Westover Farms | 1 | Quarry Hill |
| SB-08 | Tannery Branch | 4 | Mill Street, Depot, Creekside and Tannery Branch | 7 | Mill Street, Carver Heights, Depot, Creekside, School Street, Westover Farms and Tannery Branch | 4 | Carver Heights, Quarry Hill, School Street and Westover Farms | 1 | Quarry Hill |
| Final |   | 4 | Mill Street, Depot, Creekside and Tannery Branch | 7 | Mill Street, Carver Heights, Depot, Creekside, School Street, Westover Farms and Tannery Branch | 4 | Carver Heights, Quarry Hill, School Street and Westover Farms | 1 | Quarry Hill |
| Table 4-4 line | Rank shown (0 = dividing line) | Row of Table 4-3 |   |   |   |   |   |   |   |
| 1 | 1 | 16 |   |   |   |   |   |   |   |
| 2 | 2 | 12 |   |   |   |   |   |   |   |
| 3 | 3 | 2 |   |   |   |   |   |   |   |
| 4 | 4 | 10 |   |   |   |   |   |   |   |
| 5 | 5 | 6 |   |   |   |   |   |   |   |
| 6 | 6 | 4 |   |   |   |   |   |   |   |
| 7 | 7 | 9 |   |   |   |   |   |   |   |
| 8 | 8 | 14 |   |   |   |   |   |   |   |
| 9 | 9 | 15 |   |   |   |   |   |   |   |
| 10 | 10 | 1 |   |   |   |   |   |   |   |
| 11 | 11 | 5 |   |   |   |   |   |   |   |
| 12 | 0 | 0 |   |   |   |   |   |   |   |
| 13 | 12 | 8 |   |   |   |   |   |   |   |
| 14 | 13 | 11 |   |   |   |   |   |   |   |
| 15 | 14 | 13 |   |   |   |   |   |   |   |
| 16 | 15 | 7 |   |   |   |   |   |   |   |
| 17 | 16 | 3 |   |   |   |   |   |   |   |
