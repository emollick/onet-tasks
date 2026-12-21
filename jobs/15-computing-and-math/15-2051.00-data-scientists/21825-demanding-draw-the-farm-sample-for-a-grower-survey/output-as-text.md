# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026\_grower\_survey\_farm\_list.xlsx

[Open the file](output/2026_grower_survey_farm_list.xlsx) · Excel workbook, 287 KB

**Sheet: Read me**

| 2026 grower survey: farm list and how it was drawn |   |
|---|---|
| Cottonwood Fan Groundwater Authority. 25 September 2026. Goes with the memo of the same date. |   |
| Who may have this file |   |
| Authority staff only. It names farms chosen for the survey and shows who answered last year. Resolution 2025-11, section 5, keeps that with staff, so do not send it to the Board, the committee or Buena Sierra Hydrologic. The memo has the counts and can be shared. |   |
| What is on each sheet |   |
| Field list | The 394 farms to survey. One line per farm. Brenda and Samir work from this one. Headings are in row 1 so it can drive a mail merge. |
| Reserve | 50 spare farms, and when they may be used. Not for swapping in one at a time. |
| Groups | How many farms were picked from each of the nine groups, why, and the weights. |
| Margins | What William asked for, what this list should give, and the arithmetic. |
| Costs | Brenda's unit costs applied to the list, and a calculator for the 6 November check. |
| Draw | All 834 farms with the random numbers, ranks and results. Live formulas. |
| Accounts | Which account belongs to which farm (all 1,323 active farm accounts). |
| Changes | What was done with each item in Brenda's 14 September email, and who was left out and why. |
| Committee | The nine Grower Advisory Committee farms and where each one stands. |
| Outcome codes for the Field list are the same as 2025: 10 finished; 12 partial, not usable; 20 refused; 30 no contact after all attempts; 40 mail returned and no working phone; 50 does not run an irrigated farm here. Please fill in the date too. It starts the 24-month rest. |   |
| How to redo the draw |   |
| 1 | Take the active AG accounts in the 8 September roster (1,323). Make the seven changes on the Changes sheet. |
| 2 | Join accounts into one farm if they share an irrigation contact phone or an operator ID. Links chain. Names and mailing addresses are not used. Ignore how the phone number is punctuated. Same rule as 2025. |
| 3 | Add up 2026 irrigated acres by farm from the 4 September parcel file. Drop farms with none (15). That leaves 834. |
| 4 | Size: Small under 60 acres, Medium 60 up to 480, Large 480 and over. Area: the one with most of the irrigated acres. That makes nine groups. |
| 5 | Set aside 8 farms whose contact told us last year that they do not run a farm there. Mark as resting the Small and Medium farms that finished last year's survey (92). The other 734 can be asked. |
| 6 | Number all 834 farms F001 to F834 in order of their lowest account number. |
| 7 | Give each farm a random number in that order. The first is the remainder of 16807 x 20261012 divided by 2147483647. Each one after that is the remainder of 16807 x the number before it, divided by 2147483647. The starting number 20261012 is the first day of field work. It was fixed before the draw, … |
| 8 | Within each group, rank the farms that can be asked from the lowest random number up. Take the first ones up to the number on the Groups sheet. The next few are the reserve. |
| The Draw sheet does steps 7 and 8 with live formulas. Changing the starting number or the number drawn on the Groups sheet changes the results there. The Field list and Reserve are fixed copies and will not change. |   |
| How to use the weights |   |
| 1 | The weight is the number of farms each surveyed farm stands for: farms in the group divided by farms drawn. The weights add up to 826. The resting farms are covered by the others in their group. |
| 2 | After field work, allow for farms that did not answer. In each group: final weight = weight x (farms drawn, less any found not to run a farm) / farms that finished. |
| 3 | Idling shares: add the final weights of the farms that said yes, and divide by the final weights of all that answered, within the size group or area. |
| 4 | Pumping: for each area, (sum of weight x acre-feet pumped) / (sum of weight x crop water use of the same farms), times crop water use for the whole area. Use the final October to September crop water use file. The three areas add up to the Authority. |
| 5 | If the reserve is used for a size group, every farm in that group, main list and reserve, takes the second weight on the Groups sheet. |
| 6 | If it is agreed to add last year's answers from the seven resting Bench farms to the Bench idling share: give each of the seven a weight of 1, and let the farms surveyed this year stand for the other 55 (weight = 38/38, 11/11 and 6/6, then step 2). Use this for the Bench idling share only. |
| 7 | Publish a figure only where five or more farms answered (Resolution 2025-11, section 5). That rules out separate figures for the smallest groups, such as Bench Large. |

**Sheet: Field list**

| Survey ID | Farm (ask for) | Phone | Other phones on file | Mail care of | Mail address | City | ZIP | Accounts covered (main one first) | Names on the other accounts | No. of accounts | Size | Area | Group | Irrigated acres 2026 | Weight |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S26-001 | Blackburn Ag LLC | 661-555-7418 | 661-555-2663 |   | 14619 Tejon Hwy | Arvin | 93203 | A-11610; A-10177; A-12308; A-13905 | Blackburn Ag No. 2; Blackburn Ag Block 9; Agua Honda Farms GP | 4 | Large | Fan | Fan Large | 837.6 | 1.5667 |
| S26-002 | Blue Oak Growers LLC | 661-555-8412 | 661-555-2571, 661-555-3038, 661-555-6215 |   | 1779 Tejon Hwy | Arvin | 93203 | A-10629; A-10641; A-11040; A-14970 | Blue Oak Growers II; Blue Oak Growers Block 9; High Noon Farming Co GP | 4 | Large | Fan | Fan Large | 562.2 | 1.5667 |
| S26-003 | Buena Vista Acres | 661-555-3982 |   |   | 1204 Tejon Hwy | Arvin | 93203 | A-11991; A-12492; A-12848; A-13270 | Buena Vista Acres South; Arroyo Seco Farming Partners LLC; Buena Vista Acres South | 4 | Large | Fan | Fan Large | 3768.6 | 1.5667 |
| S26-004 | Buena Vista Ranch LLC | 661-555-4749 |   |   | 1867 Tejon Hwy | Arvin | 93203 | A-12103; A-10665 | Turnout Acres LLC | 2 | Large | Fan | Fan Large | 699.9 | 1.5667 |
| S26-005 | Double Arrow Vineyards LLC | 661-555-6439 |   |   | 18920 Bear Mountain Blvd | Arvin | 93203 | A-11830; A-12024 | Double Arrow Vineyards Block 9 | 2 | Large | Fan | Fan Large | 565.4 | 1.5667 |
| S26-006 | Harvest Moon Vineyards | 661-555-6318 | 661-555-2820 |   | 18107 Bear Mountain Blvd | Arvin | 93203 | A-10679; A-10313 | Harvest Moon Vineyards II | 2 | Large | Fan | Fan Large | 651.8 | 1.5667 |
| S26-007 | Ironbark Vineyards LLC | 661-555-2644 | 661-555-6044 |   | 10291 Edison Hwy | Bakersfield | 93307 | A-12439; A-10520; A-12184; A-14620 | Ironbark Vineyards Block 9; Ironbark Vineyards II; Dry Creek Ag GP | 4 | Large | Fan | Fan Large | 1926.3 | 1.5667 |
| S26-008 | Jackrabbit Ag LP | 661-555-6385 | 661-555-2956, 661-555-5576 |   | 19653 Tejon Hwy | Arvin | 93203 | A-10048; A-10047; A-11616; A-12743; A-13483 | Jackrabbit Ag Trust; Agua Honda Farming Co; Jackrabbit Ag II; Pleito Nut Co LLC | 5 | Large | Fan | Fan Large | 900 | 1.5667 |
| S26-009 | Jackrabbit Farms | 661-555-1274 |   |   | 2012 Copus Rd | Bakersfield | 93313 | A-11866; A-11528; A-12892 | Canyon Mouth Produce LLC; Southfork Growers Inc | 3 | Large | Fan | Fan Large | 935.5 | 1.5667 |
| S26-010 | Kern Island Produce LLC | 661-555-4906 | 661-555-2032 |   | 16092 Herring Rd | Arvin | 93203 | A-14506; A-10175; A-10337; A-11520; A-13958 | Kern Island Produce Trust; Kern Island Produce Holdings; Windmill Land &amp; Cattle GP; Kern Island Orchards LLC | 5 | Large | Fan | Fan Large | 965.3 | 1.5667 |
| S26-011 | Long Furrow Land &amp; Cattle Inc | 661-555-1609 |   |   | 8127 Buena Vista Blvd | Bakersfield | 93307 | A-12787; A-10515; A-11143 | Bear Mountain Orchards; Ironbark Farming Partners LLC | 3 | Large | Fan | Fan Large | 760.7 | 1.5667 |
| S26-012 | Luz del Valle Orchards GP | 661-555-4033 |   |   | 6647 Buena Vista Blvd | Bakersfield | 93307 | A-10982; A-10082; A-10182; A-10560 | Tres Pozos Produce LLC; Hilltop Land &amp; Cattle LLC; Wheelock Produce LP | 4 | Large | Fan | Fan Large | 520.7 | 1.5667 |
| S26-013 | Luz del Valle Vineyards | 661-555-4333 |   |   | 17004 Herring Rd | Arvin | 93203 | A-14666; A-10948 | Cottonwood Land &amp; Cattle Inc | 2 | Large | Fan | Fan Large | 737.6 | 1.5667 |
| S26-014 | Malaga Produce LP | 661-555-5685 |   |   | 10195 Herring Rd | Arvin | 93203 | A-13016; A-10318 | Malaga Produce North | 2 | Large | Fan | Fan Large | 539.6 | 1.5667 |
| S26-015 | Mile Square Land &amp; Cattle LP | 661-555-5185 |   |   | 15834 Old River Rd | Bakersfield | 93311 | A-13815; A-14737 | Mile Square Land &amp; Cattle South | 2 | Large | Fan | Fan Large | 529.1 | 1.5667 |
| S26-016 | Olive Drive Farming Co | 661-555-6020 |   |   | 3907 Bear Mountain Blvd | Arvin | 93203 | A-13342; A-10283; A-11738; A-14656 | High Noon Family Farm; Olive Drive Farming Co Block 9; Olive Drive Farming Co North | 4 | Large | Fan | Fan Large | 2651.6 | 1.5667 |
| S26-017 | Olive Drive Ranch Inc | 661-555-1876 |   |   | 2030 Bear Mountain Blvd | Arvin | 93203 | A-14692; A-10703; A-11200 | Olive Drive Ranch No. 2; Olive Drive Ranch North | 3 | Large | Fan | Fan Large | 552 | 1.5667 |
| S26-018 | Pleito Orchards GP | 661-555-6905 |   |   | 10877 Tejon Hwy | Arvin | 93203 | A-14661; A-10739 | Foxtail Farming Partners | 2 | Large | Fan | Fan Large | 721.9 | 1.5667 |
| S26-019 | Rabbitbrush Citrus Inc | 661-555-7069 |   |   | 10851 Breckenridge Rd | Bakersfield | 93307 | A-12320; A-13167; A-14333 | Rabbitbrush Citrus South; La Paloma Land &amp; Cattle LP | 3 | Large | Fan | Fan Large | 881 | 1.5667 |
| S26-020 | San Emidio Family Farm LP | 661-555-1580 |   |   | 17410 Weedpatch Hwy | Bakersfield | 93307 | A-14668; A-12335; A-13669; A-13851 | San Emidio Family Farm South; Larkspur Ag LLC; San Emidio Family Farm Trust | 4 | Large | Fan | Fan Large | 720.2 | 1.5667 |
| S26-021 | Sandy Loam Farming Co GP | 661-555-5950 |   |   | 3107 S Union Ave | Bakersfield | 93307 | A-11817; A-10532 | Windmill Farming Partners Inc | 2 | Large | Fan | Fan Large | 606.7 | 1.5667 |
| S26-022 | Santa Rosa Orchards Inc | 661-555-6616 | 661-555-1001, 661-555-4948 |   | 1863 Sunset Blvd | Arvin | 93203 | A-14147; A-10923; A-13504; A-13565 | Santa Rosa Orchards Block 9; Silver Dollar Family Farm LP; White Egret Family Farm | 4 | Large | Fan | Fan Large | 546.3 | 1.5667 |
| S26-023 | Santa Rosa Vineyards GP | 661-555-1184 |   |   | 14404 Sunset Blvd | Arvin | 93203 | A-10220; A-12418; A-12473; A-13467; A-13823 | Lone Palm Acres LLC; Agua Honda Orchards LP; Kern Island Growers LLC; Hilltop Vineyards LLC | 5 | Large | Fan | Fan Large | 2489.6 | 1.5667 |
| S26-024 | Silver Dollar Ag LLC | 661-555-7374 | 661-555-4691 |   | 794 Breckenridge Rd | Bakersfield | 93307 | A-11951; A-12750; A-13141; A-14271 | Pelican Orchards Inc; Broken Wheel Farming Partners LLC; Cottonwood Ranch | 4 | Large | Fan | Fan Large | 2256.9 | 1.5667 |
| S26-025 | Twin Standpipe Farming Partners LLC | 661-555-3108 | 661-555-6800 |   | 4670 Old River Rd | Bakersfield | 93311 | A-12719; A-10848; A-11802 | Twin Standpipe Farming Partners South; Copperhead Ranch GP | 3 | Large | Fan | Fan Large | 826.3 | 1.5667 |
| S26-026 | Twin Standpipe Nut Co | 661-555-7280 |   |   | 17827 Breckenridge Rd | Bakersfield | 93307 | A-14240; A-14276; A-14639 | Twin Standpipe Nut Co Trust; Twin Standpipe Nut Co Block 9 | 3 | Large | Fan | Fan Large | 791.7 | 1.5667 |
| S26-027 | Weedpatch Citrus LLC | 661-555-4557 |   |   | 16021 Panama Rd | Lamont | 93241 | A-10636; A-12748; A-12890; A-14874 | Las Moras Growers LLC; Weedpatch Citrus Trust; Weedpatch Citrus Holdings | 4 | Large | Fan | Fan Large | 568.8 | 1.5667 |
| S26-028 | Weedpatch Farming Co LP | 661-555-8148 |   |   | 6095 Edison Hwy | Bakersfield | 93307 | A-12931; A-13067 | Weedpatch Farming Co II | 2 | Large | Fan | Fan Large | 699.4 | 1.5667 |
| S26-029 | Weedpatch Orchards | 661-555-6771 |   |   | 19253 Tejon Hwy | Arvin | 93203 | A-13252; A-10704; A-13883; A-14704 | La Paloma Family Farm GP; High Noon Farming Partners Inc; Tailwater Farms LP | 4 | Large | Fan | Fan Large | 823.2 | 1.5667 |
| S26-030 | Westline Ag | 661-555-2261 |   |   | 6068 Main St | Lamont | 93241 | A-14149; A-11176; A-11203 | Muller Vineyards LLC; Westline Ag Block 9 | 3 | Large | Fan | Fan Large | 568.1 | 1.5667 |
| S26-031 | Bear Mountain Produce | 661-555-9446 |   |   | 2939 Sunset Blvd | Arvin | 93203 | A-10511; A-10453; A-11025; A-11999; A-14443 | Sycamore Farming Partners LLC; Bear Mountain Produce II; Bear Mountain Produce No. 2; Meadowlark Nut Co GP | 5 | Large | Lakebed | Lakebed Large | 4481.8 | 1.5429 |
| S26-032 | Breckenridge Acres | 661-555-9967 | 661-555-4242 |   | 4641 Edison Hwy | Bakersfield | 93307 | A-10826; A-10114; A-10237; A-11824 | Tierra Baja Nut Co GP; Tule Elk Ranch; Breckenridge Acres Holdings | 4 | Large | Lakebed | Lakebed Large | 1217.3 | 1.5429 |
| S26-033 | Buen Dia Citrus LP | 661-555-6490 | 661-555-7745 |   | 8766 Comanche Dr | Arvin | 93203 | A-10037; A-10834; A-10842 | Cottonwood Farming Co; Buen Dia Citrus North | 3 | Large | Lakebed | Lakebed Large | 533.7 | 1.5429 |
| S26-034 | Buena Vista Vineyards LLC | 661-555-2996 | 661-555-1158 |   | 1820 Edison Hwy | Bakersfield | 93307 | A-12133; A-13217; A-14857 | Buena Vista Vineyards Trust; White Egret Ag | 3 | Large | Lakebed | Lakebed Large | 1448.6 | 1.5429 |
| S26-035 | Campo Verde Family Farm LP | 661-555-3222 |   |   | 2885 Main St | Lamont | 93241 | A-10207; A-12839 | Campo Verde Family Farm North | 2 | Large | Lakebed | Lakebed Large | 605.1 | 1.5429 |
| S26-036 | Comanche Farming Partners Inc | 661-555-9218 |   |   | 11733 Old River Rd | Bakersfield | 93311 | A-10486; A-10358; A-12662; A-13916 | Sunup Orchards GP; Comanche Farming Partners North; Sycamore Citrus | 4 | Large | Lakebed | Lakebed Large | 1218.8 | 1.5429 |
| S26-037 | Derrick Land &amp; Cattle LLC | 661-555-9461 | 661-555-2270 |   | 7056 Sunset Blvd | Arvin | 93203 | A-13266; A-10632; A-10751; A-11422; A-12526; A-12569 | Derrick Land &amp; Cattle North; Derrick Land &amp; Cattle Trust; Derrick Land &amp; Cattle South; Derrick Land &amp; Cattle Block 9; Santa Rosa Farms LLC | 6 | Large | Lakebed | Lakebed Large | 2497.4 | 1.5429 |
| S26-038 | Dos Hermanos Ag LLC | 661-555-6043 | 661-555-2512 |   | 6983 Herring Rd | Arvin | 93203 | A-10359; A-11825; A-11828; A-12531; A-14294; A-14449 | Daybreak Farming Partners LP; Dos Hermanos Ag Block 9; Harvest Moon Family Farm Inc; Tierra Baja Citrus; Pelican Ag | 6 | Large | Lakebed | Lakebed Large | 5450.5 | 1.5429 |
| S26-039 | Dry Creek Farming Partners GP | 661-555-7203 | 661-555-2493 |   | 13107 Panama Rd | Lamont | 93241 | A-11264; A-11571; A-11743 | Dry Creek Farming Partners Trust; Killdeer Ranch LLC | 3 | Large | Lakebed | Lakebed Large | 756.8 | 1.5429 |
| S26-040 | Evening Star Citrus | 661-555-5827 |   |   | 6430 Old River Rd | Bakersfield | 93311 | A-14362; A-10249; A-13319 | Luz del Valle Growers GP; Evening Star Citrus South | 3 | Large | Lakebed | Lakebed Large | 1699.3 | 1.5429 |
| S26-041 | Fairfax Acres LLC | 661-555-3683 | 661-555-1764, 661-555-2727 |   | 16333 Buena Vista Blvd | Bakersfield | 93307 | A-14809; A-10178; A-12490; A-13492; A-14257; A-14297 | Pleito Acres; Rancheria Nut Co; Bear Mountain Farming Partners GP; Old River Ag LLC; Dos Hermanos Vineyards | 6 | Large | Lakebed | Lakebed Large | 1605.1 | 1.5429 |
| S26-042 | Grapevine Vineyards Inc | 661-555-6603 |   |   | 15871 Sunset Blvd | Arvin | 93203 | A-14411; A-11601; A-13112 | Luz del Valle Nut Co LLC; Poppy Hill Growers | 3 | Large | Lakebed | Lakebed Large | 2155.2 | 1.5429 |
| S26-043 | Hardpan Nut Co | 661-555-7065 | 661-555-4080 |   | 4922 Breckenridge Rd | Bakersfield | 93307 | A-10474; A-11882; A-12525 | Walker Basin Citrus LLC; Mile Square Growers | 3 | Large | Lakebed | Lakebed Large | 579 | 1.5429 |
| S26-044 | High Noon Farms LLC | 661-555-7571 | 661-555-5043 |   | 16607 S Union Ave | Bakersfield | 93307 | A-12104; A-12598; A-14047 | High Noon Farms Trust; Blue Oak Acres | 3 | Large | Lakebed | Lakebed Large | 518.5 | 1.5429 |
| S26-045 | Horned Lark Farming Partners LP | 661-555-5776 |   |   | 10984 Breckenridge Rd | Bakersfield | 93307 | A-10869; A-10183; A-10347; A-13466; A-13586; A-13818 | Horned Lark Farming Partners South; Horned Lark Farming Partners Trust; Windmill Vineyards Inc; Tecuya Citrus LLC; Old River Orchards | 6 | Large | Lakebed | Lakebed Large | 4615.2 | 1.5429 |
| S26-046 | Juniper Ranch LLC | 661-555-3576 |   |   | 16826 Breckenridge Rd | Bakersfield | 93307 | A-10655; A-12925; A-13301 | Southfork Nut Co LLC; Rabbitbrush Growers | 3 | Large | Lakebed | Lakebed Large | 1229.2 | 1.5429 |
| S26-047 | La Paloma Farms | 661-555-6249 |   |   | 13201 Breckenridge Rd | Bakersfield | 93307 | A-12212; A-13378 | La Paloma Farms No. 2 | 2 | Large | Lakebed | Lakebed Large | 955.5 | 1.5429 |
| S26-048 | Lone Palm Growers GP | 661-555-1892 | 661-555-5310 |   | 4666 Copus Rd | Bakersfield | 93313 | A-14201; A-12450; A-12489; A-13207; A-13533 | Lone Palm Growers North; Lone Palm Growers South; Adobe Ranch Inc; Comanche Vineyards Inc | 5 | Large | Lakebed | Lakebed Large | 634.7 | 1.5429 |
| S26-049 | Long Furrow Citrus | 661-555-1311 |   |   | 4357 Main St | Lamont | 93241 | A-10885; A-14062; A-14676 | Long Furrow Citrus Holdings; Southfork Land &amp; Cattle | 3 | Large | Lakebed | Lakebed Large | 636.6 | 1.5429 |
| S26-050 | Lupine Growers | 661-555-3902 | 661-555-8851 |   | 12501 Millux Rd | Bakersfield | 93313 | A-10450; A-12672; A-13891 | Blue Oak Citrus LLC; Malaga Farming Partners LLC | 3 | Large | Lakebed | Lakebed Large | 1009.9 | 1.5429 |
| S26-051 | Meadowlark Produce GP | 661-555-3180 | 661-555-4346 |   | 11331 Breckenridge Rd | Bakersfield | 93307 | A-14839; A-10676; A-11704; A-12652 | Edison Citrus; Copperhead Family Farm LLC; Meadowlark Produce Trust | 4 | Large | Lakebed | Lakebed Large | 1061 | 1.5429 |
| S26-052 | Morning Dew Land &amp; Cattle | 661-555-3660 |   |   | 1747 Weedpatch Hwy | Bakersfield | 93307 | A-10554; A-10467; A-11365; A-13537 | High Noon Produce LP; Roadrunner Farming Co; Morning Dew Land &amp; Cattle Holdings | 4 | Large | Lakebed | Lakebed Large | 1183.8 | 1.5429 |
| S26-053 | Pelican Citrus | 661-555-8404 | 661-555-9018 |   | 18015 Bear Mountain Blvd | Arvin | 93203 | A-11512; A-10326; A-10513; A-11224 | Roadrunner Produce GP; Pelican Family Farm Inc; Killdeer Farming Co | 4 | Large | Lakebed | Lakebed Large | 615.9 | 1.5429 |
| S26-054 | Quail Run Growers Inc | 661-555-8088 | 661-555-6459 |   | 1501 Tejon Hwy | Arvin | 93203 | A-13911; A-10767 | Larkspur Acres GP | 2 | Large | Lakebed | Lakebed Large | 1052.1 | 1.5429 |
| S26-055 | Redbank Citrus | 661-555-4635 | 661-555-1150 |   | 14049 Taft Hwy | Bakersfield | 93313 | A-13922; A-10550 | Daybreak Orchards | 2 | Large | Lakebed | Lakebed Large | 1399.1 | 1.5429 |
| S26-056 | Roadrunner Citrus LLC | 661-555-2303 |   |   | 10350 S Union Ave | Bakersfield | 93307 | A-13057; A-11647; A-12349; A-12980 | Roadrunner Citrus Holdings; Burrowing Owl Orchards LP; Killdeer Citrus LP | 4 | Large | Lakebed | Lakebed Large | 4051 | 1.5429 |
| S26-057 | Roadrunner Orchards LP | 661-555-5630 |   |   | 19801 Buena Vista Blvd | Bakersfield | 93307 | A-14813; A-10222; A-12777 | Bear Mountain Growers; White Egret Growers LP | 3 | Large | Lakebed | Lakebed Large | 651.8 | 1.5429 |
| S26-058 | Sandy Loam Produce LP | 661-555-2223 | 661-555-3305 |   | 4873 Taft Hwy | Bakersfield | 93313 | A-12149; A-13598; A-13682; A-14404 | Sandy Loam Produce II; Sandy Loam Produce No. 2; Stine Canal Vineyards Inc | 4 | Large | Lakebed | Lakebed Large | 700.9 | 1.5429 |
| S26-059 | Section Nine Acres LLC | 661-555-2931 | 661-555-7214 |   | 11057 Sunset Blvd | Arvin | 93203 | A-10161; A-10966; A-14016; A-14772 | Southfork Vineyards LLC; Siphon Nut Co LLC; Section Nine Acres Block 9 | 4 | Large | Lakebed | Lakebed Large | 1000.3 | 1.5429 |

… (335 more rows and more columns in the original file)

**Sheet: Reserve**

| Reserve: spare farms, kept back |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Please do not swap one of these in when somebody does not pick up. Swapping fills the survey with people who are easy to reach, and the weights stop being right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A farm that does not answer stays on the list, gets all its calls and visits, and is recorded as no contact. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The reserve is used one whole size group at a time: all 10 Large, all 16 Medium or all 24 Small. Each farm used gets the full set of steps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Emily decides on Friday 6 November, using the calculator on the Costs sheet: only if a size group is heading below what it needs and the money is there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If it is used, the whole size group, main list and reserve, changes to the second weight on the Groups sheet. Bench has no reserve because every Bench farm we may ask is already on the list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey ID | Farm (ask for) | Phone | Other phones on file | Mail care of | Mail address | City | ZIP | Accounts covered (main one first) | Names on the other accounts | No. of accounts | Size | Area | Group | Irrigated acres 2026 | Weight if used |
| R26-001 | Lone Palm Land &amp; Cattle GP | 661-555-1972 | 661-555-7964 |   | 5318 Millux Rd | Bakersfield | 93313 | A-11328; A-12714; A-13387 | Lone Palm Land &amp; Cattle No. 2; Double Arrow Growers | 3 | Large | Fan | Fan Large | 1054.4 | 1.3824 |
| R26-002 | Redbank Farming Partners LP | 661-555-4565 |   |   | 19472 Comanche Dr | Arvin | 93203 | A-14617; A-11418; A-12160; A-13268 | Westline Ranch LP; Broken Wheel Growers; Redbank Farming Partners Trust | 4 | Large | Fan | Fan Large | 2090.5 | 1.3824 |
| R26-003 | Redbank Orchards LLC | 661-555-4069 | 661-555-7139 |   | 16132 Weedpatch Hwy | Bakersfield | 93307 | A-12709; A-10342; A-11550 | Redbank Orchards No. 2; Redbank Orchards South | 3 | Large | Fan | Fan Large | 564.9 | 1.3824 |
| R26-004 | Luz del Valle Land &amp; Cattle Inc | 661-555-8130 | 661-555-5913, 661-555-8693 |   | 1566 Old River Rd | Bakersfield | 93311 | A-14915; A-11874; A-12059; A-14680 | Hilltop Acres LLC; El Rincon Orchards LP; Luz del Valle Land &amp; Cattle Holdings | 4 | Large | Fan | Fan Large | 4084.8 | 1.3824 |
| R26-005 | Broken Wheel Land &amp; Cattle | 661-555-3785 |   |   | 1302 Main St | Lamont | 93241 | A-12394; A-13927; A-14484 | Broken Wheel Land &amp; Cattle Block 9; Broken Wheel Land &amp; Cattle Block 9 | 3 | Large | Lakebed | Lakebed Large | 723.9 | 1.3171 |
| R26-006 | Rocking K Farms GP | 661-555-5447 | 661-555-1024 |   | 12736 Breckenridge Rd | Bakersfield | 93307 | A-11161; A-12443; A-13828 | Grapevine Land &amp; Cattle; Rocking K Farms South | 3 | Large | Lakebed | Lakebed Large | 571.9 | 1.3171 |
| R26-007 | Daybreak Produce | 661-555-5223 | 661-555-2833 |   | 11252 Taft Hwy | Bakersfield | 93313 | A-10021; A-12083; A-13877 | Red Hawk Citrus LP; Mesquite Produce | 3 | Large | Lakebed | Lakebed Large | 2139 | 1.3171 |
| R26-008 | Derrick Ranch Inc | 661-555-2689 |   |   | 4501 Buena Vista Blvd | Bakersfield | 93307 | A-10573; A-10346; A-11162; A-11715; A-13568; A-14254 | Blue Oak Orchards LP; Morning Dew Produce LP; Twin Standpipe Citrus LLC; Tumbleweed Orchards LP; Ironbark Ag | 6 | Large | Lakebed | Lakebed Large | 4827.4 | 1.3171 |
| R26-009 | Burrowing Owl Produce Inc | 661-555-1032 | 661-555-3002 |   | 7110 Bear Mountain Blvd | Arvin | 93203 | A-10189; A-10623; A-11775; A-12632 | Burrowing Owl Produce Block 9; Lazy Seven Growers GP; Burrowing Owl Produce South | 4 | Large | Lakebed | Lakebed Large | 653.7 | 1.3171 |
| R26-010 | Horned Lark Family Farm | 661-555-4964 | 661-555-6861 |   | 11027 Bear Mountain Blvd | Arvin | 93203 | A-12369; A-10115; A-10961; A-12026 | Agua Honda Land &amp; Cattle; Panama Farms Inc; Horned Lark Family Farm Trust | 4 | Large | Lakebed | Lakebed Large | 982 | 1.3171 |
| R26-011 | Hilltop Growers LLC | 661-555-3970 |   |   | 4872 Edison Hwy | Bakersfield | 93307 | A-14207 |   | 1 | Medium | Fan | Fan Medium | 184.6 | 1.8406 |
| R26-012 | Dry Creek Ranch GP | 661-555-9360 |   |   | 5878 Copus Rd | Bakersfield | 93313 | A-14697; A-11420 | Silver Dollar Citrus | 2 | Medium | Fan | Fan Medium | 213.2 | 1.8406 |
| R26-013 | Malaga Ranch LP | 661-555-5673 |   |   | 1283 Herring Rd | Arvin | 93203 | A-14473 |   | 1 | Medium | Fan | Fan Medium | 172.4 | 1.8406 |
| R26-014 | Roadrunner Farming Partners | 661-555-9395 |   |   | 10241 Comanche Dr | Arvin | 93203 | A-14059 |   | 1 | Medium | Fan | Fan Medium | 105.7 | 1.8406 |
| R26-015 | Poppy Hill Farming Partners II | 661-555-9172 |   |   | 3273 Buena Vista Blvd | Bakersfield | 93307 | A-10370; A-14068 | Poppy Hill Farming Partners | 2 | Medium | Fan | Fan Medium | 183.1 | 1.8406 |
| R26-016 | High Noon Citrus LLC | 661-555-7228 |   |   | 4323 Breckenridge Rd | Bakersfield | 93307 | A-12495 |   | 1 | Medium | Fan | Fan Medium | 446.4 | 1.8406 |
| R26-017 | Agua Honda Produce | 661-555-7317 |   |   | 4881 S Union Ave | Bakersfield | 93307 | A-11451; A-13322 | Buena Vista Growers | 2 | Medium | Fan | Fan Medium | 226.2 | 1.8406 |
| R26-018 | Copus Acres GP | 661-555-7723 |   |   | 7563 Edison Hwy | Bakersfield | 93307 | A-11972 |   | 1 | Medium | Fan | Fan Medium | 201.9 | 1.8406 |
| R26-019 | Copus Family Farm | 661-555-8238 | 661-555-1519 |   | 7563 Edison Hwy | Bakersfield | 93307 | A-12723; A-13975 | Copus Family Farm Block 9 | 2 | Medium | Lakebed | Lakebed Medium | 215.5 | 1.6613 |
| R26-020 | Arroyo Seco Family Farm | 661-555-9162 |   |   | 4983 S Union Ave | Bakersfield | 93307 | A-12962 |   | 1 | Medium | Lakebed | Lakebed Medium | 93.6 | 1.6613 |
| R26-021 | Triple Bar Farming Partners LLC | 661-555-3277 |   |   | 7357 Main St | Lamont | 93241 | A-14814; A-11354 | Comanche Orchards | 2 | Medium | Lakebed | Lakebed Medium | 108.6 | 1.6613 |
| R26-022 | Derrick Produce LLC | 661-555-5701 |   |   | 516 S Union Ave | Bakersfield | 93307 | A-14305 |   | 1 | Medium | Lakebed | Lakebed Medium | 281.1 | 1.6613 |
| R26-023 | Las Moras Produce GP | 661-555-3172 |   |   | 12523 Main St | Lamont | 93241 | A-10763 |   | 1 | Medium | Lakebed | Lakebed Medium | 273.9 | 1.6613 |
| R26-024 | Long Furrow Farming Co LLC | 661-555-9609 |   |   | 18880 S Union Ave | Bakersfield | 93307 | A-12431; A-12524 | Pleito Ranch Inc | 2 | Medium | Lakebed | Lakebed Medium | 150.5 | 1.6613 |
| R26-025 | Adobe Citrus GP | 661-555-7496 |   |   | 928 Comanche Dr | Arvin | 93203 | A-14222; A-13917 | Red Hawk Orchards LLC | 2 | Medium | Lakebed | Lakebed Medium | 74 | 1.6613 |
| R26-026 | Derrick Ag | 661-555-4480 |   |   | 19589 Weedpatch Hwy | Bakersfield | 93307 | A-11966; A-11790 | Derrick Ag II | 2 | Medium | Lakebed | Lakebed Medium | 287.7 | 1.6613 |
| R26-027 | Rabbitbrush Farming Partners LLC | 661-555-1993 |   |   | 5971 Edison Hwy | Bakersfield | 93307 | A-13654 |   | 1 | Small | Fan | Fan Small | 20.7 | 2.6271 |
| R26-028 | Chaparral Ranch LLC | 661-555-1370 |   |   | 6296 Main St | Lamont | 93241 | A-12488 |   | 1 | Small | Fan | Fan Small | 34.4 | 2.6271 |
| R26-029 | Panama Farming Partners LLC | 661-555-5174 |   |   | 6574 Tejon Hwy | Arvin | 93203 | A-13794 |   | 1 | Small | Fan | Fan Small | 19.2 | 2.6271 |
| R26-030 | Broken Wheel Nut Co LLC | 661-555-1098 |   |   | 8890 Tejon Hwy | Arvin | 93203 | A-10866 |   | 1 | Small | Fan | Fan Small | 17.2 | 2.6271 |
| R26-031 | Southfork Ranch GP | 661-555-9208 |   |   | 14130 Main St | Lamont | 93241 | A-14968 |   | 1 | Small | Fan | Fan Small | 50.4 | 2.6271 |
| R26-032 | Meadowlark Orchards | 661-555-1146 |   |   | 11101 Tejon Hwy | Arvin | 93203 | A-12677 |   | 1 | Small | Fan | Fan Small | 16.4 | 2.6271 |
| R26-033 | Saltbush Land &amp; Cattle | 661-555-1828 |   |   | 17397 Copus Rd | Bakersfield | 93313 | A-10085 |   | 1 | Small | Fan | Fan Small | 12.1 | 2.6271 |
| R26-034 | Westline Nut Co | 661-555-3425 |   |   | 9376 Comanche Dr | Arvin | 93203 | A-12199 |   | 1 | Small | Fan | Fan Small | 30.9 | 2.6271 |
| R26-035 | Caliente Farms LLC | 661-555-7804 |   |   | 9778 Tejon Hwy | Arvin | 93203 | A-13212 |   | 1 | Small | Fan | Fan Small | 8.7 | 2.6271 |
| R26-036 | Kit Fox Produce GP | 661-555-1548 |   |   | 8458 Sunset Blvd | Arvin | 93203 | A-13597 |   | 1 | Small | Fan | Fan Small | 18.3 | 2.6271 |
| R26-037 | Edison Ag LLC | 661-555-5969 |   |   | 5633 Bear Mountain Blvd | Arvin | 93203 | A-11026 |   | 1 | Small | Fan | Fan Small | 25 | 2.6271 |
| R26-038 | Lupine Citrus | 661-555-5115 |   |   | 13650 Main St | Lamont | 93241 | A-10502 |   | 1 | Small | Fan | Fan Small | 10.2 | 2.6271 |
| R26-039 | Tule Elk Acres | 661-555-3544 |   | c/o Haberfelde Ag Accounting | 1706 Chester Ave Ste 340 | Bakersfield | 93301 | A-13007 |   | 1 | Small | Fan | Fan Small | 5.8 | 2.6271 |
| R26-040 | Silver Dollar Land &amp; Cattle | 661-555-8715 |   |   | 14626 Main St | Lamont | 93241 | A-12303; A-11433 | Section Nine Citrus LLC | 2 | Small | Fan | Fan Small | 25.7 | 2.6271 |
| R26-041 | Fairfax Family Farm Inc | 661-555-9503 |   |   | 4895 Sunset Blvd | Arvin | 93203 | A-12927 |   | 1 | Small | Fan | Fan Small | 10.9 | 2.6271 |
| R26-042 | Copperhead Acres LLC | 661-555-5934 |   |   | 933 Taft Hwy | Bakersfield | 93313 | A-12345 |   | 1 | Small | Lakebed | Lakebed Small | 25.6 | 1.8923 |
| R26-043 | Headgate Acres Inc | 661-555-4734 |   |   | 449 Millux Rd | Bakersfield | 93313 | A-14233 |   | 1 | Small | Lakebed | Lakebed Small | 17.2 | 1.8923 |
| R26-044 | Double Arrow Farming Co Inc | 661-555-8879 |   |   | 5351 Edison Hwy | Bakersfield | 93307 | A-11094 |   | 1 | Small | Lakebed | Lakebed Small | 16.5 | 1.8923 |
| R26-045 | Copus Orchards Inc | 661-555-8771 |   |   | 17342 Breckenridge Rd | Bakersfield | 93307 | A-12231 |   | 1 | Small | Lakebed | Lakebed Small | 14.6 | 1.8923 |
| R26-046 | Jackrabbit Produce | 661-555-3395 |   |   | 7210 Tejon Hwy | Arvin | 93203 | A-11043 |   | 1 | Small | Lakebed | Lakebed Small | 16 | 1.8923 |
| R26-047 | Tailwater Produce LLC | 661-555-2063 |   |   | 15584 Breckenridge Rd | Bakersfield | 93307 | A-11394 |   | 1 | Small | Lakebed | Lakebed Small | 5.4 | 1.8923 |
| R26-048 | Wheelock Citrus GP | 661-555-4451 |   |   | 13817 Buena Vista Blvd | Bakersfield | 93307 | A-12512 |   | 1 | Small | Lakebed | Lakebed Small | 12.8 | 1.8923 |
| R26-049 | Vineland Family Farm Inc | 661-555-7360 |   |   | 13550 Weedpatch Hwy | Bakersfield | 93307 | A-11435; A-10232 | Deep Well Growers GP | 2 | Small | Lakebed | Lakebed Small | 12.2 | 1.8923 |
| R26-050 | Las Moras Nut Co II | 661-555-4195 |   |   | 14177 Main St | Lamont | 93241 | A-14303; A-11463 | Las Moras Nut Co LLC | 2 | Small | Lakebed | Lakebed Small | 6 | 1.8923 |

… (more columns in the original file)

**Sheet: Groups**

| How many farms from each group, and why |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts come from the Draw sheet. Yellow cells are the numbers that were chosen. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Area | Size | Farms on the list | Set aside: not a farm operator | Farms counted | Resting until fall 2027 | Can be asked | Drawn | Share of farms drawn | Reserve | Answer rate in 2025 | Expected to finish | Weight | Weight if reserve used | Expected cost |
| Fan Small | Fan | Small | 313 | 3 | 310 | 35 | 275 | 103 | 0.3323 | 15 | 0.36 | 37.08 | 3.0097 | 2.6271 | 3749.2 |
| Fan Medium | Fan | Medium | 128 | 1 | 127 | 20 | 107 | 61 | 0.4803 | 8 | 0.475 | 28.975 | 2.082 | 1.8406 | 4773.25 |
| Fan Large | Fan | Large | 48 | 1 | 47 | 0 | 47 | 30 | 0.6383 | 4 | 0.6296 | 18.8889 | 1.5667 | 1.3824 | 5683.33 |
| Lakebed Small | Lakebed | Small | 123 | 0 | 123 | 14 | 109 | 56 | 0.4553 | 9 | 0.36 | 20.16 | 2.1964 | 1.8923 | 2038.4 |
| Lakebed Medium | Lakebed | Medium | 104 | 1 | 103 | 16 | 87 | 54 | 0.5243 | 8 | 0.475 | 25.65 | 1.9074 | 1.6613 | 4225.5 |
| Lakebed Large | Lakebed | Large | 55 | 1 | 54 | 0 | 54 | 35 | 0.6481 | 6 | 0.6296 | 22.037 | 1.5429 | 1.3171 | 6630.56 |
| Bench Small | Bench | Small | 44 | 1 | 43 | 5 | 38 | 38 | 0.8837 | 0 | 0.36 | 13.68 | 1.1316 | none | 1383.2 |
| Bench Medium | Bench | Medium | 13 | 0 | 13 | 2 | 11 | 11 | 0.8462 | 0 | 0.475 | 5.225 | 1.1818 | none | 860.75 |
| Bench Large | Bench | Large | 6 | 0 | 6 | 0 | 6 | 6 | 1 | 0 | 0.6296 | 3.7778 | 1 | none | 1136.67 |
| All farms |   |   | 834 | 8 | 826 | 92 | 734 | 394 | 0.477 | 50 | 0.4454 | 175.474 |   |   | 30480.9 |
| All Small |   |   | 480 | 4 | 476 | 54 | 422 | 197 | 0.4139 | 24 | 0.36 | 70.92 |   |   | 7170.8 |
| All Medium |   |   | 245 | 2 | 243 | 38 | 205 | 126 | 0.5185 | 16 | 0.475 | 59.85 |   |   | 9859.5 |
| All Large |   |   | 109 | 2 | 107 | 0 | 107 | 71 | 0.6636 | 10 | 0.6296 | 44.7037 |   |   | 13450.6 |
| All Fan |   |   | 489 | 5 | 484 | 55 | 429 | 194 | 0.4008 | 27 | 0.4379 | 84.9439 |   |   | 14205.8 |
| All Lakebed |   |   | 282 | 2 | 280 | 30 | 250 | 145 | 0.5179 | 23 | 0.4679 | 67.847 |   |   | 12894.5 |
| All Bench |   |   | 63 | 1 | 62 | 7 | 55 | 55 | 0.8871 | 0 | 0.4124 | 22.6828 |   |   | 3380.62 |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weights add up to farms counted |   |   | 826 | OK |   |   |   |   |   |   |   |   |   |   |   |
| Field list has the number drawn |   |   | 394 | OK |   |   |   |   |   |   |   |   |   |   |   |
| Draw sheet, farms marked Drawn |   |   | 394 | OK |   |   |   |   |   |   |   |   |   |   |   |
| Field list matches Draw sheet |   |   | 394 | OK |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Margins**

| What was asked for and what this list should give |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All margins are at 90% confidence and allow for farms that do not answer, at the 2025 answer rates. |   |   |   |   |   |   |   |   |   |
| Figure | Reported for | Margin wanted | Expected margin | Reaches it? | If one farm in ten fewer answers, reserve not used | 2025-style: all Large drawn, rest of the \$32,000 spread over the others |   |   |   |
| A  Total pumping | The whole Authority | 0.05 | 0.0345 | Yes | 0.0375 | 0.0252 |   |   |   |
| B  Total pumping | Fan | 0.1 | 0.0506 | Yes | 0.0549 | 0.0374 |   |   |   |
| B  Total pumping | Lakebed | 0.1 | 0.0549 | Yes | 0.0598 | 0.0382 |   |   |   |
| B  Total pumping | Bench | 0.1 | 0.0629 | Yes | 0.0706 | 0.0595 |   |   |   |
| C  Share that would enroll | Small | 0.1 | 0.0947 | Yes | 0.1006 | 0.1214 |   |   |   |
| C  Share that would enroll | Medium | 0.1 | 0.0933 | Yes | 0.0999 | 0.1218 |   |   |   |
| C  Share that would enroll | Large | 0.1 | 0.0947 | Yes | 0.1033 | 0.061 |   |   |   |
| D  Share that would enroll | Fan | 0.1 | 0.0896 | Yes | 0.0953 | 0.1138 |   |   |   |
| D  Share that would enroll | Lakebed | 0.1 | 0.0936 | Yes | 0.1001 | 0.1211 |   |   |   |
| D  Share that would enroll | Bench | 0.1 | 0.1423 | No | 0.154 | 0.1423 |   |   |   |
| Percentages are of the total for pumping (A, B) and percentage points for the enrollment shares (C, D). |   |   |   |   |   |   |   |   |   |
| Bench share with last year's answers from the seven resting Bench farms added: about ±12 points. With five more fresh answers than expected as well: ±10. |   |   |   |   |   |   |   |   |   |
| Waiving the 24-month rest for those seven would give ±11 points at best, if all seven answered. |   |   |   |   |   |   |   |   |   |
| If pumping were added up last year's way, without the crop water file, this same list would give about ±11% for the Authority and ±15% to ±19% for the areas. |   |   |   |   |   |   |   |   |   |
| Working for the pumping margins (A and B) |   |   |   |   |   |   |   |   |   |
| For each group: farms counted squared x spread squared x average squared crop water use / farms finishing x (1 - farms finishing / farms counted). A margin is 1.645 x the square root of the sum, divided by the total. |   |   |   |   |   |   |   |   |   |
| Group | Farms counted | Farms expected to finish | Average squared crop water use, Fan | Same, Lakebed | Same, Bench |   | Variance, Fan | Variance, Lakebed | Variance, Bench |
| Fan Small | 310 | 37.08 | 4222.15 | 0 | 0 |   | 362572 | 0 | 0 |
| Fan Medium | 127 | 28.975 | 248975 | 425.699 | 0 |   | 4,026,017.98 | 2771.63 | 0 |
| Fan Large | 47 | 18.8889 | 12,274,107.52 | 19177.6 | 79051.5 |   | 32,311,925.65 | 20327.3 | 277940 |
| Lakebed Small | 123 | 20.16 | 0 | 3680.66 | 0 |   | 0 | 34996 | 0 |
| Lakebed Medium | 103 | 25.65 | 2142 | 259304 | 0 |   | 25040 | 1,220,492.11 | 0 |
| Lakebed Large | 54 | 22.037 | 119295 | 17,353,793.72 | 0 |   | 351651 | 20,596,722.91 | 0 |
| Bench Small | 43 | 13.68 | 0 | 0 | 2595.49 |   | 0 | 0 | 12023.7 |
| Bench Medium | 13 | 5.225 | 0 | 0 | 315621 |   | 0 | 0 | 306898 |
| Bench Large | 6 | 3.7778 | 21004.2 | 0 | 5,667,042.99 |   | 2790.05 | 0 | 1,005,379.56 |
| Area | Crop water use, Oct 2025 to Aug 2026, acre-feet | Pumping this implies at the 2025 ratio | Spread of the ratio between farms | Pumped per acre-foot of crop water use, 2025 | Farms behind the 2025 figures |   |   |   |   |
| Fan | 217663 | 198052 | 0.194 | 0.9099 | 93 |   |   |   |   |
| Lakebed | 231073 | 140100 | 0.1231 | 0.6063 | 69 |   |   |   |   |
| Bench | 25685.8 | 33088.4 | 0.2242 | 1.2882 | 13 |   |   |   |   |
| Ratio and spread: from the 2025 file. For each farm that finished and has ground in the area, pumped acre-feet there divided by WY 2025 crop water use there. The ratio is total over total. The spread is the standard deviation of the farm ratios around it. |   |   |   |   |   |   |   |   |   |
| The ratio differs by area because surface deliveries differ. The 2026 ratio will be measured again by this survey. Only the spread is borrowed from 2025, for planning. |   |   |   |   |   |   |   |   |   |
| The implied pumping is for planning the margins. It stops at August and is not an estimate of WY 2026 pumping. |   |   |   |   |   |   |   |   |   |
| The Bench spread rests on 13 farms, and one of them reported about twice what its crops used. Allowing more spread for Medium farms there gives ±7% rather than ±6%. The memo uses ±7%, and rounds the Authority figure to ±3.5%. |   |   |   |   |   |   |   |   |   |
| On last year's own answers, this method gives about ±3% for the Authority, against ±8% the way it was done then. |   |   |   |   |   |   |   |   |   |
| Check by simulation: 1,500 made-up surveys drawn and answered by these rules gave 90% margins of ±3.6% (Authority), ±5.1%, ±5.9% and ±6.7% (areas), ±9.5 to 9.6 points (sizes) and ±9.1, ±9.5 and ±15.4 points (areas). Cost passed \$32,000 in about 3 in 100. |   |   |   |   |   |   |   |   |   |
| Comparison in column G: drawn |   |   |   |   |   |   |   |   |   |
| Fan Small 66; Fan Medium 40; Fan Large 47; Lakebed Small 34; Lakebed Medium 34; Lakebed Large 54; Bench Small 38; Bench Medium 11; Bench Large 6. Cost \$31,945. |   |   |   |   |   |   |   |   |   |

**Sheet: Costs**

| What it costs |   |   |   |   |   |
|---|---|---|---|---|---|
| Unit costs: B. Morrison, 2 September 2026. Answer rates: 2025 survey. |   |   |   |   |   |
| Item | Charged per | Small | Medium | Large | All |
| Letter and paper form, first packet | case | 6.85 | 6.85 | 6.85 |   |
| Reminder card and second packet | case | 5.15 | 5.15 | 0 |   |
| Phone calls | case | 10 | 15 | 23.15 |   |
| Farm stop, staff time and mileage | case | 0 | 18 | 65 |   |
| Gift card | complete | 25 | 25 | 0 |   |
| Phone interview, data entry, callback | complete | 15 | 45 | 25 |   |
| Sit-down interview, two people | complete | 0 | 0 | 125 |   |
| Cost per farm started |   | 22 | 45 | 95 |   |
| Cost per farm that finishes, on top |   | 40 | 70 | 150 |   |
| Drawn in 2025 |   | 150 | 80 | 108 |   |
| Finished in 2025 |   | 54 | 38 | 68 |   |
| Answer rate in 2025 |   | 0.36 | 0.475 | 0.6296 |   |
| Farms drawn |   | 197 | 126 | 71 | 394 |
| Expected to finish |   | 70.92 | 59.85 | 44.7037 | 175.474 |
| Expected cost |   | 7170.8 | 9859.5 | 13450.6 | 30480.9 |
| Field money in line 5340 (34,500 less 2,500 already committed) |   |   |   |   | 32000 |
| Left over, held for the reserve and Bench farm stops |   |   |   |   | 1519.14 |
| If every Large farm we may ask were added to this list |   |   |   | 107 | 37300.9 |
| Cost of doing every Large farm on its own |   |   |   |   | 20270.6 |
| Chance spread in the total (one standard deviation) |   |   |   |   | 774.027 |
| Friday 6 November: should the reserve be used? |   |   |   |   |   |
| Fill in the yellow cells. Example shown: opening day, nothing finished yet. |   |   |   |   |   |
|   |   | Small | Medium | Large | All |
| Finished so far (fill in) |   | 0 | 0 | 0 | 0 |
| Closed without finishing so far (fill in) |   | 0 | 0 | 0 | 0 |
| Still open |   | 197 | 126 | 71 | 394 |
| Share of open farms that still finished in 2025, after 6 November |   | 0.33 | 0.49 | 0.61 |   |
| Heading for |   | 65.01 | 61.74 | 43.31 | 170.06 |
| Needed for ±10 points |   | 65 | 54 | 42 |   |
| Heading below what is needed? |   | No | No | No |   |
| Cost at that rate |   | 6934.4 | 9991.8 | 13241.5 | 30167.7 |
| Cost of using the whole reserve for that size |   | 844.8 | 1268.8 | 1865 |   |
| Money left if it is used |   | 987.5 | 563.5 | -32.7 |   |
| Use the reserve? |   | No | No | No |   |
| If more than one size says Yes, take the one furthest below its need first, and check the money again before the next. |   |   |   |   |   |
| Then, if money is left: one farm stop (\$18) at each Bench Small farm that is still open. At most 38 stops, \$684. |   |   |   |   |   |
| If the cost is heading over \$32,000: do the remaining Large interviews by phone instead of sitting down with two people. |   |   |   |   |   |

**Sheet: Draw**

| The draw: all 834 farms |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Starting number |   | 20261012 | Random number, rank, result and weight are live formulas. Crop water use is October 2025 to August 2026, acre-feet, provisional. |   |   |   |   |   |   |   |   |   |   |   |   |
| Farm no. | Farm | Main account | Accounts covered | No. of accounts | Size | Area | Group | Irrigated acres 2026 | Acres, Fan | Acres, Lakebed | Acres, Bench | Crop water, Fan | Crop water, Lakebed | Crop water, Bench | Outcome in 2025 |
| F001 | Blue Oak Land &amp; Cattle LLC | A-10013 | A-10013; A-12939 | 2 | Small | Bench | Bench Small | 7.9 | 0 | 0 | 7.9 | 0 | 0 | 21.3 | Mail returned, no phone |
| F002 | Daybreak Produce | A-10021 | A-10021; A-12083; A-13877 | 3 | Large | Lakebed | Lakebed Large | 2139 | 0 | 2139 | 0 | 0 | 4102.6 | 0 | Finished |
| F003 | Mile Square Ag LLC | A-11686 | A-11686; A-10024 | 2 | Medium | Fan | Fan Medium | 193.9 | 193.9 | 0 | 0 | 580.5 | 0 | 0 | Not drawn |
| F004 | Pleito Farms LLC | A-10027 | A-10027 | 1 | Medium | Lakebed | Lakebed Medium | 161.2 | 0 | 161.2 | 0 | 0 | 431.2 | 0 | Not drawn |
| F005 | First Light Vineyards GP | A-10029 | A-10029 | 1 | Small | Bench | Bench Small | 20.9 | 0 | 0 | 20.9 | 0 | 0 | 54 | Not drawn |
| F006 | High Noon Land &amp; Cattle LLC | A-10031 | A-10031 | 1 | Small | Lakebed | Lakebed Small | 20.7 | 0 | 20.7 | 0 | 0 | 39.3 | 0 | Not drawn |
| F007 | Buen Dia Citrus LP | A-10037 | A-10037; A-10834; A-10842 | 3 | Large | Lakebed | Lakebed Large | 533.7 | 0 | 533.7 | 0 | 0 | 944.3 | 0 | Finished |
| F008 | Southfork Citrus GP | A-10040 | A-10040 | 1 | Small | Fan | Fan Small | 5.8 | 5.8 | 0 | 0 | 14.2 | 0 | 0 | No contact |
| F009 | Siphon Farms Inc | A-10043 | A-10043 | 1 | Small | Fan | Fan Small | 9.1 | 9.1 | 0 | 0 | 28.6 | 0 | 0 | Not drawn |
| F010 | Buen Dia Vineyards GP | A-10045 | A-10045; A-11759 | 2 | Medium | Bench | Bench Medium | 384.2 | 0 | 0 | 384.2 | 0 | 0 | 867.2 | Not drawn |
| F011 | Jackrabbit Ag LP | A-10048 | A-10048; A-10047; A-11616; A-12743; A-13483 | 5 | Large | Fan | Fan Large | 900 | 900 | 0 | 0 | 2082.3 | 0 | 0 | Finished |
| F012 | Tres Pozos Ranch GP | A-10049 | A-10049 | 1 | Small | Bench | Bench Small | 25.8 | 0 | 0 | 25.8 | 0 | 0 | 58.7 | Not drawn |
| F013 | White Egret Produce LP | A-10053 | A-10053 | 1 | Small | Fan | Fan Small | 30 | 30 | 0 | 0 | 91.7 | 0 | 0 | Not drawn |
| F014 | Breckenridge Nut Co LP | A-13640 | A-13640; A-10065; A-14568; A-14938 | 4 | Large | Fan | Fan Large | 662.5 | 557.6 | 104.9 | 0 | 1624.2 | 257.6 | 0 | Finished |
| F015 | Caliente Ranch Inc | A-10756 | A-10756; A-10066 | 2 | Large | Lakebed | Lakebed Large | 780.5 | 0 | 780.5 | 0 | 0 | 1989.8 | 0 | Finished |
| F016 | Twin Standpipe Farming Co LLC | A-10069 | A-10069 | 1 | Medium | Lakebed | Lakebed Medium | 207.7 | 0 | 207.7 | 0 | 0 | 466.4 | 0 | Not drawn |
| F017 | Long Furrow Orchards GP | A-10073 | A-10073 | 1 | Medium | Fan | Fan Medium | 138.1 | 138.1 | 0 | 0 | 255.9 | 0 | 0 | Not drawn |
| F018 | Sycamore Vineyards LLC | A-10077 | A-10077; A-10989 | 2 | Small | Lakebed | Lakebed Small | 49.2 | 0 | 49.2 | 0 | 0 | 113 | 0 | No contact |
| F019 | Redbank Vineyards | A-10079 | A-10079 | 1 | Small | Fan | Fan Small | 11.3 | 11.3 | 0 | 0 | 14.7 | 0 | 0 | Not drawn |
| F020 | Luz del Valle Orchards GP | A-10982 | A-10982; A-10082; A-10182; A-10560 | 4 | Large | Fan | Fan Large | 520.7 | 520.7 | 0 | 0 | 1073.6 | 0 | 0 | No contact |
| F021 | Saltbush Land &amp; Cattle | A-10085 | A-10085 | 1 | Small | Fan | Fan Small | 12.1 | 12.1 | 0 | 0 | 38.9 | 0 | 0 | Not drawn |
| F022 | Arroyo Seco Ranch Inc | A-10090 | A-10090 | 1 | Small | Fan | Fan Small | 21 | 21 | 0 | 0 | 50.7 | 0 | 0 | Not drawn |
| F023 | La Cuesta Farms LLC | A-11709 | A-11709; A-10094; A-12137; A-14309 | 4 | Large | Fan | Fan Large | 534.2 | 534.2 | 0 | 0 | 1348.7 | 0 | 0 | Finished |
| F024 | Red Hawk Farming Co GP | A-10109 | A-10109; A-13311 | 2 | Medium | Lakebed | Lakebed Medium | 69.2 | 0 | 69.2 | 0 | 0 | 129.5 | 0 | No contact |
| F025 | Canyon Mouth Orchards Inc | A-10111 | A-10111 | 1 | Medium | Fan | Fan Medium | 135.2 | 135.2 | 0 | 0 | 245.7 | 0 | 0 | No contact |
| F026 | Breckenridge Acres | A-10826 | A-10826; A-10114; A-10237; A-11824 | 4 | Large | Lakebed | Lakebed Large | 1217.3 | 0 | 1217.3 | 0 | 0 | 4280.9 | 0 | Finished |
| F027 | Horned Lark Family Farm | A-12369 | A-12369; A-10115; A-10961; A-12026 | 4 | Large | Lakebed | Lakebed Large | 982 | 301.9 | 680.1 | 0 | 738.8 | 2202.1 | 0 | Finished |
| F028 | Las Moras Orchards | A-10116 | A-10116 | 1 | Small | Lakebed | Lakebed Small | 29.2 | 0 | 29.2 | 0 | 0 | 63.5 | 0 | Not drawn |
| F029 | Blue Oak Ranch | A-10117 | A-10117 | 1 | Small | Fan | Fan Small | 22.4 | 22.4 | 0 | 0 | 64.3 | 0 | 0 | Not drawn |
| F030 | Harvest Moon Citrus | A-10118 | A-10118 | 1 | Small | Fan | Fan Small | 17.9 | 17.9 | 0 | 0 | 52.6 | 0 | 0 | Not drawn |
| F031 | Grapevine Ag LLC | A-10120 | A-10120 | 1 | Small | Lakebed | Lakebed Small | 20.9 | 0 | 20.9 | 0 | 0 | 33.4 | 0 | Not drawn |
| F032 | Broken Wheel Ag LLC | A-10122 | A-10122 | 1 | Small | Fan | Fan Small | 21.5 | 21.5 | 0 | 0 | 29.3 | 0 | 0 | Not drawn |
| F033 | Coyote Flat Acres | A-10125 | A-10125; A-13824; A-14153 | 3 | Medium | Lakebed | Lakebed Medium | 82.3 | 0 | 82.3 | 0 | 0 | 165.2 | 0 | Not drawn |
| F034 | Old River Family Farm GP | A-12661 | A-12661; A-10129; A-10202 | 3 | Medium | Bench | Bench Medium | 205.9 | 0 | 0 | 205.9 | 0 | 0 | 540.1 | Not drawn |
| F035 | Malaga Farming Co South | A-10135 | A-10135; A-11500 | 2 | Medium | Lakebed | Lakebed Medium | 184.7 | 0 | 184.7 | 0 | 0 | 556 | 0 | Not drawn |
| F036 | Vineland Farms | A-12328 | A-12328; A-10148; A-10863 | 3 | Large | Lakebed | Lakebed Large | 573.9 | 0 | 573.9 | 0 | 0 | 1719.8 | 0 | No contact |
| F037 | Sunup Growers | A-10151 | A-10151 | 1 | Small | Lakebed | Lakebed Small | 45.7 | 0 | 45.7 | 0 | 0 | 108 | 0 | Not drawn |
| F038 | Eastside Orchards Inc | A-10152 | A-10152 | 1 | Small | Fan | Fan Small | 18.8 | 18.8 | 0 | 0 | 57.7 | 0 | 0 | Partial, not usable |
| F039 | Las Moras Ranch LP | A-10154 | A-10154; A-13526 | 2 | Medium | Fan | Fan Medium | 103.8 | 103.8 | 0 | 0 | 384.4 | 0 | 0 | Not drawn |
| F040 | Blue Oak Produce GP | A-10157 | A-10157 | 1 | Small | Fan | Fan Small | 46.1 | 46.1 | 0 | 0 | 137.6 | 0 | 0 | No contact |
| F041 | Hilltop Nut Co LLC | A-14453 | A-14453; A-10160; A-12174 | 3 | Large | Lakebed | Lakebed Large | 1095.7 | 0 | 1095.7 | 0 | 0 | 2883.4 | 0 | Finished |
| F042 | Section Nine Acres LLC | A-10161 | A-10161; A-10966; A-14016; A-14772 | 4 | Large | Lakebed | Lakebed Large | 1000.3 | 183.6 | 816.7 | 0 | 559.3 | 2080.1 | 0 | No contact |
| F043 | El Rincon Farming Co Inc | A-10169 | A-10169 | 1 | Small | Fan | Fan Small | 40.4 | 40.4 | 0 | 0 | 58.9 | 0 | 0 | Not drawn |
| F044 | Kern Island Produce LLC | A-14506 | A-14506; A-10175; A-10337; A-11520; A-13958 | 5 | Large | Fan | Fan Large | 965.3 | 965.3 | 0 | 0 | 2385.3 | 0 | 0 | Finished |
| F045 | Blackburn Ag LLC | A-11610 | A-11610; A-10177; A-12308; A-13905 | 4 | Large | Fan | Fan Large | 837.6 | 837.6 | 0 | 0 | 2573.8 | 0 | 0 | No contact |
| F046 | Fairfax Acres LLC | A-14809 | A-14809; A-10178; A-12490; A-13492; A-14257; A-14297 | 6 | Large | Lakebed | Lakebed Large | 1605.1 | 244.6 | 1360.5 | 0 | 755.5 | 3135.3 | 0 | Finished |
| F047 | Horned Lark Farming Partners LP | A-10869 | A-10869; A-10183; A-10347; A-13466; A-13586; A-13818 | 6 | Large | Lakebed | Lakebed Large | 4615.2 | 0 | 4615.2 | 0 | 0 | 12788.4 | 0 | Finished |
| F048 | Burrowing Owl Produce Inc | A-10189 | A-10189; A-10623; A-11775; A-12632 | 4 | Large | Lakebed | Lakebed Large | 653.7 | 159.6 | 494.1 | 0 | 420.7 | 1008.8 | 0 | Finished |
| F049 | Juniper Produce LP | A-10383 | A-10383; A-10192 | 2 | Small | Fan | Fan Small | 17.4 | 17.4 | 0 | 0 | 39.7 | 0 | 0 | Not drawn |
| F050 | Deep Well Acres | A-10193 | A-10193 | 1 | Small | Lakebed | Lakebed Small | 23.2 | 0 | 23.2 | 0 | 0 | 39 | 0 | Finished |
| F051 | Tumbleweed Acres LLC | A-10194 | A-10194 | 1 | Medium | Fan | Fan Medium | 148.9 | 148.9 | 0 | 0 | 386.5 | 0 | 0 | Finished |
| F052 | Saltbush Acres Inc | A-10205 | A-10205 | 1 | Small | Fan | Fan Small | 35.8 | 35.8 | 0 | 0 | 101.3 | 0 | 0 | Not drawn |
| F053 | Campo Verde Family Farm LP | A-10207 | A-10207; A-12839 | 2 | Large | Lakebed | Lakebed Large | 605.1 | 0 | 605.1 | 0 | 0 | 963 | 0 | Finished |
| F054 | Old River Citrus LP | A-10208 | A-10208; A-10682; A-14185; A-14239 | 4 | Large | Lakebed | Lakebed Large | 974.9 | 0 | 974.9 | 0 | 0 | 1768.1 | 0 | Refused |
| F055 | Buen Dia Orchards Inc | A-10219 | A-10219; A-13968 | 2 | Small | Fan | Fan Small | 40 | 40 | 0 | 0 | 102.8 | 0 | 0 | Not drawn |
| F056 | Santa Rosa Vineyards GP | A-10220 | A-10220; A-12418; A-12473; A-13467; A-13823 | 5 | Large | Fan | Fan Large | 2489.6 | 2489.6 | 0 | 0 | 4845.8 | 0 | 0 | Refused |
| F057 | Roadrunner Orchards LP | A-14813 | A-14813; A-10222; A-12777 | 3 | Large | Lakebed | Lakebed Large | 651.8 | 0 | 651.8 | 0 | 0 | 1083 | 0 | Finished |

… (777 more rows and more columns in the original file)

**Sheet: Accounts**

| Which farm each account belongs to |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Active AG accounts, 8 September 2026 roster. Phone and operator ID are as used to join accounts, after the changes from the 14 September email. |   |   |   |   |   |   |   |
| Account | Name on account | Farm no. | Farm | Phone used | Phone on roster, if different | Operator ID used | Irrigated acres 2026 |
| A-10013 | Blue Oak Land &amp; Cattle LLC | F001 | Blue Oak Land &amp; Cattle LLC | 661-555-8619 |   | 15-26-1503024 | 3.4 |
| A-10021 | Daybreak Produce | F002 | Daybreak Produce | 661-555-5223 |   | 15-26-1500996 | 652.2 |
| A-10024 | Mile Square Ag Block 9 | F003 | Mile Square Ag LLC | 661-555-2221 |   | 15-26-1504875 | 74.9 |
| A-10027 | Pleito Farms LLC | F004 | Pleito Farms LLC | 661-555-4131 |   | 15-26-1505102 | 161.2 |
| A-10029 | First Light Vineyards GP | F005 | First Light Vineyards GP | 661-555-2332 |   | 15-26-1502640 | 20.9 |
| A-10031 | High Noon Land &amp; Cattle LLC | F006 | High Noon Land &amp; Cattle LLC | 661-555-3663 |   | 15-26-1509198 | 20.7 |
| A-10037 | Buen Dia Citrus LP | F007 | Buen Dia Citrus LP | 661-555-6490 |   | 15-26-1508112 | 306.8 |
| A-10040 | Southfork Citrus GP | F008 | Southfork Citrus GP | 661-555-6423 |   | 15-26-1507333 | 5.8 |
| A-10043 | Siphon Farms Inc | F009 | Siphon Farms Inc | 661-555-4430 |   | 15-26-1505912 | 9.1 |
| A-10045 | Buen Dia Vineyards GP | F010 | Buen Dia Vineyards GP | 661-555-8718 |   | 15-26-1507073 | 272 |
| A-10047 | Jackrabbit Ag Trust | F011 | Jackrabbit Ag LP | 661-555-6385 |   | 15-26-1508768 | 120.3 |
| A-10048 | Jackrabbit Ag LP | F011 | Jackrabbit Ag LP | 661-555-6385 |   | 15-26-1508768 | 249.9 |
| A-10049 | Tres Pozos Ranch GP | F012 | Tres Pozos Ranch GP | 661-555-5851 |   | 15-26-1504974 | 25.8 |
| A-10053 | White Egret Produce LP | F013 | White Egret Produce LP | 661-555-8957 |   | 15-26-1505009 | 30 |
| A-10065 | Siphon Acres LP | F014 | Breckenridge Nut Co LP | 661-555-9806 |   | 15-26-1502045 | 107.2 |
| A-10066 | Caliente Ranch Block 9 | F015 | Caliente Ranch Inc | 661-555-3262 |   | 15-26-1503247 | 475.4 |
| A-10069 | Twin Standpipe Farming Co LLC | F016 | Twin Standpipe Farming Co LLC | 661-555-5393 |   | 15-26-1505736 | 207.7 |
| A-10073 | Long Furrow Orchards GP | F017 | Long Furrow Orchards GP | 661-555-2532 |   | 15-26-1509095 | 138.1 |
| A-10077 | Sycamore Vineyards LLC | F018 | Sycamore Vineyards LLC | 661-555-8281 |   | 15-26-1505997 | 13.1 |
| A-10079 | Redbank Vineyards | F019 | Redbank Vineyards | 661-555-3197 |   | 15-26-1500784 | 11.3 |
| A-10082 | Tres Pozos Produce LLC | F020 | Luz del Valle Orchards GP | 661-555-4033 |   |   | 31.9 |
| A-10085 | Saltbush Land &amp; Cattle | F021 | Saltbush Land &amp; Cattle | 661-555-1828 |   | 15-26-1507055 | 12.1 |
| A-10090 | Arroyo Seco Ranch Inc | F022 | Arroyo Seco Ranch Inc | 661-555-7574 |   | 15-26-1507734 | 21 |
| A-10094 | La Cuesta Farms South | F023 | La Cuesta Farms LLC | 661-555-8804 |   | 15-26-1506183 | 40.2 |
| A-10109 | Red Hawk Farming Co GP | F024 | Red Hawk Farming Co GP | 661-555-4745 |   | 15-26-1503561 | 41.6 |
| A-10111 | Canyon Mouth Orchards Inc | F025 | Canyon Mouth Orchards Inc | 661-555-4277 |   | 15-26-1505869 | 135.2 |
| A-10114 | Tierra Baja Nut Co GP | F026 | Breckenridge Acres | 661-555-4242 |   | 15-26-1502192 | 199.3 |
| A-10115 | Agua Honda Land &amp; Cattle | F027 | Horned Lark Family Farm | 661-555-6861 |   | 15-26-1506834 | 236.8 |
| A-10116 | Las Moras Orchards | F028 | Las Moras Orchards | 661-555-5470 |   | 15-26-1505573 | 29.2 |
| A-10117 | Blue Oak Ranch | F029 | Blue Oak Ranch | 661-555-6874 | 661-555-7100 | 15-26-1502482 | 22.4 |
| A-10118 | Harvest Moon Citrus | F030 | Harvest Moon Citrus | 661-555-1799 |   |   | 17.9 |
| A-10120 | Grapevine Ag LLC | F031 | Grapevine Ag LLC | 661-555-6008 |   | 15-26-1505766 | 20.9 |
| A-10122 | Broken Wheel Ag LLC | F032 | Broken Wheel Ag LLC | 661-555-3311 |   | 15-26-1505930 | 21.5 |
| A-10125 | Coyote Flat Acres | F033 | Coyote Flat Acres | 661-555-1297 |   | 15-26-1504054 | 37.6 |
| A-10129 | Valley Oak Ag | F034 | Old River Family Farm GP | 661-555-6666 |   | 15-26-1507811 | 67 |
| A-10135 | Malaga Farming Co South | F035 | Malaga Farming Co South | 661-555-8746 |   | 15-26-1504255 | 132.9 |
| A-10148 | Sunup Nut Co LLC | F036 | Vineland Farms | 661-555-9548 |   | 15-26-1505195 | 136.1 |
| A-10151 | Sunup Growers | F037 | Sunup Growers | 661-555-2384 |   | 15-26-1506966 | 45.7 |
| A-10152 | Eastside Orchards Inc | F038 | Eastside Orchards Inc | 661-555-8572 |   | 15-26-1502059 | 18.8 |
| A-10154 | Las Moras Ranch LP | F039 | Las Moras Ranch LP | 661-555-1536 |   | 15-26-1504945 | 62.9 |
| A-10157 | Blue Oak Produce GP | F040 | Blue Oak Produce GP | 661-555-7924 |   | 15-26-1500340 | 46.1 |
| A-10160 | Wheelock Nut Co Inc | F041 | Hilltop Nut Co LLC | 661-555-1327 |   |   | 432.9 |
| A-10161 | Section Nine Acres LLC | F042 | Section Nine Acres LLC | 661-555-2931 |   | 15-26-1508064 | 224.5 |
| A-10169 | El Rincon Farming Co Inc | F043 | El Rincon Farming Co Inc | 661-555-4786 |   | 15-26-1505947 | 40.4 |
| A-10175 | Kern Island Produce Trust | F044 | Kern Island Produce LLC | 661-555-4906 |   | 15-26-1501968 | 99.6 |
| A-10177 | Blackburn Ag No. 2 | F045 | Blackburn Ag LLC | 661-555-7418 |   | 15-26-1508341 | 201.8 |
| A-10178 | Pleito Acres | F046 | Fairfax Acres LLC | 661-555-2727 |   | 15-26-1508463 | 301.2 |
| A-10182 | Hilltop Land &amp; Cattle LLC | F020 | Luz del Valle Orchards GP | 661-555-4033 |   | 15-26-1507346 | 155.2 |
| A-10183 | Horned Lark Farming Partners South | F047 | Horned Lark Farming Partners LP | 661-555-5776 |   |   | 764.9 |
| A-10189 | Burrowing Owl Produce Inc | F048 | Burrowing Owl Produce Inc | 661-555-1032 |   | 15-26-1506237 | 235.9 |
| A-10192 | Juniper Produce North | F049 | Juniper Produce LP | 661-555-7343 |   | 15-26-1504808 | 7.4 |
| A-10193 | Deep Well Acres | F050 | Deep Well Acres | 661-555-1023 |   | 15-26-1504355 | 23.2 |
| A-10194 | Tumbleweed Acres LLC | F051 | Tumbleweed Acres LLC | 661-555-7041 |   |   | 148.9 |
| A-10202 | Valley Oak Ag II | F034 | Old River Family Farm GP | 661-555-6666 |   | 15-26-1507811 | 53.2 |
| A-10205 | Saltbush Acres Inc | F052 | Saltbush Acres Inc | 661-555-9153 |   | 15-26-1501983 | 35.8 |
| A-10207 | Campo Verde Family Farm LP | F053 | Campo Verde Family Farm LP | 661-555-3222 |   | 15-26-1503584 | 304.8 |
| A-10208 | Old River Citrus LP | F054 | Old River Citrus LP | 661-555-4108 |   | 15-26-1506760 | 257.7 |

… (1,266 more rows in the original file)

**Sheet: Changes**

| Changes made before the draw, and farms left out |   |   |
|---|---|---|
| Brenda's email, 14 September | What was done | Where that leaves it |
| 1. Fairfax Acres took over A-13492 and A-12490 | Joined to the Fairfax farm (now six accounts, 1,605 acres). Old phone dropped. | F046, Lakebed Large. Drawn. Finished last year, but the rest period does not apply to Large farms. |
| 2. Mile Square Land &amp; Cattle split on 1 August | Two farms. Daughter: A-13815 and A-14737, 529 acres, phone 661-555-5185. Father: A-12071, A-11450 and A-11188, 793 acres. The old operator ID and phone are no longer used to link her accounts to his. | Daughter: F687, Fan Large. Drawn. Father: F269, Fan Large. Not drawn. Both are Large in their own right. |
| 3. Poppy Hill Produce: solar lease, nothing irrigated | Off the list. The parcel file also shows no irrigated acres in 2026. | Not on the list of 834. |
| 4. Breckenridge Farming Partners (A-13996) sold to Buena Vista Produce | Joined to Buena Vista Produce (three accounts, 234 acres). | F145, Fan Medium. Resting: finished last year. |
| 5. Blue Oak Ranch, new phone | 661-555-6874 used. | F029, Fan Small. Not drawn. |
| 6. Redbank Nut Co, new phone | 661-555-9684 used. | F756, Fan Medium. Not drawn. |
| 7. Malaga Nut Co, name change coming | Nothing changed. The same people and phone, so the same farm. The new name can go in when we have it. | F488, Fan Medium. Not drawn. |
| From 1,323 accounts to 734 farms we may ask |   |   |
| Step | Farms | Reason |
| Farms under one manager, from 1,323 active AG accounts | 849 | Last year there were 852 on the list. Since then 19 have closed all their accounts and 17 are new. The September email nets to one fewer. |
| Less: no irrigated acres in 2026 | -15 | Trees pulled, ground fallow or leased for solar. Same rule as 2025. Poppy Hill Produce is one of these. |
| Farms on the list | 834 |   |
| Less: contact does not run a farm there | -8 | Told us so last year and nothing has changed on the roster. They cannot answer. Their ground stays in the crop water totals. |
| Farms counted in the weights | 826 |   |
| Less: finished the 2025 survey, under 480 acres | -92 | Resolution 2025-11, section 2: 24 months. They come free between October and December 2027. The others in their group stand for them. |
| Farms we may ask | 734 |   |
| The eight whose contact does not run a farm there |   |   |
| Brenda: if you know who farms the ground under the two Large ones, tell Emily. If that manager is already on the list, the accounts belong with that farm. |   |   |
| Farm | Accounts and group | What we were told in 2025 |
| F382  Sunup Acres LLC | A-14798; A-11781; A-11988. Lakebed Large, 1,745 irrigated acres. | Contact is a landlord, does not run the ground |
| F283  Chaparral Family Farm Inc | A-12186; A-11265; A-13675; A-14606. Fan Large, 612 irrigated acres. | Contact is a landlord, does not run the ground |
| F774  Las Moras Farms LP | A-14502. Lakebed Medium, 162 irrigated acres. | Contact is a landlord, does not run the ground |
| F326  Evening Star Orchards LLC | A-11452. Fan Medium, 138 irrigated acres. | Contact is a landlord, does not run the ground |
| F128  Larkspur Family Farm Inc | A-10497. Fan Small, 44 irrigated acres. | Horse pasture for own animals, not a farm |
| F408  Wheelock Farms LLC | A-13925; A-11919. Fan Small, 37 irrigated acres. | Lawn and windbreak, no crop |
| F777  Pelican Vineyards LP | A-14518. Bench Small, 28 irrigated acres. | Lawn and windbreak, no crop |
| F775  Bear Mountain Farms | A-14507. Fan Small, 16 irrigated acres. | Leased out, contact does not run it |

**Sheet: Committee**

| Grower Advisory Committee: where each of the nine stands |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| For Ruth and staff. Please do not pass this on, including to the Chair: it shows who is being surveyed and who answered last year. |   |   |   |   |   |   |
| Name on Keith's list | Account | Farm no. | Group | All accounts under that manager | Last year | This year |
| San Emidio Family Farm | A-14668 | F467 | Fan Large | A-14668; A-12335; A-13669; A-13851 | Finished | On the field list, by the draw |
| Tres Pozos Farms | A-11578 | F349 | Lakebed Large | A-11578; A-14277 | Finished | Not drawn |
| Old River Citrus | A-10208 | F054 | Lakebed Large | A-10208; A-10682; A-14185; A-14239 | Refused | Not drawn |
| Buena Vista Ag | A-10720 | F102 | Bench Large | A-10720; A-10420; A-10764; A-12078 | Finished | On the field list, by the draw |
| Walker Basin Farming Partners | A-11155 | F180 | Fan Medium | A-11155; A-10781 | Finished | Resting until 2 Dec 2027 |
| Weedpatch Farming Partners | A-14269 | F673 | Lakebed Medium | A-13720; A-14269 | Not drawn | On the field list, by the draw |
| Bear Mountain Acres | A-11178 | F268 | Bench Medium | A-11178; A-14248 | Not drawn | On the field list, by the draw |
| Tres Pozos Citrus | A-14316 | F668 | Fan Small | A-14316; A-13697 | Finished | Resting until 11 Nov 2027 |
| Panama Produce | A-13972 | F712 | Lakebed Small | A-13972 | Not drawn | On the field list, by the draw |
| The same draw was used for these nine as for everyone else. None was added or moved. |   |   |   |   |   |   |
| Three were not drawn last year. That matches the three who told Keith they never got a survey. It was the draw, not the mail. |   |   |   |   |   |   |
| Do not add the two resting farms or the two that were not drawn. The memo suggests how the committee can be heard instead. |   |   |   |   |   |   |

## 2026\_grower\_survey\_memo.docx

[Open the file](output/2026_grower_survey_memo.docx) · Word document, 41 KB

**COTTONWOOD FAN GROUNDWATER AUTHORITY**

**Memo**

**To** Ruth Moretti, General Manager

**Copy** William Ferguson, PG, Buena Sierra Hydrologic

**From** Emily Simpson

**Date** 25 September 2026

**Subject** Which farms we survey this fall

The list is ready: 394 farms, at an expected cost of about \$30,500 of the \$32,000 we have for field work. If farms answer as they did last year, about 175 will finish. That should meet nine of William’s ten margins.

**The one we can’t get is the Bench’s own idling figure.** William asked for ±10 points and I expect about ±14. The Bench has too few farms, so more money would not fix it. Also, this plan **does not survey every big grower**. I need your answer on that and four other points (last section) by Wednesday, September 30, so Brenda can get packets out for October 12.

#### What we will and won’t get

| **Figure**                            | **Reported for**       | **Margin asked** | **Margin expected** |
|---------------------------------------|------------------------|------------------|---------------------|
| Total pumping                         | Whole Authority        | ±5%              | ±3.5%               |
| Total pumping                         | Fan / Lakebed / Bench  | ±10% each        | ±5% / ±6% / ±7%     |
| Share that would enroll in idling     | Small / Medium / Large | ±10 points each  | ±9.5 points each    |
| Share that would enroll in idling     | Fan / Lakebed          | ±10 points each  | ±9 points each      |
| **Share that would enroll in idling** | **Bench**              | **±10 points**   | **±14 points**      |

The idling margins have little slack. If one farm in ten fewer answers than last year, they slip to just over ±10 in places. The reserve described below is for that.

**The Bench.** It has 62 farms. Seven are resting after last year’s survey, so we will ask all of the other 55. At last year’s answer rate about 23 finish, and ±10 takes about 34. What I would do instead:

- Add last year’s answers from the seven resting farms. They were asked the same question. That brings it to about ±12, and we would say in the report that those answers are a year old.

- Use leftover money for farm stops at small Bench farms that have not answered. Five more answers than I expect would bring it to about ±10.

- Show the Board the Bench figure with its margin beside it.

#### Why not all the big growers again?

The big growers (480 acres and up) account for about 70% of crop water use, so last year the pumping total depended on reaching them all. This year William’s file gives crop water use for every farm. The survey only has to tell us how much is pumped for each acre-foot the crops use, and that is fairly steady from farm to farm within an area. Drawing 71 of the 107 is enough.

Doing all 107 would cost about \$20,300. Even with the rest of the money spread as well as I can, the idling figures for Small, Medium, Fan and Lakebed would all miss, at ±11 to ±12 points. Adding the other 36 to this plan instead would bring it to about \$37,300, which is \$5,300 more than we have.

#### How the farms were chosen

*William, this section and the next are written for you to lift.*

A farm here means all the ground under one day-to-day manager, however many accounts it is billed through. Accounts were joined if they shared an irrigation contact phone or an operator ID number, the same rule as in 2025. The Authority’s 1,323 active agricultural accounts make up 834 farms with irrigated ground in 2026. Eight were set aside because the contact said last year that they do not run a farm there. The other 826 were sorted into nine groups by size (Small under 60 irrigated acres, Medium 60 up to 480, Large 480 and over) and by the management area holding most of their acres.

Small and Medium farms that finished the 2025 survey may not be asked again for 24 months (Resolution 2025-11). There are 92. They still count in the totals, and the other farms in their group stand for them. From the 734 that can be asked, farms were drawn at random within each group. On the Bench, every farm that can be asked is included. No farm was added or removed by hand.

| **Farms drawn, of farms in the group** | **Small**      | **Medium**     | **Large**     | **All**        |
|----------------------------------------|----------------|----------------|---------------|----------------|
| Fan                                    | 103 of 310     | 61 of 127      | 30 of 47      | 194 of 484     |
| Lakebed                                | 56 of 123      | 54 of 103      | 35 of 54      | 145 of 280     |
| Bench                                  | 38 of 43       | 11 of 13       | 6 of 6        | 55 of 62       |
| **All**                                | **197 of 476** | **126 of 243** | **71 of 107** | **394 of 826** |

These are about the smallest numbers that meet the margins, plus a little slack. Each farm carries a weight: the number of farms in its group divided by the number drawn. After field work the weights are raised to cover farms that did not answer. The random numbers are on file and the draw can be repeated exactly.

#### How the margins were worked out

All margins are at 90% confidence and are based on the farms expected to finish, not the farms drawn. The 2025 rates were used: 36% of Small, 48% of Medium and 63% of Large. They allow for how the farms were spread over the groups and for surveying a large part of some groups. The idling shares assume an even split, which is the most cautious case. For a share, the margin is 1.645 times the square root of a sum. Each group adds (its part of all the farms)² × 0.25 ÷ (farms finishing) × (1 − farms finishing ÷ farms in the group).

Pumping for each area will be the acre-feet pumped per acre-foot of satellite crop water use among the surveyed farms, multiplied by crop water use for the whole area. The three areas add to the Authority total. The margin depends on how much that ratio varies between farms. In the 2025 answers it varied by about 21% of its average in the Fan, 20% in the Lakebed and 17% on the Bench. On last year’s own data this method gives about ±3% for the Authority, against ±8% as it was done then. Without the crop water file, this year’s list would give about ±11%.

The margins cover only the chance of which farms are drawn and answer. They do not cover farms that stay silent being different from those that answer, growers’ rounding, or errors in the crop water file. The Bench pumping margin rests on only 13 farms’ answers from 2025, so it is the least certain.

#### What it costs

|                    | **Small**   | **Medium**  | **Large**    | **All**      |
|--------------------|-------------|-------------|--------------|--------------|
| Farms drawn        | 197         | 126         | 71           | 394          |
| Expected to finish | 71          | 60          | 45           | 175          |
| **Expected cost**  | **\$7,200** | **\$9,900** | **\$13,500** | **\$30,500** |

That leaves about \$1,500. If more farms answer than last year, the cost goes up. I put the chance of passing \$32,000 at about 3 in 100, if answer rates are like last year’s. If we were heading there, we would do the remaining Large interviews by phone rather than in person.

#### Backups

I can’t give Brenda backups to swap in one at a time. Swapping fills the survey with people who are easy to reach, and the weights stop being right. A farm that doesn’t pick up stays on the list and gets all its calls. Instead there are 50 farms in reserve, drawn the same way. On November 6 I will check the count. If a size group is falling short and the money is there, we release that group’s whole reserve and work every farm in it fully.

#### The Grower Advisory Committee

Keith asked for all nine members to be in. I have not added anyone. Three were not drawn last year, which is why they heard nothing; only about a third of small and medium farms were. The nine went through this year’s draw on the same terms as everyone else, including the 24-month rest. A member added by hand could speak only for his or her own farm, so it would not help the numbers. I have not said here who was drawn, because the Resolution keeps survey lists with staff.

They should still be heard. I suggest we take the survey questions to one of their fall meetings and bring their views on idling to the Board in February, next to the survey results but not mixed in.

#### What I need you to decide

1.  **Big growers.** Survey 71 of the 107, not all of them. I recommend yes.

2.  **The Bench.** Accept about ±12 to ±14 points, and add last year’s seven answers. I recommend yes, if William agrees.

3.  **The 24-month rest.** You could waive it for those seven Bench farms. I recommend against it. Even if all seven answered again we would only reach ±11, and growers were promised the rest. If we survey again next fall, this year’s finishers will be resting too, and few small and medium Bench farms will be left to ask.

4.  **The committee.** Give them a meeting on the survey rather than places in it. If you agree, please let Keith know.

5.  **The last \$1,500.** Let me spend it after November 6 on the reserve or on Bench farm stops, never past \$32,000.

William, please confirm two things: that the pumping totals can be built on your crop water file, and that we will have final figures through September before the analysis starts in January.
