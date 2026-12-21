# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Talcott\_CE\_Analysis\_SA\_3\_7\_9.xlsx

[Open the file](output/Talcott_CE_Analysis_SA_3_7_9.xlsx) · Excel workbook, 149 KB

**Sheet: Read Me**

| Cost-effectiveness analysis of I/I repairs, Subareas 3, 7 and 9 |   |
|---|---|
| Keney &amp; Webb Water Resources, Inc.  Project 26-0417, Town of Talcott WPCA. Method: TM-2 (August 14, 2026). |   |
| To change a rate |   |
| Go to Inputs and change the yellow cell. The Nod Brook flow charge is the first one. The tables, the ranking, the recommended list and the capital plan cut all follow. Pump station power comes from the bills on Calc Power. Cells with blue type hold source data; black type is a formula or a label. |   |
| Sheets |   |
| Inputs | Rates, unit costs, markups, TM-2 settings, capital plan amount |
| Table 1 | Infiltration by reach |
| Table 2 | Inflow by source |
| Table 3 | Recommended program, ranked, with cumulative cost and the capital plan cut |
| Table 4 | Totals by subarea |
| WPCA Page | Figures used in the one-page summary, with the close calls and the private-property list |
| Calc Isolation | Weir readings to flow |
| Calc Meter | Dry days, monthly means, annualizing factors |
| Calc Power | Pump station power per 1,000 gal |
| Calc Reach Cost | Cost build-up by reach |
| Calc Inflow | Inflow and cost build-up by source |
| Calc Ranking | All reaches and sources in one ranked list |
| Checks | Cross-checks |
| How TM-2 was read where it leaves room |   |
| •  The 1.00 test, the 0.90 to 1.10 band and the ranking use the unrounded ratio. No item changes side by rounding. |   |
| •  Meter days with no data are left out of the monthly means: M-7, January 20 to 26, 2026, and M-9, August 3 to 5, 2026. Every month still has at least 8 dry days. |   |
| •  A point repair alone carries no cleaning charge, because the SSES file gives none and the cost sheet adds cleaning only to lining and grouting. |   |
| •  Infiltration in the reaches with no recommended repair counts as found in Table 4. It is not counted as removed. |   |
| •  Sources IF-3-09 and IF-9-06 (inconclusive dye) and IF-7-08 (negative dye) are listed and left out of the totals. |   |
| •  Costs are September 2026 dollars. They are not escalated to FY2028. |   |
| •  Table 3 is set to print 49 rows. If a rate change brings in more than 49 repairs, extend its print area. The list itself holds all 67 items. |   |
| •  Amounts are carried unrounded, so a printed column can differ from its total by \$1. |   |

**Sheet: Inputs**

| Inputs: rates, unit costs and method settings |   |   |   |   |
|---|---|---|---|---|
| Change the yellow cells. Every table, the ranking and the capital plan cut recalculate from here. |   |   |   |   |
| Item | Description | Value | Unit | Source or note |
| Rates and budget |   |   |   |   |
|   | Nod Brook flow charge, FY2028 | 3.21 | \$/1,000 gal | Nod Brook rate notice, September 24, 2026 (adopted September 22) |
|   | Mill Street PS power, Subareas 3 and 7 | 0.081 | \$/1,000 gal | Calculated on Calc Power, three decimals per TM-2. Not an input. |
|   | Capital plan amount | 325000 | \$ | P. Perry, October 19, 2026 |
| Present worth and test (TM-2, section 6) |   |   |   |   |
|   | Real discount rate | 0.03 | per year |   |
|   | Years of savings, year-end | 20 | years |   |
|   | Present worth factor | 14.8775 |   | Uniform series. Not an input. |
|   | Cost-effective at a ratio of | 1 | or more | Tested on the unrounded ratio |
|   | Marginal band, low | 0.9 |   | Both ends included |
|   | Marginal band, high | 1.1 |   |   |
|   | Days per year | 365 | days |   |
| Infiltration (TM-2, sections 1 and 3) |   |   |   |   |
| M-3 | Night wastewater allowance, Subarea 3 | 9000 | gpd | 412 homes served |
| M-3 | Isolation night, Subarea 3 | 2026-04-08 | meter date |   |
| M-7 | Night wastewater allowance, Subarea 7 | 7500 | gpd | 344 homes served |
| M-7 | Isolation night, Subarea 7 | 2026-04-09 | meter date |   |
| M-9 | Night wastewater allowance, Subarea 9 | 5500 | gpd | 251 homes served |
| M-9 | Isolation night, Subarea 9 | 2026-04-10 | meter date |   |
|   | Dry day: rain over the day and the two before, at most | 0.1 | in. |   |
|   | Usual mark for excessive infiltration | 4000 | gpd/idm | Reference only |
|   | Flow removed: CIPP with tap connections sealed | 0.6 | share | Also used for PR+CIPP |
|   | Flow removed: test and seal joints | 0.5 | share | Also used for PR+T&amp;S |
|   | Flow removed: point repair alone | 0.35 | share |   |
|   | Flow removed: inflow source removed or redirected | 1 | share |   |
| Inflow (TM-2, section 2) |   |   |   |   |
|   | Runoff coefficient, roof | 0.95 |   |   |
|   | Runoff coefficient, pavement | 0.9 |   |   |
|   | Runoff coefficient, gravel | 0.5 |   |   |
|   | Runoff coefficient, lawn | 0.2 |   |   |
|   | Annual rainfall | 47 | in./yr |   |
|   | 1-year, 6-hour storm | 0.87 | in./hr | Peak inflow, for information only |
| Conversions and weirs |   |   |   |   |
|   | Gallons per cubic foot | 7.4805 | gal/cu ft |   |
|   | Gallons per day per cfs | 646317 | gpd | Flow isolation log, Notes |
|   | 60-degree weir coefficient | 1.443 | Q = C x H^2.5, cfs | Flow isolation log, Notes |
|   | 90-degree weir coefficient | 2.5 | Q = C x H^2.5, cfs | Flow isolation log, Notes |
| Unit costs, September 2026 dollars (J. Bailey, 9/18/2026) |   |   |   |   |
| 1.1 | Light cleaning | 2.75 | \$/LF | Add to any lining or grouting, by reach |
| 1.2 | Heavy cleaning, incl. root and deposit cutting | 7.5 | \$/LF | In place of 1.1 |
| 2.1 | CIPP, 8 in. | 58 | \$/LF | Incl. pre- and post-CCTV, end seals |
| 2.2 | CIPP, 10 in. | 66 | \$/LF | Same |
| 2.3 | CIPP, 12 in. | 79 | \$/LF | Same |
| 2.4 | Reopen active tap | 165 | \$/EA | Each active tap on a lined reach |
| 2.5 | Seal lateral connection | 625 | \$/EA | Each active tap on a lined reach |
| 3.1 | Test and seal joints, 8 in. | 19.5 | \$/LF | All joints tested, grout as needed. Taps not included |
| 3.2 | Test and seal joints, 10 in. | 22 | \$/LF | Same |
| 3.3 | Test and seal joints, 12 in. | 25.5 | \$/LF | Same |
| 4.1 | Point repair to 10 ft deep | 8900 | \$/EA | Up to 10 ft of pipe, paving incl. |
| 4.2 | Point repair over 10 ft deep | 13400 | \$/EA | Incl. shoring and dewatering |
| 5.1 | Cementitious lining | 285 | \$/VF | Brick or block |
| 6.1 | Reconnect catch basin to storm drain, up to 50 ft | 9800 | \$/EA | Incl. plug at sewer |
| 6.2 | Additional storm pipe beyond 50 ft | 145 | \$/LF |   |
| 6.3 | Roof leader to grade | 450 | \$/EA | Per leader, incl. cap and splash block |
| 6.4 | Redirect driveway, area or stairwell drain | 4300 | \$/EA | Incl. small drywell |
| 6.5 | Redirect sump pump | 2600 | \$/EA | To yard or storm drain |
| 6.6 | Watertight cover and gasket | 320 | \$/EA |   |

… (7 more rows in the original file)

**Sheet: Table 1**

| Table 1. Infiltration by reach |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Net flow gained in each reach on the isolation night, its repair, cost, savings and benefit-cost ratio. Reaches run upstream manhole to downstream manhole. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reach | Street | Dia. (in.) | Length (ft) | Weir at downstream MH (gpd) | Weirs entering upstream MH (gpd) | Net gain (gpd) | Peak infiltration (gpd) | Inch-diameter-miles | Peak rate (gpd/idm) | Annual average infiltration (gpd) | Repair | Share removed | Annual average removed (gpd) | Repair cost (\$) | Annual savings (\$) |
| Subarea 3, Wadsworth Street. Annualizing factor 0.57. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 308-307 | Wadsworth St | 8 | 212 | 1083.67 | 0 | 1083.67 | 1083.67 | 0.3212 | 3373.7 | 617.695 | T&amp;S | 0.5 | 308.847 | 7233.1 | 370.992 |
| 307-306 | Wadsworth St | 8 | 264 | 7992.41 | 1083.67 | 6908.73 | 6908.73 | 0.4 | 17271.8 | 3937.98 | T&amp;S | 0.5 | 1968.99 | 9007.25 | 2365.18 |
| 306-305 | Wadsworth St | 8 | 287 | 17332.2 | 7992.41 | 9339.83 | 9339.83 | 0.4348 | 21478.4 | 5323.7 | CIPP | 0.6 | 3194.22 | 37305.6 | 3836.95 |
| 305-304 | Wadsworth St | 10 | 301 | 52537.6 | 48453.2 | 4084.31 | 4084.31 | 0.5701 | 7164.51 | 2328.06 | CIPP | 0.6 | 1396.84 | 36577.6 | 1677.9 |
| 304-303 | Wadsworth St | 10 | 246 | 67031.8 | 52537.6 | 14494.2 | 14494.2 | 0.4659 | 31109.5 | 8261.7 | PR+CIPP | 0.6 | 4957.02 | 46218.5 | 5954.45 |
| 303-302 | Wadsworth St | 10 | 318 | 73810.5 | 73994.2 | -183.693 | 0 | 0.6023 | 0 | 0 | None |   |   |   |   |
| 302-301 | Wadsworth St | 12 | 195 | 85759.4 | 83360.7 | 2398.74 | 2398.74 | 0.4432 | 5412.54 | 1367.28 | T&amp;S | 0.5 | 683.64 | 8447.17 | 821.199 |
| 312-311 | Wadsworth Ct | 8 | 231 | 0 | 0 | 0 | 0 | 0.35 | 0 | 0 | None |   |   |   |   |
| 311-310 | Wadsworth Ct | 8 | 258 | 1297.31 | 0 | 1297.31 | 1297.31 | 0.3909 | 3318.7 | 739.466 | None |   |   |   |   |
| 310-303 | Ensign Ave | 8 | 276 | 6962.41 | 1297.31 | 5665.1 | 5665.1 | 0.4182 | 13547 | 3229.11 | T&amp;S | 0.5 | 1614.55 | 9416.67 | 1939.43 |
| 323-322 | Pratt Hill Rd | 8 | 240 | 2203.87 | 0 | 2203.87 | 2203.87 | 0.3636 | 6060.66 | 1256.21 | T&amp;S | 0.5 | 628.104 | 8188.41 | 754.488 |
| 322-321 | Pratt Hill Rd | 8 | 252 | 14080.4 | 2203.87 | 11876.5 | 11876.5 | 0.3818 | 31105.1 | 6769.6 | CIPP | 0.6 | 4061.76 | 32578.8 | 4879.04 |
| 321-320 | Pratt Hill Rd | 8 | 233 | 22210.9 | 17655.3 | 4555.62 | 4555.62 | 0.353 | 12904.3 | 2596.7 | CIPP | 0.6 | 1558.02 | 28973.4 | 1871.52 |
| 320-305 | Pratt Hill Rd | 8 | 290 | 31121 | 22210.9 | 8910.07 | 8910.07 | 0.4394 | 20278.1 | 5078.74 | T&amp;S | 0.5 | 2539.37 | 13652.7 | 3050.33 |
| 340-321 | Goodwin Ter | 8 | 198 | 3574.96 | 0 | 3574.96 | 3574.96 | 0.3 | 11916.5 | 2037.73 | PR | 0.35 | 713.205 | 13647.3 | 856.712 |
| 331-330 | Belden St | 8 | 267 | 7596.16 | 0 | 7596.16 | 7596.16 | 0.4045 | 18777 | 4329.81 | CIPP | 0.6 | 2597.89 | 32140.7 | 3120.62 |
| 330-302 | Belden St | 8 | 244 | 9550.19 | 7596.16 | 1954.03 | 1954.03 | 0.3697 | 5285.48 | 1113.8 | T&amp;S | 0.5 | 556.898 | 8324.88 | 668.954 |
| Subarea 3, all reaches |   |   | 4312 |   |   |   | 85943.1 | 7.0087 | 12262.3 | 48987.6 |   |   |   |   |   |
| Subarea 3, recommended reaches |   |   |   |   |   |   |   |   |   |   |   |   | 22802.4 | 205281 | 27390.6 |
| Subarea 7, Tolland Avenue. Annualizing factor 0.58. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 707-706 | Tolland Ave | 8 | 246 | 2876.07 | 0 | 2876.07 | 2876.07 | 0.3727 | 7716.29 | 1668.12 | T&amp;S | 0.5 | 834.061 | 8393.12 | 1001.89 |
| 706-705 | Tolland Ave | 8 | 281 | 16545.7 | 12426.3 | 4119.46 | 4119.46 | 0.4258 | 9675.59 | 2389.28 | CIPP | 0.6 | 1433.57 | 35867.6 | 1722.03 |
| 705-704 | Swale easement | 10 | 305 | 29266.8 | 16545.7 | 12721.1 | 12721.1 | 0.5777 | 22022.1 | 7378.25 | CIPP | 0.6 | 4426.95 | 38210.7 | 5317.72 |
| 704-703 | Swale easement | 10 | 262 | 43256.9 | 41559.5 | 1697.41 | 1697.41 | 0.4962 | 3420.74 | 984.5 | T&amp;S | 0.5 | 492.25 | 9943.4 | 591.298 |
| 703-702 | Granby Rd | 10 | 290 | 51509.5 | 43256.9 | 8252.57 | 8252.57 | 0.5492 | 15025.4 | 4786.49 | PR+T&amp;S | 0.5 | 2393.24 | 31553.7 | 2874.8 |
| 702-701 | Granby Rd | 12 | 224 | 68235.2 | 64688.7 | 3546.49 | 3546.49 | 0.5091 | 6966.32 | 2056.96 | CIPP | 0.6 | 1234.18 | 32134.1 | 1482.51 |
| 712-711 | Olcott Ln | 8 | 205 | 692.121 | 0 | 692.121 | 692.121 | 0.3106 | 2228.29 | 401.43 | None |   |   |   |   |
| 711-710 | Olcott Ln | 8 | 249 | 5904.01 | 692.121 | 5211.88 | 5211.88 | 0.3773 | 13814.6 | 3022.89 | T&amp;S | 0.5 | 1511.45 | 8495.47 | 1815.57 |
| 710-704 | Olcott Ln | 8 | 271 | 12292.6 | 5904.01 | 6388.63 | 6388.63 | 0.4106 | 15559 | 3705.41 | CIPP | 0.6 | 2223.24 | 33724.7 | 2670.59 |
| 722-721 | Spruce Ct | 8 | 236 | 0 | 0 | 0 | 0 | 0.3576 | 0 | 0 | None |   |   |   |   |
| 721-720 | Spruce St | 8 | 259 | 2394.32 | 0 | 2394.32 | 2394.32 | 0.3924 | 6101.35 | 1388.7 | T&amp;S | 0.5 | 694.352 | 10723.1 | 834.066 |
| 720-702 | Spruce St | 8 | 243 | 13179.2 | 2394.32 | 10784.9 | 10784.9 | 0.3682 | 29292.4 | 6255.26 | CIPP | 0.6 | 3753.15 | 28693.6 | 4508.34 |
| 731-730 | Hayden Pl | 8 | 222 | 1584.7 | 0 | 1584.7 | 1584.7 | 0.3364 | 4711.28 | 919.129 | PR | 0.35 | 321.695 | 13647.3 | 386.425 |
| 730-706 | Hayden Pl | 8 | 254 | 9550.19 | 1584.7 | 7965.48 | 7965.48 | 0.3848 | 20697.7 | 4619.98 | T&amp;S | 0.5 | 2309.99 | 11812.6 | 2774.79 |
| Subarea 7, all reaches |   |   | 3547 |   |   |   | 68235.2 | 5.8686 | 11627.2 | 39576.4 |   |   |   |   |   |
| Subarea 7, recommended reaches |   |   |   |   |   |   |   |   |   |   |   |   | 18146.4 | 171607 | 21797.8 |
| Subarea 9, Ledge Road. Annualizing factor 0.60. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 907-906 | Ledge Rd | 8 | 231 | 400.63 | 0 | 400.63 | 400.63 | 0.35 | 1144.66 | 240.378 | None |   |   |   |   |
| 906-905 | Ledge Rd | 8 | 268 | 4182.7 | 400.63 | 3782.07 | 3782.07 | 0.4061 | 9314.05 | 2269.24 | T&amp;S | 0.5 | 1134.62 | 9143.72 | 1329.38 |
| 905-904 | Ledge Rd | 8 | 275 | 11277.2 | 4182.7 | 7094.53 | 7094.53 | 0.4167 | 17026.9 | 4256.72 | CIPP | 0.6 | 2554.03 | 32885.9 | 2992.43 |
| 904-903 | Ledge Rd | 8 | 259 | 21599.1 | 19540.5 | 2058.56 | 2058.56 | 0.3924 | 5245.75 | 1235.14 | T&amp;S | 0.5 | 617.568 | 8836.66 | 723.573 |
| 903-902 | Easement | 10 | 312 | 43718.5 | 33377.5 | 10341.1 | 10341.1 | 0.5909 | 17500.3 | 6204.64 | CIPP | 0.6 | 3722.79 | 40009.7 | 4361.8 |
| 902-901 | Nod Rd | 10 | 238 | 44650.7 | 43718.5 | 932.136 | 932.136 | 0.4508 | 2067.93 | 559.281 | None |   |   |   |   |
| 912-911 | Filley Cir | 8 | 217 | 892.67 | 0 | 892.67 | 892.67 | 0.3288 | 2715.03 | 535.602 | T&amp;S | 0.5 | 267.801 | 7403.69 | 313.769 |
| 911-910 | Filley Cir | 8 | 244 | 5466.85 | 892.67 | 4574.18 | 4574.18 | 0.3697 | 12372.8 | 2744.51 | CIPP | 0.6 | 1646.7 | 31209.5 | 1929.36 |
| 910-903 | Filley St | 8 | 266 | 11778.4 | 5466.85 | 6311.52 | 6311.52 | 0.403 | 15660.2 | 3786.91 | T&amp;S | 0.5 | 1893.46 | 9075.49 | 2218.47 |
| 921-920 | Case Ave | 8 | 229 | 5466.85 | 0 | 5466.85 | 5466.85 | 0.347 | 15756 | 3280.11 | PR+CIPP | 0.6 | 1968.06 | 42704.7 | 2305.88 |
| 920-904 | Case Ave | 8 | 251 | 8263.31 | 5466.85 | 2796.47 | 2796.47 | 0.3803 | 7353.26 | 1677.88 | T&amp;S | 0.5 | 838.941 | 8563.71 | 982.945 |
| Subarea 9, all reaches |   |   | 2790 |   |   |   | 44650.7 | 4.4356 | 10066.4 | 26790.4 |   |   |   |   |   |
| Subarea 9, recommended reaches |   |   |   |   |   |   |   |   |   |   |   |   | 10761.4 | 108515 | 12608.6 |
| A negative net is reading error and is carried as zero (TM-2). Subarea peaks are the sum of the reaches after that step. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reaches with no recommended repair are listed but not evaluated. Their infiltration counts in the subarea totals found, not in the flow removed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Repair codes: CIPP = full-length liner with active taps reopened and sealed. T&amp;S = test and seal joints. PR = excavated point repair. Repair cost includes cleaning, manhole lining where called for, and markups. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Table 2**

| Table 2. Inflow by source |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Peak inflow is for the 1-year, 6-hour storm at 0.87 in./hr. It is for information and does not enter the test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source | Location | Type | Dye or field result | Owner | Peak inflow (cfs) | Peak inflow (gpd) | Annual average inflow (gpd) | Repair | Annual average removed (gpd) | Repair cost (\$) | Annual savings (\$) | Present worth of savings (\$) | Benefit-cost ratio | Result | 0.90 to 1.10 |
| Subarea 3, Wadsworth Street |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IF-3-01 | Wadsworth St at Ensign Ave, SE corner | Catch basin | Positive | Public | 0.3526 | 227912 | 1405.54 | Reconnect CB to storm drain | 1405.54 | 15027.4 | 1688.35 | 25118.4 | 1.6715 | Recommended |   |
| IF-3-02 | 118 Wadsworth St | Roof leader | Positive | Private | 0.013 | 8408.4 | 51.8547 | Disconnect leader to grade | 51.8547 | 641.183 | 62.2886 | 926.698 | 1.4453 | Recommended |   |
| IF-3-03 | 126 Wadsworth St | Roof leader | Positive | Private | 0.0256 | 16569.5 | 102.184 | Disconnect leader to grade | 102.184 | 1282.37 | 122.745 | 1826.14 | 1.424 | Recommended |   |
| IF-3-04 | 31 Pratt Hill Rd | Driveway drain | Positive | Private | 0.047 | 30379.6 | 187.351 | Redirect drain | 187.351 | 6126.85 | 225.049 | 3348.16 | 0.5465 | Not cost-effective |   |
| IF-3-05 | MH 322, Pratt Hill Rd | Manhole cover | n/a, flooded by hose | Public | 0.0528 | 34102.2 | 210.309 | Watertight cover and gasket | 210.309 | 490.691 | 252.626 | 3758.43 | 7.6595 | Recommended |   |
| IF-3-06 | 47 Pratt Hill Rd | Cleanout, broken cap | n/a, seen | Private | 0.0034 | 2212.74 | 13.646 | Replace cleanout cap | 13.646 | 135.361 | 16.3917 | 243.868 | 1.8016 | Recommended |   |
| IF-3-07 | 9 Goodwin Ter | Sump pump | Positive | Private | n/a | n/a | 310 | Redirect sump pump | 310 | 3704.61 | 372.377 | 5540.02 | 1.4954 | Recommended |   |
| IF-3-08 | Belden St opposite no. 22 | Catch basin | Positive | Public | 0.1629 | 105300 | 649.388 | Reconnect CB to storm drain | 649.388 | 22809.5 | 780.054 | 11605.2 | 0.5088 | Not cost-effective |   |
| IF-3-09 | 40 Belden St | Roof leader | Inconclusive | Private |   |   |   | Disconnect leader to grade |   |   |   |   |   | Not evaluated |   |
| IF-3-10 | 15 Ensign Ave | Roof leader | Positive | Private | 0.0075 | 4822.47 | 29.7402 | Disconnect leader to grade | 29.7402 | 641.183 | 35.7244 | 531.488 | 0.8289 | Not cost-effective |   |
| Subarea 3, confirmed sources |   |   |   |   | 0.6649 | 429707 | 2960.01 |   |   |   |   |   |   |   |   |
| Subarea 3, recommended sources |   |   |   |   |   |   |   |   | 2093.53 | 21281.6 | 2514.78 | 37413.5 | 1.758 |   |   |
| Subarea 7, Tolland Avenue |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IF-7-01 | Tolland Ave at Hayden Pl | Catch basin | Positive | Public | 0.4664 | 301453 | 1859.06 | Reconnect CB to storm drain | 1859.06 | 19474.3 | 2233.13 | 33223.4 | 1.706 | Recommended |   |
| IF-7-02 | Talcott Grange Hall, 60 Tolland Ave | Roof leader | Positive | Private | 0.0794 | 51316 | 316.466 | Disconnect leader to grade | 316.466 | 2564.73 | 380.144 | 5655.58 | 2.2051 | Recommended |   |
| IF-7-03 | 12 Hayden Pl | Sump pump | Positive | Private | n/a | n/a | 140 | Redirect sump pump | 140 | 3704.61 | 168.17 | 2501.95 | 0.6754 | Not cost-effective |   |
| IF-7-04 | 20 Hayden Pl | Sump pump | Positive | Private | n/a | n/a | 520 | Redirect sump pump | 520 | 3704.61 | 624.632 | 9292.94 | 2.5085 | Recommended |   |
| IF-7-05 | Grange Hall rear lot | Area drain | Positive | Private | 0.0985 | 63648.8 | 392.522 | Redirect drain | 392.522 | 6126.85 | 471.504 | 7014.78 | 1.1449 | Recommended |   |
| IF-7-06 | MH 711, Olcott Ln | Manhole cover | n/a, flooded by hose | Public | 0.0554 | 35794.3 | 220.744 | Raise frame, seal, new cover | 220.744 | 1763.42 | 265.161 | 3944.92 | 2.2371 | Recommended |   |
| IF-7-07 | 33 Olcott Ln | Roof leader | Positive | Private | 0.0174 | 11252.4 | 69.3938 | Disconnect leader to grade | 69.3938 | 1282.37 | 83.3568 | 1240.14 | 0.9671 | Not cost-effective | Marginal |
| IF-7-08 | Granby Rd at Spruce St, NW corner | Catch basin | Negative | Public |   |   |   | None |   |   |   |   |   | Not evaluated |   |
| IF-7-09 | 8 Spruce St | Stairwell drain | Positive | Private | 0.0065 | 4191.19 | 25.8471 | Redirect drain | 25.8471 | 6126.85 | 31.0479 | 461.914 | 0.0754 | Not cost-effective |   |
| Subarea 7, confirmed sources |   |   |   |   | 0.7236 | 467656 | 3544.04 |   |   |   |   |   |   |   |   |
| Subarea 7, recommended sources |   |   |   |   |   |   |   |   | 3308.8 | 33633.9 | 3974.57 | 59131.6 | 1.7581 |   |   |
| Subarea 9, Ledge Road |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IF-9-01 | Ledge Rd low point, by MH 905 | Catch basin | Positive | Public | 0.2895 | 187107 | 1153.89 | Reconnect CB to storm drain | 1153.89 | 15027.4 | 1351.95 | 20113.6 | 1.3385 | Recommended |   |
| IF-9-02 | 77 Ledge Rd | Driveway drain | Positive | Private | 0.0831 | 53724 | 331.316 | Redirect drain | 331.316 | 6126.85 | 388.187 | 5775.24 | 0.9426 | Not cost-effective | Marginal |
| IF-9-03 | 14 Filley Cir | Roof leader | Positive | Private | 0.0214 | 13849.1 | 85.4077 | Disconnect leader to grade | 85.4077 | 641.183 | 100.068 | 1488.76 | 2.3219 | Recommended |   |
| IF-9-04 | 22 Filley Cir | Sump pump | Positive | Private | n/a | n/a | 235 | Redirect sump pump | 235 | 3704.61 | 275.338 | 4096.33 | 1.1057 | Recommended |   |
| IF-9-05 | Easement, MH 903 | Manhole cover | n/a, flooded by hose | Public | 0.0395 | 25511.6 | 157.33 | Watertight cover and gasket | 157.33 | 490.691 | 184.336 | 2742.45 | 5.589 | Recommended |   |
| IF-9-06 | 5 Case Ave | Roof leader | Inconclusive | Private |   |   |   | Disconnect leader to grade |   |   |   |   |   | Not evaluated |   |
| Subarea 9, confirmed sources |   |   |   |   | 0.4335 | 280191 | 1962.94 |   |   |   |   |   |   |   |   |
| Subarea 9, recommended sources |   |   |   |   |   |   |   |   | 1631.62 | 19863.9 | 1911.69 | 28441.2 | 1.4318 |   |   |
| Sources with a negative or inconclusive dye test are listed but not evaluated and are not in the totals. Covers flooded by hose and the broken cap seen in the field count as confirmed (TM-2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| n/a = sump pumps have no storm peak. Their annual flow is the twelve-month average from the run-hour loggers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Table 3**

| Table 3. Recommended program, ranked by benefit-cost ratio |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The list, its order and the cut at the capital plan amount all update when Inputs change. Repairs are taken strictly in order; none is skipped to fit a smaller one. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommended repairs |   |   | 39 |   | Cost of repairs that fit |   | 317564 |   |   |   |   |   |   |
| Full program cost |   |   | 560182 |   | Left of the capital plan amount |   | 7435.52 |   |   |   |   |   |   |
| Capital plan amount |   |   | 325000 |   | Next repair in line |   | 306-305, \$37,306 |   |   |   |   |   |   |
| Repairs that fit, in order |   |   | 23 |   | Left for a later year |   | 242618 |   |   |   |   |   |   |
| Rank | Item | Subarea | Location | Kind | Repair | Owner | Repair cost (\$) | Cumulative cost (\$) | Annual savings (\$) | Present worth of savings (\$) | Benefit-cost ratio | Capital plan amount | 0.90 to 1.10 |
| 1 | IF-3-05 | 3 | MH 322, Pratt Hill Rd | Inflow | Watertight cover and gasket | Public | 490.691 | 490.691 | 252.626 | 3758.43 | 7.6595 | Within |   |
| 2 | IF-9-05 | 9 | Easement, MH 903 | Inflow | Watertight cover and gasket | Public | 490.691 | 981.382 | 184.336 | 2742.45 | 5.589 | Within |   |
| 3 | 307-306 | 3 | Wadsworth St, MH 307 to 306 | Reach | Test and seal joints | Public | 9007.25 | 9988.63 | 2365.18 | 35187.9 | 3.9066 | Within |   |
| 4 | 910-903 | 9 | Filley St, MH 910 to 903 | Reach | Test and seal joints | Public | 9075.49 | 19064.1 | 2218.47 | 33005.2 | 3.6367 | Within |   |
| 5 | 730-706 | 7 | Hayden Pl, MH 730 to 706 | Reach | Test and seal joints | Public | 11812.6 | 30876.7 | 2774.79 | 41281.9 | 3.4947 | Within |   |
| 6 | 320-305 | 3 | Pratt Hill Rd, MH 320 to 305 | Reach | Test and seal joints | Public | 13652.7 | 44529.5 | 3050.33 | 45381.2 | 3.324 | Within |   |
| 7 | 711-710 | 7 | Olcott Ln, MH 711 to 710 | Reach | Test and seal joints | Public | 8495.47 | 53024.9 | 1815.57 | 27011.1 | 3.1795 | Within |   |
| 8 | 310-303 | 3 | Ensign Ave, MH 310 to 303 | Reach | Test and seal joints | Public | 9416.67 | 62441.6 | 1939.43 | 28853.8 | 3.0641 | Within |   |
| 9 | IF-7-04 | 7 | 20 Hayden Pl | Inflow | Redirect sump pump | Private | 3704.61 | 66146.2 | 624.632 | 9292.94 | 2.5085 | Within |   |
| 10 | 720-702 | 7 | Spruce St, MH 720 to 702 | Reach | CIPP lining | Public | 28693.6 | 94839.8 | 4508.34 | 67072.8 | 2.3376 | Within |   |
| 11 | IF-9-03 | 9 | 14 Filley Cir | Inflow | Disconnect leader to grade | Private | 641.183 | 95480.9 | 100.068 | 1488.76 | 2.3219 | Within |   |
| 12 | IF-7-06 | 7 | MH 711, Olcott Ln | Inflow | Raise frame, seal, new cover | Public | 1763.42 | 97244.4 | 265.161 | 3944.92 | 2.2371 | Within |   |
| 13 | 322-321 | 3 | Pratt Hill Rd, MH 322 to 321 | Reach | CIPP lining | Public | 32578.8 | 129823 | 4879.04 | 72587.9 | 2.2281 | Within |   |
| 14 | IF-7-02 | 7 | Talcott Grange Hall, 60 Tolland Ave | Inflow | Disconnect leader to grade | Private | 2564.73 | 132388 | 380.144 | 5655.58 | 2.2051 | Within |   |
| 15 | 906-905 | 9 | Ledge Rd, MH 906 to 905 | Reach | Test and seal joints | Public | 9143.72 | 141532 | 1329.38 | 19777.8 | 2.163 | Within |   |
| 16 | 705-704 | 7 | Swale easement, MH 705 to 704 | Reach | CIPP lining | Public | 38210.7 | 179742 | 5317.72 | 79114.2 | 2.0705 | Within |   |
| 17 | 304-303 | 3 | Wadsworth St, MH 304 to 303 | Reach | Point repair, then CIPP lining | Public | 46218.5 | 225961 | 5954.45 | 88587.1 | 1.9167 | Within |   |
| 18 | IF-3-06 | 3 | 47 Pratt Hill Rd | Inflow | Replace cleanout cap | Private | 135.361 | 226096 | 16.3917 | 243.868 | 1.8016 | Within |   |
| 19 | 707-706 | 7 | Tolland Ave, MH 707 to 706 | Reach | Test and seal joints | Public | 8393.12 | 234489 | 1001.89 | 14905.5 | 1.7759 | Within |   |
| 20 | 920-904 | 9 | Case Ave, MH 920 to 904 | Reach | Test and seal joints | Public | 8563.71 | 243053 | 982.945 | 14623.7 | 1.7076 | Within |   |
| 21 | IF-7-01 | 7 | Tolland Ave at Hayden Pl | Inflow | Reconnect CB to storm drain | Public | 19474.3 | 262527 | 2233.13 | 33223.4 | 1.706 | Within |   |
| 22 | IF-3-01 | 3 | Wadsworth St at Ensign Ave, SE corner | Inflow | Reconnect CB to storm drain | Public | 15027.4 | 277555 | 1688.35 | 25118.4 | 1.6715 | Within |   |
| 23 | 903-902 | 9 | Easement, MH 903 to 902 | Reach | CIPP lining | Public | 40009.7 | 317564 | 4361.8 | 64892.6 | 1.6219 | Within |   |
| 24 | 306-305 | 3 | Wadsworth St, MH 306 to 305 | Reach | CIPP lining | Public | 37305.6 | 354870 | 3836.95 | 57084.1 | 1.5302 | Later year |   |
| 25 | IF-3-07 | 3 | 9 Goodwin Ter | Inflow | Redirect sump pump | Private | 3704.61 | 358575 | 372.377 | 5540.02 | 1.4954 | Later year |   |
| 26 | 302-301 | 3 | Wadsworth St, MH 302 to 301 | Reach | Test and seal joints | Public | 8447.17 | 367022 | 821.199 | 12217.4 | 1.4463 | Later year |   |
| 27 | IF-3-02 | 3 | 118 Wadsworth St | Inflow | Disconnect leader to grade | Private | 641.183 | 367663 | 62.2886 | 926.698 | 1.4453 | Later year |   |
| 28 | 331-330 | 3 | Belden St, MH 331 to 330 | Reach | CIPP lining | Public | 32140.7 | 399804 | 3120.62 | 46426.9 | 1.4445 | Later year |   |
| 29 | IF-3-03 | 3 | 126 Wadsworth St | Inflow | Disconnect leader to grade | Private | 1282.37 | 401086 | 122.745 | 1826.14 | 1.424 | Later year |   |
| 30 | 323-322 | 3 | Pratt Hill Rd, MH 323 to 322 | Reach | Test and seal joints | Public | 8188.41 | 409274 | 754.488 | 11224.9 | 1.3708 | Later year |   |
| 31 | 703-702 | 7 | Granby Rd, MH 703 to 702 | Reach | Point repair, then test and seal | Public | 31553.7 | 440828 | 2874.8 | 42769.8 | 1.3555 | Later year |   |
| 32 | 905-904 | 9 | Ledge Rd, MH 905 to 904 | Reach | CIPP lining | Public | 32885.9 | 473714 | 2992.43 | 44519.8 | 1.3538 | Later year |   |
| 33 | IF-9-01 | 9 | Ledge Rd low point, by MH 905 | Inflow | Reconnect CB to storm drain | Public | 15027.4 | 488741 | 1351.95 | 20113.6 | 1.3385 | Later year |   |
| 34 | 904-903 | 9 | Ledge Rd, MH 904 to 903 | Reach | Test and seal joints | Public | 8836.66 | 497578 | 723.573 | 10764.9 | 1.2182 | Later year |   |
| 35 | 330-302 | 3 | Belden St, MH 330 to 302 | Reach | Test and seal joints | Public | 8324.88 | 505903 | 668.954 | 9952.35 | 1.1955 | Later year |   |
| 36 | 710-704 | 7 | Olcott Ln, MH 710 to 704 | Reach | CIPP lining | Public | 33724.7 | 539628 | 2670.59 | 39731.7 | 1.1781 | Later year |   |
| 37 | 721-720 | 7 | Spruce St, MH 721 to 720 | Reach | Test and seal joints | Public | 10723.1 | 550351 | 834.066 | 12408.8 | 1.1572 | Later year |   |
| 38 | IF-7-05 | 7 | Grange Hall rear lot | Inflow | Redirect drain | Private | 6126.85 | 556478 | 471.504 | 7014.78 | 1.1449 | Later year |   |
| 39 | IF-9-04 | 9 | 22 Filley Cir | Inflow | Redirect sump pump | Private | 3704.61 | 560182 | 275.338 | 4096.33 | 1.1057 | Later year |   |

**Sheet: Table 4**

| Table 4. Totals by subarea |   |   |   |   |   |
|---|---|---|---|---|---|
| Found = all reaches and all confirmed sources. Removed, cost and savings = the recommended program (Table 3). |   |   |   |   |   |
|   | Unit | Subarea 3 | Subarea 7 | Subarea 9 | Total |
| I/I found |   |   |   |   |   |
| Peak infiltration, isolation night | gpd | 85943.1 | 68235.2 | 44650.7 | 198829 |
| Peak infiltration rate | gpd/idm | 12262.3 | 11627.2 | 10066.4 | 11484.5 |
| Peak inflow, 1-year, 6-hour storm | cfs | 0.6649 | 0.7236 | 0.4335 | 1.8219 |
| Peak inflow, same storm | gpd | 429707 | 467656 | 280191 | 1,177,554.12 |
| Peak I/I, infiltration plus inflow | gpd | 515650 | 535891 | 324842 | 1,376,383.07 |
| Annual average infiltration | gpd | 48987.6 | 39576.4 | 26790.4 | 115354 |
| Annual average inflow | gpd | 2960.01 | 3544.04 | 1962.94 | 8466.98 |
| Annual average I/I | gpd | 51947.6 | 43120.4 | 28753.3 | 123821 |
| Annual I/I | million gal/yr | 18.9609 | 15.739 | 10.495 | 45.1948 |
| I/I removed by the recommended program |   |   |   |   |   |
| Infiltration | gpd, annual average | 22802.4 | 18146.4 | 10761.4 | 51710.3 |
| Inflow | gpd, annual average | 2093.53 | 3308.8 | 1631.62 | 7033.95 |
| Annual average I/I removed | gpd | 24896 | 21455.2 | 12393 | 58744.2 |
| Annual I/I removed | million gal/yr | 9.087 | 7.8312 | 4.5235 | 21.4416 |
| Share of annual I/I found |   | 0.4793 | 0.4976 | 0.431 | 0.4744 |
| Recommended program |   |   |   |   |   |
| Repairs | number | 16 | 13 | 10 | 39 |
| of which on private property | number | 4 | 3 | 2 | 9 |
| Program cost | 2026 \$ | 226562 | 205241 | 128379 | 560182 |
| Annual savings | \$/yr | 29905.4 | 25772.4 | 14520.3 | 70198.1 |
| Present worth of savings | 2026 \$ | 444917 | 383428 | 216025 | 1,044,369.73 |
| Benefit-cost ratio |   | 1.9638 | 1.8682 | 1.6827 | 1.8643 |
| Peak I/I adds the isolation-night infiltration to the storm inflow. The two were not measured at the same time. Peaks do not enter the test. |   |   |   |   |   |

**Sheet: WPCA Page**

| Figures behind the one-page WPCA summary |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Live. If a rate changes, the PDF has to be reissued from these figures. |   |   |   |   |   |   |   |   |
| Full program and the capital plan amount | Full program | Fits, in order | Later year |   |   |   |   |   |
| Repairs | 39 | 23 | 16 |   |   |   |   |   |
| Cost | 560182 | 317564 | 242618 |   |   |   |   |   |
| Annual savings | 70198.1 | 48244.2 | 21953.9 |   |   |   |   |   |
| Present worth of savings | 1,044,369.73 | 717752 | 326618 |   |   |   |   |   |
| Benefit-cost ratio | 1.8643 | 2.2602 | 1.3462 |   |   |   |   |   |
| Repairs on private property | 9 | 4 | 5 |   |   |   |   |   |
| Cost of repairs on private property | 22505.5 | 7045.88 | 15459.6 |   |   |   |   |   |
| Capital plan amount | 325000 |   |   |   |   |   |   |   |
| Not spent after the last repair that fits | 7435.52 |   |   |   |   |   |   |   |
| Next repair in line | 306-305, \$37,306 |   |   |   |   |   |   |   |
| More money needed to add it | 29870 |   |   |   |   |   |   |   |
| Cost increase at which the last repair no longer fits | 0.0234 |   |   |   |   |   |   |   |
| Close calls, ratio inside the marginal band on either side: 5 |   |   |   |   |   |   |   |   |
| Location | Item | Subarea | Repair | Owner | Repair cost (\$) | Annual savings (\$) | Ratio | Recommended? |
| 33 Olcott Ln | IF-7-07 | 7 | Disconnect leader to grade | Private | 1282.37 | 83.3568 | 0.9671 | No |
| Pratt Hill Rd, MH 321 to 320 | 321-320 | 3 | CIPP lining | Public | 28973.4 | 1871.52 | 0.961 | No |
| 77 Ledge Rd | IF-9-02 | 9 | Redirect drain | Private | 6126.85 | 388.187 | 0.9426 | No |
| Goodwin Ter, MH 340 to 321 | 340-321 | 3 | Point repair | Public | 13647.3 | 856.712 | 0.9339 | No |
| Filley Cir, MH 911 to 910 | 911-910 | 9 | CIPP lining | Public | 31209.5 | 1929.36 | 0.9197 | No |
| Recommended repairs on private property |   |   |   |   |   |   |   |   |
| Location | Item | Subarea | Repair | Rank | Repair cost (\$) | Annual savings (\$) | Ratio | Capital plan amount |
| 20 Hayden Pl | IF-7-04 | 7 | Redirect sump pump | 9 | 3704.61 | 624.632 | 2.5085 | Within |
| 14 Filley Cir | IF-9-03 | 9 | Disconnect leader to grade | 11 | 641.183 | 100.068 | 2.3219 | Within |
| Talcott Grange Hall, 60 Tolland Ave | IF-7-02 | 7 | Disconnect leader to grade | 14 | 2564.73 | 380.144 | 2.2051 | Within |
| 47 Pratt Hill Rd | IF-3-06 | 3 | Replace cleanout cap | 18 | 135.361 | 16.3917 | 1.8016 | Within |
| 9 Goodwin Ter | IF-3-07 | 3 | Redirect sump pump | 25 | 3704.61 | 372.377 | 1.4954 | Later year |
| 118 Wadsworth St | IF-3-02 | 3 | Disconnect leader to grade | 27 | 641.183 | 62.2886 | 1.4453 | Later year |
| 126 Wadsworth St | IF-3-03 | 3 | Disconnect leader to grade | 29 | 1282.37 | 122.745 | 1.424 | Later year |
| Grange Hall rear lot | IF-7-05 | 7 | Redirect drain | 38 | 6126.85 | 471.504 | 1.1449 | Later year |
| 22 Filley Cir | IF-9-04 | 9 | Redirect sump pump | 39 | 3704.61 | 275.338 | 1.1057 | Later year |

**Sheet: Calc Isolation**

| Weir readings, flow isolation nights |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Flow\_Isolation\_Log\_Apr2026.xlsx. Flow = C x H^2.5 x 646,317. A repeat (R) replaces the earlier reading of the same line. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subarea | Set no. | Time | Crew | Read at MH | Line from MH | Pipe dia. (in.) | Weir (deg) | Head (ft) | Code | Used? (1 = yes) | Flow at weir (gpd) | Flow used (gpd) | Log remarks |
| 3 | 1 | 00:08 | B | 311 | 312 | 8 | 60 |   | ND | 1 | 0 | 0 | Pipe damp, no flow over the notch. |
| 3 | 2 | 00:15 | A | 307 | 308 | 8 | 60 | 0.067 |   | 1 | 1083.67 | 1083.67 |   |
| 3 | 3 | 00:30 | B | 310 | 311 | 8 | 60 | 0.072 |   | 1 | 1297.31 | 1297.31 |   |
| 3 | 4 | 00:34 | A | 306 | 307 | 8 | 60 | 0.149 |   | 1 | 7992.41 | 7992.41 | Clear and steady. |
| 3 | 5 | 00:54 | B | 303 | 310 | 8 | 60 | 0.141 |   | 1 | 6962.41 | 6962.41 |   |
| 3 | 6 | 01:01 | A | 305 | 306 | 8 | 90 | 0.163 |   | 1 | 17332.2 | 17332.2 |   |
| 3 | 7 | 01:17 | B | 322 | 323 | 8 | 60 | 0.089 |   | 1 | 2203.87 | 2203.87 |   |
| 3 | 8 | 01:23 | A | 304 | 305 | 10 | 90 | 0.254 |   | 1 | 52537.6 | 52537.6 |   |
| 3 | 9 | 01:44 | A | 303 | 304 | 10 | 90 | 0.28 |   | 1 | 67031.8 | 67031.8 | Can hear it running from the rim. |
| 3 | 10 | 01:45 | B | 321 | 322 | 8 | 90 | 0.175 |   | 0 | 20700.5 | 0 | Rag on the crest, head still rising. Cleared and reset. |
| 3 | 11 | 01:59 | B | 321 | 322 | 8 | 90 | 0.15 | R | 1 | 14080.4 | 14080.4 | Clean crest. |
| 3 | 12 | 02:03 | A | 302 | 303 | 10 | 90 | 0.291 |   | 1 | 73810.5 | 73810.5 |   |
| 3 | 13 | 02:24 | B | 320 | 321 | 8 | 90 | 0.18 |   | 1 | 22210.9 | 22210.9 |   |
| 3 | 14 | 02:25 | A | 301 | 302 | 12 | 90 | 0.309 |   | 1 | 85759.4 | 85759.4 | Set upstream of the meter flume. |
| 3 | 15 | 02:51 | B | 305 | 320 | 8 | 90 | 0.206 |   | 1 | 31121 | 31121 | MH 320 bench weeping. |
| 3 | 16 | 03:18 | B | 321 | 340 | 8 | 60 | 0.108 |   | 1 | 3574.96 | 3574.96 |   |
| 3 | 17 | 03:39 | B | 330 | 331 | 8 | 60 | 0.146 |   | 1 | 7596.16 | 7596.16 |   |
| 3 | 18 | 04:03 | B | 302 | 330 | 8 | 60 | 0.16 |   | 1 | 9550.19 | 9550.19 |   |
| 7 | 1 | 00:08 | B | 711 | 712 | 8 | 60 | 0.056 |   | 1 | 692.121 | 692.121 |   |
| 7 | 2 | 00:15 | A | 706 | 707 | 8 | 60 | 0.099 |   | 1 | 2876.07 | 2876.07 |   |
| 7 | 3 | 00:32 | A | 705 | 706 | 8 | 90 | 0.16 |   | 1 | 16545.7 | 16545.7 |   |
| 7 | 4 | 00:34 | B | 710 | 711 | 8 | 60 | 0.132 |   | 1 | 5904.01 | 5904.01 |   |
| 7 | 5 | 00:59 | A | 704 | 705 | 10 | 90 | 0.201 |   | 1 | 29266.8 | 29266.8 | Swale wet to the road edge. |
| 7 | 6 | 00:59 | B | 704 | 710 | 8 | 60 | 0.207 |   | 0 | 18181.8 | 0 | Rag on the crest, head still rising. Cleared and reset. |
| 7 | 7 | 01:13 | B | 704 | 710 | 8 | 60 | 0.177 | R | 1 | 12292.6 | 12292.6 | Clean crest. |
| 7 | 8 | 01:19 | A | 703 | 704 | 10 | 90 | 0.235 |   | 1 | 43256.9 | 43256.9 |   |
| 7 | 9 | 01:35 | B | 721 | 722 | 8 | 60 |   | ND | 1 | 0 | 0 | Pipe damp, no flow over the notch. |
| 7 | 10 | 01:39 | A | 702 | 703 | 10 | 90 | 0.252 |   | 1 | 51509.5 | 51509.5 |   |
| 7 | 11 | 01:55 | B | 720 | 721 | 8 | 60 | 0.092 |   | 1 | 2394.32 | 2394.32 |   |
| 7 | 12 | 02:02 | A | 701 | 702 | 12 | 90 | 0.282 |   | 1 | 68235.2 | 68235.2 |   |
| 7 | 13 | 02:19 | B | 702 | 720 | 8 | 60 | 0.182 |   | 1 | 13179.2 | 13179.2 |   |
| 7 | 14 | 02:40 | B | 730 | 731 | 8 | 60 | 0.078 |   | 1 | 1584.7 | 1584.7 |   |
| 7 | 15 | 03:05 | B | 706 | 730 | 8 | 60 | 0.16 |   | 1 | 9550.19 | 9550.19 |   |
| 9 | 1 | 00:08 | B | 911 | 912 | 8 | 60 | 0.062 |   | 1 | 892.67 | 892.67 |   |
| 9 | 2 | 00:15 | A | 906 | 907 | 8 | 60 | 0.045 |   | 1 | 400.63 | 400.63 |   |
| 9 | 3 | 00:29 | B | 910 | 911 | 8 | 60 | 0.128 |   | 1 | 5466.85 | 5466.85 |   |
| 9 | 4 | 00:36 | A | 905 | 906 | 8 | 60 | 0.115 |   | 1 | 4182.7 | 4182.7 |   |
| 9 | 5 | 00:55 | B | 903 | 910 | 8 | 60 | 0.174 |   | 1 | 11778.4 | 11778.4 |   |
| 9 | 6 | 01:02 | A | 904 | 905 | 8 | 60 | 0.171 |   | 1 | 11277.2 | 11277.2 |   |
| 9 | 7 | 01:15 | B | 920 | 921 | 8 | 60 | 0.128 |   | 1 | 5466.85 | 5466.85 |   |
| 9 | 8 | 01:27 | A | 903 | 904 | 8 | 90 | 0.178 |   | 1 | 21599.1 | 21599.1 |   |
| 9 | 9 | 01:41 | B | 904 | 920 | 8 | 60 | 0.151 |   | 1 | 8263.31 | 8263.31 |   |
| 9 | 10 | 01:44 | A | 902 | 903 | 10 | 90 | 0.236 |   | 1 | 43718.5 | 43718.5 |   |
| 9 | 11 | 02:09 | A | 901 | 902 | 10 | 90 | 0.238 |   | 1 | 44650.7 | 44650.7 | Weir at meter manhole, meter clear. |

**Sheet: Calc Meter**

| Permanent meters, water year 2026: annualizing factors |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Meter\_Night\_Flows\_WY2026.csv. Infiltration = night flow (gpm) x 1,440 less the night wastewater allowance. Blank meter days are left out, not filled. |   |   |   |   |   |   |   |   |   |   |   |
| Month | Dry days with data, M-3 | M-7 | M-9 | Dry-day mean infiltration (gpd), M-3 | M-7 | M-9 |   |   |   |   |   |
| 2025-10-01 | 13 | 13 | 13 | 9675.69 | 5714.77 | 8213.23 |   |   |   |   |   |
| 2025-11-01 | 10 | 10 | 10 | 18907.2 | 13063.2 | 12514.4 |   |   |   |   |   |
| 2025-12-01 | 12 | 12 | 12 | 43320 | 33156 | 24440 |   |   |   |   |   |
| 2026-01-01 | 10 | 8 | 10 | 63345.6 | 48174 | 33308 |   |   |   |   |   |
| 2026-02-01 | 20 | 20 | 20 | 73605.6 | 58912.8 | 38585.6 |   |   |   |   |   |
| 2026-03-01 | 18 | 18 | 18 | 86512 | 69452 | 44700 |   |   |   |   |   |
| 2026-04-01 | 17 | 17 | 17 | 88013.6 | 70310.8 | 45238.8 |   |   |   |   |   |
| 2026-05-01 | 15 | 15 | 15 | 79896 | 64010.4 | 41472.8 |   |   |   |   |   |
| 2026-06-01 | 14 | 14 | 14 | 64882.3 | 51169.7 | 34100 |   |   |   |   |   |
| 2026-07-01 | 12 | 12 | 12 | 44304 | 34116 | 24656 |   |   |   |   |   |
| 2026-08-01 | 17 | 17 | 14 | 24840 | 18394.6 | 14886.3 |   |   |   |   |   |
| 2026-09-01 | 19 | 19 | 19 | 10129.3 | 6066.32 | 8460.42 |   |   |   |   |   |
| Mean of the 12 monthly means (gpd) |   |   |   | 50619.3 | 39378.4 | 27548 |   |   |   |   |   |
| Isolation night |   |   |   | 2026-04-08 | 2026-04-09 | 2026-04-10 |   |   |   |   |   |
| Infiltration on the isolation night (gpd) |   |   |   | 88488 | 67956 | 45620 |   |   |   |   |   |
| Ratio, unrounded |   |   |   | 0.572 | 0.5795 | 0.6039 |   |   |   |   |   |
| Annualizing factor, two decimals |   |   |   | 0.57 | 0.58 | 0.6 |   |   |   |   |   |
| Dry-day test: rain on the day plus the two days before it, rounded to 0.01 in., is no more than the limit on Inputs. The record starts October 1, 2025. October 1 and 2 are wet on the rain in the record, |   |   |   |   |   |   |   |   |   |   |   |
| so the missing September 29 and 30, 2025 values do not matter. Gaps: M-7, January 20 to 26, 2026 (battery); M-9, August 3 to 5, 2026 (calibration). |   |   |   |   |   |   |   |   |   |   |   |
| Date | Rain (in.) | OW-2 depth to water (ft) | M-3 night flow (gpm) | M-7 night flow (gpm) | M-9 night flow (gpm) | Month | Dry day? (1 = yes) | M-3 infiltration (gpd) | M-7 infiltration (gpd) | M-9 infiltration (gpd) | Remark |
| 2025-10-01 | 0.62 | 9.53 | 15.4 | 10.8 | 10.8 | 2025-10-01 | 0 | 13176 | 8052 | 10052 |   |
| 2025-10-02 | 0 | 9.49 | 21.2 | 15.4 | 13.6 | 2025-10-01 | 0 | 21528 | 14676 | 14084 |   |
| 2025-10-03 | 0 | 9.52 | 15 | 11 | 10.6 | 2025-10-01 | 0 | 12600 | 8340 | 9764 |   |
| 2025-10-04 | 0 | 9.56 | 12.5 | 8.6 | 9.1 | 2025-10-01 | 1 | 9000 | 4884 | 7604 |   |
| 2025-10-05 | 0 | 9.52 | 11.4 | 7.8 | 8.6 | 2025-10-01 | 1 | 7416 | 3732 | 6884 |   |
| 2025-10-06 | 0 | 9.64 | 10.9 | 7.2 | 8.5 | 2025-10-01 | 1 | 6696 | 2868 | 6740 |   |
| 2025-10-07 | 0.3 | 9.59 | 11 | 7.5 | 8.5 | 2025-10-01 | 0 | 6840 | 3300 | 6740 |   |
| 2025-10-08 | 0 | 9.63 | 14.6 | 10.2 | 10.3 | 2025-10-01 | 0 | 12024 | 7188 | 9332 |   |
| 2025-10-09 | 0 | 9.62 | 12.1 | 8 | 9 | 2025-10-01 | 0 | 8424 | 4020 | 7460 |   |
| 2025-10-10 | 0.15 | 9.61 | 11.1 | 7.7 | 8.7 | 2025-10-01 | 0 | 6984 | 3588 | 7028 |   |
| 2025-10-11 | 0.67 | 9.59 | 13.4 | 9.6 | 10.2 | 2025-10-01 | 0 | 10296 | 6324 | 9188 |   |
| 2025-10-12 | 0 | 9.48 | 21.2 | 15.9 | 13.5 | 2025-10-01 | 0 | 21528 | 15396 | 13940 |   |
| 2025-10-13 | 1.62 | 9.48 | 18.6 | 13.3 | 12.2 | 2025-10-01 | 0 | 17784 | 11652 | 12068 |   |
| 2025-10-14 | 0 | 9.31 | 36.8 | 28.1 | 21.7 | 2025-10-01 | 0 | 43992 | 32964 | 25748 |   |
| 2025-10-15 | 0 | 9.32 | 23.4 | 17.8 | 14.8 | 2025-10-01 | 0 | 24696 | 18132 | 15812 |   |
| 2025-10-16 | 0 | 9.29 | 17.8 | 12.7 | 11.8 | 2025-10-01 | 1 | 16632 | 10788 | 11492 |   |
| 2025-10-17 | 0.02 | 9.33 | 14.6 | 10.4 | 10.7 | 2025-10-01 | 1 | 12024 | 7476 | 9908 |   |
| 2025-10-18 | 0 | 9.36 | 13.6 | 9.6 | 9.8 | 2025-10-01 | 1 | 10584 | 6324 | 8612 |   |
| 2025-10-19 | 0.09 | 9.37 | 13.1 | 9.2 | 9.7 | 2025-10-01 | 0 | 9864 | 5748 | 8468 |   |
| 2025-10-20 | 0.02 | 9.32 | 14 | 10.1 | 10 | 2025-10-01 | 0 | 11160 | 7044 | 8900 |   |
| 2025-10-21 | 0 | 9.39 | 13.5 | 9.1 | 9.5 | 2025-10-01 | 0 | 10440 | 5604 | 8180 |   |
| 2025-10-22 | 0 | 9.36 | 12.5 | 9.3 | 9.5 | 2025-10-01 | 1 | 9000 | 5892 | 8180 |   |
| 2025-10-23 | 0 | 9.42 | 12.4 | 8.7 | 9.2 | 2025-10-01 | 1 | 8856 | 5028 | 7748 |   |
| 2025-10-24 | 0 | 9.39 | 12.5 | 8.7 | 9.2 | 2025-10-01 | 1 | 9000 | 5028 | 7748 |   |
| 2025-10-25 | 0 | 9.34 | 12.5 | 9 | 9.3 | 2025-10-01 | 1 | 9000 | 5460 | 7892 |   |
| 2025-10-26 | 0 | 9.37 | 12.5 | 9.2 | 9.2 | 2025-10-01 | 1 | 9000 | 5748 | 7748 |   |
| 2025-10-27 | 0 | 9.31 | 12.5 | 8.9 | 9.4 | 2025-10-01 | 1 | 9000 | 5316 | 8036 |   |
| 2025-10-28 | 0 | 9.32 | 12.9 | 9.2 | 9.5 | 2025-10-01 | 1 | 9576 | 5748 | 8180 |   |
| 2025-10-29 | 2.43 | 9.31 | 17.1 | 12.2 | 11.2 | 2025-10-01 | 0 | 15624 | 10068 | 10628 |   |
| 2025-10-30 | 0 | 9.04 | 48.7 | 37.9 | 27.8 | 2025-10-01 | 0 | 61128 | 47076 | 34532 |   |
| 2025-10-31 | 0 | 9.03 | 30.6 | 23.2 | 18.3 | 2025-10-01 | 0 | 35064 | 25908 | 20852 |   |
| 2025-11-01 | 0 | 8.97 | 22.4 | 17 | 14.3 | 2025-11-01 | 1 | 23256 | 16980 | 15092 |   |
| 2025-11-02 | 0 | 8.96 | 19.2 | 14.2 | 12.5 | 2025-11-01 | 1 | 18648 | 12948 | 12500 |   |
| 2025-11-03 | 0.15 | 8.9 | 17.6 | 12.7 | 11.7 | 2025-11-01 | 0 | 16344 | 10788 | 11348 |   |
| 2025-11-04 | 0.59 | 8.99 | 19.9 | 14.6 | 13.1 | 2025-11-01 | 0 | 19656 | 13524 | 13364 |   |
| 2025-11-05 | 0 | 8.84 | 26.4 | 20 | 15.9 | 2025-11-01 | 0 | 29016 | 21300 | 17396 |   |
| 2025-11-06 | 0 | 8.85 | 21.4 | 16 | 13.7 | 2025-11-01 | 0 | 21816 | 15540 | 14228 |   |

… (328 more rows in the original file)

**Sheet: Calc Power**

| Mill Street Pump Station: power cost that moves with flow, FY2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: Mill\_St\_PS\_Power\_FY26.xlsx. Demand and customer charges are shown but left out. |   |   |   |   |   |   |
| Month | kWh | Supply charge, on kWh (\$) | Delivery charge, on kWh (\$) | Demand charge (\$) | Customer charge (\$) | Pumped (MG) |
| 2025-07-01 | 6170 | 690.42 | 421.41 | 491.68 | 94 | 14.2 |
| 2025-08-01 | 5700 | 637.83 | 389.31 | 479.21 | 94 | 13.1 |
| 2025-09-01 | 5740 | 642.31 | 392.04 | 506.91 | 94 | 12.9 |
| 2025-10-01 | 5960 | 666.92 | 407.07 | 516.6 | 94 | 13.6 |
| 2025-11-01 | 6640 | 743.02 | 453.51 | 524.91 | 94 | 15.1 |
| 2025-12-01 | 7680 | 859.39 | 524.54 | 488.9 | 94 | 17.8 |
| 2026-01-01 | 8240 | 1027.53 | 562.79 | 549.85 | 94 | 18.9 |
| 2026-02-01 | 8040 | 1002.59 | 549.13 | 497.21 | 94 | 18.2 |
| 2026-03-01 | 10580 | 1319.33 | 722.61 | 556.77 | 94 | 24.6 |
| 2026-04-01 | 10830 | 1350.5 | 739.69 | 522.14 | 94 | 25.9 |
| 2026-05-01 | 8900 | 1109.83 | 607.87 | 501.37 | 94 | 20.8 |
| 2026-06-01 | 6830 | 851.7 | 466.49 | 517.99 | 94 | 16.3 |
| FY2026 | 91310 | 10901.4 | 6236.46 | 6153.54 | 1128 | 211.4 |
| Supply + delivery (\$) |   | 17137.8 |   |   |   |   |
| Volume pumped (1,000 gal) |   | 211400 |   |   |   |   |
| Power cost (\$/1,000 gal), unrounded |   | 0.0811 |   |   |   |   |
| Inputs rounds this to three decimals for the savings. |   |   |   |   |   |   |

**Sheet: Calc Reach Cost**

| Repair cost by reach |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sources: SSES\_Findings\_2026.xlsx (repair, quantities, cleaning) and Inputs (unit costs and markups). All reaches are public work. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reach | Subarea | From MH | To MH | Dia. (in.) | Length (ft) | Taps, active | Repair | Cleaning (L/H) | Point repairs (ea) | Point repair depth (ft) | MH lining (VF) | Cleaning (\$) | CIPP liner (\$) | Reopen and seal taps (\$) | Test and seal (\$) |
| 308-307 | 3 | 308 | 307 | 8 | 212 | 5 | T&amp;S | L |   |   |   | 583 | 0 | 0 | 4134 |
| 307-306 | 3 | 307 | 306 | 8 | 264 | 7 | T&amp;S | L |   |   |   | 726 | 0 | 0 | 5148 |
| 306-305 | 3 | 306 | 305 | 8 | 287 | 7 | CIPP | H |   |   |   | 2152.5 | 16646 | 5530 | 0 |
| 305-304 | 3 | 305 | 304 | 10 | 301 | 4 | CIPP | L |   |   |   | 827.75 | 19866 | 3160 | 0 |
| 304-303 | 3 | 304 | 303 | 10 | 246 | 4 | PR+CIPP | H | 1 | 9.7 |   | 1845 | 16236 | 3160 | 0 |
| 303-302 | 3 | 303 | 302 | 10 | 318 | 6 | None |   |   |   |   | 0 | 0 | 0 | 0 |
| 302-301 | 3 | 302 | 301 | 12 | 195 | 1 | T&amp;S | L |   |   |   | 536.25 | 0 | 0 | 4972.5 |
| 312-311 | 3 | 312 | 311 | 8 | 231 | 6 | None |   |   |   |   | 0 | 0 | 0 | 0 |
| 311-310 | 3 | 311 | 310 | 8 | 258 | 8 | None |   |   |   |   | 0 | 0 | 0 | 0 |
| 310-303 | 3 | 310 | 303 | 8 | 276 | 8 | T&amp;S | L |   |   |   | 759 | 0 | 0 | 5382 |
| 323-322 | 3 | 323 | 322 | 8 | 240 | 6 | T&amp;S | L |   |   |   | 660 | 0 | 0 | 4680 |
| 322-321 | 3 | 322 | 321 | 8 | 252 | 6 | CIPP | H |   |   |   | 1890 | 14616 | 4740 | 0 |
| 321-320 | 3 | 321 | 320 | 8 | 233 | 6 | CIPP | L |   |   |   | 640.75 | 13514 | 4740 | 0 |
| 320-305 | 3 | 320 | 305 | 8 | 290 | 9 | T&amp;S | L |   |   | 8.6 | 797.5 | 0 | 0 | 5655 |
| 340-321 | 3 | 340 | 321 | 8 | 198 | 4 | PR |   | 1 | 6.9 |   | 0 | 0 | 0 | 0 |
| 331-330 | 3 | 331 | 330 | 8 | 267 | 6 | CIPP | L |   |   |   | 734.25 | 15486 | 4740 | 0 |
| 330-302 | 3 | 330 | 302 | 8 | 244 | 5 | T&amp;S | L |   |   |   | 671 | 0 | 0 | 4758 |
| 707-706 | 7 | 707 | 706 | 8 | 246 | 7 | T&amp;S | L |   |   |   | 676.5 | 0 | 0 | 4797 |
| 706-705 | 7 | 706 | 705 | 8 | 281 | 8 | CIPP | L |   |   |   | 772.75 | 16298 | 6320 | 0 |
| 705-704 | 7 | 705 | 704 | 10 | 305 | 5 | CIPP | L |   |   |   | 838.75 | 20130 | 3950 | 0 |
| 704-703 | 7 | 704 | 703 | 10 | 262 | 4 | T&amp;S | L |   |   |   | 720.5 | 0 | 0 | 5764 |
| 703-702 | 7 | 703 | 702 | 10 | 290 | 3 | PR+T&amp;S | L | 1 | 11.4 |   | 797.5 | 0 | 0 | 6380 |
| 702-701 | 7 | 702 | 701 | 12 | 224 | 2 | CIPP | H |   |   |   | 1680 | 17696 | 1580 | 0 |
| 712-711 | 7 | 712 | 711 | 8 | 205 | 6 | None |   |   |   |   | 0 | 0 | 0 | 0 |
| 711-710 | 7 | 711 | 710 | 8 | 249 | 7 | T&amp;S | L |   |   |   | 684.75 | 0 | 0 | 4855.5 |
| 710-704 | 7 | 710 | 704 | 8 | 271 | 7 | CIPP | L |   |   |   | 745.25 | 15718 | 5530 | 0 |
| 722-721 | 7 | 722 | 721 | 8 | 236 | 5 | None |   |   |   |   | 0 | 0 | 0 | 0 |
| 721-720 | 7 | 721 | 720 | 8 | 259 | 8 | T&amp;S | H |   |   |   | 1942.5 | 0 | 0 | 5050.5 |
| 720-702 | 7 | 720 | 702 | 8 | 243 | 5 | CIPP | L |   |   |   | 668.25 | 14094 | 3950 | 0 |
| 731-730 | 7 | 731 | 730 | 8 | 222 | 5 | PR |   | 1 | 6.4 |   | 0 | 0 | 0 | 0 |
| 730-706 | 7 | 730 | 706 | 8 | 254 | 8 | T&amp;S | L |   |   | 7.2 | 698.5 | 0 | 0 | 4953 |
| 907-906 | 9 | 907 | 906 | 8 | 231 | 6 | None |   |   |   |   | 0 | 0 | 0 | 0 |
| 906-905 | 9 | 906 | 905 | 8 | 268 | 7 | T&amp;S | L |   |   |   | 737 | 0 | 0 | 5226 |
| 905-904 | 9 | 905 | 904 | 8 | 275 | 6 | CIPP | L |   |   |   | 756.25 | 15950 | 4740 | 0 |
| 904-903 | 9 | 904 | 903 | 8 | 259 | 5 | T&amp;S | L |   |   |   | 712.25 | 0 | 0 | 5050.5 |
| 903-902 | 9 | 903 | 902 | 10 | 312 | 4 | CIPP | H |   |   |   | 2340 | 20592 | 3160 | 0 |
| 902-901 | 9 | 902 | 901 | 10 | 238 | 2 | None |   |   |   |   | 0 | 0 | 0 | 0 |
| 912-911 | 9 | 912 | 911 | 8 | 217 | 6 | T&amp;S | L |   |   |   | 596.75 | 0 | 0 | 4231.5 |
| 911-910 | 9 | 911 | 910 | 8 | 244 | 7 | CIPP | L |   |   |   | 671 | 14152 | 5530 | 0 |
| 910-903 | 9 | 910 | 903 | 8 | 266 | 8 | T&amp;S | L |   |   |   | 731.5 | 0 | 0 | 5187 |
| 921-920 | 9 | 921 | 920 | 8 | 229 | 5 | PR+CIPP | H | 1 | 6.7 |   | 1717.5 | 13282 | 3950 | 0 |
| 920-904 | 9 | 920 | 904 | 8 | 251 | 6 | T&amp;S | L |   |   |   | 690.25 | 0 | 0 | 4894.5 |

… (more columns in the original file)

**Sheet: Calc Inflow**

| Inflow flow and cost by source |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sources: SSES\_Findings\_2026.xlsx and Inputs. Confirmed = dye positive, cover flooded by hose, or broken cap seen. To bring a source in after a repeat dye test, change its dye result to Positive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source | Subarea | Type | Dye | Confirmed? (1 = yes) | Roof (sf) | Pavement (sf) | Gravel (sf) | Lawn (sf) | Sump flow (gpd) | Coefficient x area (sf) | Peak inflow (cfs) | Annual average inflow (gpd) | Recommended fix | Cost item | Qty |
| IF-3-01 | 3 | Catch basin | Positive | 1 | 1800 | 16400 |   | 5200 |   | 17510 | 0.3526 | 1405.54 | Reconnect CB to storm drain | 6.1 | 1 |
| IF-3-02 | 3 | Roof leader | Positive | 1 | 680 |   |   |   |   | 646 | 0.013 | 51.8547 | Disconnect leader to grade | 6.3 | 1 |
| IF-3-03 | 3 | Roof leader | Positive | 1 | 1340 |   |   |   |   | 1273 | 0.0256 | 102.184 | Disconnect leader to grade | 6.3 | 2 |
| IF-3-04 | 3 | Driveway drain | Positive | 1 | 420 | 1950 |   | 900 |   | 2334 | 0.047 | 187.351 | Redirect drain | 6.4 | 1 |
| IF-3-05 | 3 | Manhole cover | n/a, flooded by hose | 1 |   | 2600 |   | 1400 |   | 2620 | 0.0528 | 210.309 | Watertight cover and gasket | 6.6 | 1 |
| IF-3-06 | 3 | Cleanout, broken cap | n/a, seen | 1 |   |   |   | 850 |   | 170 | 0.0034 | 13.646 | Replace cleanout cap | 6.8 | 1 |
| IF-3-07 | 3 | Sump pump | Positive | 1 |   |   |   |   | 310 | 0 | 0 | 310 | Redirect sump pump | 6.5 | 1 |
| IF-3-08 | 3 | Catch basin | Positive | 1 |   | 8300 |   | 3100 |   | 8090 | 0.1629 | 649.388 | Reconnect CB to storm drain | 6.1 | 1 |
| IF-3-09 | 3 | Roof leader | Inconclusive | 0 | 760 |   |   |   |   | 722 | 0.0145 | 57.9552 | Disconnect leader to grade | 6.3 | 1 |
| IF-3-10 | 3 | Roof leader | Positive | 1 | 390 |   |   |   |   | 370.5 | 0.0075 | 29.7402 | Disconnect leader to grade | 6.3 | 1 |
| IF-7-01 | 7 | Catch basin | Positive | 1 | 2200 | 21500 |   | 8600 |   | 23160 | 0.4664 | 1859.06 | Reconnect CB to storm drain | 6.1 | 1 |
| IF-7-02 | 7 | Roof leader | Positive | 1 | 4150 |   |   |   |   | 3942.5 | 0.0794 | 316.466 | Disconnect leader to grade | 6.3 | 4 |
| IF-7-03 | 7 | Sump pump | Positive | 1 |   |   |   |   | 140 | 0 | 0 | 140 | Redirect sump pump | 6.5 | 1 |
| IF-7-04 | 7 | Sump pump | Positive | 1 |   |   |   |   | 520 | 0 | 0 | 520 | Redirect sump pump | 6.5 | 1 |
| IF-7-05 | 7 | Area drain | Positive | 1 |   | 3800 | 2700 | 600 |   | 4890 | 0.0985 | 392.522 | Redirect drain | 6.4 | 1 |
| IF-7-06 | 7 | Manhole cover | n/a, flooded by hose | 1 |   | 1900 |   | 5200 |   | 2750 | 0.0554 | 220.744 | Raise frame, seal, new cover | 6.7 | 1 |
| IF-7-07 | 7 | Roof leader | Positive | 1 | 910 |   |   |   |   | 864.5 | 0.0174 | 69.3938 | Disconnect leader to grade | 6.3 | 2 |
| IF-7-08 | 7 | Catch basin | Negative | 0 |   | 9700 |   | 2000 |   | 9130 | 0.1839 | 732.869 | None | none |   |
| IF-7-09 | 7 | Stairwell drain | Positive | 1 | 160 | 140 |   | 220 |   | 322 | 0.0065 | 25.8471 | Redirect drain | 6.4 | 1 |
| IF-9-01 | 9 | Catch basin | Positive | 1 | 900 | 11800 |   | 14500 |   | 14375 | 0.2895 | 1153.89 | Reconnect CB to storm drain | 6.1 | 1 |
| IF-9-02 | 9 | Driveway drain | Positive | 1 | 850 | 3600 |   | 400 |   | 4127.5 | 0.0831 | 331.316 | Redirect drain | 6.4 | 1 |
| IF-9-03 | 9 | Roof leader | Positive | 1 | 1120 |   |   |   |   | 1064 | 0.0214 | 85.4077 | Disconnect leader to grade | 6.3 | 1 |
| IF-9-04 | 9 | Sump pump | Positive | 1 |   |   |   |   | 235 | 0 | 0 | 235 | Redirect sump pump | 6.5 | 1 |
| IF-9-05 | 9 | Manhole cover | n/a, flooded by hose | 1 |   |   |   | 9800 |   | 1960 | 0.0395 | 157.33 | Watertight cover and gasket | 6.6 | 1 |
| IF-9-06 | 9 | Roof leader | Inconclusive | 0 | 600 |   |   |   |   | 570 | 0.0115 | 45.7541 | Disconnect leader to grade | 6.3 | 1 |

… (more columns in the original file)

… (2 more sheets in the original file: Calc Ranking, Checks)

## WPCA\_One\_Page\_Summary.pdf

[Open the file](output/WPCA_One_Page_Summary.pdf) · PDF, 46 KB

```
Sewer repairs for the FY2028 capital plan: Subareas 3, 7 and 9
Town of Talcott WPCA, meeting of November 17, 2026. Keney & Webb Water Resources, Inc., Project 26-0417
Groundwater and rainwater leak into these sewers, and the Town pays to pump and treat that water. We recommend 39 repairs.
They cost $560,182 and save about $70,198 a year. Over 20 years the savings are worth $1,044,370 in today’s money. That is
$1.86 for each $1 spent (a benefit-cost ratio of 1.86). The $325,000 in the draft plan pays for the first 23 repairs, at $317,564.
The other 16, at $242,618, are left for a later year.
The full program, by subarea
Subarea
Repairs
On private
property
Cost
Savings per year
20-year savings,
today’s money
Savings per
$1 spent
3, Wadsworth Street
16
4
$226,562
$29,905
$444,917
$1.96
7, Tolland Avenue
13
3
$205,241
$25,772
$383,428
$1.87
9, Ledge Road
10
2
$128,379
$14,520
$216,025
$1.68
Total
39
9
$560,182
$70,198
$1,044,370
$1.86
How far $325,000 goes
Nos. 1–23 fit: $317,564
Nos. 24–39 later: $242,618
$325,000
We took the repairs strictly in order, best return first. After No. 23, $7,436 is left. No. 24 costs $37,306, so it would need $29,870
more. The first 23 save $48,244 a year, 69% of the full program’s savings.
Fits within $325,000
No. Area Location
Repair
Cost
Running
total
1
3
Pratt Hill Rd, MH 322
Watertight cover
$491
$491
2
9
Easement, MH 903
Watertight cover
$491
$981
3
3
Wadsworth St, MH 307–306
Seal joints
$9,007
$9,989
4
9
Filley St, MH 910–903
Seal joints
$9,075
$19,064
5
7
Hayden Pl, MH 730–706
Seal joints
$11,813
$30,877
6
3
Pratt Hill Rd, MH 320–305
Seal joints
$13,653
$44,529
7
7
Olcott Ln, MH 711–710
Seal joints
$8,495
$53,025
8
3
Ensign Ave, MH 310–303
Seal joints
$9,417
$62,442
9
7
Hayden Pl *
Redirect sump pump
$3,705
$66,146
10
7
Spruce St, MH 720–702
Line pipe
$28,694
$94,840
11
9
Filley Cir *
Disconnect roof drain
$641
$95,481
12
7
Olcott Ln, MH 711
Raise, seal manhole
$1,763
$97,244
13
3
Pratt Hill Rd, MH 322–321
Line pipe
$32,579 $129,823
14
7
Grange Hall, Tolland Ave *
Disconnect roof drain
$2,565 $132,388
15
9
Ledge Rd, MH 906–905
Seal joints
$9,144 $141,532
16
7
Swale esmt., MH 705–704
Line pipe
$38,211 $179,742
17
3
Wadsworth St, MH 304–303
Spot repair, line pipe
$46,219 $225,961
18
3
Pratt Hill Rd *
Replace cleanout cap
$135 $226,096
19
7
Tolland Ave, MH 707–706
Seal joints
$8,393 $234,489
20
9
Case Ave, MH 920–904
Seal joints
$8,564 $243,053
21
7
Tolland Ave at Hayden Pl
Reroute catch basin
$19,474 $262,527
22
3
Wadsworth St at Ensign Ave
Reroute catch basin
$15,027 $277,555
23
9
Easement, MH 903–902
Line pipe
$40,010 $317,564
Left for a later year
No. Area Location
Repair
Cost
Running
total
24
3
Wadsworth St, MH 306–305
Line pipe
$37,306 $354,870
25
3
Goodwin Ter *
Redirect sump pump
$3,705 $358,575
26
3
Wadsworth St, MH 302–301
Seal joints
$8,447 $367,022
27
3
Wadsworth St *
Disconnect roof drain
$641 $367,663
28
3
Belden St, MH 331–330
Line pipe
$32,141 $399,804
29
3
Wadsworth St *
Disconnect roof drain
$1,282 $401,086
30
3
Pratt Hill Rd, MH 323–322
Seal joints
$8,188 $409,274
31
7
Granby Rd, MH 703–702
Spot repair, seal joints $31,554 $440,828
32
9
Ledge Rd, MH 905–904
Line pipe
$32,886 $473,714
33
9
Ledge Rd, by MH 905
Reroute catch basin
$15,027 $488,741
34
9
Ledge Rd, MH 904–903
Seal joints
$8,837 $497,578
35
3
Belden St, MH 330–302
Seal joints
$8,325 $505,903
36
7
Olcott Ln, MH 710–704
Line pipe
$33,725 $539,628
37
7
Spruce St, MH 721–720
Seal joints
$10,723 $550,351
38
7
Grange Hall, rear lot *
Redirect drain
$6,127 $556,478
39
9
Filley Cir *
Redirect sump pump
$3,705 $560,182
* Private property: 9 of the 39 repairs
These need the owner’s consent. They are at 8 properties (the Grange
Hall has two) and cost $22,506 in all. Four are among the first 23.
Close calls
A repair breaks even at $1.00 saved over 20 years for each $1 spent. These five fall just short, between $0.90 and $1.00, and are
not in the program. The Town may still choose to do them. Together they cost $81,239. No recommended repair is below $1.10.
Location
Area
Repair
Cost
Savings per year
Savings per $1 spent
Olcott Ln *
7
Disconnect roof drain
$1,282
$83
$0.97
Pratt Hill Rd, MH 321–320
3
Line pipe
$28,973
$1,872
$0.96
Ledge Rd *
9
Redirect drain
$6,127
$388
$0.94
Goodwin Ter, MH 340–321
3
Spot repair
$13,647
$857
$0.93
Filley Cir, MH 911–910
9
Line pipe
$31,209
$1,929
$0.92
MH = manhole. Costs are September 2026 dollars and include 15% contingency and 18% engineering. If they rise more than 2.3%, No. 23 no longer fits. Savings
use the adopted FY2028 Nod Brook flow charge of $3.21 per 1,000 gallons, plus Mill Street pumping power for Subareas 3 and 7, and a 3% real discount rate. Totals
can differ by $1 from rounding.
```
