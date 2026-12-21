# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## January\_2026\_exergy\_balance.xlsx

[Open the file](output/January_2026_exergy_balance.xlsx) · Excel workbook, 82 KB

**Sheet: Summary**

| How much work January's feed could have done, and where it went |   |   |   |   |   |
|---|---|---|---|---|---|
| Digestion and CHP plant, 1 to 31 January 2026. Method EM-07 Rev. 2, drawing PFD-100 Rev. C. For Rebecca Dominguez, capital planning. |   |   |   |   |   |
| The feed could have done at most 5,318.6 MWh of work. The plant got 1,338.5 MWh, or 25.2%. |   |   |   |   |   |
| It got 1,251.2 MWh as net power and 87.3 MWh as building heat, counted at its work value. Another 1,649.6 MWh (31.0%) left the plant unused. The remaining 2,330.5 MWh (43.8%) was destroyed inside the equipment, 85% of it in the two engines and their heat exchangers. |   |   |   |   |   |
| Maximum work (exergy) is the most work a stream could do as it comes to rest with its surroundings at 55 °F. Destroyed work is potential lost inside equipment, mainly in burning gas; it also takes in losses with no meter, such as engine radiation and the boiler stack. This balance does not say how … |   |   |   |   |   |
| Where the work went |   |   |   |   |   |
|   | Maximum work, MWh | Mean kW | % of feed | Remarks |   |
| Feed, the most obtainable | 5318.6 | 7148.66 | 1 |   |   |
| Obtained | 1338.49 | 1799.05 | 0.2517 | Plant efficiency |   |
| Net power | 1251.2 | 1681.72 | 0.2352 | Gross generation less the plant's own use |   |
| Building heat | 87.2885 | 117.323 | 0.0164 |   |   |
| Left the plant unused | 1649.62 | 2217.24 | 0.3102 | Broken down in the next table |   |
| Destroyed inside the plant | 2330.49 | 3132.38 | 0.4382 |   |   |
| Digestion | 315.09 | 423.508 | 0.0592 |   |   |
| Engines and their heat exchangers | 1976.58 | 2656.69 | 0.3716 |   |   |
| Boiler | 10.4319 | 14.0214 | 0.002 | Ran on four days only |   |
| Flare | 0 | 0 | 0 | Zero: flare gas is counted above as left unused |   |
| Hot water loop | 28.3925 | 38.1619 | 0.0053 |   |   |
| What left the plant unused, largest first |   |   |   |   |   |
| Stream | Energy, MWh | Maximum work, MWh | Mean kW of maximum work | % of feed | Remarks |
| Digestate | – | 1222.36 | 1642.96 | 0.2298 | Energy is not reported (EM-07 §9). The work is chemical, in the organic matter left after digestion. |
| Flare gas | 218.539 | 229.076 | 307.898 | 0.0431 | Energy is the heating value (LHV) of the gas flared. |
| Dump radiator | 600.822 | 114.746 | 154.229 | 0.0216 | Energy is metered heat. Handheld return temperatures used on 19 and 20 January (TT-452 failed). |
| Stack gas, both engines | 392.717 | 83.4405 | 112.151 | 0.0157 | Energy is heat above 55.0 °F. Stack flow is not metered; it is derived from fuel and stack oxygen. |
| Total |   | 1649.62 | 2217.24 | 0.3102 |   |
| The dump radiator carried 600.8 MWh of heat, but at under 200 °F that heat could do at most 114.7 MWh of work. Of the work lost at the flare, 67% went on the four days with a long engine outage (12, 13, 14 and 22 January). |   |   |   |   |   |
| ORC module quoted for the dump radiator line (CF-26-0117) |   |   |   |   |   |
| At the quote's rated point | Maximum work available, kW | Quoted net output, kW | Net output ÷ maximum | Remarks |   |
| 210 US gpm, 194 °F in, 158 °F out, 55 °F ambient | 195.112 | 74 | 0.3793 | Rated point only. January's radiator averaged 154 kW of maximum work, and its heat was below the module's 450 kW minimum on 4 days (daily means). |   |
| Effect of outdoor temperature on maximum work |   |   |   |   |   |
| Stream | Against 55.0 °F, MWh | Against outdoor mean, MWh | Change | Remarks |   |
| Stack gas, both engines | 83.4405 | 100.006 | 0.1985 | Mean outdoor temperature was 28.9 °F. Every other figure on this sheet uses 55.0 °F. |   |
| Dump radiator | 114.746 | 139.399 | 0.2148 |   |   |
| Efficiencies (exergy basis) |   |   |   |   |   |
| Control volume | Efficiency | What it compares |   |   |   |
| Whole plant | 0.2517 | Net power and building heat, to feed |   |   |   |
| CV-1 Digestion | 0.9265 | Biogas, to the exergy used up from feed, heating and power |   |   |   |
| CV-2 CHP | 0.4527 | Gross power and hot water, to biogas and auxiliary power |   |   |   |
| CV-3 Boiler | 0.1454 | Hot water, to biogas |   |   |   |
| CV-5 Hot water loop | 0.5249 | Digester and building heat, to hot water supplied and pump power |   |   |   |
| Engine 1, electrical | 0.3857 | Gross power, to biogas. Not an EM-07 term |   |   |   |
| Engine 2, electrical | 0.3798 | Gross power, to biogas. Not an EM-07 term |   |   |   |
| All four closure checks pass: gas meters +0.9% (limit ±2%), COD +0.1% (±5%), loop heat -1.4% (±3%), destruction exact. |   |   |   |   |   |
| No figure departs from EM-07 Rev. 2. Where the method is silent or had to be interpreted, the remark is beside the number and listed on the Notes sheet. Radiator figures use two handheld temperature readings (19 and 20 January). |   |   |   |   |   |

**Sheet: Balance**

| Monthly balance by control volume and for the whole plant, January 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Exergy, MWh, T0 = 55.0 °F. Mean kW is over all 744 calendar hours. Destroyed is the remainder of each balance (EM-07 §7). |   |   |   |   |   |
| Whole plant |   |   |   |   |   |
| Stream | Tags | MWh | Mean kW | % of feed | Basis |
| In: Feed (most work obtainable) | FT-101, TT-101, lab | 5318.6 | 7148.66 | 1 | The only exergy entering the plant envelope apart from its own auxiliaries, which are netted off power |
| Gross power, both engines | EQ-210, EQ-220 | 1428.32 | 1919.78 | 0.2686 |   |
| Less plant auxiliaries | EQ-110, EQ-250, EQ-450 | -177.116 | -238.059 | -0.0333 | EQ-900 (depackaging hall and offices) is outside the plant and is not deducted |
| Out: Net power |   | 1251.2 | 1681.72 | 0.2352 | Gross generation less EQ-110, EQ-250 and EQ-450 |
| Out: Building heat | FT-440, TT-441, TT-442 | 87.2885 | 117.323 | 0.0164 |   |
| Rejected: Digestate |   | 1222.36 | 1642.96 | 0.2298 |   |
| Rejected: Flare gas |   | 229.076 | 307.898 | 0.0431 |   |
| Rejected: Stack gas, both engines |   | 83.4405 | 112.151 | 0.0157 |   |
| Rejected: Dump radiator |   | 114.746 | 154.229 | 0.0216 | TT-452 handheld readings on 19 and 20 January |
| Total rejected |   | 1649.62 | 2217.24 | 0.3102 | Crosses the plant boundary unused |
| Destroyed inside the plant |   | 2330.49 | 3132.38 | 0.4382 | Plant envelope remainder, calculated without using the control volume figures |
| Plant efficiency |   |   |   | 0.2517 | (Net power + building heat) ÷ feed |
| CV-1 Digestion |   |   |   |   |   |
| Stream | Tags | MWh | Mean kW | % of input | Basis |
| In: Feed | FT-101, TT-101, lab | 5318.6 | 7148.66 | 0.9653 | Chemical exergy from COD plus physical exergy at line temperature |
| In: Digester heating | FT-430, TT-431, TT-432 | 70.8374 | 95.2116 | 0.0129 | Supply to return at the service meter |
| In: Power | EQ-110 | 120.087 | 161.407 | 0.0218 |   |
| Total in |   | 5509.53 | 7405.28 | 1 |   |
| Out: Conditioned biogas | FT-210, 220, 230, 240 | 3972.08 | 5338.81 | 0.7209 | Sum of the four user meters |
| Out: Digestate (rejected) | FT-180, TT-180, lab | 1222.36 | 1642.96 | 0.2219 | Almost all of it is chemical exergy in the remaining organic matter |
| Destroyed |   | 315.09 | 423.508 | 0.0572 |   |
| CV-1 efficiency |   |   |   | 0.9265 | Biogas ÷ (feed − digestate + digester heating + EQ-110) |
| CV-2 CHP |   |   |   |   |   |
| Stream | Tags | MWh | Mean kW | % of input | Basis |
| In: Biogas to Engine 1 | FT-210, lab | 1918.36 | 2578.45 | 0.5096 |   |
| In: Biogas to Engine 2 | FT-220, lab | 1812.43 | 2436.06 | 0.4815 |   |
| In: Power | EQ-250 | 33.48 | 45 | 0.0089 |   |
| Total in |   | 3764.27 | 5059.51 | 1 |   |
| Out: Engine 1 gross power | EQ-210 | 739.975 | 994.59 | 0.1966 |   |
| Out: Engine 2 gross power | EQ-220 | 688.342 | 925.191 | 0.1829 |   |
| Out: CHP hot water | FT-400, TT-401, TT-402 | 275.941 | 370.888 | 0.0733 | Both engines, one meter |
| Out: Engine 1 stack gas (rejected) | FT-210, TT-215, AT-215 | 42.2191 | 56.7461 | 0.0112 | Flow derived by combustion balance; physical exergy only |
| Out: Engine 2 stack gas (rejected) | FT-220, TT-225, AT-225 | 41.2215 | 55.4052 | 0.011 | Flow derived by combustion balance; physical exergy only |
| Destroyed |   | 1976.58 | 2656.69 | 0.5251 | Includes the unmetered aftercooler and radiation losses |
| CV-2 efficiency |   |   |   | 0.4527 | (Gross power + CHP hot water) ÷ (biogas to engines + EQ-250) |
| CV-3 Boiler |   |   |   |   |   |
| Stream | Tags | MWh | Mean kW | % of input | Basis |
| In: Biogas to boiler | FT-230, lab | 12.2069 | 16.4071 | 1 | Boiler ran on 12, 13, 14 and 22 January only |
| Total in |   | 12.2069 | 16.4071 | 1 |   |
| Out: Boiler hot water | FT-420, TT-421, TT-422 | 1.775 | 2.3857 | 0.1454 |   |
| Destroyed |   | 10.4319 | 14.0214 | 0.8546 | Includes the unmetered boiler stack |
| CV-3 efficiency |   |   |   | 0.1454 | Boiler hot water ÷ biogas to boiler |
| CV-4 Flare |   |   |   |   |   |
| Stream | Tags | MWh | Mean kW | % of input | Basis |
| In: Biogas to flare | FT-240, lab | 229.076 | 307.898 | 1 |   |
| Total in |   | 229.076 | 307.898 | 1 |   |
| Out: Flare gas (rejected) | FT-240, lab | 229.076 | 307.898 | 1 | EM-07 §2 lists no outlet for CV-4, but §7 counts flare gas as rejected. It is booked here as rejected, once. |
| Destroyed |   | 0 | 0 | 0 | Zero by that convention. Booked as destroyed instead, rejected falls and destroyed rises by the same amount; feed and products do not change. EM-07 defines no CV-4 efficiency. |
| CV-5 Hot water loop |   |   |   |   |   |
| Stream | Tags | MWh | Mean kW | % of input | Basis |
| In: CHP hot water | FT-400, TT-401, TT-402 | 275.941 | 370.888 | 0.9159 |   |
| In: Boiler hot water | FT-420, TT-421, TT-422 | 1.775 | 2.3857 | 0.0059 |   |
| In: Power | EQ-450 | 23.549 | 31.6519 | 0.0782 |   |
| Total in |   | 301.265 | 404.926 | 1 |   |
| Out: Digester heating | FT-430, TT-431, TT-432 | 70.8374 | 95.2116 | 0.2351 |   |
| Out: Building heat | FT-440, TT-441, TT-442 | 87.2885 | 117.323 | 0.2897 | Product at the meter, outside the plant boundary |

… (8 more rows in the original file)

**Sheet: Rejected**

| Rejected streams, largest first, with the ORC rated point alongside |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| January 2026, T0 = 55.0 °F. Maximum work is the exergy of the stream. Mean kW is over all calendar hours. |   |   |   |   |   |   |   |   |   |   |   |
| Rejected streams |   |   |   |   |   |   |   | ORC module on the dump radiator line, HP-85 |   |   |   |
| Rank | Stream | Energy, MWh | Energy, mean kW | Maximum work, MWh | Maximum work, mean kW | % of feed | Energy basis and remarks | At the quote's rated point | Value | Unit | Source or basis |
| 1 | Digestate | – | – | 1222.36 | 1642.96 | 0.2298 | Energy is not reported (EM-07 §9). The work is chemical, in the organic matter left after digestion. | Flow | 210 | US gpm | Quote CF-26-0117, 30% propylene glycol |
| 2 | Flare gas | 218.539 | 293.735 | 229.076 | 307.898 | 0.0431 | Energy is the heating value (LHV) of the gas flared. | Inlet temperature | 194 | °F | Quote |
| 3 | Dump radiator | 600.822 | 807.556 | 114.746 | 154.229 | 0.0216 | Energy is metered heat. Handheld return temperatures used on 19 and 20 January (TT-452 failed). | Outlet temperature | 158 | °F | Quote |
| 4 | Stack gas, both engines | 392.717 | 527.846 | 83.4405 | 112.151 | 0.0157 | Energy is heat above 55.0 °F. Stack flow is not metered; it is derived from fuel and stack oxygen. | Heat taken from the loop | 1026.18 | kW | EM-07 §5 loop density and specific heat |
|   | Total rejected |   |   | 1649.62 | 2217.24 | 0.3102 | No energy total, because digestate energy is not reported | Maximum work available | 195.112 | kW | EM-07 §6 hot water rule, T0 = 55.0 °F. The quote's ambient is also 55 °F, so the two are on the same footing. |
|   |   |   |   |   |   |   |   | Quoted net output | 74 | kW | Quote: 85 kW gross less 11 kW pump and fans; tested within ±3% of net output |
|   |   |   |   |   |   |   |   | Net output ÷ maximum work | 0.3793 |   | Rated point, not a January operating figure |
| Where the table comes from (fixed order) |   |   |   |   |   |   |   | January radiator against the rated point |   |   |   |
| The ranking above reads these rows and re-sorts itself. |   |   |   |   |   |   |   |   |   |   |   |
|   | Stream | Energy, MWh | Energy, mean kW | Maximum work, MWh | Maximum work, mean kW | % of feed | Energy basis and remarks | January 2026 | Value | Unit | Source or basis |
|   | Digestate | – | – | 1222.36 | 1642.96 | 0.2298 | Energy is not reported (EM-07 §9). The work is chemical, in the organic matter left after digestion. | Radiator heat, month mean | 807.556 | kW | All calendar hours, including 13 January with the radiator valved off |
|   | Flare gas | 218.539 | 293.735 | 229.076 | 307.898 | 0.0431 | Energy is the heating value (LHV) of the gas flared. | Maximum work, month mean | 154.229 | kW | Compare with the rated-point maximum above |
|   | Stack gas, both engines | 392.717 | 527.846 | 83.4405 | 112.151 | 0.0157 | Energy is heat above 55.0 °F. Stack flow is not metered; it is derived from fuel and stack oxygen. | Minimum heat input to run | 450 | kW | Quote |
|   | Dump radiator | 600.822 | 807.556 | 114.746 | 154.229 | 0.0216 | Energy is metered heat. Handheld return temperatures used on 19 and 20 January (TT-452 failed). | Days with mean radiator heat below that | 4 | days | Daily means: 13 January (valved off) and 26, 27, 28 January (engines at reduced load after the snow) |
|   | of which Engine 1 stack | 199.043 | 267.531 | 42.2191 | 56.7461 | 0.0079 | TT-215, AT-215 |   |   |   |   |
|   | of which Engine 2 stack | 193.674 | 260.315 | 41.2215 | 55.4052 | 0.0078 | TT-225, AT-225 |   |   |   |   |

**Sheet: Sensitivity**

| Outdoor-temperature sensitivity: stack gas and dump radiator |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Same streams with T0 set to the month's mean outdoor temperature (EM-07 §9). The balance itself stays at 55.0 °F. |   |   |   |   |   |   |   |
| T0 from outdoor temperature | 28.8968 | °F | Mean of the daily TT-001 values |   |   |   |   |
|   | 271.426 | K |   |   |   |   |   |
|   | Maximum work, MWh |   |   | Maximum work, mean kW |   | Energy above T0, MWh |   |
| Stream | T0 = 55.0 °F | T0 = outdoor | Change | T0 = 55.0 °F | T0 = outdoor | T0 = 55.0 °F | T0 = outdoor |
| Engine 1 stack gas | 42.2191 | 50.6198 | 0.199 | 56.7461 | 68.0373 | 199.043 | 216.364 |
| Engine 2 stack gas | 41.2215 | 49.3865 | 0.1981 | 55.4052 | 66.3797 | 193.674 | 210.451 |
| Stack gas, both engines | 83.4405 | 100.006 | 0.1985 | 112.151 | 134.417 | 392.717 | 426.814 |
| Dump radiator | 114.746 | 139.399 | 0.2148 | 154.229 | 187.365 | 600.822 | 600.822 |
| Radiator heat is metered between supply and return, so it does not depend on T0. Both radiator figures use the TT-452 handheld readings on 19 and 20 January. |   |   |   |   |   |   |   |
| Daily calculation with T0 = outdoor mean, kWh |   |   |   |   |   |   |   |
| Date | Engine 1 stack, sensible heat | Engine 1 stack, exergy | Engine 2 stack, sensible heat | Engine 2 stack, exergy | Dump radiator, exergy |   |   |
|   | kWh | kWh | kWh | kWh | kWh |   |   |
| 2026-01-01 | 6733.72 | 1554.72 | 7322.23 | 1728.01 | 5017.98 |   |   |
| 2026-01-02 | 6908.62 | 1595.1 | 7483.3 | 1784.89 | 4921.91 |   |   |
| 2026-01-03 | 7336.84 | 1716.54 | 7719.29 | 1825.62 | 5116.93 |   |   |
| 2026-01-04 | 7012.31 | 1633.45 | 7528.8 | 1791.96 | 5441.75 |   |   |
| 2026-01-05 | 7079.7 | 1652.76 | 7735.98 | 1829.57 | 5875.76 |   |   |
| 2026-01-06 | 7307.84 | 1706.02 | 7801.42 | 1856.85 | 6370.54 |   |   |
| 2026-01-07 | 7344.51 | 1710.83 | 7790.17 | 1838.44 | 6645.62 |   |   |
| 2026-01-08 | 6509.94 | 1519.75 | 7793.73 | 1843.23 | 6337.26 |   |   |
| 2026-01-09 | 7259.24 | 1687.25 | 7863.13 | 1859.64 | 7232.67 |   |   |
| 2026-01-10 | 7296.87 | 1703.46 | 7804.71 | 1861.56 | 6980.89 |   |   |
| 2026-01-11 | 7201.4 | 1677.49 | 7584.98 | 1793.85 | 5975.46 |   |   |
| 2026-01-12 | 7400.13 | 1723.78 | 3080.06 | 734.646 | 2612.2 |   |   |
| 2026-01-13 | 7522.91 | 1775.37 | 0 | 0 | 0 |   |   |
| 2026-01-14 | 7304.43 | 1694 | 3584.17 | 845.845 | 3256.76 |   |   |
| 2026-01-15 | 7345.13 | 1737.13 | 7489.83 | 1748.51 | 5323.05 |   |   |
| 2026-01-16 | 7268.16 | 1707.87 | 7518.73 | 1759.1 | 5204.41 |   |   |
| 2026-01-17 | 7311.81 | 1699.47 | 7670.17 | 1786.69 | 5395.55 |   |   |
| 2026-01-18 | 7347.51 | 1715.29 | 7625.66 | 1768.5 | 5862.46 |   |   |
| 2026-01-19 | 7341.41 | 1721.35 | 7579.62 | 1761.71 | 5208.4 |   |   |
| 2026-01-20 | 7378.63 | 1737.58 | 7734.9 | 1793.84 | 4515.5 |   |   |
| 2026-01-21 | 7342.25 | 1714.06 | 7469.15 | 1736.04 | 4287.5 |   |   |
| 2026-01-22 | 5311.8 | 1245.46 | 5229.88 | 1220.92 | 2606.06 |   |   |
| 2026-01-23 | 7460.16 | 1756.78 | 7702.32 | 1798.12 | 5619.67 |   |   |
| 2026-01-24 | 7417.36 | 1742.93 | 7499 | 1735.27 | 4291.03 |   |   |
| 2026-01-25 | 6400.15 | 1500.65 | 6664.99 | 1559.35 | 3324.74 |   |   |
| 2026-01-26 | 5222.82 | 1229.91 | 5275.88 | 1226.26 | 2227.11 |   |   |
| 2026-01-27 | 5327.11 | 1243.62 | 5592.7 | 1305.62 | 1523.37 |   |   |
| 2026-01-28 | 6111.3 | 1429.81 | 6371.85 | 1484.26 | 1960.86 |   |   |
| 2026-01-29 | 6889.88 | 1632.94 | 7014.6 | 1648.29 | 2676.95 |   |   |
| 2026-01-30 | 7214.77 | 1702.65 | 7389.8 | 1721.38 | 3367.68 |   |   |
| 2026-01-31 | 7454.94 | 1751.76 | 7529.76 | 1738.51 | 4219.22 |   |   |
| Month total | 216364 | 50619.8 | 210451 | 49386.5 | 139399 |   |   |

**Sheet: Checks**

| Closure checks, January 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| EM-07 §8 |   |   |   |   |   |   |   |
| Check | First figure | Second figure | Unit | Difference | Tolerance | Result | What is compared |
| 1  Raw gas header against the four user meters | 23662400 | 23454200 | scf | 0.0089 | ±2% | Pass | FT-201 against FT-210 + FT-220 + FT-230 + FT-240 |
| 2  COD out against COD in | 1409.38 | 1407.76 | tonnes | 0.0011 | ±5% | Pass | Methane (four user meters) plus digestate, against feed. Holdup change taken as zero. |
| 3  Heat to loop users against heat supplied | 1434.38 | 1454.35 | MWh | -0.0137 | ±3% | Pass | Digester heating, building heat and dump radiator, against CHP and boiler. Radiator uses handheld TT-452 on 19 and 20 January. |
| 4  Destruction: five control volumes against plant envelope | 2330.49 | 2330.49 | MWh | 0 | Exact | Pass | Envelope figure = feed − net power − building heat − rejected. Pass means equal to a millionth of an MWh, the limit of spreadsheet arithmetic. |
| Destruction by control volume, MWh |   |   |   |   |   |   |   |
| CV-1 Digestion | 315.09 |   |   |   |   |   |   |
| CV-2 CHP | 1976.58 |   |   |   |   |   |   |
| CV-3 Boiler | 10.4319 |   |   |   |   |   |   |
| CV-4 Flare | 0 | Zero: flare gas is counted as rejected |   |   |   |   |   |
| CV-5 Hot water loop | 28.3925 |   |   |   |   |   |   |
| Sum | 2330.49 |   |   |   |   |   |   |

**Sheet: Daily**

| Daily stream exergy calculation, T0 = 55.0 °F |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Row numbers match the Log sheet. Month totals at the foot. Control volumes are closed on the month only (EM-07 §4), so no daily balance is struck. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stream | Lab composite |   |   |   |   |   |   |   |   | Feed slurry |   |   |   |   | Digestate |
| Tags |   |   |   |   |   |   |   |   |   | FT-101, TT-101 | FT-101, TT-101 | FT-101, TT-101 | FT-101, TT-101 | FT-101, TT-101 | FT-180, TT-180 |
| Quantity | Lab period | Feed COD | Feed specific gravity | Digestate COD | Digestate specific gravity | CH4 | CO2 | N2 | O2 | Mass | COD load | Chemical exergy | Physical exergy | Exergy | Mass |
| Unit | no. | g/L | - | g/L | - | mol/mol | mol/mol | mol/mol | mol/mol | kg | kg | kWh | kWh | kWh | kg |
| 2026-01-01 | 1 | 186 | 1.041 | 46.1 | 1.014 | 0.604 | 0.383 | 0.011 | 0.002 | 204478 | 36535.1 | 138021 | 11.1574 | 138032 | 205048 |
| 2026-01-02 | 1 | 186 | 1.041 | 46.1 | 1.014 | 0.604 | 0.383 | 0.011 | 0.002 | 271154 | 48448.2 | 183027 | 13.5811 | 183040 | 206929 |
| 2026-01-03 | 1 | 186 | 1.041 | 46.1 | 1.014 | 0.604 | 0.383 | 0.011 | 0.002 | 268750 | 48018.7 | 181404 | 17.5637 | 181422 | 224777 |
| 2026-01-04 | 1 | 186 | 1.041 | 46.1 | 1.014 | 0.604 | 0.383 | 0.011 | 0.002 | 241363 | 43125.3 | 162918 | 12.8954 | 162931 | 233030 |
| 2026-01-05 | 2 | 191 | 1.043 | 46.8 | 1.015 | 0.609 | 0.379 | 0.01 | 0.002 | 267884 | 49056.5 | 185324 | 8.897 | 185333 | 238293 |
| 2026-01-06 | 2 | 191 | 1.043 | 46.8 | 1.015 | 0.609 | 0.379 | 0.01 | 0.002 | 263897 | 48326.2 | 182566 | 7.6299 | 182573 | 235219 |
| 2026-01-07 | 2 | 191 | 1.043 | 46.8 | 1.015 | 0.609 | 0.379 | 0.01 | 0.002 | 270451 | 49526.4 | 187100 | 4.3049 | 187104 | 232491 |
| 2026-01-08 | 2 | 191 | 1.043 | 46.8 | 1.015 | 0.609 | 0.379 | 0.01 | 0.002 | 251578 | 46070.4 | 174044 | 6.0755 | 174050 | 234182 |
| 2026-01-09 | 2 | 191 | 1.043 | 46.8 | 1.015 | 0.609 | 0.379 | 0.01 | 0.002 | 268556 | 49179.4 | 185789 | 7.7646 | 185797 | 233221 |
| 2026-01-10 | 2 | 191 | 1.043 | 46.8 | 1.015 | 0.609 | 0.379 | 0.01 | 0.002 | 252723 | 46280.1 | 174836 | 9.082 | 174845 | 227727 |
| 2026-01-11 | 2 | 191 | 1.043 | 46.8 | 1.015 | 0.609 | 0.379 | 0.01 | 0.002 | 246011 | 45051 | 170193 | 12.5928 | 170205 | 220888 |
| 2026-01-12 | 3 | 194 | 1.044 | 47.9 | 1.016 | 0.612 | 0.375 | 0.011 | 0.002 | 249330 | 46331.4 | 175030 | 11.4197 | 175041 | 217452 |
| 2026-01-13 | 3 | 194 | 1.044 | 47.9 | 1.016 | 0.612 | 0.375 | 0.011 | 0.002 | 220006 | 40882.4 | 154445 | 10.5427 | 154455 | 217029 |
| 2026-01-14 | 3 | 194 | 1.044 | 47.9 | 1.016 | 0.612 | 0.375 | 0.011 | 0.002 | 228898 | 42534.7 | 160687 | 8.8742 | 160696 | 227682 |
| 2026-01-15 | 3 | 194 | 1.044 | 47.9 | 1.016 | 0.612 | 0.375 | 0.011 | 0.002 | 286873 | 53307.9 | 201385 | 13.1393 | 201399 | 226144 |
| 2026-01-16 | 3 | 194 | 1.044 | 47.9 | 1.016 | 0.612 | 0.375 | 0.011 | 0.002 | 252412 | 46904.2 | 177194 | 14.3566 | 177208 | 233259 |
| 2026-01-17 | 3 | 194 | 1.044 | 47.9 | 1.016 | 0.612 | 0.375 | 0.011 | 0.002 | 269327 | 50047.3 | 189068 | 13.1962 | 189081 | 236412 |
| 2026-01-18 | 3 | 194 | 1.044 | 47.9 | 1.016 | 0.612 | 0.375 | 0.011 | 0.002 | 244311 | 45398.7 | 171506 | 12.5058 | 171519 | 232220 |
| 2026-01-19 | 4 | 188 | 1.042 | 47.2 | 1.015 | 0.606 | 0.382 | 0.01 | 0.002 | 268771 | 48492.3 | 183193 | 11.2106 | 183204 | 243172 |
| 2026-01-20 | 4 | 188 | 1.042 | 47.2 | 1.015 | 0.606 | 0.382 | 0.01 | 0.002 | 269955 | 48705.8 | 184000 | 15.6714 | 184015 | 240560 |
| 2026-01-21 | 4 | 188 | 1.042 | 47.2 | 1.015 | 0.606 | 0.382 | 0.01 | 0.002 | 278080 | 50171.8 | 189538 | 30.6136 | 189569 | 236718 |
| 2026-01-22 | 4 | 188 | 1.042 | 47.2 | 1.015 | 0.606 | 0.382 | 0.01 | 0.002 | 255005 | 46008.7 | 173810 | 10.1333 | 173821 | 243941 |
| 2026-01-23 | 4 | 188 | 1.042 | 47.2 | 1.015 | 0.606 | 0.382 | 0.01 | 0.002 | 262263 | 47318.1 | 178757 | 3.2642 | 178761 | 217891 |
| 2026-01-24 | 4 | 188 | 1.042 | 47.2 | 1.015 | 0.606 | 0.382 | 0.01 | 0.002 | 267351 | 48236.1 | 182225 | 9.8569 | 182235 | 188882 |
| 2026-01-25 | 4 | 188 | 1.042 | 47.2 | 1.015 | 0.606 | 0.382 | 0.01 | 0.002 | 162825 | 29377.2 | 110981 | 14.398 | 110995 | 183772 |
| 2026-01-26 | 5 | 183 | 1.04 | 45.6 | 1.014 | 0.598 | 0.388 | 0.011 | 0.003 | 121333 | 21349.9 | 80655.4 | 6.9011 | 80662.3 | 188274 |
| 2026-01-27 | 5 | 183 | 1.04 | 45.6 | 1.014 | 0.598 | 0.388 | 0.011 | 0.003 | 223021 | 39243.2 | 148252 | 16.0069 | 148268 | 192842 |
| 2026-01-28 | 5 | 183 | 1.04 | 45.6 | 1.014 | 0.598 | 0.388 | 0.011 | 0.003 | 283334 | 49855.8 | 188344 | 19.965 | 188364 | 211842 |
| 2026-01-29 | 5 | 183 | 1.04 | 45.6 | 1.014 | 0.598 | 0.388 | 0.011 | 0.003 | 285538 | 50243.7 | 189810 | 18.3047 | 189828 | 238288 |
| 2026-01-30 | 5 | 183 | 1.04 | 45.6 | 1.014 | 0.598 | 0.388 | 0.011 | 0.003 | 272114 | 47881.5 | 180886 | 26.508 | 180912 | 254256 |
| 2026-01-31 | 5 | 183 | 1.04 | 45.6 | 1.014 | 0.598 | 0.388 | 0.011 | 0.003 | 260579 | 45851.8 | 173218 | 20.098 | 173238 | 242549 |
| Month total |   |   |   |   |   |   |   |   |   | 7,768,171.09 | 1,407,760.08 | 5,318,204.75 | 398.511 | 5,318,603.26 | 6,964,986.13 |
| Month, MWh |   |   |   |   |   |   |   |   |   |   |   | 5318.2 | 0.3985 | 5318.6 |   |
|   | Shaded radiator cells, 19 and 20 January: TT-452 had failed, so the return temperature is the operator's handheld reading (157 °F and 158 °F), not the transmitter's flow-weighted mean. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | The feed arrives colder than T0, so its physical exergy is small but positive. Stack gas mass is fuel gas plus dry air, complete combustion, with stack O2 on a dry basis (EM-07 §6). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Constants**

| Constants and conventions |   |   |   |   |
|---|---|---|---|---|
| Every calculation sheet reads these cells by name. Blue = typed input; black = formula. |   |   |   |   |
| Quantity | Name in formulas | Value | Unit | Source |
| Reference temperature T0 | T0\_F | 55 | °F | EM-07 §3 |
| Reference temperature T0 | T0\_K | 285.928 | K | EM-07 §3 (285.93 K) |
| Temperature for the gas mixing term | Tmix\_K | 298.15 | K | EM-07 §3 |
| Chemical exergy, CH4 | ex\_CH4 | 831.6 | kJ/mol | EM-07 §5 |
| Chemical exergy, CO2 | ex\_CO2 | 19.87 | kJ/mol | EM-07 §5 |
| Chemical exergy, N2 | ex\_N2 | 0.72 | kJ/mol | EM-07 §5 |
| Chemical exergy, O2 | ex\_O2 | 3.97 | kJ/mol | EM-07 §5 |
| Lower heating value of CH4 | LHV\_CH4 | 802.3 | kJ/mol | EM-07 §5 |
| Chemical exergy of organic matter in slurry and digestate | ex\_COD | 13.6 | kJ/g COD | EM-07 §5 |
| COD of methane | COD\_CH4 | 64 | g/mol | EM-07 §5 |
| Standard cubic foot (60 °F, 14.696 psia) | mol\_scf | 1.1953 | mol/scf | EM-07 §5 |
| Specific heat, feed slurry | cp\_feed | 3.9 | kJ/kg·K | EM-07 §5 |
| Specific heat, digestate | cp\_dig | 4.1 | kJ/kg·K | EM-07 §5 |
| Specific heat, hot water loop (30% propylene glycol) | cp\_loop | 3.9 | kJ/kg·K | EM-07 §5 |
| Density, hot water loop | rho\_loop | 993 | kg/m³ | EM-07 §5 |
| Specific heat, stack gas | cp\_stack | 1.09 | kJ/kg·K | EM-07 §5 |
| Oxygen in dry combustion air | O2\_air | 0.2095 | mol/mol | EM-07 §5 |
| Molar mass, dry combustion air | MW\_air | 28.96 | g/mol | EM-07 §5 |
| Gas constant | R\_gas | 0.0083 | kJ/mol·K | Not in EM-07: standard value, used in the mixing term |
| Molar mass, CH4 | MW\_CH4 | 16.043 | g/mol | Not in EM-07: standard value, used for stack gas mass |
| Molar mass, CO2 | MW\_CO2 | 44.01 | g/mol | Not in EM-07: standard value, used for stack gas mass |
| Molar mass, N2 | MW\_N2 | 28.013 | g/mol | Not in EM-07: standard value, used for stack gas mass |
| Molar mass, O2 | MW\_O2 | 31.999 | g/mol | Not in EM-07: standard value, used for stack gas mass |
| US gallon | gal\_L | 3.7854 | L | Unit definition |
| Kilojoules per kilowatt-hour | kJ\_kWh | 3600 | kJ | Unit definition |
| Calendar hours in the month | hours\_mo | 744 | h | EM-07 §9, all calendar hours |
| Temperatures convert as K = (°F + 459.67) ÷ 1.8. Slurry density is the lab specific gravity × 1.000 kg/L (EM-07 §6). |   |   |   |   |

**Sheet: Log**

| Historian daily export, January 2026 (source data, unaltered) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied cell for cell from plant\_log\_2026-01.xlsx, sheet Daily. Blank = no flow. Shaded \* = handheld reading, see remarks below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | TT-001 | FT-101 | TT-101 | FT-180 | TT-180 | FT-201 | FT-210 | FT-220 | FT-230 | FT-240 | HR-210 | EQ-210 | TT-215 | AT-215 | HR-220 |
|   | Outdoor air, daily mean | Feed slurry to digesters, total | Feed slurry temperature | Digestate out, total | Digestate temperature | Raw biogas header, total | Biogas to Engine 1, total | Biogas to Engine 2, total | Biogas to boiler, total | Biogas to flare, total | Engine 1 run hours | Engine 1 gross generation | Engine 1 stack, after exhaust HX | Engine 1 stack O2, dry | Engine 2 run hours |
|   | °F | gal | °F | gal | °F | scf | scf | scf | scf | scf | h | kWh | °F | % vol | h |
| 2026-01-01 | 29.2 | 51890 | 45.4 | 53420 | 100.6 | 742900 | 362100 | 368900 | 0 | 8500 | 24 | 23679 | 349 | 7.8 | 24 |
| 2026-01-02 | 30.6 | 68810 | 45.8 | 53910 | 101.1 | 759700 | 369000 | 374000 | 0 | 13600 | 24 | 23916 | 349 | 7.9 | 24 |
| 2026-01-03 | 30.1 | 68200 | 44.5 | 58560 | 100.7 | 782900 | 376800 | 385000 | 0 | 9700 | 24 | 24574 | 355 | 8.2 | 24 |
| 2026-01-04 | 33.4 | 61250 | 45.5 | 60710 | 100.6 | 762500 | 367400 | 377400 | 0 | 7000 | 24 | 23954 | 353 | 8 | 24 |
| 2026-01-05 | 36.3 | 67850 | 47.5 | 62020 | 100.9 | 771100 | 374900 | 383300 | 0 | 9400 | 24 | 24652 | 354 | 7.7 | 24 |
| 2026-01-06 | 39.3 | 66840 | 48 | 61220 | 100.6 | 792600 | 381800 | 388500 | 0 | 17800 | 24 | 25226 | 354 | 7.9 | 24 |
| 2026-01-07 | 40.9 | 68500 | 49.8 | 60510 | 100.5 | 804900 | 384900 | 389900 | 0 | 24700 | 24 | 25213 | 353 | 7.9 | 24 |
| 2026-01-08 | 43.7 | 63720 | 48.6 | 60950 | 100.8 | 793600 | 337800 | 388900 | 0 | 61400 | 21 | 22122 | 354 | 8 | 24 |
| 2026-01-09 | 46.7 | 68020 | 48 | 60700 | 100.7 | 804300 | 384200 | 389600 | 0 | 26400 | 24 | 25135 | 352 | 7.8 | 24 |
| 2026-01-10 | 42.9 | 64010 | 47.2 | 59270 | 100.6 | 800200 | 386400 | 392900 | 0 | 8800 | 24 | 25396 | 354 | 7.7 | 24 |
| 2026-01-11 | 36.2 | 62310 | 45.7 | 57490 | 100.6 | 775100 | 377400 | 383800 | 0 | 10300 | 24 | 24815 | 353 | 7.9 | 24 |
| 2026-01-12 | 31.9 | 63090 | 46.2 | 56540 | 100.7 | 772400 | 383700 | 153400 | 10300 | 216000 | 24 | 25345 | 353 | 8 | 9.5 |
| 2026-01-13 | 29.9 | 55670 | 46 | 56430 | 100.6 | 734300 | 385600 | 0 | 25900 | 319500 | 24 | 25294 | 359 | 7.9 | 0 |
| 2026-01-14 | 33.7 | 57920 | 46.9 | 59200 | 100.6 | 722700 | 383700 | 178700 | 8300 | 143900 | 24 | 25304 | 351 | 7.9 | 11 |
| 2026-01-15 | 30.7 | 72590 | 46.2 | 58800 | 100.4 | 776800 | 377900 | 384500 | 0 | 8400 | 24 | 25008 | 360 | 7.8 | 24 |
| 2026-01-16 | 27.6 | 63870 | 45.2 | 60650 | 100.7 | 782300 | 379900 | 384800 | 0 | 11700 | 24 | 24914 | 357 | 7.7 | 24 |
| 2026-01-17 | 29.6 | 68150 | 45.9 | 61470 | 100.4 | 803500 | 385500 | 389500 | 0 | 20500 | 24 | 25246 | 352 | 7.8 | 24 |
| 2026-01-18 | 33.2 | 61820 | 45.7 | 60380 | 100.6 | 791600 | 379800 | 386900 | 0 | 19400 | 24 | 25140 | 354 | 8 | 24 |
| 2026-01-19 | 28.8 | 68140 | 46.6 | 63290 | 100.4 | 809700 | 385300 | 389100 | 0 | 26300 | 24 | 25174 | 356 | 7.8 | 24 |
| 2026-01-20 | 22.3 | 68440 | 45.1 | 62610 | 100.7 | 809100 | 384900 | 395500 | 0 | 20400 | 24 | 25169 | 358 | 7.8 | 24 |
| 2026-01-21 | 20.9 | 70500 | 41.4 | 61610 | 100.3 | 823400 | 385100 | 391500 | 0 | 37600 | 24 | 25294 | 354 | 7.9 | 24 |
| 2026-01-22 | 27 | 64650 | 46.8 | 63490 | 100.8 | 809200 | 276900 | 268700 | 27200 | 224400 | 17.2 | 18101 | 356 | 7.9 | 16.4 |
| 2026-01-23 | 29.8 | 66490 | 50.4 | 56710 | 100.8 | 803200 | 383900 | 390200 | 0 | 20700 | 24 | 25129 | 358 | 8 | 24 |
| 2026-01-24 | 18.7 | 67780 | 47.1 | 49160 | 101 | 800200 | 388100 | 392800 | 0 | 16000 | 24 | 25204 | 357 | 7.8 | 24 |
| 2026-01-25 | 16.7 | 41280 | 42.8 | 47830 | 100.4 | 691000 | 335900 | 339000 | 0 | 10400 | 24 | 21829 | 356 | 7.8 | 24 |
| 2026-01-26 | 21.1 | 30820 | 45.2 | 49050 | 101 | 563000 | 273700 | 279700 | 0 | 6800 | 24 | 17544 | 358 | 7.9 | 24 |
| 2026-01-27 | 20.2 | 56650 | 44 | 50240 | 101 | 581800 | 282600 | 288600 | 0 | 7400 | 24 | 18131 | 354 | 7.9 | 24 |
| 2026-01-28 | 16.8 | 71970 | 44.1 | 55190 | 101 | 668900 | 325400 | 327500 | 0 | 10100 | 24 | 20886 | 355 | 7.8 | 24 |
| 2026-01-29 | 13.8 | 72530 | 44.6 | 62080 | 100.4 | 734300 | 357800 | 363700 | 0 | 8100 | 24 | 23028 | 361 | 7.9 | 24 |
| 2026-01-30 | 15 | 69120 | 42.2 | 66240 | 100.8 | 788300 | 379500 | 385200 | 0 | 11300 | 24 | 24423 | 359 | 7.8 | 24 |
| 2026-01-31 | 18.8 | 66190 | 43.6 | 63190 | 100.4 | 806900 | 389200 | 397400 | 0 | 10000 | 24 | 25130 | 357 | 8 | 24 |
| Operator remarks (plant\_log\_2026-01.xlsx, sheet Remarks) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Shift | Initials | Remark |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-01 | Day | CH | Holiday, reduced receiving. Feed from equalization tank only until 14:00. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-08 | Day | CH | Engine 1 oil and filter change, 3 h down. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-12 | Day | AG | Engine 2 tripped 09:30, cylinder 6 misfire. Left down. Boiler started on biogas 10:15. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-13 | Day | CH | Engine 2 down all day, waiting on valve seat kit. Boiler on. Dump radiator valved off. Excess gas to flare. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-14 | Day | CH | Engine 2 back on line 13:00. Boiler off 15:30. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-15 | Day | CH | Engine 2 exhaust HX tubes were brushed during the outage. Stack running cooler. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-19 | Night | AG | TT-452 transmitter failed. Handheld at the return flange 157 °F for the day, entered by hand. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-20 | Day | AG | TT-452 still out, handheld 158 °F entered by hand. New transmitter fitted 16:00. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-22 | Day | CH | Utility feeder relay operated 06:50, both engines off. E1 back 13:40, E2 back 14:25. Boiler on biogas in between. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-25 | Day | CH | Snow. Receiving closed at noon. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-26 | Day | AG | Snow. No inbound loads, feed cut to stretch the equalization tank. Engines derated to hold gas holder level. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-01-28 | Day | CH | Receiving back to normal, catching up on feed. |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Lab**

| Laboratory results, January 2026 (source data, unaltered) and the period table used by Daily |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: lab\_results\_2026-01.csv. Right: composites by sampling period, picked from the left by SUMIFS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | stream |   | Feed slurry (S-101) | Feed slurry (S-101) | Digestate (S-180) | Digestate (S-180) | Conditioned biogas (S-205) |
|   |   |   |   |   |   |   |   |   | analyte |   | COD, total | Specific gravity | COD, total | Specific gravity | Methane |
| sample\_id | period\_from | period\_to | stream | analyte | result | unit | method | qualifier | period\_from | period\_to | g/L | - | g/L | - | % vol dry |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | COD, total | 186 | g/L | SM 5220 D |   | 2026-01-01 | 2026-01-04 | 186 | 1.041 | 46.1 | 1.014 | 60.4 |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Total solids | 12.8 | % w/w | SM 2540 G |   | 2026-01-05 | 2026-01-11 | 191 | 1.043 | 46.8 | 1.015 | 60.9 |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Volatile solids | 11.6 | % w/w | SM 2540 G |   | 2026-01-12 | 2026-01-18 | 194 | 1.044 | 47.9 | 1.016 | 61.2 |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | Specific gravity | 1.041 | - | SM 2710 F |   | 2026-01-19 | 2026-01-25 | 188 | 1.042 | 47.2 | 1.015 | 60.6 |
| L26-011 | 2026-01-01 | 2026-01-04 | Feed slurry (S-101) | pH | 4.6 | s.u. | SM 4500-H |   | 2026-01-26 | 2026-01-31 | 183 | 1.04 | 45.6 | 1.014 | 59.8 |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | COD, total | 46.1 | g/L | SM 5220 D |   |   |   |   |   |   |   |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Total solids | 4.9 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Volatile solids | 3.2 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Specific gravity | 1.014 | - | SM 2710 F |   |   |   |   |   |   |   |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | pH | 7.8 | s.u. | SM 4500-H |   |   |   |   |   |   |   |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Ammonia as N | 3910 | mg/L | SM 4500-NH3 |   |   |   |   |   |   |   |   |
| L26-012 | 2026-01-01 | 2026-01-04 | Digestate (S-180) | Volatile fatty acids | 1120 | mg/L as HAc | SM 5560 C |   |   |   |   |   |   |   |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Methane | 60.4 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Carbon dioxide | 38.3 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Nitrogen | 1.1 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-013 | 2026-01-01 | 2026-01-04 | Conditioned biogas (S-205) | Hydrogen sulfide | 25 | ppmv | ASTM D5504 |   |   |   |   |   |   |   |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | COD, total | 191 | g/L | SM 5220 D |   |   |   |   |   |   |   |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Total solids | 13.1 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Volatile solids | 11.9 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | Specific gravity | 1.043 | - | SM 2710 F |   |   |   |   |   |   |   |   |
| L26-014 | 2026-01-05 | 2026-01-11 | Feed slurry (S-101) | pH | 4.4 | s.u. | SM 4500-H |   |   |   |   |   |   |   |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | COD, total | 46.8 | g/L | SM 5220 D |   |   |   |   |   |   |   |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Total solids | 5 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Volatile solids | 3.3 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Specific gravity | 1.015 | - | SM 2710 F |   |   |   |   |   |   |   |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | pH | 7.8 | s.u. | SM 4500-H |   |   |   |   |   |   |   |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Ammonia as N | 3980 | mg/L | SM 4500-NH3 |   |   |   |   |   |   |   |   |
| L26-015 | 2026-01-05 | 2026-01-11 | Digestate (S-180) | Volatile fatty acids | 1060 | mg/L as HAc | SM 5560 C |   |   |   |   |   |   |   |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Methane | 60.9 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Carbon dioxide | 37.9 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Nitrogen | 1 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-016 | 2026-01-05 | 2026-01-11 | Conditioned biogas (S-205) | Hydrogen sulfide | 31 | ppmv | ASTM D5504 |   |   |   |   |   |   |   |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | COD, total | 194 | g/L | SM 5220 D |   |   |   |   |   |   |   |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Total solids | 13.3 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Volatile solids | 12 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | Specific gravity | 1.044 | - | SM 2710 F |   |   |   |   |   |   |   |   |
| L26-017 | 2026-01-12 | 2026-01-18 | Feed slurry (S-101) | pH | 4.5 | s.u. | SM 4500-H |   |   |   |   |   |   |   |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | COD, total | 47.9 | g/L | SM 5220 D |   |   |   |   |   |   |   |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Total solids | 5.1 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Volatile solids | 3.4 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Specific gravity | 1.016 | - | SM 2710 F |   |   |   |   |   |   |   |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | pH | 7.7 | s.u. | SM 4500-H |   |   |   |   |   |   |   |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Ammonia as N | 4050 | mg/L | SM 4500-NH3 |   |   |   |   |   |   |   |   |
| L26-018 | 2026-01-12 | 2026-01-18 | Digestate (S-180) | Volatile fatty acids | 1240 | mg/L as HAc | SM 5560 C |   |   |   |   |   |   |   |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Methane | 61.2 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Carbon dioxide | 37.5 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Nitrogen | 1.1 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Oxygen | 0.2 | % vol dry | ASTM D1946 |   |   |   |   |   |   |   |   |
| L26-019 | 2026-01-12 | 2026-01-18 | Conditioned biogas (S-205) | Hydrogen sulfide | 40 | ppmv | ASTM D5504 |   |   |   |   |   |   |   |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | COD, total | 188 | g/L | SM 5220 D |   |   |   |   |   |   |   |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Total solids | 12.9 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Volatile solids | 11.7 | % w/w | SM 2540 G |   |   |   |   |   |   |   |   |
| L26-020 | 2026-01-19 | 2026-01-25 | Feed slurry (S-101) | Specific gravity | 1.042 | - | SM 2710 F |   |   |   |   |   |   |   |   |

… (30 more rows and more columns in the original file)

**Sheet: Notes**

| Basis, readings of EM-07, and figures it does not cover |   |   |
|---|---|---|
| No figure departs from EM-07 Rev. 2. The items below are where it was silent, or had to be read one way or another. Each is also noted beside its number. |   |   |
| Item | What was done | Where it shows |
| Flare (CV-4) | EM-07 §2 gives CV-4 no outlet, and §7 calls the remainder of each balance destroyed. §7 also lists flare gas as rejected. Counting it both ways would break check 4, so it is counted once, as rejected, and CV-4 destruction is zero. | Balance, CV-4; diagram |
| TT-452, 19 and 20 January | Transmitter failed. The operator's handheld return readings (157 °F and 158 °F) are used for the whole of each day. They are spot readings, where EM-07 and the tag list expect a flow-weighted daily mean. | Every dump radiator figure |
| Electrical efficiency by engine | Requested for this report; EM-07 does not define it. Gross power ÷ chemical exergy of that engine's biogas. EQ-250 serves both engines and is not deducted. | Balance, last table |
| ORC rated point | Outside EM-07's monthly scope. Calculated with the method's own hot water rule, loop properties and T0, from quote CF-26-0117. | Rejected, right-hand table; Summary |
| Digestate energy | Not shown. EM-07 §9 asks for energy beside maximum work for the other rejected streams only. | Rejected; Summary |
| Constants not in EM-07 | Molar masses of the fuel gas components (for stack gas mass) and the gas constant (for the mixing term). Standard values. | Constants |
| Energy of stack gas | Sensible heat above T0. It therefore changes in the sensitivity, while radiator heat does not. | Sensitivity |
| Days with no flow | Engine 2 and the dump radiator were off all day on 13 January, and the boiler was off on most days. The log shows zero or blank there and the calculation returns zero. | Daily |
| Data | All log and lab values are used as received. Nothing was replaced, filled or smoothed. | Log, Lab |

## January\_2026\_exergy\_flow\_diagram.pdf

[Open the file](output/January_2026_exergy_flow_diagram.pdf) · PDF, 66 KB

```
Exergy flow (Grassmann) diagram, digestion and CHP plant, January 2026
Band width is proportional to exergy (maximum work). T0 = 55.0 °F. Monthly MWh, with mean kW over 744 h. Method EM-07 Rev. 2, drawing PFD-100 Rev. C.
Feed 5,318.6  =  products 1,338.5 (25.2%)  +  rejected 1,649.6 (31.0%)  +  destroyed 2,330.5 (43.8%)  MWh
Slurry
Biogas
Hot water (exergy between supply and return)
Electric power
Stack gas
Destroyed in the control volume
Scale: this height
= 500 MWh
The three boiler bands (12.2, 10.4 and 1.8 MWh) are too thin to print to scale and are drawn at a minimum line of 0.5 pt. Destroyed includes unmetered losses (engine aftercooler and radiation, boiler stack, pipes).
Flare gas is booked once, as rejected (EM-07 §7), so CV-4 destruction is zero. Stack gas is the sum of both engines: E1 42.2, E2 41.2 MWh. Figures are rounded; sums are struck on unrounded values.
* TT-452 had failed on 19 and 20 January; the operator's handheld return temperatures are used for those days.
CV-1
Digestion
CV-4 Flare
CV-2
CHP
Engines 1 and 2
CV-3
Boiler
CV-5
Hot water
loop
Feed: most obtainable
5,318.6 MWh
7,149 kW mean  |  100%
Conditioned biogas
3,972.1 MWh
5,339 kW
Rejected: flare gas
229.1 MWh  |  308 kW
4.3% of feed
Destroyed: 0.0 MWh
(gas counted as rejected)
Biogas to engines
E1 1,918.4 MWh
E2 1,812.4 MWh
5,015 kW
Gross power
1,428.3 MWh  |  1,920 kW
E1 740.0   E2 688.3
Product: net power
1,251.2 MWh  |  1,682 kW
23.5% of feed
Power EQ-110  120.1 MWh  |  161 kW
EQ-250  33.5 MWh  |  45 kW
Power EQ-450
23.5 MWh
32 kW
Rejected: stack gas
83.4 MWh  |  112 kW
1.6% of feed
CHP hot water
275.9 MWh
371 kW
Destroyed
1,976.6 MWh
2,657 kW
37.2% of feed
Rejected: digestate
1,222.4 MWh
1,643 kW
23.0% of feed
Destroyed
315.1 MWh
424 kW
5.9% of feed
Biogas
12.2 MWh
16 kW
Destroyed
10.4 MWh
14 kW
0.2% of feed
Boiler hot water  1.8 MWh  |  2 kW
Product: building heat
87.3 MWh  |  117 kW
1.6% of feed
Rejected: dump radiator
114.7 MWh  |  154 kW
2.2% of feed
Two handheld readings*
Destroyed
28.4 MWh  |  38 kW
0.5% of feed
Digester heating  70.8 MWh  |  95 kW
```
