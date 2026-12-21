# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GRWD\_2025\_Bill\_Rerun.xlsx

[Open the file](output/GRWD_2025_Bill_Rerun.xlsx) · Excel workbook, 451 KB

**Sheet: Summary**

| 2025 bills, rerun through TapLedger |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Germantown Ridge Water District. All 2,544 bills sent in 2025, priced again with the District plan set-up in the load workbook. |   |   |   |   |   |   |
| What it shows |   |   |   |   |   |   |
| TapLedger matches the rate resolution on all but 11 bills. Those 11 are short move-in or move-out bills, and a hand adjustment fixes each one ("Short bills" sheet). |   |   |   |   |   |   |
| The old Access program did not match the resolution on about half the bills. It made four mistakes, listed below. They are in the old program, not in TapLedger. |   |   |   |   |   |   |
| So bills will change. All 48 services with gallon meters go up. Of the rest, 174 go down, more than half of them by about \$5 a year, and 201 stay the same. |   |   |   |   |   |   |
| The year in dollars |   |   |   |   |   |   |
|   | Dollars | Compared with what we billed |   |   |   |   |
| What we billed | 502144 |   |   |   |   |   |
| What TapLedger would bill on its own | 505411 | 3266.72 |   |   |   |   |
| Hand adjustments on 11 short bills | 128.18 |   |   |   |   |   |
| What the resolution says | 505539 | 3394.9 |   |   |   |   |
| Why they differ |   |   |   |   |   |   |
| Cause | Bills | Dollars over the year | What went wrong |   |   |   |
| Gallon meters | 282 | 7551.95 | The old program dropped three digits and called 1,000 gallons one ccf. One ccf is 748 gallons, so about a quarter of the water went unbilled. |   |   |   |
| Homes with a second dwelling | 51 | -947.42 | These 13 homes pay two reservoir charges but were never given the wider price blocks that go with two dwellings. |   |   |   |
| Pumping for customers outside the District | 233 | -1313.84 | The old program charged pumping at 1.5 times. Section 6 raises only the service and volume charges. |   |   |   |
| City fee | 888 | -1895.79 | The 5 percent was also taken on the reservoir charge. Section 8 says it is not. |   |   |   |
| Short bills (TapLedger, not the old program) | 11 | -128.18 | The District plan does not shrink the price blocks on a bill under 50 days. The old program did. |   |   |   |
| All causes (equals TapLedger less billed) |   | 3266.72 |   |   |   |   |
| A bill can have more than one cause, so the bill counts overlap. Each cause includes the City fee that goes with it. |   |   |   |   |   |   |
| How the bills compare |   |   |   |   |   |   |
|   | Bills |   |   |   |   |   |
| All three the same | 1225 |   |   |   |   |   |
| TapLedger matches the resolution, the old bill did not | 1308 |   |   |   |   |   |
| TapLedger does not match the resolution (short bills) | 11 |   |   |   |   |   |
| All bills | 2544 |   |   |   |   |   |
| Who would have paid more or less for the year, after hand adjustments |   |   |   |   |   |   |
|   | Services | Change for the year, all together | Largest change for one service |   |   |   |
| Up (all have gallon meters) | 48 | 7226.08 | 862.2 |   |   |   |
| Down | 174 | -3831.18 | -274.32 |   |   |   |
| No change | 201 |   |   |   |   |   |
| All services | 423 | 3394.9 |   |   |   |   |
| By reading cycle |   |   |   |   |   |   |
| Cycle | Bills | We billed | TapLedger would bill | Resolution says | TapLedger less billed | TapLedger less resolution |
| February 2025 | 421 | 69156.1 | 69575.1 | 69575.1 | 419.08 | 0 |
| April 2025 | 422 | 69971.7 | 70396.5 | 70396.5 | 424.75 | 0 |
| June 2025 | 424 | 79146.8 | 79629.8 | 79629.8 | 483.06 | 0 |
| August 2025 | 426 | 113730 | 114462 | 114567 | 731.83 | -105.21 |
| October 2025 | 426 | 99765.4 | 100513 | 100528 | 747.38 | -15.66 |
| December 2025 | 425 | 70374.3 | 70834.9 | 70842.2 | 460.62 | -7.31 |
| Year | 2544 | 502144 | 505411 | 505539 | 3266.72 | -128.18 |
| The other sheets |   |   |   |   |   |   |
| Bills | One row for each bill, with the reason. The 11 that need an adjustment are yellow. Line-by-line detail is to the right. |   |   |   |   |   |
| By service | The year for each address, biggest increase first. Use it when someone calls. |   |   |   |   |   |
| Short bills | The 11 adjustments, and a calculator for new ones. |   |   |   |   |   |
| Gallon meters | The 48 meters, and the conversion to use before each import. |   |   |   |   |   |
| Set-up notes | The rate codes in plain words, and everything assumed. |   |   |   |   |   |

**Sheet: Bills**

| The bill |   |   |   |   |   |   |   | Usage |   | Totals, \$ |   |   |   |   | Reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bill no. | Cycle | Account | From | To | Days | Kind of bill | Kind of service | Usage billed (ccf) | Usage, TapLedger and resolution (ccf) | We billed | TapLedger would bill | Resolution says | TapLedger less billed | TapLedger less resolution | Why they are not the same |
| 48211 | 2025-02 | 1007-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 5 | 5 | 74.08 | 73.22 | 73.22 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48212 | 2025-02 | 1045-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 5 | 5 | 74.08 | 73.22 | 73.22 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48213 | 2025-02 | 1074-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 12 | 12 | 99.21 | 98.35 | 98.35 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48214 | 2025-02 | 1098-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 8 | 8 | 100.18 | 99.32 | 99.32 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48215 | 2025-02 | 1079-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 9 | 9 | 88.44 | 87.58 | 87.58 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48216 | 2025-02 | 1139-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 11 | 11 | 95.62 | 94.76 | 94.76 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48217 | 2025-02 | 1158-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Multi-family, 4 units | 27 | 27 | 255.4 | 251.95 | 251.95 | -3.45 | 0 | City fee was taken on the reservoir charge (-\$3.45). |
| 48218 | 2025-02 | 1044-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 7 | 7 | 81.26 | 80.4 | 80.4 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48219 | 2025-02 | 1076-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 8 | 8 | 84.85 | 83.99 | 83.99 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48220 | 2025-02 | 1067-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 8 | 8 | 84.85 | 83.99 | 83.99 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48221 | 2025-02 | 1018-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 11 | 11 | 95.62 | 94.76 | 94.76 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48222 | 2025-02 | 1003-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 21 | 21 | 147.98 | 147.11 | 147.11 | -0.87 | 0 | City fee was taken on the reservoir charge (-\$0.87). |
| 48223 | 2025-02 | 1126-03 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 9 | 9 | 84.23 | 84.23 | 84.23 | 0 | 0 |   |
| 48224 | 2025-02 | 1143-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 15 | 15 | 115.47 | 114.61 | 114.61 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48225 | 2025-02 | 1061-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House + 2nd dwelling | 10 | 10 | 125.48 | 123.75 | 123.75 | -1.73 | 0 | City fee was taken on the reservoir charge (-\$1.73). |
| 48226 | 2025-02 | 1049-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Non-residential | 11 | 11 | 130.29 | 129 | 129 | -1.29 | 0 | City fee was taken on the reservoir charge (-\$1.29). |
| 48227 | 2025-02 | 1146-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 9 | 9 | 88.44 | 87.58 | 87.58 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48228 | 2025-02 | 1100-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 4 | 4 | 70.49 | 69.62 | 69.62 | -0.87 | 0 | City fee was taken on the reservoir charge (-\$0.87). |
| 48229 | 2025-02 | 1155-01 | 12/30/2024 | 01/08/2025 | 9 | Closing | House | 1 | 1 | 9.29 | 9.29 | 9.29 | 0 | 0 |   |
| 48230 | 2025-02 | 1155-02 | 01/08/2025 | 02/25/2025 | 48 | Opening | House | 5 | 5 | 66.48 | 65.61 | 65.61 | -0.87 | 0 | City fee was taken on the reservoir charge (-\$0.87). |
| 48231 | 2025-02 | 1071-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Irrigation | 0 | 0 | 131.28 | 129.13 | 129.13 | -2.15 | 0 | City fee was taken on the reservoir charge (-\$2.15). |
| 48232 | 2025-02 | 1046-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 6 | 6 | 77.67 | 76.81 | 76.81 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48233 | 2025-02 | 1121-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 10 | 10 | 92.03 | 91.17 | 91.17 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48234 | 2025-02 | 1147-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House + 2nd dwelling | 15 | 15 | 133.58 | 126.38 | 126.38 | -7.2 | 0 | Two dwellings, but the price blocks were not doubled (-\$5.48). City fee was taken on the reservoir charge (-\$1.72). |
| 48235 | 2025-02 | 1140-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 13 | 13 | 104.63 | 103.77 | 103.77 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48236 | 2025-02 | 1090-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 5 | 5 | 89.41 | 88.55 | 88.55 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48237 | 2025-02 | 1050-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House (assistance) | 14 | 14 | 77.61 | 76.74 | 76.74 | -0.87 | 0 | City fee was taken on the reservoir charge (-\$0.87). |
| 48238 | 2025-02 | 1124-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 5 | 5 | 70.55 | 70.55 | 70.55 | 0 | 0 |   |
| 48239 | 2025-02 | 1068-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 7 | 7 | 91.99 | 91.99 | 91.99 | 0 | 0 |   |
| 48240 | 2025-02 | 1054-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Non-residential | 110 | 110 | 958.44 | 951.54 | 951.54 | -6.9 | 0 | City fee was taken on the reservoir charge (-\$6.90). |
| 48241 | 2025-02 | 1105-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Non-residential | 43 | 43 | 325.88 | 323.72 | 323.72 | -2.16 | 0 | City fee was taken on the reservoir charge (-\$2.16). |
| 48242 | 2025-02 | 1132-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 29 | 29 | 182.21 | 182.21 | 182.21 | 0 | 0 |   |
| 48243 | 2025-02 | 1020-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House (assistance) | 7 | 7 | 56 | 55.13 | 55.13 | -0.87 | 0 | City fee was taken on the reservoir charge (-\$0.87). |
| 48244 | 2025-02 | 1022-04 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 9 | 9 | 84.23 | 84.23 | 84.23 | 0 | 0 |   |
| 48245 | 2025-02 | 1138-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Non-residential | 6 | 6 | 83.28 | 82.41 | 82.41 | -0.87 | 0 | City fee was taken on the reservoir charge (-\$0.87). |
| 48246 | 2025-02 | 1119-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 13 | 13 | 104.63 | 103.77 | 103.77 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48247 | 2025-02 | 1081-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 9 | 9 | 98.83 | 98.83 | 98.83 | 0 | 0 |   |
| 48248 | 2025-02 | 1036-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Multi-family, 12 units | 114 | 114 | 885.13 | 874.78 | 874.78 | -10.35 | 0 | City fee was taken on the reservoir charge (-\$10.35). |
| 48249 | 2025-02 | 1096-03 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 3 | 3 | 63.71 | 63.71 | 63.71 | 0 | 0 |   |
| 48250 | 2025-02 | 1042-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Non-residential | 84 | 84 | 641.09 | 641.09 | 641.09 | 0 | 0 |   |
| 48251 | 2025-02 | 1134-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 4 | 4 | 85.82 | 84.95 | 84.95 | -0.87 | 0 | City fee was taken on the reservoir charge (-\$0.87). |
| 48252 | 2025-02 | 1019-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 10 | 10 | 87.65 | 87.65 | 87.65 | 0 | 0 |   |
| 48253 | 2025-02 | 1013-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 6 | 6 | 77.67 | 76.81 | 76.81 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48254 | 2025-02 | 1011-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | Multi-family, 6 units | 59 | 59 | 484.76 | 479.59 | 479.59 | -5.17 | 0 | City fee was taken on the reservoir charge (-\$5.17). |
| 48255 | 2025-02 | 1078-03 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 9 | 9 | 88.44 | 87.58 | 87.58 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48256 | 2025-02 | 1060-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Non-residential | 23 | 23 | 224.16 | 224.16 | 224.16 | 0 | 0 |   |
| 48257 | 2025-02 | 1152-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House (assistance) | 7 | 7 | 56 | 55.13 | 55.13 | -0.87 | 0 | City fee was taken on the reservoir charge (-\$0.87). |
| 48258 | 2025-02 | 1027-01 | 12/30/2024 | 02/25/2025 | 57 | Regular, estimated | Non-residential | 890 | 890 | 5348.12 | 5326.56 | 5326.56 | -21.56 | 0 | City fee was taken on the reservoir charge (-\$21.56). |
| 48259 | 2025-02 | 1069-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 8 | 8 | 84.85 | 83.99 | 83.99 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48260 | 2025-02 | 1154-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 18 | 18 | 147.05 | 146.19 | 146.19 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48261 | 2025-02 | 1016-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 18 | 18 | 131.72 | 130.86 | 130.86 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48262 | 2025-02 | 1108-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | Multi-family, 8 units | 54 | 54 | 503.03 | 496.13 | 496.13 | -6.9 | 0 | City fee was taken on the reservoir charge (-\$6.90). |
| 48263 | 2025-02 | 1012-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 9 | 9 | 84.23 | 84.23 | 84.23 | 0 | 0 |   |
| 48264 | 2025-02 | 1062-01 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 8 | 8 | 84.85 | 83.99 | 83.99 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48265 | 2025-02 | 1112-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | Non-residential | 87 | 87 | 853.15 | 845.38 | 845.38 | -7.77 | 0 | City fee was taken on the reservoir charge (-\$7.77). |
| 48266 | 2025-02 | 1130-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House | 9 | 9 | 103.77 | 102.91 | 102.91 | -0.86 | 0 | City fee was taken on the reservoir charge (-\$0.86). |
| 48267 | 2025-02 | 1001-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | House + 2nd dwelling | 8 | 8 | 98.06 | 98.06 | 98.06 | 0 | 0 |   |
| 48268 | 2025-02 | 1033-02 | 12/30/2024 | 02/25/2025 | 57 | Regular | Multi-family, 3 units | 20 | 20 | 202.05 | 202.05 | 202.05 | 0 | 0 |   |

… (2,486 more rows and more columns in the original file)

**Sheet: By service**

| What each service address would have paid in 2025, biggest increase first |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row for each of the 423 services. Where a customer moved out during 2025, both accounts are in the row. No names: our file has none. |   |   |   |   |   |   |   |   |   |   |
| Account now | Account closed in 2025 | Service address | Kind of service | Bills in 2025 | We billed | TapLedger, before hand adjustments | Resolution (TapLedger after hand adjustments) | Change for the year | Average change per bill | Why |
| 1324-01 |   | 12469 NW Madrone Pl | Multi-family, 16 units | 6 | 6103.26 | 6965.46 | 6965.46 | 862.2 | 143.7 | Gallon meter, City fee on reservoir |
| 1257-03 |   | 11336 NW Ridgetop Ln | Non-residential | 6 | 4168.2 | 5009.28 | 5009.28 | 841.08 | 140.18 | Gallon meter |
| 1186-01 |   | 9056 NW Ridgetop Ln | Multi-family, 22 units | 6 | 9007.14 | 9750.06 | 9750.06 | 742.92 | 123.82 | Gallon meter, City fee on reservoir |
| 1232-01 |   | 7922 NW Trillium Bench Rd | Non-residential | 6 | 3616.7 | 4217.24 | 4217.24 | 600.54 | 100.09 | Gallon meter, City fee on reservoir |
| 1166-04 |   | 12718 NW Trillium Bench Rd | House | 6 | 1187.36 | 1469.34 | 1469.34 | 281.98 | 47 | Gallon meter |
| 1561-01 |   | 5363 NW High Meadow Dr | House | 6 | 904.65 | 1175.8 | 1175.8 | 271.15 | 45.19 | Gallon meter |
| 1200-01 |   | 10033 NW Ridgetop Ln | House | 6 | 920.37 | 1179.34 | 1179.34 | 258.97 | 43.16 | Gallon meter |
| 1328-01 |   | 14602 NW Madrone Pl | Multi-family, 4 units | 6 | 1538.7 | 1711.2 | 1711.2 | 172.5 | 28.75 | Gallon meter, City fee on reservoir |
| 1209-02 |   | 14266 NW Madrone Pl | House | 6 | 690.8 | 855.52 | 855.52 | 164.72 | 27.45 | Gallon meter |
| 1205-02 |   | 14510 NW Madrone Pl | House | 6 | 830.1 | 993.04 | 993.04 | 162.94 | 27.16 | Gallon meter, City fee on reservoir |
| 1212-02 |   | 10110 NW Madrone Pl | House | 6 | 718.92 | 846.76 | 846.76 | 127.84 | 21.31 | Gallon meter |
| 1276-02 |   | 14287 NW Trillium Bench Rd | House | 6 | 695.26 | 816.84 | 816.84 | 121.58 | 20.26 | Gallon meter |
| 1223-03 |   | 9294 NW Hawkweed Dr | House | 6 | 618.1 | 738.46 | 738.46 | 120.36 | 20.06 | Gallon meter |
| 1620-01 |   | 8743 NW High Meadow Dr | House | 6 | 623.54 | 740.54 | 740.54 | 117 | 19.5 | Gallon meter |
| 1282-01 |   | 5751 NW Hawkweed Dr | House | 6 | 607.35 | 720.16 | 720.16 | 112.81 | 18.8 | Gallon meter, City fee on reservoir |
| 1204-01 |   | 10342 NW Hawkweed Dr | House | 6 | 600.36 | 712.72 | 712.72 | 112.36 | 18.73 | Gallon meter |
| 1220-04 |   | 11220 NW Trillium Bench Rd | House | 6 | 629.82 | 736.62 | 736.62 | 106.8 | 17.8 | Gallon meter, City fee on reservoir |
| 1583-01 |   | 13921 NW High Meadow Dr | House | 6 | 571.72 | 675.92 | 675.92 | 104.2 | 17.37 | Gallon meter |
| 1251-02 |   | 13147 NW Hawkweed Dr | House | 6 | 563.14 | 662.28 | 662.28 | 99.14 | 16.52 | Gallon meter |
| 1197-02 |   | 10009 NW Ridgetop Ln | House | 6 | 598.95 | 697.89 | 697.89 | 98.94 | 16.49 | Gallon meter, City fee on reservoir |
| 1188-01 |   | 6415 NW Madrone Pl | House | 6 | 603.89 | 702.82 | 702.82 | 98.93 | 16.49 | Gallon meter, City fee on reservoir |
| 1297-01 |   | 6546 NW Ridgetop Ln | House | 6 | 611.2 | 710.13 | 710.13 | 98.93 | 16.49 | Gallon meter, City fee on reservoir |
| 1589-01 |   | 12006 NW High Meadow Dr | House | 6 | 563.02 | 660.82 | 660.82 | 97.8 | 16.3 | Gallon meter |
| 1190-01 |   | 6324 NW Ridgetop Ln | House | 6 | 684.9 | 780.18 | 780.18 | 95.28 | 15.88 | Gallon meter, City fee on reservoir |
| 1529-01 |   | 5994 NW Cedar Notch Rd | House | 6 | 574.08 | 667.22 | 667.22 | 93.14 | 15.52 | Gallon meter |
| 1244-03 | 1244-02 | 6112 NW Madrone Pl | House | 7 | 643.22 | 724.44 | 734.88 | 91.66 | 13.09 | Gallon meter, Short bill, needs hand adjustment |
| 1532-01 |   | 7227 NW Observatory Loop | House | 6 | 544.38 | 627.08 | 627.08 | 82.7 | 13.78 | Gallon meter |
| 1569-02 |   | 6680 NW Observatory Loop | House | 6 | 516.42 | 583.4 | 583.4 | 66.98 | 11.16 | Gallon meter |
| 1609-04 |   | 6657 NW Cedar Notch Rd | House | 6 | 513.5 | 579.3 | 579.3 | 65.8 | 10.97 | Gallon meter |
| 1625-01 |   | 13022 NW High Meadow Dr | House | 6 | 507.1 | 572.34 | 572.34 | 65.24 | 10.87 | Gallon meter |
| 1313-02 |   | 12186 NW Ridgetop Ln | House | 6 | 517.32 | 582.47 | 582.47 | 65.15 | 10.86 | Gallon meter, City fee on reservoir |
| 1613-02 |   | 13357 NW High Meadow Dr | House | 6 | 493.12 | 553.7 | 553.7 | 60.58 | 10.1 | Gallon meter |
| 1296-01 |   | 10589 NW Trillium Bench Rd | House | 6 | 496.7 | 556.7 | 556.7 | 60 | 10 | Gallon meter |
| 1249-01 |   | 11145 NW Trillium Bench Rd | House | 6 | 508.92 | 568.59 | 568.59 | 59.67 | 9.95 | Gallon meter, City fee on reservoir |
| 1300-01 |   | 7983 NW Madrone Pl | House | 6 | 568.3 | 627.26 | 627.26 | 58.96 | 9.83 | Gallon meter |
| 1587-01 |   | 10679 NW High Meadow Dr | House | 6 | 522.66 | 581.1 | 581.1 | 58.44 | 9.74 | Gallon meter, City fee on reservoir |
| 1224-01 |   | 6531 NW Ridgetop Ln | House | 6 | 592.5 | 649.79 | 649.79 | 57.29 | 9.55 | Gallon meter, City fee on reservoir |
| 1304-03 |   | 6331 NW Hawkweed Dr | House | 6 | 568.3 | 624.3 | 624.3 | 56 | 9.33 | Gallon meter |
| 1283-01 |   | 9502 NW Madrone Pl | House | 6 | 513.12 | 566.76 | 566.76 | 53.64 | 8.94 | Gallon meter, City fee on reservoir |
| 1189-01 |   | 14044 NW Trillium Bench Rd | House | 6 | 592.5 | 645.6 | 645.6 | 53.1 | 8.85 | Gallon meter, City fee on reservoir |
| 1571-01 |   | 9214 NW Observatory Loop | House | 6 | 758 | 809.26 | 809.26 | 51.26 | 8.54 | Gallon meter |
| 1269-01 |   | 8135 NW Trillium Bench Rd | House | 6 | 464.7 | 513.92 | 513.92 | 49.22 | 8.2 | Gallon meter |
| 1553-01 |   | 9458 NW High Meadow Dr | House | 6 | 548.1 | 596.44 | 596.44 | 48.34 | 8.06 | Gallon meter |
| 1267-02 |   | 5669 NW Madrone Pl | House | 6 | 432.7 | 472.7 | 472.7 | 40 | 6.67 | Gallon meter |
| 1321-02 |   | 8117 NW Madrone Pl | House | 6 | 550.5 | 583.14 | 583.14 | 32.64 | 5.44 | Gallon meter, City fee on reservoir |
| 1599-02 | 1599-01 | 9342 NW High Meadow Dr | House | 7 | 422.01 | 454.63 | 454.63 | 32.62 | 4.66 | Gallon meter |
| 1180-03 |   | 13136 NW Hawkweed Dr | House | 6 | 433.32 | 461.76 | 461.76 | 28.44 | 4.74 | Gallon meter, City fee on reservoir |
| 1281-01 |   | 12683 NW Trillium Bench Rd | House | 6 | 412.32 | 436.56 | 436.56 | 24.24 | 4.04 | Gallon meter, City fee on reservoir |
| 1010-02 |   | 12175 NW Quarry St | House (assistance) | 6 | 1028.76 | 1028.76 | 1028.76 | 0 | 0 | No change |
| 1012-02 |   | 7949 NW Quarry St | House | 6 | 608.4 | 608.4 | 608.4 | 0 | 0 | No change |
| 1019-01 |   | 14194 NW Old Tannery Ave | House | 6 | 599.7 | 599.7 | 599.7 | 0 | 0 | No change |
| 1022-04 |   | 9278 NW Old Tannery Ave | House | 6 | 604.98 | 604.98 | 604.98 | 0 | 0 | No change |
| 1033-02 |   | 10967 NW Quarry St | Multi-family, 3 units | 6 | 1253.34 | 1253.34 | 1253.34 | 0 | 0 | No change |
| 1038-01 |   | 7990 NW Saltzman Landing Rd | House | 6 | 940.17 | 940.17 | 940.17 | 0 | 0 | No change |
| 1042-01 |   | 11856 NW Old Tannery Ave | Non-residential | 6 | 4191.34 | 4191.34 | 4191.34 | 0 | 0 | No change |
| 1056-02 |   | 13185 NW Saltzman Landing Rd | House | 6 | 447.24 | 447.24 | 447.24 | 0 | 0 | No change |
| 1059-01 |   | 6875 NW Saltzman Landing Rd | House | 6 | 613.38 | 613.38 | 613.38 | 0 | 0 | No change |

… (366 more rows in the original file)

**Sheet: Short bills**

| Short opening and closing bills: the hand adjustment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| On the District plan TapLedger prorates the service charge on a bill under 50 days but leaves the price blocks full size. Section 11 says the blocks shrink too. In 2025 there were 38 short bills; these 11 used enough water for it to matter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To use it for a new mover: fill in the yellow cells on the next empty row. Post the last column in TapLedger as an adjustment before the bill is approved. Zero means nothing to post. Houses and apartments only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Block 1 rate | Block 2 rate | Block 3 rate | Block 1 limit, ccf | Block 2 limit, ccf | Outside multiplier | Assistance, share of block 1 paid | City fee | Full period, days | Short if under, days |   |   |
| Rates used (Resolution 2024-11) |   |   |   | 3.42 | 5.16 | 8.07 | 12 | 30 | 1.5 | 0.6 | 0.05 | 60 | 50 |   |   |
| Bill no. | Account | Reading date | Opening or closing | Days | Dwelling units | Usage, ccf | Outside? Y | Assistance? Y | City? Y | Block 1 ends at | Block 2 ends at | Water at full blocks (TapLedger) | Water at shrunk blocks (resolution) | Water part | City fee part |
| 49594 | 1244-02 | 07/15/2025 | Closing | 19 | 1 | 7 |   |   |   | 4 | 10 | 23.94 | 29.16 | 5.22 | 0 |
| 49595 | 1244-03 | 08/27/2025 | Opening | 43 | 1 | 15 |   |   |   | 9 | 22 | 56.52 | 61.74 | 5.22 | 0 |
| 49712 | 1495-01 | 08/27/2025 | Opening | 35 | 1 | 8 |   |   |   | 7 | 18 | 27.36 | 29.1 | 1.74 | 0 |
| 49748 | 1516-03 | 07/24/2025 | Closing | 28 | 1 | 26 |   |   |   | 6 | 14 | 113.28 | 158.64 | 45.36 | 0 |
| 49749 | 1516-04 | 08/27/2025 | Opening | 34 | 1 | 28 |   |   |   | 7 | 17 | 123.6 | 164.31 | 40.71 | 0 |
| 49781 | 1488-01 | 08/27/2025 | Opening | 16 | 1 | 8 |   |   |   | 4 | 8 | 27.36 | 34.32 | 6.96 | 0 |
| 49931 | 1068-01 | 09/22/2025 | Closing | 27 | 1 | 8 |   |   |   | 6 | 14 | 27.36 | 30.84 | 3.48 | 0 |
| 49932 | 1068-02 | 10/27/2025 | Opening | 35 | 1 | 11 |   |   |   | 7 | 18 | 37.62 | 44.58 | 6.96 | 0 |
| 50298 | 1661-01 | 10/13/2025 | Closing | 46 | 1 | 12 | Y |   |   | 10 | 23 | 61.56 | 66.78 | 5.22 | 0 |
| 50519 | 1323-02 | 11/10/2025 | Closing | 13 | 1 | 4 |   |   | Y | 3 | 7 | 13.68 | 15.42 | 1.74 | 0.09 |
| 50649 | 1550-02 | 12/08/2025 | Closing | 40 | 1 | 11 |   |   | Y | 8 | 20 | 37.62 | 42.84 | 5.22 | 0.26 |
| Total for the 11 bills of 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gallon meters**

| The 48 meters that read gallons |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| TapLedger does no arithmetic on imported readings, and its Factor box is too coarse for gallons (0.0013 instead of 0.0013368). So each gallon reading is turned into whole ccf before import: gallons divided by 748.052, fraction dropped. Because the whole register is converted each time, a leftover … |   |   |   |   |   |   |   |   |
| Gallons in one ccf |   |   | 748.052 |   |   |   |   |   |
| Meter ID | Account | Size | Service address | December 2025 reading date | December 2025 reading, gallons | Starting reading loaded, ccf | New reading, gallons | Reading to import, ccf |
| 21399464 | 1282-01 | 5/8 | 5751 NW Hawkweed Dr | 12/30/2025 | 313510 | 419 |   |   |
| 21236962 | 1304-03 | 3/4 | 6331 NW Hawkweed Dr | 12/30/2025 | 131060 | 175 |   |   |
| 21864378 | 1223-03 | 5/8 | 9294 NW Hawkweed Dr | 12/30/2025 | 115550 | 154 |   |   |
| 21396842 | 1204-01 | 5/8 | 10342 NW Hawkweed Dr | 12/30/2025 | 228450 | 305 |   |   |
| 21929510 | 1180-03 | 5/8 | 13136 NW Hawkweed Dr | 12/30/2025 | 88640 | 118 |   |   |
| 21465562 | 1251-02 | 5/8 | 13147 NW Hawkweed Dr | 12/30/2025 | 97890 | 130 |   |   |
| 21320482 | 1267-02 | 5/8 | 5669 NW Madrone Pl | 12/30/2025 | 126910 | 169 |   |   |
| 21646561 | 1244-03 | 3/4 | 6112 NW Madrone Pl | 12/30/2025 | 93350 | 124 |   |   |
| 21430915 | 1188-01 | 5/8 | 6415 NW Madrone Pl | 12/30/2025 | 141560 | 189 |   |   |
| 21477083 | 1300-01 | 3/4 | 7983 NW Madrone Pl | 12/30/2025 | 168970 | 225 |   |   |
| 21532911 | 1321-02 | 3/4 | 8117 NW Madrone Pl | 12/30/2025 | 52000 | 69 |   |   |
| 21825203 | 1283-01 | 5/8 | 9502 NW Madrone Pl | 12/30/2025 | 82750 | 110 |   |   |
| 21200873 | 1212-02 | 3/4 | 10110 NW Madrone Pl | 12/30/2025 | 137900 | 184 |   |   |
| 21456144 | 1324-01 | 2 | 12469 NW Madrone Pl | 12/30/2025 | 1082890 | 1447 |   |   |
| 21292586 | 1209-02 | 5/8 | 14266 NW Madrone Pl | 12/30/2025 | 164000 | 219 |   |   |
| 21218400 | 1205-02 | 3/4 | 14510 NW Madrone Pl | 12/30/2025 | 375700 | 502 |   |   |
| 21678645 | 1328-01 | 1 | 14602 NW Madrone Pl | 12/30/2025 | 647810 | 865 |   |   |
| 21944931 | 1190-01 | 3/4 | 6324 NW Ridgetop Ln | 12/30/2025 | 211060 | 282 |   |   |
| 21390368 | 1224-01 | 3/4 | 6531 NW Ridgetop Ln | 12/30/2025 | 178810 | 239 |   |   |
| 21156440 | 1297-01 | 5/8 | 6546 NW Ridgetop Ln | 12/30/2025 | 153280 | 204 |   |   |
| 21681816 | 1186-01 | 2 | 9056 NW Ridgetop Ln | 12/30/2025 | 983340 | 1314 |   |   |
| 21619600 | 1197-02 | 5/8 | 10009 NW Ridgetop Ln | 12/30/2025 | 172020 | 229 |   |   |
| 21135399 | 1200-01 | 3/4 | 10033 NW Ridgetop Ln | 12/30/2025 | 398780 | 533 |   |   |
| 21663456 | 1257-03 | 1.5 | 11336 NW Ridgetop Ln | 12/30/2025 | 994710 | 1329 |   |   |
| 21826897 | 1313-02 | 5/8 | 12186 NW Ridgetop Ln | 12/30/2025 | 186500 | 249 |   |   |
| 21591307 | 1232-01 | 1.5 | 7922 NW Trillium Bench Rd | 12/30/2025 | 1343500 | 1795 |   |   |
| 21575709 | 1269-01 | 5/8 | 8135 NW Trillium Bench Rd | 12/30/2025 | 60530 | 80 |   |   |
| 21918849 | 1296-01 | 5/8 | 10589 NW Trillium Bench Rd | 12/30/2025 | 128730 | 172 |   |   |
| 21655774 | 1249-01 | 5/8 | 11145 NW Trillium Bench Rd | 12/30/2025 | 103570 | 138 |   |   |
| 21338580 | 1220-04 | 5/8 | 11220 NW Trillium Bench Rd | 12/30/2025 | 174130 | 232 |   |   |
| 21486469 | 1281-01 | 5/8 | 12683 NW Trillium Bench Rd | 12/30/2025 | 66730 | 89 |   |   |
| 21649544 | 1166-04 | 1 | 12718 NW Trillium Bench Rd | 12/30/2025 | 282340 | 377 |   |   |
| 21667707 | 1189-01 | 3/4 | 14044 NW Trillium Bench Rd | 12/30/2025 | 63370 | 84 |   |   |
| 21778449 | 1276-02 | 3/4 | 14287 NW Trillium Bench Rd | 12/30/2025 | 208440 | 278 |   |   |
| 21359060 | 1529-01 | 5/8 | 5994 NW Cedar Notch Rd | 12/31/2025 | 184470 | 246 |   |   |
| 21424669 | 1609-04 | 5/8 | 6657 NW Cedar Notch Rd | 12/31/2025 | 72090 | 96 |   |   |
| 21636565 | 1561-01 | 5/8 | 5363 NW High Meadow Dr | 12/31/2025 | 489550 | 654 |   |   |
| 21131999 | 1620-01 | 5/8 | 8743 NW High Meadow Dr | 12/31/2025 | 174060 | 232 |   |   |
| 21148244 | 1599-02 | 5/8 | 9342 NW High Meadow Dr | 12/31/2025 | 35700 | 47 |   |   |
| 21456460 | 1553-01 | 3/4 | 9458 NW High Meadow Dr | 12/31/2025 | 71500 | 95 |   |   |
| 21106999 | 1587-01 | 5/8 | 10679 NW High Meadow Dr | 12/31/2025 | 104220 | 139 |   |   |
| 21277956 | 1589-01 | 5/8 | 12006 NW High Meadow Dr | 12/31/2025 | 123830 | 165 |   |   |
| 21831808 | 1625-01 | 5/8 | 13022 NW High Meadow Dr | 12/31/2025 | 169570 | 226 |   |   |
| 21568761 | 1613-02 | 5/8 | 13357 NW High Meadow Dr | 12/31/2025 | 142990 | 191 |   |   |
| 21134352 | 1583-01 | 5/8 | 13921 NW High Meadow Dr | 12/31/2025 | 167780 | 224 |   |   |
| 21959378 | 1569-02 | 5/8 | 6680 NW Observatory Loop | 12/31/2025 | 135230 | 180 |   |   |
| 21559919 | 1532-01 | 5/8 | 7227 NW Observatory Loop | 12/31/2025 | 143830 | 192 |   |   |
| 21917388 | 1571-01 | 1 | 9214 NW Observatory Loop | 12/31/2025 | 136540 | 182 |   |   |

**Sheet: Set-up notes**

| How TapLedger is set up, and what was assumed |   |   |   |   |
|---|---|---|---|---|
| The 18 rate codes (the District plan allows 20) |   |   |   |   |
|   | Code | Prints on the bill | Who gets it and what it charges | Accounts |
|   | SVCIN | Service charge | Houses and apartments inside the District. Service charge by meter size. | 317 |
|   | SVCOUT | Service charge, outside | Houses and apartments outside. Service charge times 1.5. | 46 |
|   | WRESL | Water use | Inside, Lower Zone. The three blocks, widened by dwelling units. | 72 |
|   | WRESM | Water use with pumping | Inside, Middle Zone. Same blocks with the 0.58 pumping built into each rate. | 150 |
|   | WRESU | Water use with pumping | Inside, Upper Zone. Same blocks with the 1.24 pumping built in. | 95 |
|   | WRESOUT | Water use, outside | Outside. The three blocks times 1.5. Pumping is its own line. | 46 |
|   | WLIAIN | Water, assistance rate | Low-Income Assistance, inside. Service charge and block 1 at 60 percent. | 17 |
|   | WLIAOUT | Water, assistance rate | Low-Income Assistance, outside. As above, times 1.5. | 2 |
|   | WNR | Water, non-residential | Businesses inside, Lower and Upper Zones. Service charge and 4.31 per ccf. | 16 |
|   | WNRM | Water with pumping | Businesses inside, Middle Zone. Service charge and 4.89 per ccf (4.31 + 0.58 pumping). | 10 |
|   | WNROUT | Water, outside | Businesses outside. Service charge and 4.31, times 1.5. | 3 |
|   | WIRR | Irrigation water | Irrigation inside. Service charge, and 7.28 (July to October) or 4.90 per ccf by reading date. | 10 |
|   | WIRROUT | Irrigation, outside | Irrigation outside. As above, times 1.5. | 2 |
|   | PUMPM | Pumping, Middle Zone | Middle Zone 0.58 per ccf, where it is not already in the water rate. | 43 |
|   | PUMPU | Pumping, Upper Zone | Upper Zone 1.24 per ccf, where it is not already in the water rate. | 19 |
|   | RESERV | Reservoir Capital Charge | Everyone. 8.625 times the Quantity. Quantity is 2 for each dwelling, or twice the meter equivalents. | 423 |
|   | FIRE | Private fire line | Private fire lines. 9.10 times inches of diameter. | 11 |
|   | CITYFEE | City fee, 5 percent | City accounts. 5 percent of everything except the reservoir charge. | 148 |
| Why it is built this way |   |   |   |   |
| 1 | TapLedger allows four charge lines on an account on the District plan. A City apartment house in the Middle Zone needs five charges (service, water, pumping, reservoir, City fee), so pumping is built into the water rate for homes inside the District in the Middle and Upper Zones. Those bills will … |   |   |   |
| 2 | MultiplyByUnits multiplies the service charge as well as the blocks (guide 9.2, step a). So the service charge has its own code with that switched off. With it on, as Piotr suggested, the 36-unit building would be charged 36 service charges every bill. |   |   |   |
| 3 | Irrigation needs no season tables. Each change of season is entered ahead as a dated set of rates: nine sets, January 2025 to November 2028, which covers the whole subscription. The limit is ten. When the Board changes rates, delete the sets that have passed to make room. |   |   |   |
| 4 | Quantities must be whole numbers, and a 3/4 inch meter counts as 1.5 equivalents and a 1 inch as 2.5. So the reservoir charge is set at half (\$8.625) and every quantity is doubled. A house is 2, a house with a second dwelling is 4. |   |   |   |
| 5 | Four accounts have two meters. Each has a combined meter (COMB1104, COMB1112, COMB1186, COMB1256) with its own size code, such as 3+1.5, priced at the sum of the two service charges. |   |   |   |
| 6 | Two codes are spare. An assistance customer with a second dwelling would need both. A City business in the Upper Zone that adds a fire line would need one. There are none of either today. |   |   |   |
| Assumptions |   |   |   |   |
| 1 | Everything here follows Setup Guide 6.2. Nothing has been loaded or run in TapLedger yet, because there is no login. The "TapLedger would bill" figures come from applying the guide's rules to the finished load workbook. |   |   |   |
| 2 | Starting readings are the last December readings (12/29 to 12/31/2025). Balances are from the January 9 export and total \$55,037.10 over 426 accounts: 423 active, and 3 closed with a balance (1089-01, 1347-02, 1426-02). Both are replaced on the day you go live. |   |   |   |
| 3 | One ccf is 748.052 gallons. Gallon meters are loaded in ccf with Factor 1.0000 and 6 dials. At the changeover the old and new ways of rounding can differ by up to about 1 ccf on a gallon meter, once. |   |   |   |
| 4 | Today's zone, City, dwelling-unit and assistance entries were used for all of 2025. With them, the old program's own rules reproduce all 2,544 bills to the cent, so no 2025 difference is left unexplained. |   |   |   |
| 5 | Estimated readings were used as they stand. Three 4-dial meters passed 9999 in 2025 and were rolled over. |   |   |   |
| 6 | Only opening and closing bills were under 50 days in 2025. TapLedger prorates any bill under 50 days, so keep regular readings at least 50 days apart. |   |   |   |
| 7 | Low-Income Assistance has its own class, SFLIA, because the late-charge exemption goes by class. Late charge: \$12.00, once, 30 days after the bill date. |   |   |   |
| 8 | HIGH\_PCT is 200, Wanda's "over double" rule. TapLedger compares with the same cycle last year, so it catches nothing in the first year. Jeffrey should keep comparing with the last reading until then. LOW\_PCT is empty. |   |   |   |
| 9 | Names and mailing addresses are empty, as you asked. |   |   |   |
| 10 | Memo prints on the route sheet and every user sees it, so not every note went over. Meter-access and billing-handling notes were kept. Left out: all payment details, "snowbird" (an empty house), "bill goes to daughter", the August disputes and the fixed toilet leak. "Dialysis" became CALL BEFORE … |   |   |   |
| 11 | Accounts whose old notes hold card details: 1129-01, 1214-01, 1223-03, 1267-02, 1276-02, 1321-02, 1352-02. Erase them in Access and in every copy of the export and backup once those customers are signed up in Wallet. |   |   |   |

## GRWD\_TapLedger\_Board\_Memo.docx

[Open the file](output/GRWD_TapLedger_Board_Memo.docx) · Word document, 39 KB

#### TapLedger: does it fit, on which plan, and when

**To:** Karen Gray, General Manager, for the Board of Commissioners

**From:** Kenton Street Systems

**Date:** January 21, 2026

**Keep the TapLedger order, and stay on the District plan. You do not need the Professional plan. Go live with the April readings, not February.** If the Board disagrees, the way out closes at **5:00 p.m. on Friday, January 30**, two days after the meeting.

The Board should also know that **some bills will change**. TapLedger is not the cause. The old Access program has not been following the rate resolution, and TapLedger will.

##### What it costs

|                                 | **District (ordered)** | **Professional (Piotr's advice)** |
|---------------------------------|------------------------|-----------------------------------|
| Each year                       | \$4,380                | \$9,840                           |
| One time                        | \$1,450 to load        | \$1,450 to load + \$3,250 to move |
| Three years, all in             | **\$14,590**           | **\$34,220**                      |
| Board's limit of \$5,000 a year | Under                  | Over, and would need a new vote   |

Piotr counted every mix of customer, meter, zone and boundary and passed the plan's 20 rate codes. Set up carefully, the District needs 18. The summer sprinkler rate is entered ahead by date, so it needs no extra feature. You can move up on the first of any month at the same price, but you cannot move back down. Waiting costs nothing.

##### What the District plan won't do, and how you live with it

- **Short bills for people moving in or out.** It does not shrink the price blocks as Section 11 requires. In 2025 that touched 11 bills, \$128 in all. Jeffrey posts a small adjustment on each; we have given him a calculator. Professional does this by itself, for \$5,460 more a year.

- **The 48 meters that read gallons.** It cannot convert gallons exactly. Jeffrey converts those readings on a sheet we have supplied before he loads them. Piotr's shortcut (0.0013) would have missed about 5 percent of that water, or \$1,580 a year.

- **Automatic payments.** They do not carry over. All 88 customers on autopay must sign up again. Seven have card numbers typed in their Access notes. **Please do not send those notes to Piotr.** Erase them once those customers have signed up.

- **The office computer.** TapLedger will not print bills from the 2016 Dell, because Windows 10 is out of support. You need a Windows 11 computer first. Allow about \$1,000, which is our estimate and not a quote.

- **High-reading warnings.** There are none in the first year. Jeffrey keeps Wanda's rule: anything over double gets a second look.

##### Whose bills change, and why

We repriced all 2,544 bills from 2025. Of the 423 services, **48 would have paid more, 174 less, and 201 the same**. The District would have billed \$3,395 more on \$502,144, under 1 percent. Some customers are in more than one row below.

| **Who**                                         | **Change for the year**                                                                                                                    | **What the old program did wrong**                                                                                   |
|-------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| 48 with gallon meters                           | **Up.** The 43 houses: typically \$83, from \$24 to \$282. Three apartment buildings, a church and an assisted living home: \$173 to \$862 | Treated 1,000 gallons as one billing unit. A unit is 748 gallons, so about a quarter of their water was never billed |
| 13 homes with a second dwelling                 | **Down** \$78 on average, and as much as \$274                                                                                             | Charged two reservoir charges but gave only one home's share of the low-priced water                                 |
| 39 outside the District, Middle and Upper Zones | **Down** \$34 on average                                                                                                                   | Charged time and a half on pumping, which the resolution does not allow                                              |
| 148 in the City area                            | **Down** about \$5 for a house, unless it has a gallon meter                                                                               | Took the City's 5 percent on the reservoir charge too                                                                |

In November the Board asked that nobody's bill change because of the software. The rates are the same, but the old program was not applying them. Copying its mistakes into TapLedger would break Section 13, which says no one may charge more or less than the resolution. Only a new resolution could keep the old amounts.

##### When to start

Piotr offers the week of February 23 or the week of April 27. February leaves under four weeks after the meeting for a new computer, 88 autopay sign-ups and a letter to customers, with no trial run. Take April.

| **When**                        | **What happens**                                                                                                                                       |
|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| By Tue., January 27             | Piotr confirms in writing that our workbook will load on the District plan                                                                             |
| Wed., January 28                | Board meets                                                                                                                                            |
| **Fri., January 30, 5:00 p.m.** | **Last moment to cancel.** Piotr asked for an answer "by the end of the month". That is a day too late                                                 |
| February                        | New computer, sign-ins, names and addresses added. Bill the February readings from Access as usual and run them in TapLedger's test company to compare |
| March                           | Letter to customers whose bills will change. Autopay sign-ups begin                                                                                    |
| Week of April 27                | Go live, with fresh balances and February's readings as the start. First TapLedger bills go out in early May                                           |

##### What has to be decided

**The Board, January 28**

1.  **Keep the order, on the District plan?** We recommend yes. If no, TapLedger must have Karen's written notice by the January 30 deadline, and refunds everything paid. After that the District owes all three years.

2.  **Send the letter before bills change?** We recommend yes, in March, with a call from Karen to the five large gallon-meter customers.

3.  **What about past bills?** In 2025 the gallon meters were billed \$7,552 too little, and the other three errors came to \$4,157 too much. Gallon meters go back to 2021, and February's Access bills will repeat all four errors. We recommend asking Ms. Elliott, District counsel, about refunds, collecting, and the City fee (billed \$1,727 too high in 2025) before anyone is promised or billed anything.

**Karen:** get Piotr's confirmation, tell him District and April, and buy the computer. TapLedger also needs a supervisor to approve every bill run. That would be you, from any web browser.

*What this rests on: TapLedger's setup guide, your records and the resolution. We have no login yet, so nothing has been run in TapLedger itself. That is why Piotr's confirmation comes before the meeting.*

## GRWD\_TapLedger\_Load\_Workbook.xlsx

[Open the file](output/GRWD_TapLedger_Load_Workbook.xlsx) · Excel workbook, 81 KB

**Sheet: README**

- TapLedger UB 6.2  -  Load Workbook
- Customer: Germantown Ridge Water District          Order: TL-25-1187          Plan: District
- Fill in every sheet and return the workbook. Setup Guide chapter 14 gives the rules for each sheet.
- Do not rename sheets or headings, and do not add columns. Grey rows are examples: delete them.
- Dates as mm/dd/yyyy. Money and rates as plain numbers. Leave a cell empty when it does not apply.
- Accounts: Name and MailAddr may be left empty and loaded later from your own file.
- Load order: Company, Classes, RateCodes, SizeTable, Blocks, Accounts, Meters, ServiceLines. The load stops at the first sheet with an error.

**Sheet: Company**

| Setting | Value | Allowed |
|---|---|---|
| BILL\_UNIT | CCF | CCF or KGAL |
| CYCLE | BIMONTHLY | MONTHLY, BIMONTHLY or QUARTERLY |
| PRORATE | Y | Y or N |
| PRORATE\_BELOW | 50 | days, 1 to 99 |
| NOMINAL\_DAYS | 60 | days, 1 to 99 |
| FINAL\_FLAT | N | Y or N |
| LATE\_TYPE | FLAT | FLAT or PERCENT |
| LATE\_AMOUNT | 12 | dollars, or percent |
| LATE\_DAYS | 30 | days after bill date, 1 to 99 |
| LATE\_REPEAT | N | Y or N |
| HIGH\_PCT | 200 | reading check, percent of same cycle last year |
| LOW\_PCT |   | reading check, percent of same cycle last year |

**Sheet: Classes**

| Class | Description | LateExempt |
|---|---|---|
| SF | Single family, incl. accessory dwelling | N |
| SFLIA | Single family, Low-Income Assistance | Y |
| MF | Multi-family, duplex and up | N |
| NR | Non-residential | N |
| IR | Irrigation only | N |

**Sheet: RateCodes**

| Code | Type | BillText | MultiplyByUnits | InPercentBase | Prorate | Rate |
|---|---|---|---|---|---|---|
| SVCIN | MTR | Service charge | N | Y | Y |   |
| SVCOUT | MTR | Service charge, outside | N | Y | Y |   |
| WRESL | MTR | Water use | Y | Y | Y |   |
| WRESM | MTR | Water use with pumping | Y | Y | Y |   |
| WRESU | MTR | Water use with pumping | Y | Y | Y |   |
| WRESOUT | MTR | Water use, outside | Y | Y | Y |   |
| WLIAIN | MTR | Water, assistance rate | N | Y | Y |   |
| WLIAOUT | MTR | Water, assistance rate | N | Y | Y |   |
| WNR | MTR | Water, non-residential | N | Y | Y |   |
| WNRM | MTR | Water with pumping | N | Y | Y |   |
| WNROUT | MTR | Water, outside | N | Y | Y |   |
| WIRR | MTR | Irrigation water | N | Y | Y |   |
| WIRROUT | MTR | Irrigation, outside | N | Y | Y |   |
| PUMPM | MTR | Pumping, Middle Zone | N | Y | Y |   |
| PUMPU | MTR | Pumping, Upper Zone | N | Y | Y |   |
| RESERV | FLAT | Reservoir Capital Charge | N | N | N | 8.625 |
| FIRE | FLAT | Private fire line | N | Y | Y | 9.1 |
| CITYFEE | PCT | City fee, 5 percent | N | N | N | 0.05 |

**Sheet: SizeTable**

| Code | Effective | Size | Amount |
|---|---|---|---|
| SVCIN | 01/01/2025 | 5/8 | 36.2 |
| SVCIN | 01/01/2025 | 3/4 | 50.8 |
| SVCIN | 01/01/2025 | 1 | 81.9 |
| SVCIN | 01/01/2025 | 1.5 | 156.4 |
| SVCIN | 01/01/2025 | 2 | 246.1 |
| SVCIN | 01/01/2025 | 3 | 486 |
| SVCIN | 01/01/2025 | 4 | 753.5 |
| SVCIN | 01/01/2025 | 3+1.5 | 642.4 |
| SVCIN | 01/01/2025 | 2+2 | 492.2 |
| SVCOUT | 01/01/2025 | 5/8 | 54.3 |
| SVCOUT | 01/01/2025 | 3/4 | 76.2 |
| SVCOUT | 01/01/2025 | 1 | 122.85 |
| SVCOUT | 01/01/2025 | 1.5 | 234.6 |
| SVCOUT | 01/01/2025 | 2 | 369.15 |
| SVCOUT | 01/01/2025 | 3 | 729 |
| SVCOUT | 01/01/2025 | 4 | 1130.25 |
| WLIAIN | 01/01/2025 | 5/8 | 21.72 |
| WLIAIN | 01/01/2025 | 3/4 | 30.48 |
| WLIAIN | 01/01/2025 | 1 | 49.14 |
| WLIAIN | 01/01/2025 | 1.5 | 93.84 |
| WLIAIN | 01/01/2025 | 2 | 147.66 |
| WLIAIN | 01/01/2025 | 3 | 291.6 |
| WLIAIN | 01/01/2025 | 4 | 452.1 |
| WLIAOUT | 01/01/2025 | 5/8 | 32.58 |
| WLIAOUT | 01/01/2025 | 3/4 | 45.72 |
| WLIAOUT | 01/01/2025 | 1 | 73.71 |
| WLIAOUT | 01/01/2025 | 1.5 | 140.76 |
| WLIAOUT | 01/01/2025 | 2 | 221.49 |
| WLIAOUT | 01/01/2025 | 3 | 437.4 |
| WLIAOUT | 01/01/2025 | 4 | 678.15 |
| WNR | 01/01/2025 | 5/8 | 36.2 |
| WNR | 01/01/2025 | 3/4 | 50.8 |
| WNR | 01/01/2025 | 1 | 81.9 |
| WNR | 01/01/2025 | 1.5 | 156.4 |
| WNR | 01/01/2025 | 2 | 246.1 |
| WNR | 01/01/2025 | 3 | 486 |
| WNR | 01/01/2025 | 4 | 753.5 |
| WNR | 01/01/2025 | 2+5/8 | 282.3 |
| WNRM | 01/01/2025 | 5/8 | 36.2 |
| WNRM | 01/01/2025 | 3/4 | 50.8 |
| WNRM | 01/01/2025 | 1 | 81.9 |
| WNRM | 01/01/2025 | 1.5 | 156.4 |
| WNRM | 01/01/2025 | 2 | 246.1 |
| WNRM | 01/01/2025 | 3 | 486 |
| WNRM | 01/01/2025 | 4 | 753.5 |
| WNRM | 01/01/2025 | 3+1 | 567.9 |
| WNROUT | 01/01/2025 | 5/8 | 54.3 |
| WNROUT | 01/01/2025 | 3/4 | 76.2 |
| WNROUT | 01/01/2025 | 1 | 122.85 |
| WNROUT | 01/01/2025 | 1.5 | 234.6 |
| WNROUT | 01/01/2025 | 2 | 369.15 |
| WNROUT | 01/01/2025 | 3 | 729 |
| WNROUT | 01/01/2025 | 4 | 1130.25 |
| WIRR | 01/01/2025 | 5/8 | 36.2 |
| WIRR | 01/01/2025 | 3/4 | 50.8 |
| WIRR | 01/01/2025 | 1 | 81.9 |
| WIRR | 01/01/2025 | 1.5 | 156.4 |
| WIRR | 01/01/2025 | 2 | 246.1 |
| WIRR | 01/01/2025 | 3 | 486 |

… (120 more rows in the original file)

**Sheet: Blocks**

| Code | Effective | Block | UpTo | Rate |
|---|---|---|---|---|
| WRESL | 01/01/2025 | 1 | 12 | 3.42 |
| WRESL | 01/01/2025 | 2 | 30 | 5.16 |
| WRESL | 01/01/2025 | 3 |   | 8.07 |
| WRESM | 01/01/2025 | 1 | 12 | 4 |
| WRESM | 01/01/2025 | 2 | 30 | 5.74 |
| WRESM | 01/01/2025 | 3 |   | 8.65 |
| WRESU | 01/01/2025 | 1 | 12 | 4.66 |
| WRESU | 01/01/2025 | 2 | 30 | 6.4 |
| WRESU | 01/01/2025 | 3 |   | 9.31 |
| WRESOUT | 01/01/2025 | 1 | 12 | 5.13 |
| WRESOUT | 01/01/2025 | 2 | 30 | 7.74 |
| WRESOUT | 01/01/2025 | 3 |   | 12.105 |
| WLIAIN | 01/01/2025 | 1 | 12 | 2.052 |
| WLIAIN | 01/01/2025 | 2 | 30 | 5.16 |
| WLIAIN | 01/01/2025 | 3 |   | 8.07 |
| WLIAOUT | 01/01/2025 | 1 | 12 | 3.078 |
| WLIAOUT | 01/01/2025 | 2 | 30 | 7.74 |
| WLIAOUT | 01/01/2025 | 3 |   | 12.105 |
| WNR | 01/01/2025 | 1 |   | 4.31 |
| WNRM | 01/01/2025 | 1 |   | 4.89 |
| WNROUT | 01/01/2025 | 1 |   | 6.465 |
| WIRR | 01/01/2025 | 1 |   | 4.9 |
| WIRR | 07/01/2025 | 1 |   | 7.28 |
| WIRR | 11/01/2025 | 1 |   | 4.9 |
| WIRR | 07/01/2026 | 1 |   | 7.28 |
| WIRR | 11/01/2026 | 1 |   | 4.9 |
| WIRR | 07/01/2027 | 1 |   | 7.28 |
| WIRR | 11/01/2027 | 1 |   | 4.9 |
| WIRR | 07/01/2028 | 1 |   | 7.28 |
| WIRR | 11/01/2028 | 1 |   | 4.9 |
| WIRROUT | 01/01/2025 | 1 |   | 7.35 |
| WIRROUT | 07/01/2025 | 1 |   | 10.92 |
| WIRROUT | 11/01/2025 | 1 |   | 7.35 |
| WIRROUT | 07/01/2026 | 1 |   | 10.92 |
| WIRROUT | 11/01/2026 | 1 |   | 7.35 |
| WIRROUT | 07/01/2027 | 1 |   | 10.92 |
| WIRROUT | 11/01/2027 | 1 |   | 7.35 |
| WIRROUT | 07/01/2028 | 1 |   | 10.92 |
| WIRROUT | 11/01/2028 | 1 |   | 7.35 |
| PUMPM | 01/01/2025 | 1 |   | 0.58 |
| PUMPU | 01/01/2025 | 1 |   | 1.24 |

**Sheet: Accounts**

| Account | Status | Name | ServiceAddr | MailAddr | Class | Units | Route | Seq | OpeningBalance | Memo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1007-01 | A |   | 5404 NW Ferrymans Ct |   | SF | 1 | 1 | 10 | 74.08 |   |
| 1045-01 | A |   | 6150 NW Ferrymans Ct |   | SF | 1 | 1 | 20 | 74.08 |   |
| 1074-02 | A |   | 6219 NW Ferrymans Ct |   | SF | 1 | 1 | 30 | 0 |   |
| 1098-01 | A |   | 7483 NW Ferrymans Ct |   | SF | 1 | 1 | 40 | 96.59 |   |
| 1079-01 | A |   | 8011 NW Ferrymans Ct |   | SF | 1 | 1 | 50 | 92.03 |   |
| 1139-01 | A |   | 8234 NW Ferrymans Ct |   | SF | 1 | 1 | 60 | 104.63 |   |
| 1158-01 | A |   | 8327 NW Ferrymans Ct |   | MF | 4 | 1 | 70 | 269.77 |   |
| 1044-01 | A |   | 8845 NW Ferrymans Ct |   | SF | 1 | 1 | 80 | 81.26 |   |
| 1076-01 | A |   | 8931 NW Ferrymans Ct |   | SF | 1 | 1 | 90 | 84.85 |   |
| 1067-01 | A |   | 9428 NW Ferrymans Ct |   | SF | 1 | 1 | 100 | 0 | Landlord pays, tenant calls |
| 1018-01 | A |   | 10200 NW Ferrymans Ct |   | SF | 1 | 1 | 110 | 99.21 |   |
| 1003-01 | A |   | 10512 NW Ferrymans Ct |   | SF | 1 | 1 | 120 | -83.09 | Box is in the ivy |
| 1126-03 | A |   | 10967 NW Ferrymans Ct |   | SF | 1 | 1 | 130 | 91.07 |   |
| 1143-02 | A |   | 11399 NW Ferrymans Ct |   | SF | 1 | 1 | 140 | 115.47 | Gated, get code from office |
| 1061-01 | A |   | 11698 NW Ferrymans Ct |   | SF | 2 | 1 | 150 | 0 |   |
| 1049-01 | A |   | 12065 NW Ferrymans Ct |   | NR | 1 | 1 | 160 | 130.29 |   |
| 1146-01 | A |   | 12694 NW Ferrymans Ct |   | SF | 1 | 1 | 170 | 84.85 |   |
| 1100-01 | A |   | 12792 NW Ferrymans Ct |   | SF | 1 | 1 | 180 | 0 |   |
| 1155-02 | A |   | 13372 NW Ferrymans Ct |   | SF | 1 | 1 | 190 | 77.67 |   |
| 1071-01 | A |   | 14080 NW Ferrymans Ct |   | IR | 1 | 1 | 200 | 136.43 | Irrigation only |
| 1046-01 | A |   | 14452 NW Ferrymans Ct |   | SF | 1 | 1 | 210 | 74.08 | Box floods in winter |
| 1121-02 | A |   | 14511 NW Ferrymans Ct |   | SF | 1 | 1 | 220 | 99.21 | Landlord pays, tenant calls |
| 1147-01 | A |   | 5863 NW Old Tannery Ave |   | SF | 2 | 1 | 230 | 128.16 |   |
| 1140-01 | A |   | 5997 NW Old Tannery Ave |   | SF | 1 | 1 | 240 | 0 |   |
| 1090-02 | A |   | 6555 NW Old Tannery Ave |   | SF | 1 | 1 | 250 | 0 |   |
| 1050-01 | A |   | 6832 NW Old Tannery Ave |   | SFLIA | 1 | 1 | 260 | 0 |   |
| 1124-01 | A |   | 6868 NW Old Tannery Ave |   | SF | 1 | 1 | 270 | -53.65 |   |
| 1068-02 | A |   | 7085 NW Old Tannery Ave |   | SF | 1 | 1 | 280 | 181.28 |   |
| 1054-01 | A |   | 7219 NW Old Tannery Ave |   | NR | 1 | 1 | 290 | 0 | Warehouse |
| 1105-01 | A |   | 7678 NW Old Tannery Ave |   | NR | 1 | 1 | 300 | 0 | CALL BEFORE ANY SHUTOFF |
| 1132-01 | A |   | 7924 NW Old Tannery Ave |   | SF | 1 | 1 | 310 | 195.44 |   |
| 1020-01 | A |   | 9191 NW Old Tannery Ave |   | SFLIA | 1 | 1 | 320 | 53.84 |   |
| 1022-04 | A |   | 9278 NW Old Tannery Ave |   | SF | 1 | 1 | 330 | 84.23 |   |
| 1138-01 | A |   | 9425 NW Old Tannery Ave |   | NR | 1 | 1 | 340 | 83.28 |   |
| 1119-02 | A |   | 9727 NW Old Tannery Ave |   | SF | 1 | 1 | 350 | 99.21 |   |
| 1081-02 | A |   | 10791 NW Old Tannery Ave |   | SF | 1 | 1 | 360 | 102.25 |   |
| 1036-01 | A |   | 11277 NW Old Tannery Ave |   | MF | 12 | 1 | 370 | 874.36 |   |
| 1096-03 | A |   | 11607 NW Old Tannery Ave |   | SF | 1 | 1 | 380 | 67.13 |   |
| 1042-01 | A |   | 11856 NW Old Tannery Ave |   | NR | 1 | 1 | 390 | 0 |   |
| 1134-01 | A |   | 13030 NW Old Tannery Ave |   | SF | 1 | 1 | 400 | 0 |   |
| 1019-01 | A |   | 14194 NW Old Tannery Ave |   | SF | 1 | 1 | 410 | 94.49 |   |
| 1013-01 | A |   | 14432 NW Old Tannery Ave |   | SF | 1 | 1 | 420 | 0 |   |
| 1011-02 | A |   | 14636 NW Old Tannery Ave |   | MF | 6 | 1 | 430 | 955.17 |   |
| 1078-03 | A |   | 14727 NW Old Tannery Ave |   | SF | 1 | 1 | 440 | 0 | Gated, get code from office |
| 1060-01 | A |   | 5710 NW Quarry St |   | NR | 1 | 1 | 450 | 224.16 |   |
| 1152-01 | A |   | 5736 NW Quarry St |   | SFLIA | 1 | 1 | 460 | 53.84 |   |
| 1027-01 | A |   | 6298 NW Quarry St |   | NR | 1 | 1 | 470 | 5171.63 | Food plant |
| 1069-01 | A |   | 6826 NW Quarry St |   | SF | 1 | 1 | 480 | 81.26 |   |
| 1154-01 | A |   | 7444 NW Quarry St |   | SF | 1 | 1 | 490 | 0 | Meter under deck, use mirror |
| 1016-02 | A |   | 7672 NW Quarry St |   | SF | 1 | 1 | 500 | 0 |   |
| 1108-01 | A |   | 7678 NW Quarry St |   | MF | 8 | 1 | 510 | 492.26 | Dog in back yard |
| 1012-02 | A |   | 7949 NW Quarry St |   | SF | 1 | 1 | 520 | 87.65 |   |
| 1062-01 | A |   | 8522 NW Quarry St |   | SF | 1 | 1 | 530 | 81.26 |   |
| 1112-02 | A |   | 8945 NW Quarry St |   | NR | 1 | 1 | 540 | 798.84 | Shop + office meter, one bill |
| 1130-02 | A |   | 9176 NW Quarry St |   | SF | 1 | 1 | 550 | 0 | Gated, get code from office |
| 1001-02 | A |   | 9914 NW Quarry St |   | SF | 2 | 1 | 560 | 94.64 |   |
| 1033-02 | A |   | 10967 NW Quarry St |   | MF | 3 | 1 | 570 | 205.47 |   |
| 1128-05 | A |   | 11440 NW Quarry St |   | SF | 1 | 1 | 580 | 96.59 |   |
| 1110-02 | A |   | 12036 NW Quarry St |   | SF | 1 | 1 | 590 | 84.85 | OK to leave message |

… (367 more rows in the original file)

**Sheet: Meters**

| MeterID | Account | Size | Dials | Factor | StartDate | StartRead | CombineInto |
|---|---|---|---|---|---|---|---|
| 70204965 | 1007-01 | 5/8 | 5 | 1 | 12/29/2025 | 50015 |   |
| 70704242 | 1045-01 | 5/8 | 5 | 1 | 12/29/2025 | 44825 |   |
| 70149365 | 1074-02 | 5/8 | 5 | 1 | 12/29/2025 | 40800 |   |
| 70761561 | 1098-01 | 3/4 | 4 | 1 | 12/29/2025 | 3781 |   |
| 70204215 | 1079-01 | 5/8 | 4 | 1 | 12/29/2025 | 5271 |   |
| 70653518 | 1139-01 | 5/8 | 5 | 1 | 12/29/2025 | 70762 |   |
| 58133065 | 1158-01 | 1 | 5 | 1 | 12/29/2025 | 31333 |   |
| 70246699 | 1044-01 | 5/8 | 5 | 1 | 12/29/2025 | 61442 |   |
| 70122252 | 1076-01 | 5/8 | 5 | 1 | 12/29/2025 | 54538 |   |
| 58384699 | 1067-01 | 5/8 | 5 | 1 | 12/29/2025 | 36881 |   |
| 58952593 | 1018-01 | 5/8 | 5 | 1 | 12/29/2025 | 75387 |   |
| 70806922 | 1003-01 | 5/8 | 4 | 1 | 12/29/2025 | 3650 |   |
| 63756876 | 1126-03 | 5/8 | 5 | 1 | 12/29/2025 | 72656 |   |
| 58507370 | 1143-02 | 5/8 | 4 | 1 | 12/29/2025 | 5097 |   |
| 63593039 | 1061-01 | 3/4 | 5 | 1 | 12/29/2025 | 72356 |   |
| 70890355 | 1049-01 | 3/4 | 5 | 1 | 12/29/2025 | 46718 |   |
| 58689211 | 1146-01 | 5/8 | 4 | 1 | 12/29/2025 | 5088 |   |
| 70301402 | 1100-01 | 5/8 | 5 | 1 | 12/29/2025 | 56732 |   |
| 70906769 | 1155-02 | 5/8 | 5 | 1 | 12/29/2025 | 60755 |   |
| 58244164 | 1071-01 | 1 | 5 | 1 | 12/29/2025 | 74487 |   |
| 63650155 | 1046-01 | 5/8 | 4 | 1 | 12/29/2025 | 6992 |   |
| 63750697 | 1121-02 | 5/8 | 4 | 1 | 12/29/2025 | 3426 |   |
| 58722966 | 1147-01 | 5/8 | 5 | 1 | 12/29/2025 | 66929 |   |
| 63956378 | 1140-01 | 5/8 | 5 | 1 | 12/29/2025 | 72323 |   |
| 58328887 | 1090-02 | 3/4 | 5 | 1 | 12/29/2025 | 44254 |   |
| 58459312 | 1050-01 | 5/8 | 4 | 1 | 12/29/2025 | 6376 |   |
| 70762905 | 1124-01 | 5/8 | 5 | 1 | 12/29/2025 | 68261 |   |
| 58118796 | 1068-02 | 3/4 | 5 | 1 | 12/29/2025 | 58455 |   |
| 58425533 | 1054-01 | 2 | 6 | 1 | 12/29/2025 | 34595 |   |
| 70989332 | 1105-01 | 1 | 5 | 1 | 12/29/2025 | 67036 |   |
| 63522889 | 1132-01 | 5/8 | 4 | 1 | 12/29/2025 | 6473 |   |
| 63666072 | 1020-01 | 5/8 | 5 | 1 | 12/29/2025 | 57170 |   |
| 58510523 | 1022-04 | 5/8 | 5 | 1 | 12/29/2025 | 25226 |   |
| 58834507 | 1138-01 | 5/8 | 5 | 1 | 12/29/2025 | 43400 |   |
| 58983858 | 1119-02 | 5/8 | 5 | 1 | 12/29/2025 | 34457 |   |
| 70767264 | 1081-02 | 3/4 | 5 | 1 | 12/29/2025 | 40909 |   |
| 70145887 | 1036-01 | 2 | 6 | 1 | 12/29/2025 | 15443 |   |
| 70784242 | 1096-03 | 5/8 | 5 | 1 | 12/29/2025 | 43825 |   |
| 58532463 | 1042-01 | 1.5 | 5 | 1 | 12/29/2025 | 30472 |   |
| 70671506 | 1134-01 | 3/4 | 4 | 1 | 12/29/2025 | 6374 |   |
| 70320555 | 1019-01 | 5/8 | 4 | 1 | 12/29/2025 | 7341 |   |
| 58537089 | 1013-01 | 5/8 | 4 | 1 | 12/29/2025 | 6351 |   |
| 63138701 | 1011-02 | 1.5 | 5 | 1 | 12/29/2025 | 29374 |   |
| 63972388 | 1078-03 | 5/8 | 4 | 1 | 12/29/2025 | 4361 |   |
| 58541679 | 1060-01 | 1 | 5 | 1 | 12/29/2025 | 70562 |   |
| 58644453 | 1152-01 | 5/8 | 4 | 1 | 12/29/2025 | 3833 |   |
| 63183047 | 1027-01 | 4 | 6 | 1 | 12/29/2025 | 26852 |   |
| 70691610 | 1069-01 | 5/8 | 5 | 1 | 12/29/2025 | 32723 |   |
| 70827845 | 1154-01 | 3/4 | 5 | 1 | 12/29/2025 | 75908 |   |
| 63592393 | 1016-02 | 5/8 | 5 | 1 | 12/29/2025 | 70249 |   |
| 63970946 | 1108-01 | 1.5 | 4 | 1 | 12/29/2025 | 4982 |   |
| 70480331 | 1012-02 | 5/8 | 5 | 1 | 12/29/2025 | 69852 |   |
| 70627017 | 1062-01 | 5/8 | 4 | 1 | 12/29/2025 | 5673 |   |
| COMB1112 | 1112-02 | 2+5/8 |   |   | 12/29/2025 |   |   |
| 70985041 | 1112-02 | 2 | 6 | 1 | 12/29/2025 | 41362 | COMB1112 |
| 70684781 | 1112-02 | 5/8 | 5 | 1 | 12/29/2025 | 38500 | COMB1112 |
| 70970356 | 1130-02 | 3/4 | 4 | 1 | 12/29/2025 | 4702 |   |
| 70500304 | 1001-02 | 5/8 | 4 | 1 | 12/29/2025 | 5197 |   |
| 70310361 | 1033-02 | 1 | 5 | 1 | 12/29/2025 | 66653 |   |

… (372 more rows in the original file)

**Sheet: ServiceLines**

| Account | Line | Code | MeterID | Quantity |
|---|---|---|---|---|
| 1007-01 | 1 | SVCIN | 70204965 | 1 |
| 1007-01 | 2 | WRESL | 70204965 | 1 |
| 1007-01 | 3 | RESERV |   | 2 |
| 1007-01 | 4 | CITYFEE |   | 1 |
| 1045-01 | 1 | SVCIN | 70704242 | 1 |
| 1045-01 | 2 | WRESL | 70704242 | 1 |
| 1045-01 | 3 | RESERV |   | 2 |
| 1045-01 | 4 | CITYFEE |   | 1 |
| 1074-02 | 1 | SVCIN | 70149365 | 1 |
| 1074-02 | 2 | WRESL | 70149365 | 1 |
| 1074-02 | 3 | RESERV |   | 2 |
| 1074-02 | 4 | CITYFEE |   | 1 |
| 1098-01 | 1 | SVCIN | 70761561 | 1 |
| 1098-01 | 2 | WRESL | 70761561 | 1 |
| 1098-01 | 3 | RESERV |   | 2 |
| 1098-01 | 4 | CITYFEE |   | 1 |
| 1079-01 | 1 | SVCIN | 70204215 | 1 |
| 1079-01 | 2 | WRESL | 70204215 | 1 |
| 1079-01 | 3 | RESERV |   | 2 |
| 1079-01 | 4 | CITYFEE |   | 1 |
| 1139-01 | 1 | SVCIN | 70653518 | 1 |
| 1139-01 | 2 | WRESL | 70653518 | 1 |
| 1139-01 | 3 | RESERV |   | 2 |
| 1139-01 | 4 | CITYFEE |   | 1 |
| 1158-01 | 1 | SVCIN | 58133065 | 1 |
| 1158-01 | 2 | WRESL | 58133065 | 1 |
| 1158-01 | 3 | RESERV |   | 8 |
| 1158-01 | 4 | CITYFEE |   | 1 |
| 1044-01 | 1 | SVCIN | 70246699 | 1 |
| 1044-01 | 2 | WRESL | 70246699 | 1 |
| 1044-01 | 3 | RESERV |   | 2 |
| 1044-01 | 4 | CITYFEE |   | 1 |
| 1076-01 | 1 | SVCIN | 70122252 | 1 |
| 1076-01 | 2 | WRESL | 70122252 | 1 |
| 1076-01 | 3 | RESERV |   | 2 |
| 1076-01 | 4 | CITYFEE |   | 1 |
| 1067-01 | 1 | SVCIN | 58384699 | 1 |
| 1067-01 | 2 | WRESL | 58384699 | 1 |
| 1067-01 | 3 | RESERV |   | 2 |
| 1067-01 | 4 | CITYFEE |   | 1 |
| 1018-01 | 1 | SVCIN | 58952593 | 1 |
| 1018-01 | 2 | WRESL | 58952593 | 1 |
| 1018-01 | 3 | RESERV |   | 2 |
| 1018-01 | 4 | CITYFEE |   | 1 |
| 1003-01 | 1 | SVCIN | 70806922 | 1 |
| 1003-01 | 2 | WRESL | 70806922 | 1 |
| 1003-01 | 3 | RESERV |   | 2 |
| 1003-01 | 4 | CITYFEE |   | 1 |
| 1126-03 | 1 | SVCIN | 63756876 | 1 |
| 1126-03 | 2 | WRESL | 63756876 | 1 |
| 1126-03 | 3 | RESERV |   | 2 |
| 1143-02 | 1 | SVCIN | 58507370 | 1 |
| 1143-02 | 2 | WRESL | 58507370 | 1 |
| 1143-02 | 3 | RESERV |   | 2 |
| 1143-02 | 4 | CITYFEE |   | 1 |
| 1061-01 | 1 | SVCIN | 63593039 | 1 |
| 1061-01 | 2 | WRESL | 63593039 | 1 |
| 1061-01 | 3 | RESERV |   | 4 |
| 1061-01 | 4 | CITYFEE |   | 1 |

… (1,371 more rows in the original file)
