# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Project\_Lantern\_forecast\_model.xlsx

[Open the file](output/Project_Lantern_forecast_model.xlsx) · Excel workbook, 650 KB

**Sheet: Read me**

| Project Lantern: supporting forecast model |   |
|---|---|
| Purpose | Supports the Investment Committee memorandum on \$20 million of Sable Point Marine Group senior secured notes. August 24, 2026. |
| How it works | Assumptions drives Market (U.S. retail and wholesale) and six scenario sheets with one layout. Each scenario sheet runs retail sales, dealer stock, shipments, income statement, cash flow, balance sheet and covenants by quarter. Two numbers at the top of each sheet (B3 and B4) pick the scenario and … |
| To change something | Edit a blue cell on Assumptions. No macros, no links to other files, no circular references. Interest is charged on opening balances to avoid circularity. Only the table on Sensitivity holds pasted values. |
| Scenarios | Base. Downside: U.S. retail falls as it did in FY2009 and FY2010. Recession: house view recession case. Dealers hold: base retail, but dealers keep stock at the June 2026 level for two years (tests our main judgment). |
| Key step 1: retail | Straits publishes before all filings arrive. Completion estimates what is still to come, state by state. Michigan is treated separately from January 2026 because it changed filing method. |
| Key step 2: dealer stock | Dealer stock rolls the last portal count (September 2024) forward with shipments and completed registrations. It ties to every earlier count, adds up to the company's own total of about 3,600 boats, and fits the Huron extract. |
| Key step 3: shipments | Shipments to U.S. dealers = retail sales + change in dealer stock. |
| Colors | Blue: input or source data. Black: formula. Pale yellow: assumption you can change. Pink: covenant breach. |
| Data as of | Straits release August 10, 2026 (June 2026 at first release). Council edition August 12, 2026. Huron June 30, 2026. Databook July 22, 2026 (FY2026 unaudited). Terms draft 3, August 6, 2026. House view July 15, 2026. Request log August 14, 2026. |
| Known limits | 1. FY2026 accounts are unaudited. 2. Sable Point's dealer stock split is our estimate; a serial-number count is due about November 10, 2026. 3. Michigan's electronic filing pattern rests on six months. 4. Normal stock rests on three years. 5. Borrowing base assumes all receivables and inventory are … |
| Not modeled | Lost sales if Inland Waters failed (about 17% of pontoon units); only the repurchase claim is shown. The \$2.6 million Building 5 saving starts after January 2028 and is excluded, as in the management case. |
| Sheet | Contents |
| Summary | Results of all scenarios, checks, holding limits |
| Assumptions | All inputs with sources |
| Market | U.S. retail, dealer stock and wholesale to FY2028 |
| Base - offered | Quarterly forecast |
| Downside - offered | Quarterly forecast |
| Recession - offered | Quarterly forecast |
| Dealers hold - offered | Quarterly forecast |
| Base - our terms | Quarterly forecast |
| Downside - our terms | Quarterly forecast |
| Management | Management case, implied dealer stock, bridge |
| Drawing tests | Conditions for the second drawing, tested against our base case |
| Sensitivity | Single changes to the base case; distance from covenant |
| Huron | Dealer extract, aging, Inland Waters, repurchase claim |
| Retail | Published and completed registrations |
| Dealer stock | Monthly roll-forward and tie-out |
| Calibration | Seasonality, working capital, variable cost |
| Completion | Filing lag by state |
| Databook | Company history |
| Industry stats | Council history |
| Straits data | Source rows with completion applied |
| Release history | Source rows |

**Sheet: Summary**

| Summary of results |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All figures link to the scenario sheets. \$ thousands unless stated. Fiscal years end June 30. |   |   |   |   |   |   |   |   |   |   |
|   | Q1 FY27 | Q2 FY27 | Q3 FY27 | Q4 FY27 | Q1 FY28 | Q2 FY28 | Q3 FY28 | Q4 FY28 | FY2027 | FY2028 |
| Base case on the terms offered |   |   |   |   |   |   |   |   |   |   |
| Pontoon units | 813.676 | 873.441 | 1176.06 | 901.163 | 1083.12 | 969.161 | 1276.8 | 1098.93 | 3764.34 | 4428.02 |
| Fishing units | 1194.82 | 1079.61 | 1527.15 | 1199.13 | 1214.97 | 1009.23 | 1547.55 | 1087.91 | 5000.7 | 4859.65 |
| Net sales | 55504.2 | 56107.7 | 77756.4 | 61344.7 | 67348.6 | 59390.5 | 83109.7 | 68034.2 | 250713 | 277883 |
| EBITDA before non-recurring items | 2968.34 | 3133.66 | 7698.02 | 4085.01 | 5902.86 | 3605.88 | 8587.59 | 5443.3 | 17885 | 23539.6 |
| Unsold pontoons at U.S. dealers | 2069.46 | 2524.41 | 2988.66 | 1837.79 | 1660.18 | 2204.92 | 2759.14 | 1770.07 | 1837.79 | 1770.07 |
| Total Debt | 26705.6 | 78327 | 81089.2 | 62254.5 | 60288.6 | 71852.2 | 76129.3 | 57579.7 | 62254.5 | 57579.7 |
| Consolidated EBITDA, four quarters | 30598.3 | 28795 | 24568 | 17885 | 20819.6 | 21291.8 | 22181.3 | 23539.6 | 17885 | 23539.6 |
| Leverage | 0.8728 | 2.7202 | 3.3006 | 3.4808 | 2.8958 | 3.3746 | 3.4321 | 2.4461 | 3.4808 | 2.4461 |
| Leverage test |   | Pass | BREACH | BREACH | Pass | BREACH | BREACH | Pass |   |   |
| Fixed charge coverage | 3.5788 | 3.4359 | 3.0016 | 1.5612 | 1.9798 | 1.642 | 1.7714 | 1.9431 | 1.5612 | 1.9431 |
| Fixed charge test |   | Pass | Pass | Pass | Pass | Pass | Pass | Pass |   |   |
| Revolver availability | 13901.5 | 16556.9 | 22410.8 | 21315.2 | 24838.5 | 18807.3 | 24370.7 | 25794 | 21315.2 | 25794 |
| Leverage if Inland Waters claim called | 1.3985 | 3.2788 | 3.9554 | 4.3803 | 3.6684 | 4.1302 | 4.1574 | 3.1295 |   |   |
| Downside case on the terms offered: retail falls as in FY2009 and FY2010 |   |   |   |   |   |   |   |   |   |   |
| Pontoon units | 545.07 | 572.358 | 710.981 | 608.482 | 554.108 | 630.353 | 811.559 | 690.824 | 2436.89 | 2686.84 |
| Fishing units | 945.814 | 723.089 | 1144.25 | 884.378 | 754.174 | 720.577 | 1104.93 | 807.09 | 3697.53 | 3386.77 |
| Net sales | 39903.8 | 37304.1 | 51745.5 | 43409.8 | 37511.4 | 40160.6 | 55814.4 | 45922.6 | 172363 | 179409 |
| EBITDA before non-recurring items | -929.173 | -1493.29 | 616.774 | -960.643 | -1021.53 | -702.537 | 2465.66 | 427.945 | -2766.33 | 1169.54 |
| Unsold pontoons at U.S. dealers | 2097.1 | 2352.78 | 2524.12 | 1569.82 | 1267.53 | 1610.36 | 1931.96 | 1203.9 | 1569.82 | 1203.9 |
| Total Debt | 29745.6 | 83312.1 | 88333.9 | 80060.3 | 81279.6 | 89734.3 | 95456.2 | 86102.5 | 80060.3 | 86102.5 |
| Consolidated EBITDA, four quarters | 26450.8 | 19770.5 | 8212.31 | -3266.33 | -3108.69 | -2067.93 | -219.045 | 1169.54 | -3266.33 | 1169.54 |
| Leverage | 1.1246 | 4.214 | 10.7563 | n.m. | n.m. | n.m. | n.m. | 73.6207 | n.m. | 73.6207 |
| Leverage test |   | BREACH | BREACH | BREACH | BREACH | BREACH | BREACH | BREACH |   |   |
| Fixed charge coverage | 2.9006 | 1.8928 | 0.1954 | -1.2693 | -1.2277 | -0.8252 | -0.5871 | -0.4043 | -1.2693 | -0.4043 |
| Fixed charge test |   | Pass | BREACH | BREACH | BREACH | BREACH | BREACH | BREACH |   |   |
| Revolver availability | 7716.4 | 5425.03 | 3894.74 | -4329.27 | -6853.81 | -10936 | -8825.67 | -12679.8 | -4329.27 | -12679.8 |
| Leverage if Inland Waters claim called | 1.7327 | 5.0276 | 12.7151 | n.m. | n.m. | n.m. | n.m. | 87.3752 |   |   |
| House view recession case on the terms offered |   |   |   |   |   |   |   |   |   |   |
| Pontoon units | 685.719 | 720.391 | 912.742 | 726.811 | 699.989 | 746.296 | 1026.36 | 850.653 | 3045.66 | 3323.3 |
| Fishing units | 1143.78 | 907.928 | 1353.99 | 1055.16 | 991.94 | 877.058 | 1344.88 | 945.43 | 4460.86 | 4159.31 |
| Net sales | 49182 | 46663 | 63772.9 | 51456.4 | 47792.7 | 47839.4 | 69055.8 | 55159.9 | 211074 | 219848 |
| EBITDA before non-recurring items | 1343.27 | 826.273 | 4218.91 | 1651.61 | 1333.16 | 1018.14 | 5506.81 | 2545.69 | 8040.06 | 10403.8 |
| Unsold pontoons at U.S. dealers | 2108.07 | 2468.23 | 2767.14 | 1716.32 | 1402.38 | 1808.27 | 2254.55 | 1425.34 | 1716.32 | 1425.34 |
| Total Debt | 27851.7 | 80489.2 | 82587.2 | 67811.3 | 68591.9 | 78384.4 | 82490.9 | 68034.5 | 67811.3 | 68034.5 |
| Consolidated EBITDA, four quarters | 28723.3 | 24362.5 | 16406.4 | 7540.06 | 7779.95 | 8221.82 | 9509.72 | 10403.8 | 7540.06 | 10403.8 |
| Leverage | 0.9697 | 3.3038 | 5.0338 | 8.9935 | 8.8165 | 9.5337 | 8.6744 | 6.5394 | 8.9935 | 6.5394 |
| Leverage test |   | BREACH | BREACH | BREACH | BREACH | BREACH | BREACH | BREACH |   |   |
| Fixed charge coverage | 3.3445 | 2.7976 | 1.8757 | 0.3984 | 0.4659 | 0.4405 | 0.6273 | 0.766 | 0.3984 | 0.766 |
| Fixed charge test |   | Pass | Pass | BREACH | BREACH | BREACH | BREACH | BREACH |   |   |
| Revolver availability | 11485.3 | 11457.9 | 15645.4 | 11670.8 | 10111.3 | 5248.38 | 11360.9 | 9504.71 | 11670.8 | 9504.71 |
| Leverage if Inland Waters claim called | 1.5297 | 3.9641 | 6.0143 | 11.1269 | 10.8842 | 11.4903 | 10.366 | 8.0856 |   |   |
| Base retail, but dealers keep stock at the June 2026 level; terms offered |   |   |   |   |   |   |   |   |   |   |
| Pontoon units | 965.48 | 993.286 | 1295.9 | 1080.93 | 1114.03 | 1009.85 | 1317.49 | 1098.93 | 4335.6 | 4540.3 |
| Fishing units | 1194.82 | 1079.61 | 1527.15 | 1199.13 | 1214.97 | 1009.23 | 1547.55 | 1087.91 | 5000.7 | 4859.65 |
| Net sales | 61510.1 | 60849.2 | 82497.8 | 68456.9 | 68586.3 | 61019.6 | 84738.7 | 68034.2 | 273314 | 282379 |
| EBITDA before non-recurring items | 4520.69 | 4359.2 | 8923.56 | 5923.33 | 6220.04 | 4023.36 | 9005.07 | 5443.3 | 23726.8 | 24691.8 |
| Unsold pontoons at U.S. dealers | 2221.26 | 2796.06 | 3380.16 | 2409.05 | 2262.36 | 2847.78 | 3442.69 | 2453.61 | 2409.05 | 2453.61 |
| Total Debt | 25792.9 | 77268.1 | 80139.1 | 59316.9 | 57000 | 68327.2 | 72128.5 | 54750 | 59316.9 | 54750 |
| Consolidated EBITDA, four quarters | 32150.7 | 31572.9 | 28571.5 | 23726.8 | 25426.1 | 25090.3 | 25171.8 | 24691.8 | 23726.8 | 24691.8 |
| Leverage | 0.8023 | 2.4473 | 2.8049 | 2.5 | 2.2418 | 2.7233 | 2.8654 | 2.2173 | 2.5 | 2.2173 |
| Leverage test |   | Pass | Pass | Pass | Pass | Pass | Pass | Pass |   |   |
| Fixed charge coverage | 3.8026 | 3.841 | 3.6119 | 2.2324 | 2.5483 | 2.0265 | 2.0946 | 2.1043 | 2.2324 | 2.1043 |
| Fixed charge test |   | Pass | Pass | Pass | Pass | Pass | Pass | Pass |   |   |
| Revolver availability | 16019.9 | 19349.7 | 23360.9 | 26811.9 | 29589.3 | 23959.2 | 28371.5 | 28904.5 | 26811.9 | 28904.5 |
| Leverage if Inland Waters claim called | 1.3026 | 2.9568 | 3.3679 | 3.178 | 2.8745 | 3.3644 | 3.5045 | 2.8688 |   |   |
| Base case on our terms: first drawing only, Building 5 not started |   |   |   |   |   |   |   |   |   |   |

… (36 more rows in the original file)

**Sheet: Assumptions**

| Assumptions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every forecast assumption is on this sheet; the proposed drawing-test levels are on sheet Drawing tests. Blue = input; black = formula. Change an input and the whole workbook follows. |   |   |   |   |   |   |
|   | Unit | Base | Downside | Recession | Dealers hold | Basis and source |
| U.S. retail market |   |   |   |   |   |   |
| Retail method: 1 = house view driver, 2 = observed downturn | switch | 1 | 2 | 1 | 1 | Downside applies the change actually recorded in FY2009 and FY2010 (second and third years of the 2008-2010 downturn), Council history |
| Real recreational durables spending, FY2027 | % | -1 | -9.5 | -9.5 | -1 | House view, T. Reynolds, July 15, 2026: base and recession cases |
| Real recreational durables spending, FY2028 | % | 1.9 | -3 | -3 | 1.9 | As above |
| Pontoon retail response to 1% of recreational spending | x | 1.5 | 1.5 | 1.5 | 1.5 | Judgment. House view says boats move more than recreational spending. A fit on FY2020-FY2026 gives about 1.2 but rests mainly on FY2021 |
| Fishing retail response | x | 1 | 1 | 1 | 1 | Judgment. Fishing boats fell less than pontoons in FY2008-10 and since FY2021 |
| Pontoon drag, FY2027 (payback for 2020-21, used boats, loan cost) | pts | -2 | -2 | -2 | -2 | Residual after the response above was -8.5 in FY2024, -8.1 in FY2025 and -3.0 in FY2026; assumed to keep fading |
| Pontoon drag, FY2028 | pts | -1 | -1 | -1 | -1 | As above |
| Fishing drag, FY2027 | pts | -0.8 | -0.8 | -0.8 | -0.8 | Residual was -1.1 in FY2026 |
| Fishing drag, FY2028 | pts | -0.4 | -0.4 | -0.4 | -0.4 | As above |
| Industry pontoon dealer stock at June 30, 2027 / retail | % | 0.39 | 0.39 | 0.39 | 0.39 | 39.5% at June 30, 2026 (our estimate), 42.5% a year earlier. Floor plan lenders are tightening terms on aged stock (house view) |
| Industry pontoon dealer stock at June 30, 2028 / retail | % | 0.39 | 0.36 | 0.37 | 0.39 | Downside: 36.0% recorded at June 2010 |
| Industry fishing dealer stock at June 30, 2027 / retail | % | 0.37 | 0.38 | 0.37 | 0.37 | 37.0% at June 30, 2026 (our estimate); 38-40% in FY2018, FY2019, FY2024 and FY2025 |
| Industry fishing dealer stock at June 30, 2028 / retail | % | 0.37 | 0.35 | 0.36 | 0.37 | Downside: 35.0% recorded at June 2010 |
| Sable Point: share and dealer stock |   |   |   |   |   |   |
| Share of U.S. pontoon retail | % | 0.0896 | 0.0896 | 0.0896 | 0.0896 | FY2026 completed. Between 8.7% and 9.0% in every year since FY2019: no retail share gain |
| Share of U.S. fishing retail | % | 0.1076 | 0.1076 | 0.1076 | 0.1076 | FY2026 completed |
| Pontoon dealer stock above normal, end Q1 FY27 | % of retail | 0.13 | 0.3 | 0.22 | 0.168 | Normal by quarter is on sheet Calibration. June 30, 2026 was 16.8 points above normal (60% of a year of retail against 44%) |
| Pontoon dealer stock above normal, end Q2 FY27 | % of retail | 0.1 | 0.24 | 0.18 | 0.168 | First half consistent with about 1,480 pontoons scheduled to build before December 31 (log item 5) |
| Pontoon dealer stock above normal, end Q3 FY27 | % of retail | 0.07 | 0.15 | 0.12 | 0.168 | Company-paid interest on Spring Load boats runs out between November 2026 and March 2027 |
| Pontoon dealer stock above normal, end Q4 FY27 | % of retail | 0.025 | 0.08 | 0.06 | 0.168 | Dealers cut 4.5 points in FY2024, the last correction; this one starts from a higher level and older stock (20% over a year old at Huron) |
| Pontoon dealer stock above normal, end Q1 FY28 | % of retail | 0.02 | 0.07 | 0.04 | 0.168 |   |
| Pontoon dealer stock above normal, end Q2 FY28 | % of retail | 0.01 | 0.05 | 0.02 | 0.168 |   |
| Pontoon dealer stock above normal, end Q3 FY28 | % of retail | 0 | 0.02 | 0.01 | 0.168 |   |
| Pontoon dealer stock above normal, end Q4 FY28 | % of retail | 0 | 0 | 0 | 0.168 | Back to normal. "Dealers hold" keeps stock at the June 2026 level throughout |
| Fishing dealer stock above (below) normal, end Q1 FY27 | % of retail | -0.08 | -0.01 | -0.04 | -0.08 | June 30, 2026 was 9.9 points below normal; dealers report being short (log item 8) |
| Fishing dealer stock above (below) normal, end Q2 FY27 | % of retail | -0.06 | -0.03 | -0.04 | -0.06 |   |
| Fishing dealer stock above (below) normal, end Q3 FY27 | % of retail | -0.05 | -0.04 | -0.04 | -0.05 |   |
| Fishing dealer stock above (below) normal, end Q4 FY27 | % of retail | -0.02 | -0.03 | -0.02 | -0.02 |   |
| Fishing dealer stock above (below) normal, end Q1 FY28 | % of retail | -0.01 | -0.02 | -0.01 | -0.01 |   |
| Fishing dealer stock above (below) normal, end Q2 FY28 | % of retail | -0.01 | -0.02 | -0.01 | -0.01 |   |
| Fishing dealer stock above (below) normal, end Q3 FY28 | % of retail | 0 | -0.01 | 0 | 0 |   |
| Fishing dealer stock above (below) normal, end Q4 FY28 | % of retail | 0 | 0 | 0 | 0 |   |
| Canada and commercial follow U.S. retail: 1 = yes, 0 = flat | switch | 0 | 1 | 1 | 0 | Company says Canada is steady (log item 21) |
| Extra Norcast boats the present crew can finish if pontoon hours fall | units | 1000 | 1000 | 1000 | 1000 | Log item 8. Used as a check only |
| Sable Point: price, cost and spending |   |   |   |   |   |   |
| Pontoon list price change, FY2027 | % | 0.012 | 0.012 | 0.012 | 0.012 | Company, log item 7 |
| Pontoon list price change, FY2028 | % | 0.012 | 0.012 | 0.012 | 0.012 | Company, log item 7 |
| Pontoon extra dealer support, FY2027 (reduces net price) | % | -0.01 | -0.03 | -0.02 | -0.01 | Judgment. Incentives rose from 4.6% to 6.3% of gross sales in FY2026 and were 8.3% in the fourth quarter; old stock has to be cleared |
| Pontoon extra dealer support, FY2028 | % | 0 | 0.01 | 0.005 | 0 | Part reversal in the downside |
| Fishing net price change, FY2027 | % | 0.015 | 0.015 | 0.015 | 0.015 | Company, log item 7 |
| Fishing net price change, FY2028 | % | 0.015 | 0.015 | 0.015 | 0.015 | Company, log item 7 |
| Unit cost inflation, FY2027 | % | 0.015 | 0.005 | 0.01 | 0.015 | Judgment. House view has goods inflation still firm in categories exposed to metals tariffs |
| Unit cost inflation, FY2028 | % | 0.015 | 0.005 | 0.01 | 0.015 | Judgment. House view has goods inflation still firm in categories exposed to metals tariffs |
| Parts and accessories change, FY2027 | % | 0 | -0.08 | -0.04 | 0 | Management holds parts flat |
| Parts and accessories change, FY2028 | % | 0 | -0.03 | -0.01 | 0 | Management holds parts flat |
| Overhead and administrative inflation, FY2027 | % | 0.03 | 0.03 | 0.03 | 0.03 | Rose 4.3% in FY2026 and 3.0% in FY2025. Management case implies a fall; see sheet Management |
| Overhead and administrative inflation, FY2028 | % | 0.03 | 0.03 | 0.03 | 0.03 | Rose 4.3% in FY2026 and 3.0% in FY2025. Management case implies a fall; see sheet Management |
| Cost savings, full-year rate | \$000 | 1250 | 1500 | 1500 | 1250 | Company expects \$1.0-1.5 million over a full year, after a quarter (log item 18) |
| Savings start in forecast quarter number | no. | 2 | 2 | 2 | 2 | Q2 FY2027 |
| Non-recurring cash charges, FY2027 | \$000 | 1000 | 2000 | 2000 | 1000 | \$1.9 million in FY2026, \$0.5 million in FY2025 |
| Non-recurring cash charges, FY2028 | \$000 | 1000 | 1000 | 1000 | 1000 |   |
| Maintenance capital expenditure, FY2027 | \$000 | 6000 | 5000 | 5000 | 6000 | Management case \$6.0 million. Cut in the downside toward the \$4.8 million spent in FY2024 |
| Maintenance capital expenditure, FY2028 | \$000 | 6000 | 4500 | 4500 | 6000 | Management case \$6.0 million. Cut in the downside toward the \$4.8 million spent in FY2024 |
| Distributions, FY2027 (half December, half June) | \$000 | 3000 | 3000 | 3000 | 3000 | Log item 26. Suspended in FY2028 in the downside |
| Distributions, FY2028 (half December, half June) | \$000 | 3000 | 0 | 0 | 3000 | Log item 26. Suspended in FY2028 in the downside |
| Tax rate | % | 0.25 | 0.25 | 0.25 | 0.25 | Log item 26. No refund or carry-forward is assumed for losses |

… (41 more rows in the original file)

**Sheet: Market**

| U.S. market forecast, retail and wholesale |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Units. Season and fiscal years end June 30. FY2026 retail is completed for filings not yet received. |   |   |   |   |   |   |   |   |   |   |
|   | FY2025 actual | FY2026 estimate | FY2027 base | FY2028 base | FY2027 downside | FY2028 downside | FY2027 recession | FY2028 recession | FY2027 dealers hold | FY2028 dealers hold |
| Pontoon boats |   |   |   |   |   |   |   |   |   |   |
| Retail sales | 47496 | 46217.7 | 44600.1 | 45425.2 | 34028.8 | 30895.7 | 38707.3 | 36578.4 | 44600.1 | 45425.2 |
| Retail, change | -0.0601 | -0.0269 | -0.035 | 0.0185 | -0.2637 | -0.0921 | -0.1625 | -0.055 | -0.035 | 0.0185 |
| Dealer stock at June 30 | 20186 | 18255.3 | 17394 | 17715.8 | 13271.2 | 11122.4 | 15095.9 | 13534 | 17394 | 17715.8 |
| Dealer stock / retail | 0.425 | 0.395 | 0.39 | 0.39 | 0.39 | 0.36 | 0.39 | 0.37 | 0.39 | 0.39 |
| Wholesale shipments to U.S. dealers | 45346 | 44287 | 43738.8 | 45747 | 29044.7 | 28746.9 | 35547.9 | 35016.6 | 43738.8 | 45747 |
| Wholesale, change | -0.0463 | -0.0234 | -0.0124 | 0.0459 | -0.3442 | -0.0103 | -0.1973 | -0.0149 | -0.0124 | 0.0459 |
| Aluminum fishing boats |   |   |   |   |   |   |   |   |   |   |
| Retail sales | 39981 | 39619.5 | 38906.4 | 39490 | 30906.3 | 28205.3 | 35538.7 | 34330.4 | 38906.4 | 39490 |
| Retail, change | -0.0172 | -0.009 | -0.018 | 0.015 | -0.2199 | -0.0874 | -0.103 | -0.034 | -0.018 | 0.015 |
| Dealer stock at June 30 | 15513 | 14648.5 | 14395.4 | 14611.3 | 11744.4 | 9871.86 | 13149.3 | 12358.9 | 14395.4 | 14611.3 |
| Dealer stock / retail | 0.388 | 0.3697 | 0.37 | 0.37 | 0.38 | 0.35 | 0.37 | 0.36 | 0.37 | 0.37 |
| Wholesale shipments to U.S. dealers | 39222 | 38755 | 38653.3 | 39705.9 | 28002.2 | 26332.8 | 34039.6 | 33540 | 38653.3 | 39705.9 |
| Wholesale, change | 0.0079 | -0.0119 | -0.0026 | 0.0272 | -0.2775 | -0.0596 | -0.1217 | -0.0147 | -0.0026 | 0.0272 |
| Range and checks |   |   |   |   |   |   |   |   |   |   |
| Average year-to-year swing in the pontoon growth rate, points | 1.5989 | FY2013-FY2019 and FY2024-FY2026, years without a sharp turn. The memorandum uses plus or minus 5 points as a working range around the base retail change. |   |   |   |   |   |   |   |   |
| FY2009 and FY2010 wholesale change actually recorded, pontoon | -0.3948 | -0.0078 | Compare downside wholesale above. |   |   |   |   |   |   |   |
| Response implied by FY2020-FY2026 (pontoon growth on recreational spending) | 1.1845 |   |   |   |   |   |   |   |   |   |
| House view: real recreational durables, change %, FY2020-FY2026 |   | 6.3 | 24.8 | 2.1 | 1.6 | 0.9 | 1.4 | 0.2 |   |   |
| Pontoon retail, completed, change %, FY2020-FY2026 |   | 2.2645 | 20.7473 | -13.0649 | -9.1155 | -7.2037 | -6.0137 | -2.6914 |   |   |
| Residual after assumed response (the drag) |   | -7.1855 | -16.4527 | -16.2149 | -11.5155 | -8.5537 | -8.1137 | -2.9914 |   |   |

**Sheet: Base - offered**

| Base case on the terms offered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \$ thousands unless stated. FY2026 actual (unaudited); FY2027-FY2028 forecast. Scenario and terms numbers pick the column on sheet Assumptions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario number: 1 Base, 2 Downside, 3 Recession, 4 Dealers hold stock | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terms: 1 offered, 2 ours | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter number |   |   |   |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |   |
|   |   | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Q3 FY27 | Q4 FY27 | Q1 FY28 | Q2 FY28 | Q3 FY28 | Q4 FY28 | FY2026 | FY2027 |
| Pontoon: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 12811.2 | 3578.14 | 6506.64 | 21704.1 | 13048.2 | 3644.33 | 6627.02 | 22105.7 |   | 44600.1 |
| U.S. retail, Sable Point | units | 1186.55 | 331.06 | 596.133 | 2025.98 | 1147.5 | 320.494 | 582.8 | 1944.04 | 1168.72 | 326.423 | 593.582 | 1980.01 | 4139.72 | 3994.83 |
| Dealer stock / fiscal-year retail | % | 0.3878 | 0.5453 | 0.7434 | 0.6028 | 0.518 | 0.6319 | 0.7481 | 0.46 | 0.408 | 0.5419 | 0.6781 | 0.435 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1605.45 | 2257.39 | 3077.26 | 2495.28 | 2069.46 | 2524.41 | 2988.66 | 1837.79 | 1660.18 | 2204.92 | 2759.14 | 1770.07 | 2495.28 | 1837.79 |
| Shipments to U.S. dealers | units | 888 | 983 | 1416 | 1444 | 721.676 | 775.441 | 1047.06 | 793.163 | 991.123 | 871.161 | 1147.8 | 990.929 | 4731 | 3337.34 |
| Canada and commercial | units | 92 | 98 | 129 | 108 | 92 | 98 | 129 | 108 | 92 | 98 | 129 | 108 | 427 | 427 |
| Pontoon units shipped, all channels | units | 980 | 1081 | 1545 | 1552 | 813.676 | 873.441 | 1176.06 | 901.163 | 1083.12 | 969.161 | 1276.8 | 1098.93 | 5158 | 3764.34 |
| Fishing: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 9450.43 | 4235.6 | 8153.06 | 17067.3 | 9592.19 | 4299.14 | 8275.35 | 17323.3 |   | 38906.4 |
| U.S. retail, Sable Point | units | 1060.7 | 467.872 | 897.782 | 1835.52 | 1016.58 | 455.624 | 877.024 | 1835.93 | 1031.83 | 462.458 | 890.179 | 1863.47 | 4261.87 | 4185.16 |
| Dealer stock / fiscal-year retail | % | 0.2901 | 0.3835 | 0.4776 | 0.2675 | 0.2882 | 0.4115 | 0.527 | 0.3466 | 0.3582 | 0.4615 | 0.577 | 0.3666 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1236.3 | 1634.43 | 2035.65 | 1140.13 | 1206.36 | 1722.35 | 2205.47 | 1450.67 | 1521.81 | 1960.58 | 2450.95 | 1557.39 | 1140.13 | 1450.67 |
| Shipments to U.S. dealers | units | 850 | 866 | 1299 | 940 | 1082.82 | 971.611 | 1360.15 | 1081.13 | 1102.97 | 901.226 | 1380.55 | 969.906 | 3955 | 4495.7 |
| Canada and commercial | units | 112 | 108 | 167 | 118 | 112 | 108 | 167 | 118 | 112 | 108 | 167 | 118 | 505 | 505 |
| Fishing units shipped, all channels | units | 962 | 974 | 1466 | 1058 | 1194.82 | 1079.61 | 1527.15 | 1199.13 | 1214.97 | 1009.23 | 1547.55 | 1087.91 | 4460 | 5000.7 |
| Income statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pontoon net price | \$000/boat | 39.2724 | 39.3312 | 39.6356 | 39.5747 | 39.5635 | 39.5635 | 39.5635 | 39.5635 | 40.0382 | 40.0382 | 40.0382 | 40.0382 |   |   |
| Net sales: pontoon |   | 38487 | 42517 | 61237 | 61420 | 32191.8 | 34556.3 | 46528.9 | 35653.1 | 43366.3 | 38803.5 | 51120.9 | 43999.2 | 203661 | 148930 |
| Net sales: fishing |   | 16479 | 16802 | 25126 | 18295 | 20856.4 | 18845.4 | 26657.5 | 20931.6 | 21526.3 | 17881 | 27418.8 | 19275 | 76702 | 87290.8 |
| Net sales: parts and accessories |   | 2456 | 2706 | 4570 | 4760 | 2456 | 2706 | 4570 | 4760 | 2456 | 2706 | 4570 | 4760 | 14492 | 14492 |
| Net sales |   | 57422 | 62025 | 90933 | 84475 | 55504.2 | 56107.7 | 77756.4 | 61344.7 | 67348.6 | 59390.5 | 83109.7 | 68034.2 | 294855 | 250713 |
| Materials, direct labor and freight |   | 42668 | 46305 | 67309 | 62706 | 41949.5 | 42314 | 58650.5 | 46251.5 | 50854.3 | 44795.4 | 62762.6 | 51243 | 218988 | 189165 |
| Overhead, selling, engineering and administrative |   | 10278 | 10653 | 11379 | 10991 | 10586.3 | 10660.1 | 11407.9 | 11008.2 | 10591.4 | 10989.3 | 11759.5 | 11347.9 | 43301 | 43662.5 |
| Boats repurchased from lenders (cash paid) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Loss on repurchased boats |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| EBITDA before non-recurring items |   | 4476 | 5067 | 12245 | 10778 | 2968.34 | 3133.66 | 7698.02 | 4085.01 | 5902.86 | 3605.88 | 8587.59 | 5443.3 | 32566 | 17885 |
| Non-recurring cash charges |   | 190 | 380 | 570 | 760 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 1900 | 1000 |
| Building 5 spending |   |   |   |   |   | 0 | 7000 | 10000 | 10000 | 8000 | 6000 | 0 | 0 |   | 27000 |
| Depreciation and amortization |   | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 2262.5 | 2262.5 | 7000 | 7000 |
| Interest expense |   | 362 | 355 | 665 | 745 | 436 | 1172.29 | 1404.23 | 1448.43 | 1136.38 | 1106.4 | 1282.75 | 1347.97 | 2127 | 4460.95 |
| Interest earned on construction account |   |   |   |   |   | 0 | 127.5 | 217.5 | 142.5 | 75 | 22.5 | 0 | 0 |   | 487.5 |
| Income before tax |   | 2174 | 2582 | 9260 | 7523 | 532.337 | 88.8701 | 4511.29 | 779.085 | 2841.48 | 521.973 | 4792.34 | 1582.83 | 21539 | 5911.58 |
| Income tax (paid as accrued) |   | 544 | 646 | 2315 | 1881 | 133.084 | 22.2175 | 1127.82 | 194.771 | 710.37 | 130.493 | 1198.09 | 395.708 | 5386 | 1477.89 |
| Net income |   | 1630 | 1936 | 6945 | 5642 | 399.253 | 66.6525 | 3383.46 | 584.314 | 2131.11 | 391.48 | 3594.26 | 1187.12 | 16153 | 4433.68 |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA less non-recurring charges |   |   |   |   |   | 2718.34 | 2883.66 | 7448.02 | 3835.01 | 5652.86 | 3355.88 | 8337.59 | 5193.3 |   | 16885 |
| Working capital |   |   |   |   |   | -86.8353 | -9483.1 | -7314.66 | 20369.5 | -1334.3 | -9836.02 | -9552.86 | 18969 |   | 3484.86 |
| Interest paid in cash |   | -362 | -355 | -665 | -745 | -436 | -427.289 | -485.232 | -2317.43 | -217.38 | -1975.4 | -363.746 | -2216.97 | -2127 | -3665.95 |
| Interest received |   |   |   |   |   | 0 | 127.5 | 217.5 | 142.5 | 75 | 22.5 | 0 | 0 |   | 487.5 |
| Taxes paid |   | -544 | -646 | -2315 | -1881 | -133.084 | -22.2175 | -1127.82 | -194.771 | -710.37 | -130.493 | -1198.09 | -395.708 | -5386 | -1477.89 |
| Maintenance capital expenditure |   | -2090 | -2185 | -1710 | -1615 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -7600 | -6000 |
| Building 5 spending |   |   |   |   |   | 0 | -7000 | -10000 | -10000 | -8000 | -6000 | 0 | 0 |   | -27000 |
| Boats repurchased, net of loss booked in EBITDA |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Resale of repurchased boats, two quarters later |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Term loan repayment (scheduled principal) |   | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -3000 | -3000 |
| Notes drawn |   |   |   |   |   | 0 | 48000 | 0 | 0 | 0 | 0 | 0 | 0 |   | 48000 |
| Fees and expenses |   |   |   |   |   | 0 | -700 | 0 | 0 | 0 | 0 | 0 | 0 |   | -700 |
| Distributions |   | 0 | -10000 | 0 | -10000 | 0 | -1500 | 0 | -1500 | 0 | -1500 | 0 | -1500 | -20000 | -3000 |
| Cash flow before revolver |   |   |   |   |   | -187.582 | 29628.6 | -13512.2 | 8084.77 | -6784.19 | -18313.5 | -5027.11 | 17799.6 |   | 24013.5 |
| Balance sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating cash |   | 3031 | 2963 | 2982 | 2982 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 2982 | 3000 |
| Construction account |   | 0 | 0 | 0 | 0 | 0 | 34000 | 24000 | 14000 | 6000 | 0 | 0 | 0 | 0 | 14000 |
| Trade receivables |   | 8523 | 11046 | 30119 | 18147 | 8334.43 | 10158.4 | 22909.7 | 11682.4 | 10113 | 10752.8 | 24487 | 12956.3 | 18147 | 11682.4 |

… (31 more rows and more columns in the original file)

**Sheet: Downside - offered**

| Downside case on the terms offered: retail falls as in FY2009 and FY2010 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \$ thousands unless stated. FY2026 actual (unaudited); FY2027-FY2028 forecast. Scenario and terms numbers pick the column on sheet Assumptions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario number: 1 Base, 2 Downside, 3 Recession, 4 Dealers hold stock | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terms: 1 offered, 2 ours | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter number |   |   |   |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |   |
|   |   | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Q3 FY27 | Q4 FY27 | Q1 FY28 | Q2 FY28 | Q3 FY28 | Q4 FY28 | FY2026 | FY2027 |
| Pontoon: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 9774.61 | 2730.03 | 4964.41 | 16559.7 | 8874.64 | 2478.67 | 4507.33 | 15035 |   | 34028.8 |
| U.S. retail, Sable Point | units | 1186.55 | 331.06 | 596.133 | 2025.98 | 875.511 | 244.529 | 444.662 | 1483.26 | 794.901 | 222.015 | 403.721 | 1346.69 | 4139.72 | 3047.96 |
| Dealer stock / fiscal-year retail | % | 0.3878 | 0.5453 | 0.7434 | 0.6028 | 0.688 | 0.7719 | 0.8281 | 0.515 | 0.458 | 0.5819 | 0.6981 | 0.435 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1605.45 | 2257.39 | 3077.26 | 2495.28 | 2097.1 | 2352.78 | 2524.12 | 1569.82 | 1267.53 | 1610.36 | 1931.96 | 1203.9 | 2495.28 | 1569.82 |
| Shipments to U.S. dealers | units | 888 | 983 | 1416 | 1444 | 477.333 | 500.204 | 616.002 | 528.965 | 492.608 | 564.842 | 725.324 | 618.628 | 4731 | 2122.5 |
| Canada and commercial | units | 92 | 98 | 129 | 108 | 67.737 | 72.1546 | 94.979 | 79.5173 | 61.5003 | 65.5112 | 86.2341 | 72.196 | 427 | 314.388 |
| Pontoon units shipped, all channels | units | 980 | 1081 | 1545 | 1552 | 545.07 | 572.358 | 710.981 | 608.482 | 554.108 | 630.353 | 811.559 | 690.824 | 5158 | 2436.89 |
| Fishing: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 7507.19 | 3364.66 | 6476.59 | 13557.9 | 6851.12 | 3070.62 | 5910.59 | 12373 |   | 30906.3 |
| U.S. retail, Sable Point | units | 1060.7 | 467.872 | 897.782 | 1835.52 | 807.548 | 361.936 | 696.686 | 1458.42 | 736.975 | 330.306 | 635.801 | 1330.96 | 4261.87 | 3324.59 |
| Dealer stock / fiscal-year retail | % | 0.2901 | 0.3835 | 0.4776 | 0.2675 | 0.3582 | 0.4415 | 0.537 | 0.3366 | 0.3482 | 0.4515 | 0.567 | 0.3666 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1236.3 | 1634.43 | 2035.65 | 1140.13 | 1191.03 | 1467.93 | 1785.22 | 1119.13 | 1056.6 | 1369.98 | 1720.23 | 1112.35 | 1140.13 | 1119.13 |
| Shipments to U.S. dealers | units | 850 | 866 | 1299 | 940 | 858.445 | 638.841 | 1013.98 | 792.329 | 674.441 | 643.692 | 986.043 | 723.086 | 3955 | 3303.59 |
| Canada and commercial | units | 112 | 108 | 167 | 118 | 87.3686 | 84.2483 | 130.273 | 92.0491 | 79.7333 | 76.8857 | 118.888 | 84.0047 | 505 | 393.939 |
| Fishing units shipped, all channels | units | 962 | 974 | 1466 | 1058 | 945.814 | 723.089 | 1144.25 | 884.378 | 754.174 | 720.577 | 1104.93 | 807.09 | 4460 | 3697.53 |
| Income statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pontoon net price | \$000/boat | 39.2724 | 39.3312 | 39.6356 | 39.5747 | 38.7738 | 38.7738 | 38.7738 | 38.7738 | 39.6268 | 39.6268 | 39.6268 | 39.6268 |   |   |
| Net sales: pontoon |   | 38487 | 42517 | 61237 | 61420 | 21134.4 | 22192.5 | 27567.4 | 23593.1 | 21957.5 | 24978.9 | 32159.5 | 27375.1 | 203661 | 94487.5 |
| Net sales: fishing |   | 16479 | 16802 | 25126 | 18295 | 16509.9 | 12622 | 19973.7 | 15437.5 | 13362.1 | 12766.9 | 19576.7 | 14299.7 | 76702 | 64543.1 |
| Net sales: parts and accessories |   | 2456 | 2706 | 4570 | 4760 | 2259.52 | 2489.52 | 4204.4 | 4379.2 | 2191.73 | 2414.83 | 4078.27 | 4247.82 | 14492 | 13332.6 |
| Net sales |   | 57422 | 62025 | 90933 | 84475 | 39903.8 | 37304.1 | 51745.5 | 43409.8 | 37511.4 | 40160.6 | 55814.4 | 45922.6 | 294855 | 172363 |
| Materials, direct labor and freight |   | 42668 | 46305 | 67309 | 62706 | 30246.6 | 28199.8 | 39160.3 | 32801.7 | 28004 | 29936.3 | 41651.8 | 34209.3 | 218988 | 130408 |
| Overhead, selling, engineering and administrative |   | 10278 | 10653 | 11379 | 10991 | 10586.3 | 10597.6 | 11345.4 | 10945.7 | 10528.9 | 10926.8 | 11697 | 11285.4 | 43301 | 43475 |
| Boats repurchased from lenders (cash paid) |   |   |   |   |   | 0 | 0 | 2492.25 | 2492.25 | 0 | 0 | 0 | 0 |   | 4984.49 |
| Loss on repurchased boats |   |   |   |   |   | 0 | 0 | 623.062 | 623.062 | 0 | 0 | 0 | 0 |   | 1246.12 |
| EBITDA before non-recurring items |   | 4476 | 5067 | 12245 | 10778 | -929.173 | -1493.29 | 616.774 | -960.643 | -1021.53 | -702.537 | 2465.66 | 427.945 | 32566 | -2766.33 |
| Non-recurring cash charges |   | 190 | 380 | 570 | 760 | 500 | 500 | 500 | 500 | 250 | 250 | 250 | 250 | 1900 | 2000 |
| Building 5 spending |   |   |   |   |   | 0 | 7000 | 10000 | 10000 | 8000 | 6000 | 0 | 0 |   | 27000 |
| Depreciation and amortization |   | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 2262.5 | 2262.5 | 7000 | 7000 |
| Interest expense |   | 362 | 355 | 665 | 745 | 354.25 | 1131.69 | 1378.06 | 1443.34 | 1263.65 | 1276.76 | 1367.64 | 1429.15 | 2127 | 4307.34 |
| Interest earned on construction account |   |   |   |   |   | 0 | 127.5 | 217.5 | 142.5 | 75 | 22.5 | 0 | 0 |   | 487.5 |
| Income before tax |   | 2174 | 2582 | 9260 | 7523 | -3533.42 | -4747.49 | -2793.78 | -4511.48 | -4210.18 | -3956.79 | -1414.48 | -3513.71 | 21539 | -15586.2 |
| Income tax (paid as accrued) |   | 544 | 646 | 2315 | 1881 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5386 | 0 |
| Net income |   | 1630 | 1936 | 6945 | 5642 | -3533.42 | -4747.49 | -2793.78 | -4511.48 | -4210.18 | -3956.79 | -1414.48 | -3513.71 | 16153 | -15586.2 |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA less non-recurring charges |   |   |   |   |   | -1429.17 | -1993.29 | 116.774 | -1460.64 | -1271.53 | -952.537 | 2215.66 | 177.945 |   | -4766.33 |
| Working capital |   |   |   |   |   | 555.838 | -6864.05 | -1777.8 | 16523.3 | -422.311 | -6123.12 | -6363.96 | 12598.9 |   | 8437.27 |
| Interest paid in cash |   | -362 | -355 | -665 | -745 | -354.25 | -386.693 | -459.058 | -2312.34 | -344.648 | -2145.76 | -448.644 | -2298.15 | -2127 | -3512.34 |
| Interest received |   |   |   |   |   | 0 | 127.5 | 217.5 | 142.5 | 75 | 22.5 | 0 | 0 |   | 487.5 |
| Taxes paid |   | -544 | -646 | -2315 | -1881 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -5386 | 0 |
| Maintenance capital expenditure |   | -2090 | -2185 | -1710 | -1615 | -1250 | -1250 | -1250 | -1250 | -1125 | -1125 | -1125 | -1125 | -7600 | -5000 |
| Building 5 spending |   |   |   |   |   | 0 | -7000 | -10000 | -10000 | -8000 | -6000 | 0 | 0 |   | -27000 |
| Boats repurchased, net of loss booked in EBITDA |   |   |   |   |   | 0 | 0 | -1869.19 | -1869.19 | 0 | 0 | 0 | 0 |   | -3738.37 |
| Resale of repurchased boats, two quarters later |   |   |   |   |   | 0 | 0 | 0 | 0 | 1869.19 | 1869.19 | 0 | 0 |   | 0 |
| Term loan repayment (scheduled principal) |   | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -3000 | -3000 |
| Notes drawn |   |   |   |   |   | 0 | 48000 | 0 | 0 | 0 | 0 | 0 | 0 |   | 48000 |
| Fees and expenses |   |   |   |   |   | 0 | -700 | 0 | 0 | 0 | 0 | 0 | 0 |   | -700 |
| Distributions |   | 0 | -10000 | 0 | -10000 | 0 | -1500 | 0 | -1500 | 0 | 0 | 0 | 0 | -20000 | -3000 |
| Cash flow before revolver |   |   |   |   |   | -3227.58 | 27683.5 | -15771.8 | -2476.39 | -9969.3 | -15204.7 | -6471.94 | 8603.7 |   | 6207.73 |
| Balance sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating cash |   | 3031 | 2963 | 2982 | 2982 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 2982 | 3000 |
| Construction account |   | 0 | 0 | 0 | 0 | 0 | 34000 | 24000 | 14000 | 6000 | 0 | 0 | 0 | 0 | 14000 |
| Trade receivables |   | 8523 | 11046 | 30119 | 18147 | 5991.9 | 6753.97 | 15246 | 8266.9 | 5632.66 | 7271.14 | 16444.9 | 8745.44 | 18147 | 8266.9 |

… (31 more rows and more columns in the original file)

**Sheet: Recession - offered**

| House view recession case on the terms offered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \$ thousands unless stated. FY2026 actual (unaudited); FY2027-FY2028 forecast. Scenario and terms numbers pick the column on sheet Assumptions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario number: 1 Base, 2 Downside, 3 Recession, 4 Dealers hold stock | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terms: 1 offered, 2 ours | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter number |   |   |   |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |   |
|   |   | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Q3 FY27 | Q4 FY27 | Q1 FY28 | Q2 FY28 | Q3 FY28 | Q4 FY28 | FY2026 | FY2027 |
| Pontoon: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 11118.5 | 3105.38 | 5646.96 | 18836.5 | 10507 | 2934.58 | 5336.37 | 17800.5 |   | 38707.3 |
| U.S. retail, Sable Point | units | 1186.55 | 331.06 | 596.133 | 2025.98 | 995.884 | 278.149 | 505.798 | 1687.19 | 941.11 | 262.851 | 477.979 | 1594.39 | 4139.72 | 3467.02 |
| Dealer stock / fiscal-year retail | % | 0.3878 | 0.5453 | 0.7434 | 0.6028 | 0.608 | 0.7119 | 0.7981 | 0.495 | 0.428 | 0.5519 | 0.6881 | 0.435 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1605.45 | 2257.39 | 3077.26 | 2495.28 | 2108.07 | 2468.23 | 2767.14 | 1716.32 | 1402.38 | 1808.27 | 2254.55 | 1425.34 | 2495.28 | 1716.32 |
| Shipments to U.S. dealers | units | 888 | 983 | 1416 | 1444 | 608.669 | 638.316 | 804.705 | 636.361 | 627.177 | 668.735 | 924.263 | 765.178 | 4731 | 2688.05 |
| Canada and commercial | units | 92 | 98 | 129 | 108 | 77.05 | 82.075 | 108.037 | 90.45 | 72.8123 | 77.5609 | 102.095 | 85.4753 | 427 | 357.613 |
| Pontoon units shipped, all channels | units | 980 | 1081 | 1545 | 1552 | 685.719 | 720.391 | 912.742 | 726.811 | 699.989 | 746.296 | 1026.36 | 850.653 | 5158 | 3045.66 |
| Fishing: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 8632.42 | 3868.98 | 7447.34 | 15590 | 8338.92 | 3737.43 | 7194.13 | 15059.9 |   | 35538.7 |
| U.S. retail, Sable Point | units | 1060.7 | 467.872 | 897.782 | 1835.52 | 928.589 | 416.186 | 801.11 | 1677.01 | 897.017 | 402.035 | 773.872 | 1620 | 4261.87 | 3822.9 |
| Dealer stock / fiscal-year retail | % | 0.2901 | 0.3835 | 0.4776 | 0.2675 | 0.3282 | 0.4315 | 0.537 | 0.3466 | 0.3582 | 0.4615 | 0.577 | 0.3666 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1236.3 | 1634.43 | 2035.65 | 1140.13 | 1254.86 | 1649.72 | 2052.8 | 1325.1 | 1322.98 | 1704.42 | 2130.72 | 1353.91 | 1140.13 | 1325.1 |
| Shipments to U.S. dealers | units | 850 | 866 | 1299 | 940 | 1043.32 | 811.052 | 1204.19 | 949.317 | 894.892 | 783.476 | 1200.17 | 843.182 | 3955 | 4007.87 |
| Canada and commercial | units | 112 | 108 | 167 | 118 | 100.464 | 96.876 | 149.799 | 105.846 | 97.0482 | 93.5822 | 144.706 | 102.247 | 505 | 452.985 |
| Fishing units shipped, all channels | units | 962 | 974 | 1466 | 1058 | 1143.78 | 907.928 | 1353.99 | 1055.16 | 991.94 | 877.058 | 1344.88 | 945.43 | 4460 | 4460.86 |
| Income statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pontoon net price | \$000/boat | 39.2724 | 39.3312 | 39.6356 | 39.5747 | 39.1686 | 39.1686 | 39.1686 | 39.1686 | 39.8345 | 39.8345 | 39.8345 | 39.8345 |   |   |
| Net sales: pontoon |   | 38487 | 42517 | 61237 | 61420 | 26858.7 | 28216.7 | 35750.9 | 28468.2 | 27883.7 | 29728.3 | 40884.4 | 33885.3 | 203661 | 119294 |
| Net sales: fishing |   | 16479 | 16802 | 25126 | 18295 | 19965.5 | 15848.5 | 23634.8 | 18418.6 | 17574.8 | 15539.3 | 23828 | 16750.7 | 76702 | 77867.5 |
| Net sales: parts and accessories |   | 2456 | 2706 | 4570 | 4760 | 2357.76 | 2597.76 | 4387.2 | 4569.6 | 2334.18 | 2571.78 | 4343.33 | 4523.9 | 14492 | 13912.3 |
| Net sales |   | 57422 | 62025 | 90933 | 84475 | 49182 | 46663 | 63772.9 | 51456.4 | 47792.7 | 47839.4 | 69055.8 | 55159.9 | 294855 | 211074 |
| Materials, direct labor and freight |   | 42668 | 46305 | 67309 | 62706 | 37252.4 | 35239.2 | 48208.6 | 38859.1 | 35930.6 | 35894.5 | 51852 | 41328.9 | 218988 | 159559 |
| Overhead, selling, engineering and administrative |   | 10278 | 10653 | 11379 | 10991 | 10586.3 | 10597.6 | 11345.4 | 10945.7 | 10528.9 | 10926.8 | 11697 | 11285.4 | 43301 | 43475 |
| Boats repurchased from lenders (cash paid) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Loss on repurchased boats |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| EBITDA before non-recurring items |   | 4476 | 5067 | 12245 | 10778 | 1343.27 | 826.273 | 4218.91 | 1651.61 | 1333.16 | 1018.14 | 5506.81 | 2545.69 | 32566 | 8040.06 |
| Non-recurring cash charges |   | 190 | 380 | 570 | 760 | 500 | 500 | 500 | 500 | 250 | 250 | 250 | 250 | 1900 | 2000 |
| Building 5 spending |   |   |   |   |   | 0 | 7000 | 10000 | 10000 | 8000 | 6000 | 0 | 0 |   | 27000 |
| Depreciation and amortization |   | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 2262.5 | 2262.5 | 7000 | 7000 |
| Interest expense |   | 362 | 355 | 665 | 745 | 354.25 | 1107.07 | 1341.36 | 1368.63 | 1131.97 | 1140.36 | 1245.63 | 1289.78 | 2127 | 4171.32 |
| Interest earned on construction account |   |   |   |   |   | 0 | 127.5 | 217.5 | 142.5 | 75 | 22.5 | 0 | 0 |   | 487.5 |
| Income before tax |   | 2174 | 2582 | 9260 | 7523 | -1260.98 | -2403.3 | 845.046 | -1824.52 | -1723.81 | -2099.72 | 1748.67 | -1256.59 | 21539 | -4643.76 |
| Income tax (paid as accrued) |   | 544 | 646 | 2315 | 1881 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5386 | 0 |
| Net income |   | 1630 | 1936 | 6945 | 5642 | -1260.98 | -2403.3 | 845.046 | -1824.52 | -1723.81 | -2099.72 | 1748.67 | -1256.59 | 16153 | -4643.76 |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA less non-recurring charges |   |   |   |   |   | 843.269 | 326.273 | 3718.91 | 1151.61 | 1083.16 | 768.141 | 5256.81 | 2295.69 |   | 6040.06 |
| Working capital |   |   |   |   |   | 177.271 | -8279.21 | -4362.07 | 18469.4 | -600.788 | -7448.77 | -7911.66 | 15444.5 |   | 6005.42 |
| Interest paid in cash |   | -362 | -355 | -665 | -745 | -354.25 | -362.072 | -422.36 | -2237.63 | -212.972 | -2009.36 | -326.633 | -2158.78 | -2127 | -3376.32 |
| Interest received |   |   |   |   |   | 0 | 127.5 | 217.5 | 142.5 | 75 | 22.5 | 0 | 0 |   | 487.5 |
| Taxes paid |   | -544 | -646 | -2315 | -1881 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -5386 | 0 |
| Maintenance capital expenditure |   | -2090 | -2185 | -1710 | -1615 | -1250 | -1250 | -1250 | -1250 | -1125 | -1125 | -1125 | -1125 | -7600 | -5000 |
| Building 5 spending |   |   |   |   |   | 0 | -7000 | -10000 | -10000 | -8000 | -6000 | 0 | 0 |   | -27000 |
| Boats repurchased, net of loss booked in EBITDA |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Resale of repurchased boats, two quarters later |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Term loan repayment (scheduled principal) |   | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -3000 | -3000 |
| Notes drawn |   |   |   |   |   | 0 | 48000 | 0 | 0 | 0 | 0 | 0 | 0 |   | 48000 |
| Fees and expenses |   |   |   |   |   | 0 | -700 | 0 | 0 | 0 | 0 | 0 | 0 |   | -700 |
| Distributions |   | 0 | -10000 | 0 | -10000 | 0 | -1500 | 0 | -1500 | 0 | 0 | 0 | 0 | -20000 | -3000 |
| Cash flow before revolver |   |   |   |   |   | -1333.71 | 28612.5 | -12848 | 4025.9 | -9530.6 | -16542.5 | -4856.48 | 13706.4 |   | 18456.7 |
| Balance sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating cash |   | 3031 | 2963 | 2982 | 2982 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 2982 | 3000 |
| Construction account |   | 0 | 0 | 0 | 0 | 0 | 34000 | 24000 | 14000 | 6000 | 0 | 0 | 0 | 0 | 14000 |
| Trade receivables |   | 8523 | 11046 | 30119 | 18147 | 7385.09 | 8448.42 | 18789.7 | 9799.29 | 7176.48 | 8661.42 | 20346.2 | 10504.6 | 18147 | 9799.29 |

… (31 more rows and more columns in the original file)

**Sheet: Dealers hold - offered**

| Base retail, but dealers keep stock at the June 2026 level; terms offered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \$ thousands unless stated. FY2026 actual (unaudited); FY2027-FY2028 forecast. Scenario and terms numbers pick the column on sheet Assumptions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario number: 1 Base, 2 Downside, 3 Recession, 4 Dealers hold stock | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terms: 1 offered, 2 ours | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter number |   |   |   |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |   |
|   |   | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Q3 FY27 | Q4 FY27 | Q1 FY28 | Q2 FY28 | Q3 FY28 | Q4 FY28 | FY2026 | FY2027 |
| Pontoon: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 12811.2 | 3578.14 | 6506.64 | 21704.1 | 13048.2 | 3644.33 | 6627.02 | 22105.7 |   | 44600.1 |
| U.S. retail, Sable Point | units | 1186.55 | 331.06 | 596.133 | 2025.98 | 1147.5 | 320.494 | 582.8 | 1944.04 | 1168.72 | 326.423 | 593.582 | 1980.01 | 4139.72 | 3994.83 |
| Dealer stock / fiscal-year retail | % | 0.3878 | 0.5453 | 0.7434 | 0.6028 | 0.556 | 0.6999 | 0.8461 | 0.603 | 0.556 | 0.6999 | 0.8461 | 0.603 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1605.45 | 2257.39 | 3077.26 | 2495.28 | 2221.26 | 2796.06 | 3380.16 | 2409.05 | 2262.36 | 2847.78 | 3442.69 | 2453.61 | 2495.28 | 2409.05 |
| Shipments to U.S. dealers | units | 888 | 983 | 1416 | 1444 | 873.48 | 895.286 | 1166.9 | 972.93 | 1022.03 | 911.848 | 1188.49 | 990.929 | 4731 | 3908.6 |
| Canada and commercial | units | 92 | 98 | 129 | 108 | 92 | 98 | 129 | 108 | 92 | 98 | 129 | 108 | 427 | 427 |
| Pontoon units shipped, all channels | units | 980 | 1081 | 1545 | 1552 | 965.48 | 993.286 | 1295.9 | 1080.93 | 1114.03 | 1009.85 | 1317.49 | 1098.93 | 5158 | 4335.6 |
| Fishing: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 9450.43 | 4235.6 | 8153.06 | 17067.3 | 9592.19 | 4299.14 | 8275.35 | 17323.3 |   | 38906.4 |
| U.S. retail, Sable Point | units | 1060.7 | 467.872 | 897.782 | 1835.52 | 1016.58 | 455.624 | 877.024 | 1835.93 | 1031.83 | 462.458 | 890.179 | 1863.47 | 4261.87 | 4185.16 |
| Dealer stock / fiscal-year retail | % | 0.2901 | 0.3835 | 0.4776 | 0.2675 | 0.2882 | 0.4115 | 0.527 | 0.3466 | 0.3582 | 0.4615 | 0.577 | 0.3666 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1236.3 | 1634.43 | 2035.65 | 1140.13 | 1206.36 | 1722.35 | 2205.47 | 1450.67 | 1521.81 | 1960.58 | 2450.95 | 1557.39 | 1140.13 | 1450.67 |
| Shipments to U.S. dealers | units | 850 | 866 | 1299 | 940 | 1082.82 | 971.611 | 1360.15 | 1081.13 | 1102.97 | 901.226 | 1380.55 | 969.906 | 3955 | 4495.7 |
| Canada and commercial | units | 112 | 108 | 167 | 118 | 112 | 108 | 167 | 118 | 112 | 108 | 167 | 118 | 505 | 505 |
| Fishing units shipped, all channels | units | 962 | 974 | 1466 | 1058 | 1194.82 | 1079.61 | 1527.15 | 1199.13 | 1214.97 | 1009.23 | 1547.55 | 1087.91 | 4460 | 5000.7 |
| Income statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pontoon net price | \$000/boat | 39.2724 | 39.3312 | 39.6356 | 39.5747 | 39.5635 | 39.5635 | 39.5635 | 39.5635 | 40.0382 | 40.0382 | 40.0382 | 40.0382 |   |   |
| Net sales: pontoon |   | 38487 | 42517 | 61237 | 61420 | 38197.7 | 39297.8 | 51270.4 | 42765.3 | 44604 | 40432.5 | 52749.9 | 43999.2 | 203661 | 171531 |
| Net sales: fishing |   | 16479 | 16802 | 25126 | 18295 | 20856.4 | 18845.4 | 26657.5 | 20931.6 | 21526.3 | 17881 | 27418.8 | 19275 | 76702 | 87290.8 |
| Net sales: parts and accessories |   | 2456 | 2706 | 4570 | 4760 | 2456 | 2706 | 4570 | 4760 | 2456 | 2706 | 4570 | 4760 | 14492 | 14492 |
| Net sales |   | 57422 | 62025 | 90933 | 84475 | 61510.1 | 60849.2 | 82497.8 | 68456.9 | 68586.3 | 61019.6 | 84738.7 | 68034.2 | 294855 | 273314 |
| Materials, direct labor and freight |   | 42668 | 46305 | 67309 | 62706 | 46403 | 45829.9 | 62166.4 | 51525.4 | 51774.8 | 46006.9 | 63974.2 | 51243 | 218988 | 205925 |
| Overhead, selling, engineering and administrative |   | 10278 | 10653 | 11379 | 10991 | 10586.3 | 10660.1 | 11407.9 | 11008.2 | 10591.4 | 10989.3 | 11759.5 | 11347.9 | 43301 | 43662.5 |
| Boats repurchased from lenders (cash paid) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Loss on repurchased boats |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| EBITDA before non-recurring items |   | 4476 | 5067 | 12245 | 10778 | 4520.69 | 4359.2 | 8923.56 | 5923.33 | 6220.04 | 4023.36 | 9005.07 | 5443.3 | 32566 | 23726.8 |
| Non-recurring cash charges |   | 190 | 380 | 570 | 760 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 1900 | 1000 |
| Building 5 spending |   |   |   |   |   | 0 | 7000 | 10000 | 10000 | 8000 | 6000 | 0 | 0 |   | 27000 |
| Depreciation and amortization |   | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 2262.5 | 2262.5 | 7000 | 7000 |
| Interest expense |   | 362 | 355 | 665 | 745 | 436 | 1157.69 | 1387.29 | 1433.23 | 1091.58 | 1056.25 | 1228.99 | 1286.96 | 2127 | 4414.2 |
| Interest earned on construction account |   |   |   |   |   | 0 | 127.5 | 217.5 | 142.5 | 75 | 22.5 | 0 | 0 |   | 487.5 |
| Income before tax |   | 2174 | 2582 | 9260 | 7523 | 2084.69 | 1329.02 | 5753.77 | 2632.6 | 3203.46 | 989.61 | 5263.58 | 1643.84 | 21539 | 11800.1 |
| Income tax (paid as accrued) |   | 544 | 646 | 2315 | 1881 | 521.174 | 332.255 | 1438.44 | 658.151 | 800.865 | 247.402 | 1315.9 | 410.961 | 5386 | 2950.02 |
| Net income |   | 1630 | 1936 | 6945 | 5642 | 1563.52 | 996.764 | 4315.33 | 1974.45 | 2402.6 | 742.207 | 3947.69 | 1232.88 | 16153 | 8850.07 |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA less non-recurring charges |   |   |   |   |   | 4270.69 | 4109.2 | 8673.56 | 5673.33 | 5970.04 | 3773.36 | 8755.07 | 5193.3 |   | 22726.8 |
| Working capital |   |   |   |   |   | -338.416 | -10266.9 | -8355.38 | 20966.8 | -1120.16 | -10085 | -9430.51 | 20114.1 |   | 2006.07 |
| Interest paid in cash |   | -362 | -355 | -665 | -745 | -436 | -412.686 | -468.289 | -2302.23 | -172.582 | -1925.25 | -309.99 | -2155.96 | -2127 | -3619.2 |
| Interest received |   |   |   |   |   | 0 | 127.5 | 217.5 | 142.5 | 75 | 22.5 | 0 | 0 |   | 487.5 |
| Taxes paid |   | -544 | -646 | -2315 | -1881 | -521.174 | -332.255 | -1438.44 | -658.151 | -800.865 | -247.402 | -1315.9 | -410.961 | -5386 | -2950.02 |
| Maintenance capital expenditure |   | -2090 | -2185 | -1710 | -1615 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -7600 | -6000 |
| Building 5 spending |   |   |   |   |   | 0 | -7000 | -10000 | -10000 | -8000 | -6000 | 0 | 0 |   | -27000 |
| Boats repurchased, net of loss booked in EBITDA |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Resale of repurchased boats, two quarters later |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Term loan repayment (scheduled principal) |   | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -3000 | -3000 |
| Notes drawn |   |   |   |   |   | 0 | 48000 | 0 | 0 | 0 | 0 | 0 | 0 |   | 48000 |
| Fees and expenses |   |   |   |   |   | 0 | -700 | 0 | 0 | 0 | 0 | 0 | 0 |   | -700 |
| Distributions |   | 0 | -10000 | 0 | -10000 | 0 | -1500 | 0 | -1500 | 0 | -1500 | 0 | -1500 | -20000 | -3000 |
| Cash flow before revolver |   |   |   |   |   | 725.105 | 29774.8 | -13621.1 | 10072.3 | -6298.56 | -18211.8 | -4551.33 | 18990.5 |   | 26951.1 |
| Balance sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating cash |   | 3031 | 2963 | 2982 | 2982 | 3000 | 3000 | 3000 | 3000 | 3134.58 | 3000 | 3000 | 5361.94 | 2982 | 3000 |
| Construction account |   | 0 | 0 | 0 | 0 | 0 | 34000 | 24000 | 14000 | 6000 | 0 | 0 | 0 | 0 | 14000 |
| Trade receivables |   | 8523 | 11046 | 30119 | 18147 | 9236.26 | 11016.9 | 24306.7 | 13036.8 | 10298.8 | 11047.7 | 24967 | 12956.3 | 18147 | 13036.8 |

… (31 more rows and more columns in the original file)

**Sheet: Base - our terms**

| Base case on our terms: first drawing only, Building 5 not started |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \$ thousands unless stated. FY2026 actual (unaudited); FY2027-FY2028 forecast. Scenario and terms numbers pick the column on sheet Assumptions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario number: 1 Base, 2 Downside, 3 Recession, 4 Dealers hold stock | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terms: 1 offered, 2 ours | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter number |   |   |   |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |   |
|   |   | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Q3 FY27 | Q4 FY27 | Q1 FY28 | Q2 FY28 | Q3 FY28 | Q4 FY28 | FY2026 | FY2027 |
| Pontoon: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 12811.2 | 3578.14 | 6506.64 | 21704.1 | 13048.2 | 3644.33 | 6627.02 | 22105.7 |   | 44600.1 |
| U.S. retail, Sable Point | units | 1186.55 | 331.06 | 596.133 | 2025.98 | 1147.5 | 320.494 | 582.8 | 1944.04 | 1168.72 | 326.423 | 593.582 | 1980.01 | 4139.72 | 3994.83 |
| Dealer stock / fiscal-year retail | % | 0.3878 | 0.5453 | 0.7434 | 0.6028 | 0.518 | 0.6319 | 0.7481 | 0.46 | 0.408 | 0.5419 | 0.6781 | 0.435 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1605.45 | 2257.39 | 3077.26 | 2495.28 | 2069.46 | 2524.41 | 2988.66 | 1837.79 | 1660.18 | 2204.92 | 2759.14 | 1770.07 | 2495.28 | 1837.79 |
| Shipments to U.S. dealers | units | 888 | 983 | 1416 | 1444 | 721.676 | 775.441 | 1047.06 | 793.163 | 991.123 | 871.161 | 1147.8 | 990.929 | 4731 | 3337.34 |
| Canada and commercial | units | 92 | 98 | 129 | 108 | 92 | 98 | 129 | 108 | 92 | 98 | 129 | 108 | 427 | 427 |
| Pontoon units shipped, all channels | units | 980 | 1081 | 1545 | 1552 | 813.676 | 873.441 | 1176.06 | 901.163 | 1083.12 | 969.161 | 1276.8 | 1098.93 | 5158 | 3764.34 |
| Fishing: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 9450.43 | 4235.6 | 8153.06 | 17067.3 | 9592.19 | 4299.14 | 8275.35 | 17323.3 |   | 38906.4 |
| U.S. retail, Sable Point | units | 1060.7 | 467.872 | 897.782 | 1835.52 | 1016.58 | 455.624 | 877.024 | 1835.93 | 1031.83 | 462.458 | 890.179 | 1863.47 | 4261.87 | 4185.16 |
| Dealer stock / fiscal-year retail | % | 0.2901 | 0.3835 | 0.4776 | 0.2675 | 0.2882 | 0.4115 | 0.527 | 0.3466 | 0.3582 | 0.4615 | 0.577 | 0.3666 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1236.3 | 1634.43 | 2035.65 | 1140.13 | 1206.36 | 1722.35 | 2205.47 | 1450.67 | 1521.81 | 1960.58 | 2450.95 | 1557.39 | 1140.13 | 1450.67 |
| Shipments to U.S. dealers | units | 850 | 866 | 1299 | 940 | 1082.82 | 971.611 | 1360.15 | 1081.13 | 1102.97 | 901.226 | 1380.55 | 969.906 | 3955 | 4495.7 |
| Canada and commercial | units | 112 | 108 | 167 | 118 | 112 | 108 | 167 | 118 | 112 | 108 | 167 | 118 | 505 | 505 |
| Fishing units shipped, all channels | units | 962 | 974 | 1466 | 1058 | 1194.82 | 1079.61 | 1527.15 | 1199.13 | 1214.97 | 1009.23 | 1547.55 | 1087.91 | 4460 | 5000.7 |
| Income statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pontoon net price | \$000/boat | 39.2724 | 39.3312 | 39.6356 | 39.5747 | 39.5635 | 39.5635 | 39.5635 | 39.5635 | 40.0382 | 40.0382 | 40.0382 | 40.0382 |   |   |
| Net sales: pontoon |   | 38487 | 42517 | 61237 | 61420 | 32191.8 | 34556.3 | 46528.9 | 35653.1 | 43366.3 | 38803.5 | 51120.9 | 43999.2 | 203661 | 148930 |
| Net sales: fishing |   | 16479 | 16802 | 25126 | 18295 | 20856.4 | 18845.4 | 26657.5 | 20931.6 | 21526.3 | 17881 | 27418.8 | 19275 | 76702 | 87290.8 |
| Net sales: parts and accessories |   | 2456 | 2706 | 4570 | 4760 | 2456 | 2706 | 4570 | 4760 | 2456 | 2706 | 4570 | 4760 | 14492 | 14492 |
| Net sales |   | 57422 | 62025 | 90933 | 84475 | 55504.2 | 56107.7 | 77756.4 | 61344.7 | 67348.6 | 59390.5 | 83109.7 | 68034.2 | 294855 | 250713 |
| Materials, direct labor and freight |   | 42668 | 46305 | 67309 | 62706 | 41949.5 | 42314 | 58650.5 | 46251.5 | 50854.3 | 44795.4 | 62762.6 | 51243 | 218988 | 189165 |
| Overhead, selling, engineering and administrative |   | 10278 | 10653 | 11379 | 10991 | 10586.3 | 10660.1 | 11407.9 | 11008.2 | 10591.4 | 10989.3 | 11759.5 | 11347.9 | 43301 | 43662.5 |
| Boats repurchased from lenders (cash paid) |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Loss on repurchased boats |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| EBITDA before non-recurring items |   | 4476 | 5067 | 12245 | 10778 | 2968.34 | 3133.66 | 7698.02 | 4085.01 | 5902.86 | 3605.88 | 8587.59 | 5443.3 | 32566 | 17885 |
| Non-recurring cash charges |   | 190 | 380 | 570 | 760 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 250 | 1900 | 1000 |
| Building 5 spending |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Depreciation and amortization |   | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 7000 | 7000 |
| Interest expense |   | 362 | 355 | 665 | 745 | 436 | 578.644 | 696.445 | 746.975 | 416.378 | 339.417 | 495.601 | 565.423 | 2127 | 2458.06 |
| Interest earned on construction account |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Income before tax |   | 2174 | 2582 | 9260 | 7523 | 532.337 | 555.016 | 5001.57 | 1338.04 | 3486.48 | 1266.46 | 6091.99 | 2877.88 | 21539 | 7426.96 |
| Income tax (paid as accrued) |   | 544 | 646 | 2315 | 1881 | 133.084 | 138.754 | 1250.39 | 334.509 | 871.621 | 316.615 | 1523 | 719.47 | 5386 | 1856.74 |
| Net income |   | 1630 | 1936 | 6945 | 5642 | 399.253 | 416.262 | 3751.18 | 1003.53 | 2614.86 | 949.843 | 4568.99 | 2158.41 | 16153 | 5570.22 |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA less non-recurring charges |   |   |   |   |   | 2718.34 | 2883.66 | 7448.02 | 3835.01 | 5652.86 | 3355.88 | 8337.59 | 5193.3 |   | 16885 |
| Working capital |   |   |   |   |   | -86.8353 | -9483.1 | -7314.66 | 20369.5 | -1334.3 | -9836.02 | -9552.86 | 18969 |   | 3484.86 |
| Interest paid in cash |   | -362 | -355 | -665 | -745 | -436 | -469.998 | -541.07 | -852.35 | -261.003 | -444.792 | -340.226 | -670.798 | -2127 | -2299.42 |
| Interest received |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Taxes paid |   | -544 | -646 | -2315 | -1881 | -133.084 | -138.754 | -1250.39 | -334.509 | -871.621 | -316.615 | -1523 | -719.47 | -5386 | -1856.74 |
| Maintenance capital expenditure |   | -2090 | -2185 | -1710 | -1615 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -1500 | -7600 | -6000 |
| Building 5 spending |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Boats repurchased, net of loss booked in EBITDA |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Resale of repurchased boats, two quarters later |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Term loan repayment (scheduled principal) |   | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -3000 | -3000 |
| Notes drawn |   |   |   |   |   | 0 | 7000 | 0 | 0 | 0 | 0 | 0 | 0 |   | 7000 |
| Fees and expenses |   |   |   |   |   | 0 | -700 | 0 | 0 | 0 | 0 | 0 | 0 |   | -700 |
| Distributions |   | 0 | -10000 | 0 | -10000 | 0 | -1500 | 0 | -1500 | 0 | -1500 | 0 | -1500 | -20000 | -3000 |
| Cash flow before revolver |   |   |   |   |   | -187.582 | -4658.19 | -3908.1 | 19267.6 | 935.934 | -10991.6 | -5328.5 | 19022 |   | 10513.7 |
| Balance sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating cash |   | 3031 | 2963 | 2982 | 2982 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 2982 | 3000 |
| Construction account |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Trade receivables |   | 8523 | 11046 | 30119 | 18147 | 8334.43 | 10158.4 | 22909.7 | 11682.4 | 10113 | 10752.8 | 24487 | 12956.3 | 18147 | 11682.4 |

… (31 more rows and more columns in the original file)

**Sheet: Downside - our terms**

| Downside case on our terms: first drawing only, Building 5 not started |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \$ thousands unless stated. FY2026 actual (unaudited); FY2027-FY2028 forecast. Scenario and terms numbers pick the column on sheet Assumptions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario number: 1 Base, 2 Downside, 3 Recession, 4 Dealers hold stock | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terms: 1 offered, 2 ours | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter number |   |   |   |   |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |   |
|   |   | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 | Q3 FY27 | Q4 FY27 | Q1 FY28 | Q2 FY28 | Q3 FY28 | Q4 FY28 | FY2026 | FY2027 |
| Pontoon: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 9774.61 | 2730.03 | 4964.41 | 16559.7 | 8874.64 | 2478.67 | 4507.33 | 15035 |   | 34028.8 |
| U.S. retail, Sable Point | units | 1186.55 | 331.06 | 596.133 | 2025.98 | 875.511 | 244.529 | 444.662 | 1483.26 | 794.901 | 222.015 | 403.721 | 1346.69 | 4139.72 | 3047.96 |
| Dealer stock / fiscal-year retail | % | 0.3878 | 0.5453 | 0.7434 | 0.6028 | 0.688 | 0.7719 | 0.8281 | 0.515 | 0.458 | 0.5819 | 0.6981 | 0.435 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1605.45 | 2257.39 | 3077.26 | 2495.28 | 2097.1 | 2352.78 | 2524.12 | 1569.82 | 1267.53 | 1610.36 | 1931.96 | 1203.9 | 2495.28 | 1569.82 |
| Shipments to U.S. dealers | units | 888 | 983 | 1416 | 1444 | 477.333 | 500.204 | 616.002 | 528.965 | 492.608 | 564.842 | 725.324 | 618.628 | 4731 | 2122.5 |
| Canada and commercial | units | 92 | 98 | 129 | 108 | 67.737 | 72.1546 | 94.979 | 79.5173 | 61.5003 | 65.5112 | 86.2341 | 72.196 | 427 | 314.388 |
| Pontoon units shipped, all channels | units | 980 | 1081 | 1545 | 1552 | 545.07 | 572.358 | 710.981 | 608.482 | 554.108 | 630.353 | 811.559 | 690.824 | 5158 | 2436.89 |
| Fishing: units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| U.S. retail, industry | units |   |   |   |   | 7507.19 | 3364.66 | 6476.59 | 13557.9 | 6851.12 | 3070.62 | 5910.59 | 12373 |   | 30906.3 |
| U.S. retail, Sable Point | units | 1060.7 | 467.872 | 897.782 | 1835.52 | 807.548 | 361.936 | 696.686 | 1458.42 | 736.975 | 330.306 | 635.801 | 1330.96 | 4261.87 | 3324.59 |
| Dealer stock / fiscal-year retail | % | 0.2901 | 0.3835 | 0.4776 | 0.2675 | 0.3582 | 0.4415 | 0.537 | 0.3366 | 0.3482 | 0.4515 | 0.567 | 0.3666 |   |   |
| Dealer stock, end of quarter (U.S.) | units | 1236.3 | 1634.43 | 2035.65 | 1140.13 | 1191.03 | 1467.93 | 1785.22 | 1119.13 | 1056.6 | 1369.98 | 1720.23 | 1112.35 | 1140.13 | 1119.13 |
| Shipments to U.S. dealers | units | 850 | 866 | 1299 | 940 | 858.445 | 638.841 | 1013.98 | 792.329 | 674.441 | 643.692 | 986.043 | 723.086 | 3955 | 3303.59 |
| Canada and commercial | units | 112 | 108 | 167 | 118 | 87.3686 | 84.2483 | 130.273 | 92.0491 | 79.7333 | 76.8857 | 118.888 | 84.0047 | 505 | 393.939 |
| Fishing units shipped, all channels | units | 962 | 974 | 1466 | 1058 | 945.814 | 723.089 | 1144.25 | 884.378 | 754.174 | 720.577 | 1104.93 | 807.09 | 4460 | 3697.53 |
| Income statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pontoon net price | \$000/boat | 39.2724 | 39.3312 | 39.6356 | 39.5747 | 38.7738 | 38.7738 | 38.7738 | 38.7738 | 39.6268 | 39.6268 | 39.6268 | 39.6268 |   |   |
| Net sales: pontoon |   | 38487 | 42517 | 61237 | 61420 | 21134.4 | 22192.5 | 27567.4 | 23593.1 | 21957.5 | 24978.9 | 32159.5 | 27375.1 | 203661 | 94487.5 |
| Net sales: fishing |   | 16479 | 16802 | 25126 | 18295 | 16509.9 | 12622 | 19973.7 | 15437.5 | 13362.1 | 12766.9 | 19576.7 | 14299.7 | 76702 | 64543.1 |
| Net sales: parts and accessories |   | 2456 | 2706 | 4570 | 4760 | 2259.52 | 2489.52 | 4204.4 | 4379.2 | 2191.73 | 2414.83 | 4078.27 | 4247.82 | 14492 | 13332.6 |
| Net sales |   | 57422 | 62025 | 90933 | 84475 | 39903.8 | 37304.1 | 51745.5 | 43409.8 | 37511.4 | 40160.6 | 55814.4 | 45922.6 | 294855 | 172363 |
| Materials, direct labor and freight |   | 42668 | 46305 | 67309 | 62706 | 30246.6 | 28199.8 | 39160.3 | 32801.7 | 28004 | 29936.3 | 41651.8 | 34209.3 | 218988 | 130408 |
| Overhead, selling, engineering and administrative |   | 10278 | 10653 | 11379 | 10991 | 10586.3 | 10597.6 | 11345.4 | 10945.7 | 10528.9 | 10926.8 | 11697 | 11285.4 | 43301 | 43475 |
| Boats repurchased from lenders (cash paid) |   |   |   |   |   | 0 | 0 | 2492.25 | 2492.25 | 0 | 0 | 0 | 0 |   | 4984.49 |
| Loss on repurchased boats |   |   |   |   |   | 0 | 0 | 623.062 | 623.062 | 0 | 0 | 0 | 0 |   | 1246.12 |
| EBITDA before non-recurring items |   | 4476 | 5067 | 12245 | 10778 | -929.173 | -1493.29 | 616.774 | -960.643 | -1021.53 | -702.537 | 2465.66 | 427.945 | 32566 | -2766.33 |
| Non-recurring cash charges |   | 190 | 380 | 570 | 760 | 500 | 500 | 500 | 500 | 250 | 250 | 250 | 250 | 1900 | 2000 |
| Building 5 spending |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Depreciation and amortization |   | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 1750 | 7000 | 7000 |
| Interest expense |   | 362 | 355 | 665 | 745 | 354.25 | 538.047 | 667.895 | 736.701 | 541.742 | 504.854 | 579.478 | 640.725 | 2127 | 2296.89 |
| Interest earned on construction account |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Income before tax |   | 2174 | 2582 | 9260 | 7523 | -3533.42 | -4281.34 | -2301.12 | -3947.34 | -3563.27 | -3207.39 | -113.815 | -2212.78 | 21539 | -14063.2 |
| Income tax (paid as accrued) |   | 544 | 646 | 2315 | 1881 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5386 | 0 |
| Net income |   | 1630 | 1936 | 6945 | 5642 | -3533.42 | -4281.34 | -2301.12 | -3947.34 | -3563.27 | -3207.39 | -113.815 | -2212.78 | 16153 | -14063.2 |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA less non-recurring charges |   |   |   |   |   | -1429.17 | -1993.29 | 116.774 | -1460.64 | -1271.53 | -952.537 | 2215.66 | 177.945 |   | -4766.33 |
| Working capital |   |   |   |   |   | 555.838 | -6864.05 | -1777.8 | 16523.3 | -422.311 | -6123.12 | -6363.96 | 12598.9 |   | 8437.27 |
| Interest paid in cash |   | -362 | -355 | -665 | -745 | -354.25 | -429.401 | -512.52 | -842.076 | -386.367 | -610.229 | -424.103 | -746.1 | -2127 | -2138.25 |
| Interest received |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Taxes paid |   | -544 | -646 | -2315 | -1881 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -5386 | 0 |
| Maintenance capital expenditure |   | -2090 | -2185 | -1710 | -1615 | -1250 | -1250 | -1250 | -1250 | -1125 | -1125 | -1125 | -1125 | -7600 | -5000 |
| Building 5 spending |   |   |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   | 0 |
| Boats repurchased, net of loss booked in EBITDA |   |   |   |   |   | 0 | 0 | -1869.19 | -1869.19 | 0 | 0 | 0 | 0 |   | -3738.37 |
| Resale of repurchased boats, two quarters later |   |   |   |   |   | 0 | 0 | 0 | 0 | 1869.19 | 1869.19 | 0 | 0 |   | 0 |
| Term loan repayment (scheduled principal) |   | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -750 | -3000 | -3000 |
| Notes drawn |   |   |   |   |   | 0 | 7000 | 0 | 0 | 0 | 0 | 0 | 0 |   | 7000 |
| Fees and expenses |   |   |   |   |   | 0 | -700 | 0 | 0 | 0 | 0 | 0 | 0 |   | -700 |
| Distributions |   | 0 | -10000 | 0 | -10000 | 0 | -1500 | 0 | -1500 | 0 | 0 | 0 | 0 | -20000 | -3000 |
| Cash flow before revolver |   |   |   |   |   | -3227.58 | -6486.74 | -6042.73 | 8851.37 | -2086.02 | -7691.7 | -6447.4 | 10155.8 |   | -6905.68 |
| Balance sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating cash |   | 3031 | 2963 | 2982 | 2982 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 3000 | 2982 | 3000 |
| Construction account |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Trade receivables |   | 8523 | 11046 | 30119 | 18147 | 5991.9 | 6753.97 | 15246 | 8266.9 | 5632.66 | 7271.14 | 16444.9 | 8745.44 | 18147 | 8266.9 |

… (31 more rows and more columns in the original file)

**Sheet: Management**

| Management case, restated on term sheet definitions, and bridge to our base case |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| \$ thousands unless stated. Source: databook of July 22, 2026. |   |   |   |   |   |   |   |   |   |   |
|   | Q1 FY27 | Q2 FY27 | Q3 FY27 | Q4 FY27 | Q1 FY28 | Q2 FY28 | Q3 FY28 | Q4 FY28 | FY2027 | FY2028 |
| Pontoon units | 1177 | 1234 | 1722 | 1607 | 1302 | 1365 | 1905 | 1778 | 5740 | 6350 |
| Aluminum fishing units | 1010 | 1034 | 1528 | 1128 | 1054 | 1078 | 1592 | 1176 | 4700 | 4900 |
| Net sales: pontoon | 46930 | 49203 | 68661 | 64076 | 52537 | 55079 | 76869 | 71745 | 228870 | 256230 |
| Net sales: fishing | 17633 | 18052 | 26676 | 19693 | 18677 | 19102 | 28210 | 20839 | 82054 | 86828 |
| Net sales: parts | 2482 | 2774 | 4526 | 4818 | 2482 | 2774 | 4526 | 4818 | 14600 | 14600 |
| EBITDA before non-recurring items | 7041 | 7479 | 14503 | 12325 | 8574 | 9081 | 16860 | 14458 | 41348 | 48973 |
| Maintenance capital expenditure | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 1500 | 6000 | 6000 |
| Revolving credit facility | 15307 | 19177 | 24656 | 0 | 0 | 524 | 5122 | 0 | 0 | 0 |
| Term loan | 12000 | 11250 | 10500 | 9750 | 9000 | 8250 | 7500 | 6750 | 9750 | 6750 |
| Senior secured notes | 0 | 48000 | 48000 | 48000 | 48000 | 48000 | 48000 | 48000 | 48000 | 48000 |
| Net sales | 67045 | 70029 | 99863 | 88587 | 73696 | 76955 | 109605 | 97402 | 325524 | 357658 |
| Total Debt | 27307 | 78427 | 83156 | 57750 | 57000 | 56774 | 60622 | 54750 |   |   |
| Consolidated EBITDA, four quarters (no non-recurring items assumed after FY2026) | 34921 | 37543 | 39801 | 41348 | 42881 | 44483 | 46840 | 48973 |   |   |
| Total Debt / Consolidated EBITDA | 0.782 | 2.089 | 2.0893 | 1.3967 | 1.3293 | 1.2763 | 1.2942 | 1.118 |   |   |
| Dealer stock the management case implies (the company does not forecast it, log item 16) |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | FY2026 | FY2027 | FY2028 |
| Pontoon retail growth assumed by management |   |   |   |   |   |   |   |   | 0.03 | 0.04 |
| Sable Point U.S. pontoon retail at constant share |   |   |   |   |   |   |   | 4139.72 | 4263.91 | 4434.47 |
| Less Canada and commercial, at FY2026 level |   |   |   |   |   |   |   |   | 427 | 427 |
| Pontoon shipments to U.S. dealers |   |   |   |   |   |   |   | 4731 | 5313 | 5923 |
| Implied unsold pontoons at U.S. dealers, June 30 |   |   |   |   |   |   |   | 2495.28 | 3544.37 | 5032.9 |
| as a share of a year of retail (normal 44%) |   |   |   |   |   |   |   | 0.6028 | 0.8312 | 1.1349 |
| Retail share needed to hold stock level instead (FY2026: 9.0%) |   |   |   |   |   |   |   |   | 0.1116 | 0.1196 |
| Rated capacity used, pontoons |   |   |   |   |   |   |   |   | 0.8697 | 0.9621 |
| Bridge of EBITDA before non-recurring items: management to our base case |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | FY2027 | FY2028 |
| Management case |   |   |   |   |   |   |   |   | 41348 | 48973 |
| Management contribution per pontoon, \$000 |   |   |   |   |   |   |   |   | 10.6847 | 10.8129 |
| Lower pontoon retail sales |   |   |   |   |   |   |   |   | -2875.07 | -3954.65 |
| Dealers reduce pontoon stock instead of adding to it |   |   |   |   |   |   |   |   | -18234.4 | -16827.6 |
| More Norcast boats |   |   |   |   |   |   |   |   | 1149.07 | -156.489 |
| Price, dealer support and unit cost |   |   |   |   |   |   |   |   | -1758.74 | -2476.87 |
| Overhead and administrative cost (management implies no inflation) |   |   |   |   |   |   |   |   | -1743.85 | -2017.73 |
| Our base case |   |   |   |   |   |   |   |   | 17885 | 23539.6 |
| Check against base case sheet |   |   |   |   |   |   |   |   | 0 | 0 |
| Memo: fixed cost implied by management |   |   |   |   |   |   |   | 43301 | 41918.7 | 42670.3 |
| Leverage at closing: information memorandum against term sheet definition |   |   |   |   |   |   |   |   |   |   |
| Total debt as adjusted (information memorandum, page 2), \$000 | 69000 |   |   |   |   |   |   |   |   |   |
| Adjusted EBITDA as presented, \$000 | 36300 |   |   |   |   |   |   |   |   |   |
| Leverage as presented | 1.9008 |   |   |   |   |   |   |   |   |   |
| FY2026 Consolidated EBITDA on the term sheet definition, \$000 | 32166 |   |   |   |   |   |   |   |   |   |
| Leverage on the term sheet definition | 2.1451 |   |   |   |   |   |   |   |   |   |
| Building 5 savings claimed, \$000 a year | 2600 |   |   |   |   |   |   |   |   |   |
| Interest on \$41.0 million at 7.45%, \$000 a year | 3054.5 |   |   |   |   |   |   |   |   |   |

**Sheet: Drawing tests**

| Conditions proposed for the second drawing (\$41.0 million issue, \$17.1 million ours) |   |   |   |   |
|---|---|---|---|---|
| All three tests must be met on the same date. The commitment ends October 15, 2027, so June 30, 2027 is the last usable date. |   |   |   |   |
|   | Sep 30, 2026 | Dec 31, 2026 | Mar 31, 2027 | Jun 30, 2027 |
| Test 1: unsold pontoons at U.S. dealers, by serial-number count |   |   |   |   |
| Not more than (normal for the date plus a small allowance) | 1900 | 2350 | 2950 | 1950 |
| Normal for the date, at FY2026 retail | 1606.35 | 2201.99 | 2807.28 | 1800.95 |
| Our base case | 2069.46 | 2524.41 | 2988.66 | 1837.79 |
| Result | Not met | Not met | Not met | Met |
| Test 2: leverage as if all \$48.0 million were drawn |   |   |   |   |
| Not more than, x | 2.5 | 2.5 | 2.5 | 2.5 |
| Our base case, x | 2.2356 | 2.7301 | 3.3284 | 3.4528 |
| Result | Met | Not met | Not met | Not met |
| Test 3: pontoons shipped in the last four quarters (80% of rated capacity) |   |   |   |   |
| Not less than | 5280 | 5280 | 5280 | 5280 |
| Our base case | 4991.68 | 4784.12 | 4415.17 | 3764.34 |
| Result | Not met | Not met | Not met | Not met |
| All three met in our base case? | No | No | No | No |
| Would the company pass at September 30, 2026 if it is right about its channel? |   |   |   |   |
| Unsold pontoons if June 2026 were at the June 2024 count | 1960 |   |   |   |
| Plus management first-quarter pontoon shipments to U.S. dealers | 1085 |   |   |   |
| Less first-quarter retail, FY2026 level plus 3% | -1222.14 |   |   |   |
| Unsold pontoons at September 30, 2026 | 1822.86 |   |   |   |
| Test 1 | Met |   |   |   |
| Test 2: management debt and earnings | Met |   |   |   |
| Test 3: management shipments | Met |   |   |   |

… (10 more sheets in the original file: Sensitivity, Huron, Retail, Dealer stock, Calibration, Completion, Databook, Industry stats, Straits data, Release history)

## Project\_Lantern\_IC\_memorandum.docx

[Open the file](output/Project_Lantern_IC_memorandum.docx) · Word document, 166 KB

**To:** Investment Committee, meeting of Thursday, August 27, 2026  
**From:** Abebe Bailey, Senior Investment Analyst **Presented by:** Roy Simpson, Chief Investment Officer  
**Date:** August 24, 2026 **Subject:** \$20 million of \$48 million senior secured notes due 2033, 7.45% indicated

#### Recommendation: approve \$20 million with conditions, and hold back the plant money

Commit \$20.0 million, but fund only **\$2.9 million** on October 15, 2026. Release the other **\$17.1 million**, our share of the \$41.0 million for the new plant (Building 5), only if three tests are met by October 15, 2027. If the issuer will not accept the conditions on page 3, decline. We do not recommend the notes on the terms offered, for three reasons:

- **Dealers hold too many pontoons.** We estimate 2,495 unsold at U.S. dealers on June 30, about 60% of a year’s retail sales against a normal 44%. Dealers will order less than they sell until that clears.

- **The debt limit fails in our base case.** Building 5 is debt-funded ahead of need. We forecast FY2027 EBITDA (earnings before interest, tax, depreciation and amortization) of \$17.9 million against management’s \$41.3 million, and debt above the 3.25x limit from March 31, 2027, five months after funding. The shortfall is small, but no case we tested leaves much room.

- **One dealer could cause a default by itself.** If Inland Waters, the largest dealer group, failed, Sable Point could owe its main floor plan lender about \$16 million within 15 days of repossession.

We would still commit because the company has little debt today (0.8x EBITDA), stays well inside its limits in our base case if Building 5 waits, and can settle the main question soon: a serial-number count of dealer stock is due about November 10, before the contractor’s price lapses on November 30.

#### The dealer channel is not balanced

The information memorandum says dealers held about 3,600 unsold boats, in line with June 2024, and calls the channel balanced. The total is right; the mix is not. The company did not ask dealers for a split. We rebuilt one from the last count (September 2024), adding shipments and subtracting retail registrations. The method matches every earlier count to within nine boats. It gives **2,495 pontoons, up 27% on June 2024, and 1,140 Norcast fishing boats, down 32%**.

The excess came from the Spring Load program, which paid dealers to take pontoons from March to June. Shipments to U.S. dealers rose 12% in FY2026 while retail sales of those boats fell about 3%. Share of shipments rose to 10.7%, but share of retail stayed at about 9%, as in every year since 2019. Huron, the main floor plan lender (it finances dealers’ stock), supports this: 20% of the pontoons it finances are over a year old, against 9% last June. The 22% rise in orders is weak evidence of demand. About 85% are dealer stock orders, with no deposit, and can be canceled until 30 days before the build week.

(picture: Left: unsold Sable Point pontoons at U.S. dealers each June, 2019 to 2028, with our base case and the level implied by the management case. Right: Total Debt to EBITDA by quarter against the 3.25x limit.)

We calculated management’s bars from its planned shipments and its own retail growth rates, at today’s retail share. The company told us it does not forecast dealer stock.

#### U.S. market: a small further fall, then a modest recovery

Table 1. U.S. units, years ended June 30 (change on prior year)

| ** **             | **FY2025**     | **FY2026 est.** | **FY2027 base** | **FY2028 base** | **FY2027 downside** | **FY2028 downside** |
|-------------------|----------------|-----------------|-----------------|-----------------|---------------------|---------------------|
| Pontoon retail    | 47,496 (−6.0%) | 46,218 (−2.7%)  | 44,600 (−3.5%)  | 45,425 (+1.9%)  | 34,029 (−26.4%)     | 30,896 (−9.2%)      |
| Pontoon wholesale | 45,346 (−4.6%) | 44,287 (−2.3%)  | 43,739 (−1.2%)  | 45,747 (+4.6%)  | 29,045 (−34.4%)     | 28,747 (−1.0%)      |
| Fishing retail    | 39,981 (−1.7%) | 39,620 (−0.9%)  | 38,906 (−1.8%)  | 39,490 (+1.5%)  | 30,906 (−22.0%)     | 28,205 (−8.7%)      |
| Fishing wholesale | 39,222 (+0.8%) | 38,755 (−1.2%)  | 38,653 (−0.3%)  | 39,706 (+2.7%)  | 28,002 (−27.7%)     | 26,333 (−6.0%)      |

Published registrations show pontoon retail down 13.7% in FY2026. Most of that fall is late paperwork. Using each state’s filing history, we estimate a fall of **2.7%**. Michigan went electronic in January, so its old filing lag no longer applies; using it would have shown growth instead of a fall. A year ago the same method came within 0.1% of the final count, while the published figure was 13% short.

For FY2027 we assume recreational spending falls 1.0% (July house view), boats move 1.5 times as much, and the after-effects of the 2020–21 buying surge take off another two points. We would put a range of five points either side on the FY2027 pontoon figure. The **downside repeats the U.S. boat downturn of FY2009 and FY2010**, when pontoon retail fell 26% and then 9%. It is harsher than the house recession case (one chance in four), which we also ran.

#### Sable Point: forecast and covenant tests

Table 2. Quarterly forecast on the terms offered, with both covenants at each test date (breaches in red)

| **\$ million, except units**                   | **Q1 FY27** | **Q2 FY27** | **Q3 FY27** | **Q4 FY27** | **Q1 FY28** | **Q2 FY28** | **Q3 FY28** | **Q4 FY28** | **FY27** | **FY28** |
|------------------------------------------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|----------|----------|
| **Base case**                                  |             |             |             |             |             |             |             |             |          |          |
| Pontoon units                                  | 814         | 873         | 1,176       | 901         | 1,083       | 969         | 1,277       | 1,099       | 3,764    | 4,428    |
| Fishing units                                  | 1,195       | 1,080       | 1,527       | 1,199       | 1,215       | 1,009       | 1,548       | 1,088       | 5,001    | 4,860    |
| Net sales                                      | 55.5        | 56.1        | 77.8        | 61.3        | 67.3        | 59.4        | 83.1        | 68.0        | 250.7    | 277.9    |
| EBITDA                                         | 3.0         | 3.1         | 7.7         | 4.1         | 5.9         | 3.6         | 8.6         | 5.4         | 17.9     | 23.5     |
| Total Debt, period end                         | 26.7        | 78.3        | 81.1        | 62.3        | 60.3        | 71.9        | 76.1        | 57.6        | 62.3     | 57.6     |
| Debt / EBITDA (max 3.25x)                      | –           | 2.72x       | **3.30x**   | **3.48x**   | 2.90x       | **3.37x**   | **3.43x**   | 2.45x       |          |          |
| Fixed charges (min 1.15x)                      | –           | 3.44x       | 3.00x       | 1.56x       | 1.98x       | 1.64x       | 1.77x       | 1.94x       |          |          |
| On our terms: debt (max 2.75x)                 | –           | 1.31x       | 1.66x       | 1.16x       | 0.92x       | 1.38x       | 1.53x       | 0.60x       |          |          |
| On our terms: charges (min 1.15x)              | –           | 3.39x       | 2.90x       | 1.89x       | 2.39x       | 2.46x       | 2.68x       | 2.99x       |          |          |
| **Downside case (FY2009 and FY2010 repeated)** |             |             |             |             |             |             |             |             |          |          |
| Pontoon units                                  | 545         | 572         | 711         | 608         | 554         | 630         | 812         | 691         | 2,437    | 2,687    |
| Fishing units                                  | 946         | 723         | 1,144       | 884         | 754         | 721         | 1,105       | 807         | 3,698    | 3,387    |
| Net sales                                      | 39.9        | 37.3        | 51.7        | 43.4        | 37.5        | 40.2        | 55.8        | 45.9        | 172.4    | 179.4    |
| EBITDA                                         | −0.9        | −1.5        | 0.6         | −1.0        | −1.0        | −0.7        | 2.5         | 0.4         | −2.8     | 1.2      |
| Total Debt, period end                         | 29.7        | 83.3        | 88.3        | 80.1        | 81.3        | 89.7        | 95.5        | 86.1        | 80.1     | 86.1     |
| Debt / EBITDA (max 3.25x)                      | –           | **4.21x**   | **10.76x**  | **neg.**    | **neg.**    | **neg.**    | **neg.**    | **\>15x**   |          |          |
| Fixed charges (min 1.15x)                      | –           | 1.89x       | **0.20x**   | **−1.27x**  | **−1.23x**  | **−0.83x**  | **−0.59x**  | **−0.40x**  |          |          |
| On our terms: debt (max 2.75x)                 | –           | 2.15x       | **5.82x**   | **neg.**    | **neg.**    | **neg.**    | **neg.**    | **\>15x**   |          |          |
| On our terms: charges (min 1.15x)              | –           | 1.88x       | **0.19x**   | **−1.61x**  | **−1.54x**  | **−1.27x**  | **−0.92x**  | **−0.64x**  |          |          |

Q1 is July to September. Tests run from December 31, 2026 on term sheet definitions: debt includes undrawn construction cash, and EBITDA excludes expected savings and launch costs. “neg.” means four-quarter EBITDA is zero or less, a breach. Fixed charge coverage is EBITDA after maintenance spending and tax, divided by cash interest and scheduled principal. The downside also has lenders returning 6% of financed boats, as in 2009, and adds \$1.5 million a year of cost cuts.

Table 3. Why our base case EBITDA differs from management’s, \$ million

| ** **                            | **FY2027** | **FY2028** | **Explanation**                                                                                                     |
|----------------------------------|------------|------------|---------------------------------------------------------------------------------------------------------------------|
| **Management case**              | **41.3**   | **49.0**   | 5,740 and 6,350 pontoons; we forecast 3,764 and 4,428                                                               |
| Dealers cut pontoon stock        | −18.2      | −16.8      | Management’s volumes need unsold pontoons to reach 3,544, then 5,033, or its retail share to rise from 9% to 11–12% |
| Lower pontoon retail             | −2.9       | −4.0       | We have −3.5% and +1.9%; management has +3% and +4%                                                                 |
| More Norcast boats               | +1.1       | −0.2       | Dealers are short, and lower pontoon output frees paint and rigging hours                                           |
| Price, dealer support, unit cost | −1.8       | −2.5       | Old stock needs support; costs rise slightly faster than prices                                                     |
| Overhead                         | −1.7       | −2.0       | Management’s figures imply none of the usual 3–4% growth                                                            |
| **Our base case**                | **17.9**   | **23.5**   |                                                                                                                     |

**The breach is narrow, but so is any pass.** Our base case misses the debt limit by only \$0.4 million of EBITDA in March 2027 and \$1.3 million in June 2027. If FY2027 retail were five points better, or dealers kept all their excess stock for two years, the limit would hold, but debt would still peak at 2.9x to 3.0x. If retail were five points worse it would reach 4.3x. The house recession case breaks the limit at every test date, with FY2027 EBITDA of \$8.0 million. From October 2029, when \$6.0 million a year of note principal falls due, FY2028 earnings would give fixed charge coverage of only 1.10x.

**Building 5 can wait.** Our forecast uses 57% of pontoon capacity in FY2027 and 67% in FY2028; management’s own ceiling is 90%. The plant’s promised savings of \$2.6 million a year are less than the \$3.1 million of interest on its cost. The information memorandum shows debt at 1.9x EBITDA after closing only by counting those savings and launch costs; on the term sheet definition it is 2.1x.

**Inland Waters.** This group of ten stores holds a quarter of the pontoons Huron finances. Of those, 31% are over a year old. It has drawn 97% of its credit line and owes \$0.52 million of the \$0.58 million of past-due stock payments in the whole Huron file. It declined to speak to us or share accounts. Sable Point must buy back a failed dealer’s newer boats, and the claim counts as debt once demanded. A \$16.1 million claim would lift base case leverage to 3.3x in December 2026 and 4.4x in June 2027 on the terms offered; on ours it would peak at 2.3x.

#### Terms we require

[TABLE]

If the company is right that its channel is balanced, it could pass on September 30 figures in mid-November and still keep its contractor’s price. In our base case it passes the stock test by June 2027 but not the other two, so Building 5 would not be funded within the year. Waiting costs the company about \$1.2–1.6 million a year in contract price, against \$3.1 million a year of interest saved. Permits run to May 2028. We tighten distributions because the company paid out \$72 million over the last three years against net income of \$43 million.

**Our terms do not remove the downside risk.** In the downside both covenants fail from March 2027 even without Building 5, and the revolver falls up to \$8.8 million short (\$12.7 million on the terms offered). But we would then have \$2.9 million at risk, not \$20 million, within a \$7.0 million issue with a first lien on property carried at \$50.6 million. Counsel should confirm that the term loan does not share that lien.

**Why not defer or decline outright?** Orders close on August 31, before any of the evidence below arrives, so deferring would probably lose the allocation. A conditional commitment costs little. The issuer has said it would consider delayed funding for part of the issue; five other investors have the same draft, and the two-stage funding must suit them too. It may refuse us, and we should accept that.

#### What would change this recommendation, and when

| **When**             | **Evidence**                                 | **Effect**                                                                              |
|----------------------|----------------------------------------------|-----------------------------------------------------------------------------------------|
| Week of September 28 | Audited FY2026 accounts                      | A cut in EBITDA of over \$1.0 million: do not fund                                      |
| October              | Council survey of dealer stock, June 30      | Tests our industry stock estimate of 18,300 pontoons                                    |
| About November 10    | Serial-number count; September registrations | We expect about 2,070 pontoons. Under 1,900 and our central concern is wrong            |
| Mid-November         | September-quarter shipments                  | We forecast 814 pontoons; management 1,177. July shipments were requested, not received |
| Any time             | Inland Waters default or larger arrears      | Before October 15: do not fund                                                          |

#### Evidence, limits and compliance

| **Assumption**          | **Rests on (as of)**                                                            | **Known limits**                                                                                                                                                  |
|-------------------------|---------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FY2026 retail           | Straits registrations and release history (August 10, 2026)                     | June is a first release. Michigan’s new pattern has six months of data. Our Sable Point data license ends September 30 and must be renewed                        |
| Dealer stock            | Company count (September 2024), shipments, registrations; Huron (June 30, 2026) | Our estimate, not a count. Huron finances about 71% of these pontoons                                                                                             |
| Market growth           | House view (July 15, 2026); Council history (August 12, 2026)                   | The 1.5 response and the two-point drag are judgments                                                                                                             |
| Pace of stock reduction | FY2024 correction; builds scheduled to December (July 30, 2026)                 | Judgment, and the one that matters most: normal by June 2028, nearly so by June 2027                                                                              |
| Costs, cash and debt    | Databook (July 22, 2026); company answers (to August 13, 2026)                  | FY2026 is unaudited. The borrowing base assumes all stock and receivables qualify                                                                                 |
| Inland Waters claim     | Huron extract (June 30, 2026); buy-back terms in Note 9                         | Huron boats only; lost sales not included. Huron’s boats alone imply a \$77.3 million maximum claim, above the \$76.2 million the company reports for all lenders |

**PP-04 limits.** Single issuer: \$20.0 million against \$25.0 million, assuming no other Sable Point holding. Share of issue: 41.7% at each drawing, against 50%. Recreational products: \$51.5 million against \$60.0 million. Maturity: seven years against 15. A leverage covenant is maintained throughout.
