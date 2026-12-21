# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Territory\_07\_Calculations.xlsx

[Open the file](output/Territory_07_Calculations.xlsx) · Excel workbook, 364 KB

**Sheet: Guide**

| Territory 07 can liner market report: calculations |   |   |
|---|---|---|
| Evidence through November 16, 2026. For the Pricing Committee of December 4, 2026. |   |   |
| Sheet | What it holds | Source |
| Report\_figures | Every figure in the report with a link to its cell. Start here. |   |
| Checks | Reconciliations. All should read OK. |   |
| Assumptions | Every judgment, in yellow, with its basis. | 02, 06, 07, 11, 12 |
| C1\_Ship | Shipments by month and distributor | 01, 02 |
| C1\_Recon | Shipments against sell-through and stock, item by item; finds the Interlake gap | 01, 03 |
| C1\_Accounts | Every account and item, with the cause of each change | 03, 04 |
| C1\_Bridge | The decline by cause (report Table 1) | C1\_Recon, C1\_Accounts |
| C2\_Weights | Film weights and lab results | 05, 09 |
| C2\_Price | Price position against Lakemont, Ridge Choice, Castleton (Table 2) | 02, 05, 06, 07, 10, 12 |
| C3\_HP | Norwell Vantage HP (Table 3) | 02, 04, 08, 09 |
| C4\_Resin | Resin, index reset, January prices (Table 4) | 06, 11 |
| C5\_Exposure | 2027 exposure (Table 5) | 03, 04, 10 |
| C6\_Deviation | Cost of 10%; the recommended deviation (Table 6) | 02, 07, 12 |
| In\_ sheets | The source documents as entered. Blue figures are typed from the source. | 02 to 12 |
| Data\_Ship, Data\_Sell | The shipment file and the four distributor reports, line by line | 01, 03 |
| Source file numbers |   |   |
| 01 MPP Territory 07 shipments, January 2025 to October 2026 (csv) |   |   |
| 02 Price schedule D-26B (xlsx) |   |   |
| 03 Distributor sell-through and stock (xlsx) |   |   |
| 04 Field call notes, July to November 2026 (docx) |   |   |
| 05 Case weigh log (xlsx) |   |   |
| 06 Lakemont sheet LF-410 and letter of October 2 (pdf) |   |   |
| 07 Lakemont invoices 62918 and 63402 (scan) |   |   |
| 08 Norwell Vantage HP sheet, letter, quotation Q-26-3381 (pdf) |   |   |
| 09 Lab report 26-10-1187 (pdf) |   |   |
| 10 Mon-Yough bid tabulation 27-08 (pdf) |   |   |
| 11 Resin index (csv) |   |   |
| 12 SP-14 deviated pricing (docx) |   |   |
| Colour: blue = typed from a source; black = formula or label; yellow fill = judgment. Pounds are cases x nominal case weight unless the heading says measured. |   |   |

**Sheet: Report\_figures**

| Every calculated figure in the report, in report order |   |   |   |   |
|---|---|---|---|---|
| Values are live links. "Calculated at" is the cell to open; its precedents run to an input sheet, and each input sheet names the source file. |   |   |   |   |
| Section | Figure | Value | Calculated at | Source files (inputs numbering) |
| 1 | Shipments Aug-Oct 2025, lb | 370755 | C1\_Ship!B60 | 01, 02 |
| 1 | Shipments Aug-Oct 2026, lb | 251217 | C1\_Ship!C60 | 01, 02 |
| 1 | Decline, lb | -119538 | C1\_Ship!D60 | 01, 02 |
| 1 | Decline, % | -0.3224 | C1\_Ship!E60 | 01, 02 |
| 1 | July 2026 against July 2025, % | 0.4673 | C1\_Ship!D64 | 01, 02 |
| 1 | August 2026 against August 2025, % | -0.5124 | C1\_Ship!D65 | 01, 02 |
| 1 | September 2026 against September 2025, % | -0.3092 | C1\_Ship!D66 | 01, 02 |
| 1 | October 2026 against October 2025, % | -0.1434 | C1\_Ship!D67 | 01, 02 |
| 1 | July 2026 over July 2025, lb | 57937.3 | C1\_Ship!G42 | 01, 02 |
| 1 | Stock effect, five distributors, lb | -39192.1 | C1\_Bridge!B23 | 03, 02, 04 |
| 1 | Stock effect, five distributors, % of decline | 0.3279 | C1\_Bridge!C23 | 03, 02, 04 |
| 1 | Stock effect, four distributors with both counts, lb | -35814.1 | C1\_Bridge!B5 | 03, 02, 04 |
| 1 | Stock effect, four distributors with both counts, % of decline | 0.2996 | C1\_Bridge!C5 | 03, 02, 04 |
| 1 | Stock effect, Ten Mile, lb | -3378 | C1\_Bridge!B6 | 03, 02, 04 |
| 1 | Stock effect, Ten Mile, % of decline | 0.0283 | C1\_Bridge!C6 | 03, 02, 04 |
| 1 | Shenango Valley through Interlake, lb | -24096.3 | C1\_Bridge!B7 | 01, 03, 04 (09/03, 10/29) |
| 1 | Shenango Valley through Interlake, % of decline | 0.2016 | C1\_Bridge!C7 | 01, 03, 04 (09/03, 10/29) |
| 1 | Lost to competitors, lb | -46520.4 | C1\_Bridge!B25 | 03, 02, 04 |
| 1 | Lost to competitors, % of decline | 0.3892 | C1\_Bridge!C25 | 03, 02, 04 |
| 1 | Lakemont brand, all, lb | -17712.1 | C1\_Bridge!B24 | 03, 02, 04 |
| 1 | Lakemont brand, all, % of decline | 0.1482 | C1\_Bridge!C24 | 03, 02, 04 |
| 1 | Lakemont: Mon Valley, lb | -12403.8 | C1\_Bridge!B8 | 03, 02, 04 |
| 1 | Lakemont: Mon Valley, % of decline | 0.1038 | C1\_Bridge!C8 | 03, 02, 04 |
| 1 | Lakemont: Parkway, lb | -3718 | C1\_Bridge!B9 | 03, 02, 04 |
| 1 | Lakemont: Parkway, % of decline | 0.0311 | C1\_Bridge!C9 | 03, 02, 04 |
| 1 | Lakemont: Wilkinsburg, lb | -1590.3 | C1\_Bridge!B10 | 03, 02, 04 |
| 1 | Lakemont: Wilkinsburg, % of decline | 0.0133 | C1\_Bridge!C10 | 03, 02, 04 |
| 1 | Ridge Choice, lb | -16882.6 | C1\_Bridge!B11 | 03, 02, 04 |
| 1 | Ridge Choice, % of decline | 0.1412 | C1\_Bridge!C11 | 03, 02, 04 |
| 1 | Norwell: Riverbend, lb | -11925.7 | C1\_Bridge!B12 | 03, 02, 04 |
| 1 | Norwell: Riverbend, % of decline | 0.0998 | C1\_Bridge!C12 | 03, 02, 04 |
| 1 | Neville Forge closed, lb | -7954.5 | C1\_Bridge!B13 | 03, 04 (07/22) |
| 1 | Neville Forge closed, % of decline | 0.0665 | C1\_Bridge!C13 | 03, 04 (07/22) |
| 1 | Grant Street item change, lb | -3440.8 | C1\_Bridge!B14 | 03, 04 (08/13) |
| 1 | Grant Street item change, % of decline | 0.0288 | C1\_Bridge!C14 | 03, 04 (08/13) |
| 1 | Won from Castleton at Airport Corridor Hotels, lb | 1710 | C1\_Bridge!B15 | 03, 02, 04 |
| 1 | Won from Castleton at Airport Corridor Hotels, % of decline | -0.0143 | C1\_Bridge!C15 | 03, 02, 04 |
| 1 | All other accounts, net, lb | 46.9 | C1\_Bridge!B16 | 03, 02, 04 |
| 1 | All other accounts, net, % of decline | -0.0004 | C1\_Bridge!C16 | 03, 02, 04 |
| 1 | Ten Mile unexplained, lb | -90.5 | C1\_Bridge!B17 | 03, 02, 04 |
| 1 | Ten Mile unexplained, % of decline | 0.0008 | C1\_Bridge!C17 | 03, 02, 04 |
| 1 | Closure, item change, win and other, net, lb | -9728.9 | C1\_Bridge!B52 | 03, 02, 04 |
| 1 | Closure, item change, win and other, net, % of decline | 0.0814 | C1\_Bridge!C52 | 03, 02, 04 |
| 1 | Lakemont brand plus Ridge Choice, lb | -34594.7 | C1\_Bridge!B27 | 03, 02, 04 |
| 1 | Lakemont brand plus Ridge Choice, % of decline | 0.2894 | C1\_Bridge!C27 | 03, 02, 04 |
| 1 | Lakemont HDPE losses, lb | -13994.1 | C1\_Bridge!B28 | 03, 02, 04 |
| 1 | Lakemont HDPE losses, % of decline | 0.1171 | C1\_Bridge!C28 | 03, 02, 04 |
| 1 | Not lost to a competitor, lb | -73017.3 | C1\_Bridge!B26 | 03, 02, 04 |
| 1 | Not lost to a competitor, % of decline | 0.6108 | C1\_Bridge!C26 | 03, 02, 04 |
| 1 | Interlake gap, cases | -1259 | C1\_Recon!J39 | 01, 03 |
| 1 | July 31 stock above July 31, 2025, lb | 51868.6 | C1\_Bridge!D49 | 03, 02 |
| 1 | October 31 stock still above last year, lb | 16054.5 | C1\_Bridge!D48 | 03, 02 |
| 1 | Drawn from stock Aug-Oct 2026, lb | 29096.3 | C1\_Bridge!B51 | 03, 02 |
| 1 | Ridge Choice cases gained | 907 | C1\_Bridge!B44 | 03 |
| 1 | Sentry cases lost at the same accounts | -907 | C1\_Bridge!B43 | 03 |
| 1 | Ridge Choice, COUNTER / MISC, lb | -3203.6 | C1\_Bridge!B33 | 03, 02 |
| 1 | Ridge Choice, Greensburg Parish Schools, lb | -2099.1 | C1\_Bridge!B34 | 03, 02 |

… (274 more rows in the original file)

**Sheet: Checks**

| Checks |   |   |   |
|---|---|---|---|
| All should read OK. |   |   |   |
| Check | Value | Expected | Result |
| Bridge adds to shipment decline | 0 | 0 | OK |
| Chartiers reconciles, 2026 gap, cases | 0 | 0 | OK |
| Laurel Ridge reconciles, 2026 gap, cases | 0 | 0 | OK |
| Tri-Boro reconciles, 2026 gap, cases | 0 | 0 | OK |
| All four reconcile, 2025 gap, cases | 0 | 0 | OK |
| Data\_Ship row count, as in the source file | 1927 | 1927 | OK |
| Cases x price = extended amount, sum of differences | 0 | 0 | OK |
| CRD and RBL rows net to zero cases | 0 | 0 | OK |
| Account list covers all Muskingum sell-through, cases 2025+2026 | 0 | 0 | OK |
| Lakemont invoice extensions | 0 | 0 | OK |
| Invoice 62918 nominal weight recomputed less stated | 0 | 0 | OK |
| Invoice 63402 nominal weight recomputed less stated | 0 | 0 | OK |
| Nominal weights vs dimensions, largest difference % | 0 | 0 | OK |

**Sheet: Assumptions**

| Assumptions and judgments |   |   |
|---|---|---|
| Yellow cells are judgments. Change them and everything downstream moves. |   |   |
| Assumption | Value | Basis |
| Lakemont freight, \$ per nominal lb | 0.063 | Average of the two invoices; both work out at 6.30 cents \[07\]. Single-drop, Ashtabula to McKees Rocks. Other destinations not evidenced. |
| Lakemont distributor rebate, % of merchandise | 0.03 | Sheet LF-410 terms; both invoices show REBATE ENROLLED: Y \[06\]\[07\] |
| Muskingum rebate on liners | 0 | None in 2026 \[02\] |
| SP-14 floor, LLDPE, \$ per nominal lb | 1.18 | SP-14 s.3 \[12\] |
| SP-14 floor, HDPE, \$ per nominal lb | 1.26 | SP-14 s.3 \[12\] |
| Territory 07 allotment, Jan 1 to Jun 30, 2027 | 20000 | SP-14 s.5 \[12\] |
| Deviation requested by this office, % | 0.1 | Call note 11/10 \[04\]; B. Chavez memo Nov 17 |
| December 2026 LLDPE settlement used, cents/lb | 61 | JUDGMENT: December held at the November preliminary. Not a forecast; sensitivity on C4\_Resin. |
| December 2026 HDPE settlement used, cents/lb | 62 | JUDGMENT: as above |
| Aug-Oct quarter to year multiplier | 3.8749 | JUDGMENT: 2025 Territory 07 full-year pounds / Aug-Oct 2025 pounds. Assumes every account follows the territory pattern. Schools use the bid tab quantities instead. |
| October to year multiplier | 11.9277 | JUDGMENT: 2025 full-year pounds / October 2025 pounds |
| Film density factor, LLDPE, lb per cu in | 0.0332 | JUDGMENT: 0.92 g/cc. Used only to check nominal weights on C2\_Weights. |
| Film density factor, HDPE, lb per cu in | 0.0343 | JUDGMENT: 0.95 g/cc. Same use. |
| Micron per mil | 25.4 | Unit conversion |

**Sheet: C1\_Ship**

| 1. Shipments by month and distributor, nominal pounds |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Cases x nominal case weight from Data\_Ship. |   |   |   |   |   |   |   |
| Customer no. | 20114 | 20131 | 20158 | 20163 | 20127 |   |   |
| Month | Chartiers | Laurel Ridge | Shenango Valley | Ten Mile | Tri-Boro | Territory |   |
| 202501 | 47957.3 | 24418.3 | 9940.6 | 8760.3 | 23470.5 | 114547 |   |
| 202502 | 47149.8 | 23661 | 9825.2 | 8500.6 | 21508.3 | 110645 |   |
| 202503 | 52185.8 | 25473.5 | 10448.2 | 8858.9 | 24068.5 | 121035 |   |
| 202504 | 51330.1 | 26543.4 | 10924 | 9470.4 | 25049.4 | 123317 |   |
| 202505 | 52989.4 | 26813.2 | 10825.5 | 9386.4 | 25026.8 | 125041 |   |
| 202506 | 52228.8 | 26309.2 | 10309 | 9313.7 | 24046.5 | 122207 |   |
| 202507 | 52380.6 | 26595.6 | 10751.4 | 8830.3 | 25424 | 123982 |   |
| 202508 | 51849 | 26296.8 | 10564.9 | 9040.1 | 24622.9 | 122374 |   |
| 202509 | 54182.5 | 27495.2 | 11040.3 | 9470.6 | 25745.9 | 127934 |   |
| 202510 | 51020.6 | 25895.5 | 10389.4 | 8883.3 | 24257.8 | 120447 |   |
| 202511 | 49772.1 | 24416.2 | 10478.8 | 8350.4 | 22375.7 | 115393 |   |
| 202512 | 46556.5 | 23704.1 | 9478.3 | 8082.5 | 21910.6 | 109732 |   |
| 2025 total | 609602 | 307622 | 124976 | 106948 | 287507 | 1,436,654.50 |   |
| Multipliers used on the Assumptions sheet |   |   |   |   |   |   |   |
| Year / Aug-Oct quarter, 2025 |   |   |   |   |   |   | 3.8749 |
| Year / October, 2025 |   |   |   |   |   |   | 11.9277 |
| Month | Chartiers | Laurel Ridge | Shenango Valley | Ten Mile | Tri-Boro | Territory |   |
| 202601 | 48197.3 | 24404.6 | 9693.5 | 8668.2 | 23593.2 | 114557 |   |
| 202602 | 47122.6 | 23858.5 | 9516.2 | 8027.9 | 22585.1 | 111110 |   |
| 202603 | 50665.7 | 25541 | 9950.4 | 9179.8 | 25120.6 | 120458 |   |
| 202604 | 52110.1 | 27534.1 | 10468.7 | 9466.5 | 24694.7 | 124274 |   |
| 202605 | 54311.9 | 26617.5 | 11066 | 8747.7 | 25765.6 | 126509 |   |
| 202606 | 52724.8 | 25532 | 10189.6 | 9394.9 | 24364.3 | 122206 |   |
| 202607 | 78180.5 | 44534.7 | 14338.9 | 12765.6 | 32099.5 | 181919 |   |
| 202608 | 22798.8 | 11041.2 | 5674.8 | 5267.8 | 14880.8 | 59663.4 |   |
| 202609 | 37300.1 | 18123.2 | 0 | 8606.7 | 24353 | 88383 |   |
| 202610 | 43519.1 | 21121.2 | 0 | 10051 | 28479.4 | 103171 |   |
| 2026 Jan-Oct | 486931 | 248308 | 80898.1 | 90176.1 | 245936 | 1,152,249.30 |   |
| 2025 Jan-Oct | 513274 | 259502 | 105018 | 90514.6 | 243221 | 1,211,529.30 |   |
| Change % | -0.0513 | -0.0431 | -0.2297 | -0.0037 | 0.0112 | -0.0489 |   |
| July 2026 over July 2025, lb | 25799.9 | 17939.1 | 3587.5 | 3935.3 | 6675.5 | 57937.3 |   |
| August to October by distributor |   |   |   |   |   |   |   |
| Distributor | Aug-Oct 2025 | Aug-Oct 2026 | Change | Change % | Share of 2026 quarter | (2025 territory) |   |
| Chartiers | 157052 | 103618 | -53434.1 | -0.3402 | 0.4125 |   |   |
| Laurel Ridge | 79687.5 | 50285.6 | -29401.9 | -0.369 | 0.2002 |   |   |
| Shenango Valley | 31994.6 | 5674.8 | -26319.8 | -0.8226 | 0.0226 |   |   |
| Ten Mile | 27394 | 23925.5 | -3468.5 | -0.1266 | 0.0952 |   |   |
| Tri-Boro | 74626.6 | 67713.2 | -6913.4 | -0.0926 | 0.2695 |   |   |
| Territory 07 | 370755 | 251217 | -119538 | -0.3224 | 1 | 370755 |   |
| Month against same month, territory |   |   |   |   |   |   |   |
| Month | 2025 | 2026 | Change % |   |   |   |   |
| July | 123982 | 181919 | 0.4673 |   |   |   |   |
| August | 122374 | 59663.4 | -0.5124 |   |   |   |   |
| September | 127934 | 88383 | -0.3092 |   |   |   |   |
| October | 120447 | 103171 | -0.1434 |   |   |   |   |

**Sheet: C1\_Recon**

| 1. Reconciliation: shipments = sell-through + stock change, by distributor and item |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| If the three sources agree, the gap is zero. A gap means liners reached the distributor that Territory 07 did not ship. Cases, except the pounds column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Distributor | Item | Shipped 25 | Sold through 25 | Stock change 25 | Gap 25 | Shipped 26 | Sold through 26 | Stock change 26 | Gap 26 | lb/case | Gap 26 lb | Shipped chg lb | Sold chg lb | Stock swing lb |
| Chartiers | ST3339-13K | 893 | 845 | 48 | 0 | 639 | 721 | -82 | 0 | 16.7 | 0 | -4241.8 | -2070.8 | -2171 |
| Chartiers | ST4046-15K | 947 | 940 | 7 | 0 | 584 | 663 | -79 | 0 | 18.3 | 0 | -6642.9 | -5069.1 | -1573.8 |
| Chartiers | ST3858-15K | 1509 | 1515 | -6 | 0 | 645 | 786 | -141 | 0 | 22 | 0 | -19008 | -16038 | -2970 |
| Chartiers | ST4347-20K | 658 | 650 | 8 | 0 | 398 | 435 | -37 | 0 | 26.9 | 0 | -6994 | -5783.5 | -1210.5 |
| Chartiers | ST3858-12K | 61 | 60 | 1 | 0 | 54 | 59 | -5 | 0 | 17.6 | 0 | -123.2 | -17.6 | -105.6 |
| Chartiers | TR2433-08N | 2087 | 2005 | 82 | 0 | 1461 | 1622 | -161 | 0 | 17.1 | 0 | -10704.6 | -6549.3 | -4155.3 |
| Chartiers | TR3037-10N | 647 | 630 | 17 | 0 | 702 | 743 | -41 | 0 | 15 | 0 | 825 | 1695 | -870 |
| Chartiers | TR3340-13N | 360 | 350 | 10 | 0 | 324 | 349 | -25 | 0 | 23.2 | 0 | -835.2 | -23.2 | -812 |
| Chartiers | TR4048-16N | 748 | 725 | 23 | 0 | 500 | 548 | -48 | 0 | 20.8 | 0 | -5158.4 | -3681.6 | -1476.8 |
| Chartiers | TR4348-17N | 186 | 180 | 6 | 0 | 157 | 179 | -22 | 0 | 19 | 0 | -551 | -19 | -532 |
| Chartiers total |   | 8096 | 7900 | 196 | 0 | 5464 | 6105 | -641 | 0 |   | 0 | -53434.1 | -37557.1 | -15877 |
| Laurel Ridge | ST3339-13K | 826 | 785 | 41 | 0 | 278 | 350 | -72 | 0 | 16.7 | 0 | -9151.6 | -7264.5 | -1887.1 |
| Laurel Ridge | ST4046-15K | 355 | 340 | 15 | 0 | 90 | 133 | -43 | 0 | 18.3 | 0 | -4849.5 | -3788.1 | -1061.4 |
| Laurel Ridge | ST3858-15K | 756 | 735 | 21 | 0 | 361 | 473 | -112 | 0 | 22 | 0 | -8690 | -5764 | -2926 |
| Laurel Ridge | ST4347-20K | 375 | 365 | 10 | 0 | 324 | 363 | -39 | 0 | 26.9 | 0 | -1371.9 | -53.8 | -1318.1 |
| Laurel Ridge | ST3858-12K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17.6 | 0 | 0 | 0 | 0 |
| Laurel Ridge | TR2433-08N | 763 | 730 | 33 | 0 | 646 | 727 | -81 | 0 | 17.1 | 0 | -2000.7 | -51.3 | -1949.4 |
| Laurel Ridge | TR3037-10N | 364 | 350 | 14 | 0 | 310 | 352 | -42 | 0 | 15 | 0 | -810 | 30 | -840 |
| Laurel Ridge | TR3340-13N | 188 | 175 | 13 | 0 | 157 | 173 | -16 | 0 | 23.2 | 0 | -719.2 | -46.4 | -672.8 |
| Laurel Ridge | TR4048-16N | 298 | 280 | 18 | 0 | 243 | 281 | -38 | 0 | 20.8 | 0 | -1144 | 20.8 | -1164.8 |
| Laurel Ridge | TR4348-17N | 190 | 185 | 5 | 0 | 155 | 182 | -27 | 0 | 19 | 0 | -665 | -57 | -608 |
| Laurel Ridge total |   | 4115 | 3945 | 170 | 0 | 2564 | 3034 | -470 | 0 |   | 0 | -29401.9 | -16974.3 | -12427.6 |
| Shenango Valley | ST3339-13K | 329 | 325 | 4 | 0 | 55 | 324 | -14 | -255 | 16.7 | -4258.5 | -4575.8 | -16.7 | -300.6 |
| Shenango Valley | ST4046-15K | 137 | 130 | 7 | 0 | 21 | 127 | -8 | -98 | 18.3 | -1793.4 | -2122.8 | -54.9 | -274.5 |
| Shenango Valley | ST3858-15K | 212 | 205 | 7 | 0 | 40 | 205 | -9 | -156 | 22 | -3432 | -3784 | 0 | -352 |
| Shenango Valley | ST4347-20K | 182 | 180 | 2 | 0 | 36 | 183 | -9 | -138 | 26.9 | -3712.2 | -3927.4 | 80.7 | -295.9 |
| Shenango Valley | ST3858-12K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17.6 | 0 | 0 | 0 | 0 |
| Shenango Valley | TR2433-08N | 404 | 400 | 4 | 0 | 72 | 402 | -20 | -310 | 17.1 | -5301 | -5677.2 | 34.2 | -410.4 |
| Shenango Valley | TR3037-10N | 149 | 145 | 4 | 0 | 24 | 146 | -9 | -113 | 15 | -1695 | -1875 | 15 | -195 |
| Shenango Valley | TR3340-13N | 47 | 45 | 2 | 0 | 9 | 45 | -3 | -33 | 23.2 | -765.6 | -881.6 | 0 | -116 |
| Shenango Valley | TR4048-16N | 127 | 125 | 2 | 0 | 22 | 124 | -5 | -97 | 20.8 | -2017.6 | -2184 | -20.8 | -145.6 |
| Shenango Valley | TR4348-17N | 82 | 80 | 2 | 0 | 14 | 79 | -6 | -59 | 19 | -1121 | -1292 | -19 | -152 |
| Shenango Valley total |   | 1669 | 1635 | 34 | 0 | 293 | 1635 | -83 | -1259 |   | -24096.3 | -26319.8 | 18.5 | -2242 |
| Ten Mile | ST3339-13K | 330 | not released | no count | n/a | 284 | 324 | -40 | n/a | 16.7 | n/a | -768.2 | -100.2 | -668 |
| Ten Mile | ST4046-15K | 170 | not released | no count | n/a | 149 | 169 | -20 | n/a | 18.3 | n/a | -384.3 | -18.3 | -366 |
| Ten Mile | ST3858-15K | 260 | not released | no count | n/a | 225 | 258 | -33 | n/a | 22 | n/a | -770 | -44 | -726 |
| Ten Mile | ST4347-20K | 110 | not released | no count | n/a | 95 | 110 | -15 | n/a | 26.9 | n/a | -403.5 | 0 | -403.5 |
| Ten Mile | TR2433-08N | 310 | not released | no count | n/a | 275 | 310 | -35 | n/a | 17.1 | n/a | -598.5 | 0 | -598.5 |
| Ten Mile | TR3340-13N | 90 | not released | no count | n/a | 80 | 94 | -14 | n/a | 23.2 | n/a | -232 | 92.8 | -324.8 |
| Ten Mile | TR4048-16N | 130 | not released | no count | n/a | 115 | 129 | -14 | n/a | 20.8 | n/a | -312 | -20.8 | -291.2 |
| Ten Mile total |   | 1400 |   |   |   | 1223 | 1394 | -171 |   |   |   | -3468.5 | -90.5 | -3378 |
| Tri-Boro | ST3339-13K | 734 | 695 | 39 | 0 | 650 | 683 | -33 | 0 | 16.7 | 0 | -1402.8 | -200.4 | -1202.4 |
| Tri-Boro | ST4046-15K | 408 | 390 | 18 | 0 | 372 | 390 | -18 | 0 | 18.3 | 0 | -658.8 | 0 | -658.8 |
| Tri-Boro | ST3858-15K | 776 | 760 | 16 | 0 | 759 | 758 | 1 | 0 | 22 | 0 | -374 | -44 | -330 |
| Tri-Boro | ST4347-20K | 210 | 200 | 10 | 0 | 191 | 204 | -13 | 0 | 26.9 | 0 | -511.1 | 107.6 | -618.7 |
| Tri-Boro | ST3858-12K | 31 | 30 | 1 | 0 | 29 | 30 | -1 | 0 | 17.6 | 0 | -35.2 | 0 | -35.2 |
| Tri-Boro | TR2433-08N | 1002 | 970 | 32 | 0 | 843 | 881 | -38 | 0 | 17.1 | 0 | -2718.9 | -1521.9 | -1197 |
| Tri-Boro | TR3037-10N | 155 | 145 | 10 | 0 | 138 | 147 | -9 | 0 | 15 | 0 | -255 | 30 | -285 |
| Tri-Boro | TR3340-13N | 213 | 205 | 8 | 0 | 195 | 205 | -10 | 0 | 23.2 | 0 | -417.6 | 0 | -417.6 |
| Tri-Boro | TR4048-16N | 230 | 220 | 10 | 0 | 215 | 221 | -6 | 0 | 20.8 | 0 | -312 | 20.8 | -332.8 |
| Tri-Boro | TR4348-17N | 129 | 130 | -1 | 0 | 117 | 128 | -11 | 0 | 19 | 0 | -228 | -38 | -190 |
| Tri-Boro total |   | 3888 | 3745 | 143 | 0 | 3509 | 3647 | -138 | 0 |   | 0 | -6913.4 | -1645.9 | -5267.5 |
| Ten Mile: no 2025 count and no item sales. Sold-through 2026 is inferred (shipped less stock change) and compared with 2025 shipments; its 2025 stock change is not known, so "Sold chg" carries that uncertainty. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shenango Valley: the gap is liners sold or stocked with Muskingum labels that Territory 07 did not ship after August 27. Attributed to Interlake on call notes 09/03 and 10/29. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: C1\_Accounts**

| 1. Muskingum sell-through by account and item, with the cause assigned to each change |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cause codes in yellow are judgments, with the evidence beside them. Cases; pounds at nominal weight. |   |   |   |   |   |   |   |   |   |   |   |
| Distributor | Customer | Item | Aug-Oct 25 | Aug-Oct 26 | Change | lb/case | Change lb | Cause | Oct 25 | Oct 26 | Evidence |
| Chartiers | AIRPORT CORRIDOR HOTELS LLC | ST3339-13K | 110 | 109 | -1 | 16.7 | -16.7 | OTHER | 37 | 37 |   |
| Chartiers | AIRPORT CORRIDOR HOTELS LLC | TR2433-08N | 260 | 256 | -4 | 17.1 | -68.4 | OTHER | 79 | 78 |   |
| Chartiers | AIRPORT CORRIDOR HOTELS LLC | TR3037-10N | 0 | 114 | 114 | 15 | 1710 | WON | 0 | 66 | Castleton CF3037-10 down by the same amount in sell-through |
| Chartiers | BRIDGEVILLE FOOD COMMISSARY | ST3858-15K | 120 | 121 | 1 | 22 | 22 | OTHER | 39 | 40 |   |
| Chartiers | BRIDGEVILLE FOOD COMMISSARY | TR4348-17N | 130 | 130 | 0 | 19 | 0 | OTHER | 44 | 45 |   |
| Chartiers | CARNOT LOGISTICS PARK | ST3339-13K | 85 | 87 | 2 | 16.7 | 33.4 | OTHER | 26 | 26 |   |
| Chartiers | CARNOT LOGISTICS PARK | ST4347-20K | 90 | 87 | -3 | 26.9 | -80.7 | OTHER | 28 | 27 |   |
| Chartiers | CARNOT LOGISTICS PARK | TR4048-16N | 55 | 56 | 1 | 20.8 | 20.8 | OTHER | 18 | 18 |   |
| Chartiers | CORAOPOLIS COLD STORAGE | ST4046-15K | 80 | 83 | 3 | 18.3 | 54.9 | OTHER | 26 | 27 |   |
| Chartiers | CORAOPOLIS COLD STORAGE | ST4347-20K | 120 | 120 | 0 | 26.9 | 0 | OTHER | 39 | 38 |   |
| Chartiers | COUNTER / ALL OTHER | ST3339-13K | 190 | 188 | -2 | 16.7 | -33.4 | OTHER | 64 | 63 |   |
| Chartiers | COUNTER / ALL OTHER | ST3858-12K | 60 | 59 | -1 | 17.6 | -17.6 | OTHER | 20 | 19 |   |
| Chartiers | COUNTER / ALL OTHER | ST3858-15K | 130 | 126 | -4 | 22 | -88 | OTHER | 42 | 41 |   |
| Chartiers | COUNTER / ALL OTHER | ST4046-15K | 85 | 83 | -2 | 18.3 | -36.6 | OTHER | 27 | 26 |   |
| Chartiers | COUNTER / ALL OTHER | ST4347-20K | 45 | 45 | 0 | 26.9 | 0 | OTHER | 14 | 15 |   |
| Chartiers | COUNTER / ALL OTHER | TR2433-08N | 210 | 207 | -3 | 17.1 | -51.3 | OTHER | 70 | 68 |   |
| Chartiers | COUNTER / ALL OTHER | TR3037-10N | 90 | 88 | -2 | 15 | -30 | OTHER | 30 | 29 |   |
| Chartiers | COUNTER / ALL OTHER | TR3340-13N | 70 | 72 | 2 | 23.2 | 46.4 | OTHER | 23 | 23 |   |
| Chartiers | COUNTER / ALL OTHER | TR4048-16N | 80 | 80 | 0 | 20.8 | 0 | OTHER | 26 | 27 |   |
| Chartiers | COUNTER / ALL OTHER | TR4348-17N | 50 | 49 | -1 | 19 | -19 | OTHER | 16 | 16 |   |
| Chartiers | CRAFTON NURSING &amp; REHAB | ST4046-15K | 95 | 96 | 1 | 18.3 | 18.3 | OTHER | 31 | 32 |   |
| Chartiers | CRAFTON NURSING &amp; REHAB | TR3037-10N | 140 | 138 | -2 | 15 | -30 | OTHER | 44 | 45 |   |
| Chartiers | CRAFTON NURSING &amp; REHAB | TR3340-13N | 60 | 60 | 0 | 23.2 | 0 | OTHER | 19 | 18 |   |
| Chartiers | GRANT STREET TOWER MANAGEMENT | ST3858-15K | 250 | 0 | -250 | 22 | -5500 | SWITCH | 76 | 0 | Moved to Trimline 40x48, bag for bag; call note 08/13 |
| Chartiers | GRANT STREET TOWER MANAGEMENT | TR2433-08N | 140 | 142 | 2 | 17.1 | 34.2 | OTHER | 43 | 45 |   |
| Chartiers | GRANT STREET TOWER MANAGEMENT | TR3037-10N | 170 | 172 | 2 | 15 | 30 | OTHER | 52 | 50 |   |
| Chartiers | GRANT STREET TOWER MANAGEMENT | TR4048-16N | 0 | 99 | 99 | 20.8 | 2059.2 | SWITCH | 0 | 31 | Moved to Trimline 40x48, bag for bag; call note 08/13 |
| Chartiers | MON VALLEY BUILDING SERVICES | ST3858-15K | 90 | 91 | 1 | 22 | 22 | OTHER | 30 | 31 |   |
| Chartiers | MON VALLEY BUILDING SERVICES | TR2433-08N | 560 | 174 | -386 | 17.1 | -6600.6 | LAKEMONT | 175 | 0 | LH2433-8 and LH4048-16 in sell-through; call notes 08/19, 11/05 |
| Chartiers | MON VALLEY BUILDING SERVICES | TR3037-10N | 120 | 118 | -2 | 15 | -30 | OTHER | 39 | 38 |   |
| Chartiers | MON VALLEY BUILDING SERVICES | TR4048-16N | 400 | 121 | -279 | 20.8 | -5803.2 | LAKEMONT | 136 | 0 | LH2433-8 and LH4048-16 in sell-through; call notes 08/19, 11/05 |
| Chartiers | MONTOUR BUSINESS CAMPUS | ST3339-13K | 150 | 156 | 6 | 16.7 | 100.2 | OTHER | 48 | 50 |   |
| Chartiers | MONTOUR BUSINESS CAMPUS | TR2433-08N | 95 | 94 | -1 | 17.1 | -17.1 | OTHER | 31 | 31 |   |
| Chartiers | MONTOUR BUSINESS CAMPUS | TR4048-16N | 130 | 130 | 0 | 20.8 | 0 | OTHER | 42 | 41 |   |
| Chartiers | NEVILLE FORGE WORKS | ST3339-13K | 130 | 0 | -130 | 16.7 | -2171 | CLOSED | 43 | 0 | Plant closed, last heat June 26; call note 07/22 |
| Chartiers | NEVILLE FORGE WORKS | ST4347-20K | 215 | 0 | -215 | 26.9 | -5783.5 | CLOSED | 73 | 0 | Plant closed, last heat June 26; call note 07/22 |
| Chartiers | PARKWAY CENTER PROPERTIES | ST3858-15K | 205 | 36 | -169 | 22 | -3718 | LAKEMONT | 68 | 0 | LL3858X15 in sell-through; call note 08/20 |
| Chartiers | PARKWAY CENTER PROPERTIES | TR2433-08N | 130 | 128 | -2 | 17.1 | -34.2 | OTHER | 42 | 40 |   |
| Chartiers | PARKWAY CENTER PROPERTIES | TR4048-16N | 60 | 62 | 2 | 20.8 | 41.6 | OTHER | 19 | 19 |   |
| Chartiers | RIVERBEND HEALTH PARTNERS | ST3858-15K | 560 | 250 | -310 | 22 | -6820 | NORWELL | 179 | 0 | Vantage HP standard, agreement to December 2027; call note 09/15; HP cases in sell-through |
| Chartiers | RIVERBEND HEALTH PARTNERS | ST4046-15K | 540 | 261 | -279 | 18.3 | -5105.7 | NORWELL | 163 | 0 | Vantage HP standard, agreement to December 2027; call note 09/15; HP cases in sell-through |
| Chartiers | RIVERBEND HEALTH PARTNERS | ST4347-20K | 180 | 183 | 3 | 26.9 | 80.7 | OTHER | 59 | 61 |   |
| Chartiers | RIVERBEND HEALTH PARTNERS | TR2433-08N | 420 | 426 | 6 | 17.1 | 102.6 | OTHER | 135 | 137 |   |
| Chartiers | RIVERBEND HEALTH PARTNERS | TR3340-13N | 150 | 147 | -3 | 23.2 | -69.6 | OTHER | 50 | 51 |   |
| Chartiers | ROBINSON RETAIL PARTNERS | ST3339-13K | 180 | 181 | 1 | 16.7 | 16.7 | OTHER | 58 | 58 |   |
| Chartiers | ROBINSON RETAIL PARTNERS | ST3858-15K | 160 | 162 | 2 | 22 | 44 | OTHER | 54 | 52 |   |
| Chartiers | ROBINSON RETAIL PARTNERS | TR3340-13N | 70 | 70 | 0 | 23.2 | 0 | OTHER | 23 | 23 |   |
| Chartiers | SOUTH HILLS SENIOR LIVING | ST4046-15K | 140 | 140 | 0 | 18.3 | 0 | OTHER | 44 | 44 |   |
| Chartiers | SOUTH HILLS SENIOR LIVING | TR2433-08N | 190 | 195 | 5 | 17.1 | 85.5 | OTHER | 58 | 58 |   |
| Chartiers | SOUTH HILLS SENIOR LIVING | TR3037-10N | 110 | 113 | 3 | 15 | 45 | OTHER | 35 | 36 |   |
| Laurel Ridge | Blairsville Distribution Ctr | ST3858-15K | 110 | 109 | -1 | 22 | -22 | OTHER | 36 | 35 |   |
| Laurel Ridge | Blairsville Distribution Ctr | TR4048-16N | 150 | 153 | 3 | 20.8 | 62.4 | OTHER | 49 | 51 |   |
| Laurel Ridge | COUNTER / MISC | ST3339-13K | 130 | 63 | -67 | 16.7 | -1118.9 | RIDGE CHOICE | 42 | 13 | RC item up by about the same cases in sell-through; call notes 08/12, 09/22 |
| Laurel Ridge | COUNTER / MISC | ST3858-15K | 105 | 51 | -54 | 22 | -1188 | RIDGE CHOICE | 35 | 10 | RC item up by about the same cases in sell-through; call notes 08/12, 09/22 |
| Laurel Ridge | COUNTER / MISC | ST4046-15K | 95 | 46 | -49 | 18.3 | -896.7 | RIDGE CHOICE | 31 | 10 | RC item up by about the same cases in sell-through; call notes 08/12, 09/22 |
| Laurel Ridge | COUNTER / MISC | ST4347-20K | 40 | 40 | 0 | 26.9 | 0 | OTHER | 13 | 13 |   |
| Laurel Ridge | COUNTER / MISC | TR2433-08N | 140 | 139 | -1 | 17.1 | -17.1 | OTHER | 47 | 46 |   |

… (128 more rows in the original file)

**Sheet: C1\_Bridge**

| 1. Where the pounds went: Aug-Oct 2026 against Aug-Oct 2025 |   |   |   |   |
|---|---|---|---|---|
| Every line is nominal pounds. The lines add to the shipment decline with nothing left over. |   |   |   |   |
| Cause | Pounds | % of decline | Oct run rate, lb a month | How derived |
| Stock: July pre-buy worked off, four distributors | -35814.1 | 0.2996 |   | Stock change Aug-Oct 2026 less stock change Aug-Oct 2025, dated counts \[03\] |
| Stock: Ten Mile Supply | -3378 | 0.0283 |   | Rack count Jul 31 to Oct 30, 2026 \[03\]. No 2025 count, so its 2025 stock change is unknown |
| Shenango Valley now supplied through Interlake (Ohio territory) | -24096.3 | 0.2016 |   | Sell-through + stock change less Territory 07 shipments; call notes 09/03, 10/29 |
| Lakemont: Mon Valley Building Services, 24x33 and 40x48 HDPE (via Chartiers) | -12403.8 | 0.1038 | -5821.3 | C1\_Accounts |
| Lakemont: Parkway Center Properties, 38x58 LLDPE (via Chartiers) | -3718 | 0.0311 | -1496 | C1\_Accounts |
| Lakemont: Wilkinsburg Property Mgmt, 24x33 HDPE (via Tri-Boro) | -1590.3 | 0.0133 | -957.6 | C1\_Accounts |
| Ridge Choice: Laurel Ridge Paper private label, 8 named accounts and counter | -16882.6 | 0.1412 | -7524.7 | C1\_Accounts |
| Norwell Vantage HP: Riverbend Health Partners, 38x58 and 40x46 (via Chartiers) | -11925.7 | 0.0998 | -6920.9 | C1\_Accounts |
| Neville Forge Works closed | -7954.5 | 0.0665 |   | C1\_Accounts; call note 07/22 |
| Grant Street Tower: 38x58 LLDPE replaced by our own Trimline 40x48 | -3440.8 | 0.0288 |   | C1\_Accounts; call note 08/13 |
| Won from Castleton: Airport Corridor Hotels, 30x37 | 1710 | -0.0143 |   | C1\_Accounts |
| All other accounts, net | 46.9 | -0.0004 |   | C1\_Accounts |
| Ten Mile, not explained by the 2026 count | -90.5 | 0.0008 |   | 2026 shipments less 2026 stock change, against 2025 shipments |
| Sum of causes | -119538 | 1 |   |   |
| Shipment decline, from C1\_Ship | -119538 |   |   |   |
| Difference | 0 |   |   |   |
| Groups |   |   |   |   |
| Stock, all five distributors | -39192.1 | 0.3279 |   |   |
| Lakemont brand | -17712.1 | 0.1482 |   |   |
| Lost to competitors (Lakemont, Ridge Choice, Norwell) | -46520.4 | 0.3892 |   |   |
| Not lost to a competitor (stock, Interlake, closure, switch, win, other) | -73017.3 | 0.6108 |   |   |
| Lakemont brand plus Ridge Choice | -34594.7 | 0.2894 |   |   |
| Lakemont HDPE: Mon Valley and Wilkinsburg | -13994.1 | 0.1171 |   |   |
| Sell-through decline, four reporting distributors | -56158.8 | 0.4698 |   |   |
| Ridge Choice accounts, pounds lost Aug-Oct |   |   |   |   |
| COUNTER / MISC | -3203.6 |   |   |   |
| Greensburg Parish Schools | -2099.1 |   |   |   |
| Hempfield Plaza Mgmt | -2310.9 |   |   |   |
| Irwin Auto Exchange | -2389.3 |   |   |   |
| Jeannette Glass Works | -2046 |   |   |   |
| Ligonier Resort &amp; Spa | -1285.9 |   |   |   |
| Mt. Pleasant Care Center | -1518.9 |   |   |   |
| Norvelt Community Center | -976.8 |   |   |   |
| Unity Medical Arts | -1052.1 |   |   |   |
| Muskingum cases lost | -907 |   |   |   |
| Ridge Choice cases gained | 907 |   |   |   |
| Stock position, pounds |   |   |   |   |
|   | Oct 31 2025 | Oct 31 2026 | Excess still to work off | Four distributors with both counts |
| Muskingum liners on hand | 174708 | 190762 | 16054.5 |   |
| July 31 2026 over July 31 2025 |   |   | 51868.6 |   |
| Grant Street, dollars at D-26B: before / after a quarter | 7150 | 2831.4 |   |   |
| Drawn from stock Aug-Oct 2026, five distributors, lb | 29096.3 |   |   |   |
| Closure, item switch, win and all other, net, lb | -9728.9 | 0.0814 |   |   |

**Sheet: C2\_Weights**

| 2. Measured film weight against nominal, by item |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Average net film at label count from In\_Weights. The check column recomputes nominal weight from size, gauge and count. |   |   |   |   |   |   |   |   |
| Item | Maker | Cases weighed | Nominal lb | Measured net film lb | Short % | Beyond the schools' 5% rule? | Calculated from dimensions | Note |
| ST3339-13K | MUSKINGUM | 3 | 16.7 | 16.43 | -0.0162 | no | 16.6641 |   |
| ST4046-15K | MUSKINGUM | 5 | 18.3 | 16.956 | -0.0734 | YES | 18.3264 | MUSKINGUM item. 5 lots of 5 short, Tri-Boro and Laurel Ridge docks |
| ST3858-15K | MUSKINGUM | 3 | 22 | 21.7567 | -0.0111 | no | 21.9518 |   |
| ST4347-20K | MUSKINGUM | 2 | 26.9 | 26.305 | -0.0221 | no | 26.8389 |   |
| ST3858-12K | MUSKINGUM | 2 | 17.6 | 17.38 | -0.0125 | no | 17.5615 |   |
| TR2433-08N | MUSKINGUM | 3 | 17.1 | 16.9533 | -0.0086 | no | 17.1122 |   |
| TR3340-13N | MUSKINGUM | 2 | 23.2 | 22.93 | -0.0116 | no | 23.1728 |   |
| TR4048-16N | MUSKINGUM | 2 | 20.8 | 20.41 | -0.0187 | no | 20.742 |   |
| LL3339X13 | LAKEMONT | 3 | 16.7 | 14.8533 | -0.1106 | YES | 16.6641 |   |
| LL4046X15 | LAKEMONT | 3 | 18.3 | 16.15 | -0.1175 | YES | 18.3264 |   |
| LL3858X15 | LAKEMONT | 3 | 22 | 19.122 | -0.1308 | YES | 21.9518 | One of three cases also 3 bags short of count |
| LL4347X20 | LAKEMONT | 2 | 26.9 | 24.155 | -0.102 | YES | 26.8389 |   |
| LH2433-8 | LAKEMONT | 2 | 17.1 | 16.94 | -0.0094 | no | 17.1122 |   |
| LH4048-16 | LAKEMONT | 3 | 20.8 | 20.5433 | -0.0123 | no | 20.742 |   |
| LH3340-13 | LAKEMONT | 2 | 23.2 | 22.82 | -0.0164 | no | 23.1728 |   |
| RC3339 | RIDGE CHOICE | 3 | 16.7 | 14.8233 | -0.1124 | YES | 16.6641 |   |
| RC4046 | RIDGE CHOICE | 2 | 18.3 | 16.165 | -0.1167 | YES | 18.3264 |   |
| RC3858 | RIDGE CHOICE | 3 | 22 | 19.1733 | -0.1285 | YES | 21.9518 |   |
| VHP4046-09 | NORWELL | 2 | 16.5 | 16.325 | -0.0106 | no | 16.4938 |   |
| VHP3858-09 | NORWELL | 2 | 19.8 | 19.47 | -0.0167 | no | 19.7567 |   |
| Not weighed: TR3037-10N, TR4348-17N, LH3037-10, LH4348-17, VHP4347-12, any Castleton item. |   |   |   |   |   |   |   |   |
| Lot codes ZV 26-236 to ZV 26-273 on the 40x46 read as day-of-year (Aug 24 to Sep 30, 2026); Zanesville to confirm. Lots before ZV 26-236 were not weighed. |   |   |   |   |   |   |   |   |
| Group |   | Min short % | Max short % |   |   |   |   |   |
| Lakemont and Ridge Choice LLDPE |   | -0.102 | -0.1308 |   |   |   |   |   |
| Lakemont HDPE |   | -0.0094 | -0.0164 |   |   |   |   |   |
| Muskingum, all but 40x46 |   | -0.0086 | -0.0221 |   |   |   |   |   |
| 40x46, case by case |   |   |   |   |   |   |   |   |
| Lot |   |   | Nominal | Net film | Short % |   |   |   |
| ZV 26-236 3 |   |   | 18.3 | 16.87 | -0.0781 |   |   |   |
| ZV 26-240 3 |   |   | 18.3 | 17.01 | -0.0705 |   |   |   |
| ZV 26-257 3 |   |   | 18.3 | 16.86 | -0.0787 |   |   |   |
| ZV 26-260 3 |   |   | 18.3 | 17.02 | -0.0699 |   |   |   |
| ZV 26-273 1 |   |   | 18.3 | 17.02 | -0.0699 |   |   |   |
| 38x58 lab results, against Sentry 1.5 mil (sample A) |   |   |   |   |   |   |   |   |
| Sample | Item | Gauge vs label | Dart | Tear MD | Tear TD | Load |   |   |
| A | ST3858-15K | -0.0133 | 0 | 0 | 0 | 0 |   |   |
| B | LL3858X15 | -0.1333 | -0.1512 | -0.1805 | -0.1562 | -0.1549 |   |   |
| C | VHP3858-09 | -0.0111 | 0.3721 | -0.0341 | -0.2109 | -0.0282 |   |   |
| D | ST3858-12K | -0.0083 | -0.1977 | -0.2683 | -0.2656 | -0.2113 |   |   |
| E | ST4347-20K | -0.02 | 0 | 0 | 0 | 0 | 43x47: E is the base for F |   |
| F | VHP4347-12 | -0.0083 | 0.3074 | -0.2621 | -0.2989 | -0.2708 |   |   |
| Sentry 1.2 mil (D) against Lakemont "1.5 mil" (B) |   |   | -0.0548 | -0.1071 | -0.1296 | -0.0667 |   |   |

**Sheet: C2\_Price**

| 2. Price position against Lakemont, item by item |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Distributor net cost per case, delivered to the dock, after rebate. Lakemont at the 10,000 lb bracket, which is what both invoices show. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Muskingum item | Lakemont item | D-26B delivered | LF-410 10,000 lb+ | + Freight | - Rebate 3% | Lakemont net delivered | Gap \$ | Gap % | Gap % at 5,000-9,999 lb | Our measured lb | Their measured lb | Our \$ / measured lb | Their \$ / measured lb | Gap % per measured lb | SP-14 floor \$/case |
| ST3339-13K | LL3339X13 | 21.88 | 19.1 | 1.0521 | -0.573 | 19.5791 | -2.3009 | -0.1052 | -0.0883 | 16.43 | 14.8533 | 1.3317 | 1.3182 | -0.0102 | 19.706 |
| ST4046-15K | LL4046X15 | 23.79 | 20.64 | 1.1529 | -0.6192 | 21.1737 | -2.6163 | -0.11 | -0.0933 | 16.956 | 16.15 | 1.403 | 1.3111 | -0.0656 | 21.594 |
| ST3858-15K | LL3858X15 | 28.6 | 24.52 | 1.386 | -0.7356 | 25.1704 | -3.4296 | -0.1199 | -0.1033 | 21.7567 | 19.122 | 1.3145 | 1.3163 | 0.0013 | 25.96 |
| ST4347-20K | LL4347X20 | 34.7 | 30.81 | 1.6947 | -0.9243 | 31.5804 | -3.1196 | -0.0899 | -0.0726 | 26.305 | 24.155 | 1.3191 | 1.3074 | -0.0089 | 31.742 |
| TR2433-08N | LH2433-8 | 23.68 | 21.59 | 1.0773 | -0.6477 | 22.0196 | -1.6604 | -0.0701 | -0.0525 | 16.9533 | 16.94 | 1.3968 | 1.2999 | -0.0694 | 21.546 |
| TR3037-10N | LH3037-10 | 20.85 | 19.66 | 0.945 | -0.5898 | 20.0152 | -0.8348 | -0.04 | -0.0219 | not weighed | not weighed | not weighed | not weighed | not weighed | 18.9 |
| TR3340-13N | LH3340-13 | 31.9 | 29.74 | 1.4616 | -0.8922 | 30.3094 | -1.5906 | -0.0499 | -0.0319 | 22.93 | 22.82 | 1.3912 | 1.3282 | -0.0453 | 29.232 |
| TR4048-16N | LH4048-16 | 28.6 | 25.77 | 1.3104 | -0.7731 | 26.3073 | -2.2927 | -0.0802 | -0.0625 | 20.41 | 20.5433 | 1.4013 | 1.2806 | -0.0861 | 26.208 |
| TR4348-17N | LH4348-17 | 26.22 | 24.99 | 1.197 | -0.7497 | 25.4373 | -0.7827 | -0.0299 | -0.0114 | not weighed | not weighed | not weighed | not weighed | not weighed | 23.94 |
| ST3858-12K | no 1.2 mil | 23.06 |   |   |   |   |   |   |   |   |   |   |   |   | 20.768 |
| Average gap weighted by Aug-Oct 2026 Muskingum sell-through dollars |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Cases sold through | \$ at D-26B | \$ at Lakemont net |   |   |   |   |   |   |   |   |   |   |   |   |
| ST3339-13K | 2078 | 45466.6 | 40685.4 |   |   |   |   |   |   |   |   |   |   |   |   |
| ST4046-15K | 1313 | 31236.3 | 27801.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| ST3858-15K | 2222 | 63549.2 | 55928.6 |   |   |   |   |   |   |   |   |   |   |   |   |
| ST4347-20K | 1185 | 41119.5 | 37422.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| TR2433-08N | 3632 | 86005.8 | 79975.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| TR3037-10N | 1388 | 28939.8 | 27781.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| TR3340-13N | 772 | 24626.8 | 23398.9 |   |   |   |   |   |   |   |   |   |   |   |   |
| TR4048-16N | 1174 | 33576.4 | 30884.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| TR4348-17N | 568 | 14893 | 14448.4 |   |   |   |   |   |   |   |   |   |   |   |   |
| All nine |   | 369413 | 338326 | -0.0842 |   |   |   |   |   |   |   |   |   |   |   |
| Count of items where 10% off breaks the SP-14 floor (of 10) |   |   |   |   |   |   | 10 |   |   |   |   |   |   |   |   |
| Sentry 38x58 1.2 mil at schedule against Lakemont 38x58 "1.5 mil" net delivered |   |   |   |   |   |   | -0.0838 | -2.1104 |   |   |   |   |   |   |   |
| Sentry 40x46 \$/lb if brought to the weight standard of our 38x58 |   |   |   |   |   |   | 1.3145 | -0.0026 | Lakemont gap per measured lb after the fix |   |   |   |   |   |   |
| Other competitors: the only price evidence is resale bids to the schools (distributor margin included) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Muskingum (Tri-Boro) | Ridge Choice (Laurel Ridge) | Ridge Choice gap | Castleton (Penn-Ohio) | Castleton gap |   |   |   |   |   |   |   |   |   |   |
| ST3339-13K | 26.05 | 24.15 | -0.0729 | 26.6 | 0.0211 |   |   |   |   |   |   |   |   |   |   |
| ST3858-15K | 33.9 | 31.2 | -0.0796 | 34.4 | 0.0147 |   |   |   |   |   |   |   |   |   |   |
| TR4048-16N | 33.75 | none | none | 34.1 | 0.0104 |   |   |   |   |   |   |   |   |   |   |
| TR2433-08N | 26.8 | none | none | 27.45 | 0.0243 |   |   |   |   |   |   |   |   |   |   |
| ST4347-20K | 38.4 | none | none | 40.15 | 0.0456 |   |   |   |   |   |   |   |   |   |   |
| Not a manufacturer price comparison. What would settle it: one Ridge Choice supplier invoice or acknowledgment from Laurel Ridge, and one Castleton invoice from Chartiers or Shenango Valley, which both stock it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: C3\_HP**

| 3. Norwell Vantage HP against Sentry |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Delivered distributor price per bag. HP from quotation Q-26-3381; Sentry at D-26B. |   |   |   |   |   |   |   |   |   |   |
| HP item | Sentry item | HP \$/case | HP bags | HP \$/bag | Sentry \$/bag | Gap per bag % | HP \$/lb nominal | Sentry \$/lb nominal | Sentry \$/case to match HP per bag | SP-14 floor |
| VHP4046-09 | ST4046-15K | 30.6 | 150 | 0.204 | 0.2379 | -0.1425 | 1.8545 | 1.3 | 20.4 | 21.594 |
| VHP3858-09 | ST3858-15K | 36.6 | 150 | 0.244 | 0.286 | -0.1469 | 1.8485 | 1.3 | 24.4 | 25.96 |
| VHP4347-12 | ST4347-20K | 29.9 | 100 | 0.299 | 0.347 | -0.1383 | 1.8571 | 1.29 | 29.9 | 31.742 |
| Sentry 1.2 mil 38x58 |   |   |   |   | 0.2306 | 0.0581 | HP over Sentry 1.2 per bag |   |   |   |
| Lakemont 38x58 "1.5" |   |   |   |   | 0.2517 | -0.0306 | HP against Lakemont per bag |   |   |   |
| What HP is worth to a buyer who pays per bag, at distributor cost |   |   |   |   |   |   |   |   |   |   |
| Account | Sentry item | Bags a quarter (Aug-Oct 25) | Saving \$/bag | Saving \$ a quarter |   |   |   |   |   |   |
| Riverbend | ST4046-15K | 54000 | 0.0339 | 1830.6 |   |   |   |   |   |   |
| Riverbend | ST3858-15K | 56000 | 0.042 | 2352 |   |   |   |   |   |   |
| Total |   |   |   | 4182.6 |   |   |   |   |   |   |
| HP value at parity with Sentry 1.5 mil, 38x58, \$/case of 150 |   |   |   | 42.9 | 6.3 | saving per HP case |   |   |   |   |
| HP 38x58 over Sentry 1.5, by the case |   |   |   | 0.2797 |   |   |   |   |   |   |
| Trial log at Riverbend (call note 09/15) |   |   |   |   |   |   |   |   |   |   |
| HP failures / bags | 2 | 1500 | 0.0013 |   |   |   |   |   |   |   |
| Sentry 1.5 failures / bags | 3 | 1500 | 0.002 | One bag in 1,500 is not a measurable difference. |   |   |   |   |   |   |
| Muskingum pounds still sold in the sizes HP can replace, October 2026 |   |   |   |   |   |   |   |   |   |   |
| Item | Cases Oct 26 | lb Oct 26 | lb a year |   |   |   |   |   |   |   |
| ST3858-15K | 591 | 13002 | 155084 |   |   |   |   |   |   |   |
| ST4046-15K | 320 | 5856 | 69848.8 |   |   |   |   |   |   |   |
| Both |   | 18858 | 224933 |   |   |   |   |   |   |   |

**Sheet: C4\_Resin**

| 4. Resin, the Lakemont index reset, and January prices |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cents per lb from In\_Resin. December is an assumption (Assumptions sheet). |   |   |   |   |   |   |   |   |   |   |   |
| Quarterly average, cents/lb | LLDPE | HDPE | Months |   |   |   |   |   |   |   |   |
| Q2 2026 | 68.1667 | 66.3333 | Apr-Jun |   |   |   |   |   |   |   |   |
| Q3 2026 | 69.6667 | 68.3333 | Jul-Sep |   |   |   |   |   |   |   |   |
| Q4 2026 (Dec assumed) | 61.5 | 62.3333 | Oct, Nov prelim, Dec |   |   |   |   |   |   |   |   |
| October 1 reset (Q3 less Q2) | 1.5 | 2 |   |   |   |   |   |   |   |   |   |
| January 1 reset (Q4 less Q3) | -8.1667 | -6 |   |   |   |   |   |   |   |   |   |
| December settlement at which the reset would be zero | 85.5 | 80 |   |   |   |   |   |   |   |   |   |
| Reset if December settles 3 cents higher than November | -7.1667 | -5 |   |   |   |   |   |   |   |   |   |
| Reset if December settles 3 cents lower | -9.1667 | -7 |   |   |   |   |   |   |   |   |   |
| Resin against our own schedule |   |   |   |   |   |   |   |   |   |   |   |
|   | LLDPE | HDPE |   |   |   |   |   |   |   |   |   |
| D-26A to D-26B, cents per nominal lb (average of items) | 8.5211 | 9.0365 |   |   |   |   |   |   |   |   |   |
| D-26A to D-26B, % | 0.07 | 0.07 |   |   |   |   |   |   |   |   |   |
| Resin, June settlement to November preliminary | -10 | -7 |   |   |   |   |   |   |   |   |   |
| Resin, July peak to November preliminary | -11 | -8 |   |   |   |   |   |   |   |   |   |
| Resin, February (D-26A effective) to November preliminary | 1 | 3 |   |   |   |   |   |   |   |   |   |
| Resin, February to June settlement | 11 | 10 |   |   |   |   |   |   |   |   |   |
| SP-14 floor if moved cent for cent with resin since June, \$/lb | 1.08 | 1.19 | Arithmetic only. Only the Committee changes a floor. |   |   |   |   |   |   |   |   |
| Schedule change by item |   |   |   |   |   |   |   |   |   |   |   |
| Item | D-26A | D-26B | Cents per lb |   |   |   |   |   |   |   |   |
| ST3339-13K | 20.45 | 21.88 | 8.5629 |   |   |   |   |   |   |   |   |
| ST4046-15K | 22.23 | 23.79 | 8.5246 |   |   |   |   |   |   |   |   |
| ST3858-15K | 26.73 | 28.6 | 8.5 |   |   |   |   |   |   |   |   |
| ST4347-20K | 32.43 | 34.7 | 8.4387 |   |   |   |   |   |   |   |   |
| ST3858-12K | 21.55 | 23.06 | 8.5795 |   |   |   |   |   |   |   |   |
| TR2433-08N | 22.13 | 23.68 | 9.0643 |   |   |   |   |   |   |   |   |
| TR3037-10N | 19.49 | 20.85 | 9.0667 |   |   |   |   |   |   |   |   |
| TR3340-13N | 29.81 | 31.9 | 9.0086 |   |   |   |   |   |   |   |   |
| TR4048-16N | 26.73 | 28.6 | 8.9904 |   |   |   |   |   |   |   |   |
| TR4348-17N | 24.5 | 26.22 | 9.0526 |   |   |   |   |   |   |   |   |
| Lakemont index account, January 1, 2027, if December holds at the November preliminary |   |   |   |   |   |   |   |   |   |   |   |
| Muskingum item | LF-410 now | Reset \$/case | January price | Change % | Net delivered Jan | D-26B | Gap % now | Gap % January | SP-14 floor | Match inside floor in January? | January gap % per measured lb |
| ST3339-13K | 19.1 | -1.3638 | 17.7362 | -0.0714 | 18.2562 | 21.88 | -0.1052 | -0.1656 | 19.706 | NO | -0.0771 |
| ST4046-15K | 20.64 | -1.4945 | 19.1455 | -0.0724 | 19.724 | 23.79 | -0.11 | -0.1709 | 21.594 | NO | -0.1295 |
| ST3858-15K | 24.52 | -1.7967 | 22.7233 | -0.0733 | 23.4276 | 28.6 | -0.1199 | -0.1809 | 25.96 | NO | -0.068 |
| ST4347-20K | 30.81 | -2.1968 | 28.6132 | -0.0713 | 29.4495 | 34.7 | -0.0899 | -0.1513 | 31.742 | NO | -0.0758 |
| TR2433-08N | 21.59 | -1.026 | 20.564 | -0.0475 | 21.0244 | 23.68 | -0.0701 | -0.1121 | 21.546 | NO | -0.1114 |
| TR3037-10N | 19.66 | -0.9 | 18.76 | -0.0458 | 19.1422 | 20.85 | -0.04 | -0.0819 | 18.9 | yes | not weighed |
| TR3340-13N | 29.74 | -1.392 | 28.348 | -0.0468 | 28.9592 | 31.9 | -0.0499 | -0.0922 | 29.232 | NO | -0.0878 |
| TR4048-16N | 25.77 | -1.248 | 24.522 | -0.0484 | 25.0967 | 28.6 | -0.0802 | -0.1225 | 26.208 | NO | -0.1282 |
| TR4348-17N | 24.99 | -1.14 | 23.85 | -0.0456 | 24.3315 | 26.22 | -0.0299 | -0.072 | 23.94 | yes | not weighed |
| Sentry 38x58 1.2 mil at D-26B against Lakemont 38x58 in January |   |   |   |   | 23.06 |   |   | -0.0157 |   |   |   |
| Did the announced increases hold? |   |   |   |   |   |   |   |   |   |   |   |
| Item | Price before | Announced | Price seen after the effective date | Document |   |   |   |   |   | Held? |   |
| Lakemont LH2433-8 | 21.59 | 0.06 | 21.59 | Invoice 63402, Nov 9 (index account, exempt) |   |   |   |   |   | no increase |   |
| Lakemont LH4048-16 | 25.77 | 0.06 | 25.77 | Invoice 63402, Nov 9 (index account, exempt) |   |   |   |   |   | no increase |   |
| Lakemont LH2433-8 | 21.59 | 0.06 | 21.59 | Ack. 88417, Nov 10, published-price account; read, not copied |   |   |   |   |   | no increase |   |
| Lakemont LH3340-13 | 29.74 | 0.06 | 29.74 | Ack. 88417, Nov 10, published-price account; read, not copied |   |   |   |   |   | no increase |   |
| Norwell VHP3858-09 | 36.6 | 0.05 | 36.6 | Quotation Q-26-3381, Oct 27 |   |   |   |   |   | no increase |   |

… (15 more sheets in the original file: C5\_Exposure, C6\_Deviation, In\_Items, In\_LakemontSheet, In\_LakemontInv, In\_Norwell, In\_Resin, In\_Lab, In\_Weights, In\_Bid, In\_Stock, In\_Xref, In\_Notes, Data\_Ship, Data\_Sell)

## Territory\_07\_Can\_Liner\_Market\_Report.docx

[Open the file](output/Territory_07_Can_Liner_Market_Report.docx) · Word document, 48 KB

**To:** Barbara Chavez, Vice President, Sales, for the Pricing Committee of December 4, 2026. **From:** Muskingum line desk, Saw Mill Run Associates, Pittsburgh. **Copy:** Brenda Rahman.

Evidence through November 16, 2026. Pounds are cases times nominal case weight unless marked "measured". Numbers in brackets are source files, listed at the end. Workbook sheet names are given under each table.

#### Answers

**1.** **Where the pounds went.** August to October shipments fell 119,538 lb, 32.2%. **39,192 lb (32.8%)** was July pre-buy stock being used up. **24,096 lb (20.2%)** is Shenango Valley, still selling Muskingum but now supplied by Interlake through your Ohio territory. **46,520 lb (38.9%)** went to competitors: Lakemont brand 17,712, Laurel Ridge's private label 16,883, Norwell 11,926. The other 9,729 lb (8.1%) is a plant closure, an item change and small differences, net of one win.

**2.** **Price position.** Delivered and after rebate, Lakemont is 3.0% to 12.0% under you per case, not 12% across the board. On low density the case is lighter: per pound of film actually in the box, three of four items are within about 1%. On high density the weight is equal and the gap is real: 7.0% on 24x33, 8.0% on 40x48. Your own 40x46 is 7.3% light.

**3.** **New products.** Norwell Vantage HP costs 13.8% to 14.7% less per bag. In 38x58 it carries the same load as your 1.5 mil; in 43x47 it does not replace your 2.0 mil. It has taken Riverbend and is on trial at Hazelwood Technical College.

**4.** **First quarter prices go down.** Lakemont's index accounts reset January 1 by about 8.2 cents per lb on low density and 6.0 on high density. Neither Lakemont's announced 6% nor Norwell's 5% has shown up in an invoice, quotation or acknowledgment we have seen.

**5.** **Exposure not in the figures.** At October's rate the competitor losses above are worth about 271,000 lb a year, and the Mon-Yough schools take another 43,242 lb from January 1. Together that is 21.9% of 2025 shipments.

**6.** **No to the 10%.** Our office asked for it, and our own evidence does not support it. It would cost \$81,560 for January to June against a \$20,000 allotment, and it breaks the SP-14 floor on all ten items. We ask instead for **\$1,872 a 90-day term, \$3,744 for two**, on Trimline 24x33 and 40x48, for one account: Mon Valley Building Services through Chartiers. The ceiling, if Lakemont resets and you lower the floor, is **\$5,862**. The larger answers are not territory money: a weight challenge on the schools award, a correction to your 40x46, and a January review of the schedule and floors.

#### 1. Where did the pounds go?

**Table 1. The decline by cause, August to October 2026 against 2025**

| **Cause**                                                                     | **Pounds lost** | **Share**  | **Evidence**                                                                  |
|-------------------------------------------------------------------------------|-----------------|------------|-------------------------------------------------------------------------------|
| Stock: July pre-buy used up, four distributors                                | 35,814          | 30.0%      | Dated counts, both years \[03\]                                               |
| Stock: Ten Mile Supply                                                        | 3,378           | 2.8%       | 2026 rack counts; no 2025 count \[03\]                                        |
| Shenango Valley supplied through Interlake, Youngstown                        | 24,096          | 20.2%      | 1,259 cases sold or stocked that Territory 07 did not ship \[01\]\[03\]\[04\] |
| Lakemont: Mon Valley Building Services, 24x33 and 40x48, via Chartiers        | 12,404          | 10.4%      | Sell-through \[03\]; notes 8/19, 11/5                                         |
| Lakemont: Parkway Center Properties, 38x58, via Chartiers                     | 3,718           | 3.1%       | Sell-through \[03\]; note 8/20                                                |
| Lakemont: Wilkinsburg Property Mgmt, 24x33, via Tri-Boro                      | 1,590           | 1.3%       | Sell-through \[03\]; notes 9/24, 11/13                                        |
| Ridge Choice, Laurel Ridge private label: 33x39, 38x58, 40x46                 | 16,883          | 14.1%      | 907 Sentry cases out, 907 Ridge Choice in \[03\]                              |
| Norwell Vantage HP: Riverbend Health Partners, 38x58 and 40x46, via Chartiers | 11,926          | 10.0%      | Sell-through \[03\]; note 9/15                                                |
| Neville Forge Works closed                                                    | 7,954           | 6.7%       | Last heat June 26; note 7/22                                                  |
| Grant Street Tower: 38x58 replaced by Trimline 40x48                          | 3,441           | 2.9%       | Same bag count, your item; note 8/13                                          |
| Won from Castleton: Airport Corridor Hotels, 30x37                            | (1,710)         | (1.4%)     | Sell-through \[03\]                                                           |
| All other accounts, net, and Ten Mile unexplained                             | 44              | 0.0%       | \[03\]                                                                        |
| **Decline**                                                                   | **119,538**     | **100.0%** | **370,755 to 251,217 lb \[01\]**                                              |

Workbook: C1_Bridge, C1_Accounts, C1_Recon. At Chartiers, Laurel Ridge and Tri-Boro, shipments equal sell-through plus stock change on every item, to the case, in both years. Lines can differ by 1 lb from rounding.

**Stock.** July shipments were 57,937 lb over July 2025 because orders on hand at June 26 shipped at the old schedule. The effect is fading: shipments were 51.2% under last year in August, 30.9% in September, 14.3% in October, with Shenango at zero. Of the 51,869 lb of extra stock at July 31, 16,054 lb was left at October 31. Shipments will recover part of the decline with no price action, and that recovery should not be credited to one.

**Interlake.** Shenango's sell-through is level with 2025 and its rack carried only Muskingum labels on October 29, but we have not seen Interlake's orders. Your Interlake invoices for August to October, by ship-to, would settle it. Our territory credit depends on the answer, so check our figure.

**Ridge Choice is probably Lakemont film.** The cartons carry the same Ashtabula box maker's stamp and lot-code pattern as Lakemont's, and the cases are short by the same amount \[05\]. If so, Lakemont accounts for 34,595 lb, 28.9% of the decline. Laurel Ridge will not name the maker. A supplier invoice would settle it. Pounds lost by account: counter sales 3,204, Irwin Auto Exchange 2,389, Hempfield Plaza 2,311, Greensburg Parish Schools 2,099, Jeannette Glass 2,046, Mt. Pleasant Care Center 1,519, Ligonier Resort 1,286, Unity Medical Arts 1,052, Norvelt Community Center 977.

**Our own part.** Our notes record the Riverbend trial on July 14 and Ridge Choice on the shelf on August 12. They record no counter-offer at either account before the business moved. The "Lakemont is taking the business at 12%" report was one buyer's statement, passed on before we had checked it.

#### 2. What is our real price position?

**Basis.** Lakemont's price at its 10,000 lb bracket, plus freight at 6.3 cents per nominal lb from its invoices, less its 3% rebate, against D-26B, which is delivered and carries no rebate \[02\]\[06\]\[07\]. Film weights are from our scale: net of carton, at the labelled count, two to five cases an item \[05\].

**Table 2. Muskingum against Lakemont, distributor cost per case**

| **Item**         | **D-26B** | **Lakemont price** | **Lakemont net delivered** | **Gap per case** | **Our film, lb** | **Their film, lb** | **Gap per measured lb** | **SP-14 floor** | **Can match inside floor** |
|------------------|-----------|--------------------|----------------------------|------------------|------------------|--------------------|-------------------------|-----------------|----------------------------|
| 33x39 1.3 mil LD | \$21.88   | \$19.10            | \$19.58                    | −10.5%           | 16.4             | 14.9               | −1.0%                   | \$19.71         | No                         |
| 40x46 1.5 mil LD | \$23.79   | \$20.64            | \$21.17                    | −11.0%           | 17.0             | 16.1               | −6.6%                   | \$21.59         | No                         |
| 38x58 1.5 mil LD | \$28.60   | \$24.52            | \$25.17                    | −12.0%           | 21.8             | 19.1               | +0.1%                   | \$25.96         | No                         |
| 43x47 2.0 mil LD | \$34.70   | \$30.81            | \$31.58                    | −9.0%            | 26.3             | 24.2               | −0.9%                   | \$31.74         | No                         |
| 24x33 8 mic HD   | \$23.68   | \$21.59            | \$22.02                    | −7.0%            | 17.0             | 16.9               | −6.9%                   | \$21.55         | Yes                        |
| 30x37 10 mic HD  | \$20.85   | \$19.66            | \$20.02                    | −4.0%            | n/w              | n/w                | n/w                     | \$18.90         | Yes                        |
| 33x40 13 mic HD  | \$31.90   | \$29.74            | \$30.31                    | −5.0%            | 22.9             | 22.8               | −4.5%                   | \$29.23         | Yes                        |
| 40x48 16 mic HD  | \$28.60   | \$25.77            | \$26.31                    | −8.0%            | 20.4             | 20.5               | −8.6%                   | \$26.21         | Yes                        |
| 43x48 17 mic HD  | \$26.22   | \$24.99            | \$25.44                    | −3.0%            | n/w              | n/w                | n/w                     | \$23.94         | Yes                        |

LD low density, HD high density, n/w not weighed. 30x37 and 43x48 prices are from the sheet only; the other seven are confirmed on invoices. Weighted on your August to October mix the gap per case is 8.4%. At Lakemont's 5,000 lb bracket each gap is 1.7 to 1.9 points smaller. Workbook: C2_Price.

**Low density: they sell a lighter case.** Lakemont and Ridge Choice cases weigh 10.2% to 13.1% under nominal \[05\]. The laboratory measured Lakemont's 38x58 at 1.30 mil against a 1.5 label; it failed at 60 lb, yours at 71 \[09\]. Lakemont's bill of lading on invoice 62918 implies the same: 11.8% short on low density; invoice 63402, all high density, is 0.9% short \[07\]. That answers a 12% claim today. It will not after January 1, when the index reset puts Lakemont 6.8% to 13.0% under you per measured pound as well (C4_Resin).

**Your 40x46 is short too.** All five cases, five lots, weighed 7.0% to 7.9% under nominal. Your other seven items weighed run 0.9% to 2.2% under. Two accounts have complained (section 5). At proper weight the 6.6% gap per measured pound on this item closes to 0.3%.

**Other competitors.** Norwell is priced per bag in section 3. We have no Ridge Choice or Castleton distributor price. In the schools bid, resale prices with distributor margin included, Ridge Choice was 7.3% and 8.0% under Muskingum on two items, and Castleton was 1.0% to 4.6% over on five \[10\]. One supplier invoice for each would settle it.

#### 3. What are the new products worth, and where do they threaten us?

**Table 3. Norwell Vantage HP against Sentry (HP / Sentry)**

| **Size and claim**     | **Cost per bag** | **Gap per bag** | **Load, lb** | **Dart, g** | **Cross tear, g** | **Finding**                                                    |
|------------------------|------------------|-----------------|--------------|-------------|-------------------|----------------------------------------------------------------|
| 38x58: 0.9 mil for 1.5 | 24.4¢ / 28.6¢    | −14.7%          | 69 / 71      | 236 / 172   | 505 / 640         | Claim holds on load and dart. Cross tear is 21% lower.         |
| 40x46: 0.9 mil for 1.5 | 20.4¢ / 23.8¢    | −14.2%          | no test      | no test     | no test           | Not tested in the lab. Ran at Riverbend.                       |
| 43x47: 1.2 mil for 2.0 | 29.9¢ / 34.7¢    | −13.8%          | 70 / 96      | 302 / 231   | 610 / 870         | Claim fails on load and tear. Split on wet waste at Riverbend. |

Prices: quotation Q-26-3381, delivered, good for shipment through January 29, 2027 \[08\]; D-26B \[02\]. Tests: report 26-10-1187, repeatability 5% on load, 10% on dart and tear \[09\]. Workbook: C3_HP, C2_Weights.

**Worth.** HP looks 28% dearer by the case and 14.7% cheaper by the bag. A buyer who pays by the bag gets the same job in 38x58 for 4.2 cents less. At distributor cost that is \$4,183 a quarter on Riverbend's two sizes. Riverbend's trial log, 2 failures in 1,500 bags against your 3, shows no difference either way.

**Threat.** Buyers who budget per bag, in 38x58 and 40x46. You still sell 224,933 lb a year in those sizes at October's rate, but only Riverbend (gone through December 2027) and Hazelwood (decides in January) are known to buy that way. Price cannot meet it: matching HP needs \$24.40 on the 38x58 and \$20.40 on the 40x46, under floors of \$25.96 and \$21.59. It does not threaten the 43x47 or high density.

**Ridge Choice.** It is sold at the counter as "1.5 mil at a better price" and weighs what Lakemont's does. We have no laboratory test and no supplier price, so we put no value on it.

**You already have an answer to the light case.** Sentry 38x58 1.2 mil at \$23.06 is 8.4% under Lakemont's 38x58 delivered, with no deviation. It tested 5.5% to 13.0% below Lakemont's "1.5 mil" on the four measures, inside the combined repeatability of the tests \[09\]. It does not meet a 1.5 mil specification such as the schools'.

#### 4. Which way will prices move through the first quarter?

Down at Lakemont's index accounts, flat at Norwell through January 29, and no evidence of an increase anywhere.

**Table 4. Lakemont index price at January 1 if December resin holds at the November preliminary**

| **Item**         | **Lakemont price now** | **January price** | **Change** | **Gap to D-26B now** | **Gap to D-26B in January** |
|------------------|------------------------|-------------------|------------|----------------------|-----------------------------|
| 33x39 1.3 mil LD | \$19.10                | \$17.74           | −7.1%      | −10.5%               | −16.6%                      |
| 40x46 1.5 mil LD | \$20.64                | \$19.15           | −7.2%      | −11.0%               | −17.1%                      |
| 38x58 1.5 mil LD | \$24.52                | \$22.72           | −7.3%      | −12.0%               | −18.1%                      |
| 43x47 2.0 mil LD | \$30.81                | \$28.61           | −7.1%      | −9.0%                | −15.1%                      |
| 24x33 8 mic HD   | \$21.59                | \$20.56           | −4.8%      | −7.0%                | −11.2%                      |
| 30x37 10 mic HD  | \$19.66                | \$18.76           | −4.6%      | −4.0%                | −8.2%                       |
| 33x40 13 mic HD  | \$29.74                | \$28.35           | −4.7%      | −5.0%                | −9.2%                       |
| 40x48 16 mic HD  | \$25.77                | \$24.52           | −4.8%      | −8.0%                | −12.2%                      |
| 43x48 17 mic HD  | \$24.99                | \$23.85           | −4.6%      | −3.0%                | −7.2%                       |

Gaps are net delivered, per case. Each 3 cents on the December settlement moves the reset 1 cent. Workbook: C4_Resin.

**Resin.** Low density is 11 cents off its July peak and high density 8 \[11\]. The October to December average runs 61.5 and 62.3 cents against 69.7 and 68.3 the quarter before. December would have to settle at 85.5 cents on low density, or 80.0 on high, for the reset to be zero.

**Announced increases.** Norwell's 5% took effect October 1; its October 27 quotation is at spring prices \[08\]. Lakemont's 6% took effect November 2 for published-price accounts; index accounts such as Chartiers are exempt by its terms \[06\]. Our only sight of a published-price account is a November 10 acknowledgment at Laurel Ridge, two items at the old price. Mr. Whitfield read it and was not given a copy \[04\]. A January invoice to a published-price account would settle whether the 6% holds. We have no price evidence on Castleton.

**Your own schedule.** D-26B added 8.5 cents on low density and 9.0 on high. Resin has since fallen 10 and 7 cents from the June settlement it followed, and stands 1 and 3 cents above February, when D-26A took effect. Buyers are asking about it (notes 10/20, 11/4).

#### 5. What is exposed in 2027 that the figures do not show?

**Table 5. Exposure, pounds a year**

| **Business**                                                | **Pounds** | **Evidence**                                                         | **Note**                                                 |
|-------------------------------------------------------------|------------|----------------------------------------------------------------------|----------------------------------------------------------|
| **Already lost**                                            |            |                                                                      |                                                          |
| Accounts in section 1, at October's rate                    | 271,004    | The quarter showed 180,264 lb a year; most moved part way through it | Laurel Ridge 89,753, Riverbend 82,551, Mon Valley 69,435 |
| Mon-Yough schools, from January 1                           | 43,242     | 33x39, 38x58, 40x48 awarded to Chartiers on Lakemont \[10\]          | 32,010 lb can be contested on weight                     |
| **Undecided**                                               |            |                                                                      |                                                          |
| Hazelwood Technical College, 38x58 and 40x46                | 23,143     | HP trial in two dorms; note 10/22                                    | Decides in January; only 38x58 is in trial               |
| Crafton Nursing and Braddock Clinics, 40x46                 | 11,842     | "Feels thin", double bagging; note 10/6                              | Part of 69,849 lb in all Sentry 40x46                    |
| Laurel Ridge accounts still on Sentry in Ridge Choice sizes | 32,081     | Told "big ones stay on Sentry"; note 8/12                            | Blairsville, Donegal, Latrobe, Scottdale                 |
| Trimline 24x33 and 40x48 at Chartiers and Tri-Boro          | 169,764    | Equal Lakemont bag; gap widens in January                            | Schools excluded                                         |
| Chartiers, all items                                        | 401,514    | Mr. Ortiz, 9/10: will move the category without 10%                  | 41.2% of the quarter. Spoken, not written                |

Do not add the undecided lines; they overlap. Annual figures use the 2025 monthly pattern; the schools are the Council's estimated quantities. Workbook: C5_Exposure.

We cannot put odds on Chartiers leaving. Mr. Ortiz gave us both Lakemont invoices and still takes 43,519 lb a month. What would settle it is a written Lakemont offer on the whole category. Two trade-show remarks, that Castleton is for sale and that Lakemont is adding a line, have nothing behind them; we gave them no weight.

#### 6. What should Muskingum do?

**No to 10% across the territory.** (a) SP-14 does not allow it: the price falls below the floor on all ten items, and a deviation must name an item and an end user \[12\]. (b) It costs \$40,780 a term, 4.1 times the allotment over two. (c) 61.1% of the decline did not go to a competitor. (d) It would not recover Riverbend, which buys by the bag under agreement, or the schools, which are awarded. The losses that a price inside the floor could reverse are Lakemont high density at Mon Valley and Wilkinsburg, 11.7% of the decline.

**Table 6. Deviation requested: Mon Valley Building Services through Chartiers, January 1 to June 29, 2027**

| **Step (one replaces the next; costs do not add)**                                                     | **24x33: price / credit** | **40x48: price / credit** | **One term** | **Two terms** |
|--------------------------------------------------------------------------------------------------------|---------------------------|---------------------------|--------------|---------------|
| 1\. Match Lakemont's documented price. **Approve Dec 4.**                                              | \$22.02 / \$1.66          | \$26.31 / \$2.29          | \$1,872      | \$3,744       |
| 2\. Go to the present floor, once a January Lakemont invoice shows the reset. **Pre-authorize Dec 4.** | \$21.55 / \$2.13          | \$26.21 / \$2.39          | \$2,179      | \$4,357       |
| 3\. Match the January price. Only if the Committee lowers the high density floor. **Ceiling.**         | \$21.02 / \$2.66          | \$25.10 / \$3.50          | \$2,931      | \$5,862       |

Forecast 565 and 408 cases a term, his whole use of both sizes. Evidence: Lakemont invoice 63402, November 9, 25 days old at the meeting. The second term, from April 1, needs fresh evidence. Workbook: C6_Deviation.

The owner has no contract and told us he would return at even money (note 11/5). It is worth 18,148 lb a term. Step 1 alone will not be even money after January 1: Lakemont's delivered price should fall another \$1.00 and \$1.21 a case, to below the floor by \$0.53 and \$1.11. Chartiers must pass the credit through; we will get that and the owner's order in writing before any credit is claimed. **Nothing else is requested.** Wilkinsburg is \$284 a term, but Tri-Boro has shown no document. At the ceiling \$14,138 of the allotment is unused.

**Table 7. What is not price, and who does it**

| **Action**                                                                                                                                                                                                                                                                                                                                      | **At stake**                | **Who**                                                                         | **By**                      |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|---------------------------------------------------------------------------------|-----------------------------|
| **Correct the 40x46.** Check lots ZV 26-236 to 26-273 and back, correct the gauge, replace stock at Crafton and Braddock. Have the plant's finding before Tri-Boro files; Lakemont can weigh ours too.                                                                                                                                          | 69,849 lb a year            | Barbara Chavez to name the plant owner; Ngozi Hart and Wayne Peters at accounts | Check Dec 9, replace Dec 18 |
| **Contest schools items 1 and 2.** Tri-Boro asks the Purchasing Agent in writing to weigh the first deliveries and check the gauge certificate due with them. More than 5% under is nonconforming; two such deliveries can cancel the item \[10\]. Name both Lakemont and Ridge Choice, or the next bidder in line is Ridge Choice, also short. | 32,010 lb a year            | Wayne Peters with Tri-Boro; Zanesville supplies gauge certificates              | Dec 11                      |
| **Review D-26B and both floors on the December settlement.** Cent for cent since June the floors would be \$1.08 and \$1.19. Set the meeting date now: the first Friday is January 1. We have no cost data, so we propose no schedule figure.                                                                                                   | Gap of 7% to 18% in January | Ingrid Harvey; Pricing Committee                                                | January                     |
| **Offer Sentry 38x58 1.2 mil** at schedule to Parkway (two-case trial agreed) and Laurel Ridge, stated as 1.2 mil. Show Laurel Ridge the weights; ask for a chance to quote its private label.                                                                                                                                                  | 17,844 and 31,227 lb a year | W. Peters; Randy Whitfield                                                      | Dec 18                      |
| **Hazelwood:** run 1.5 and 1.2 mil beside HP in the dorms before the January decision.                                                                                                                                                                                                                                                          | 23,143 lb a year            | Ngozi Hart                                                                      | Start by Dec 14             |
| **Decide whether to make a thin high-strength liner.** Nothing in the present line meets HP per bag at equal strength. Riverbend reopens December 2027.                                                                                                                                                                                         | 82,551 lb a year            | Barbara Chavez                                                                  | First quarter               |
| **Confirm Interlake** shipments to Shenango and which territory is credited.                                                                                                                                                                                                                                                                    | 24,096 lb a quarter         | Ingrid Harvey                                                                   | Dec 18                      |

**The cost of the schools challenge.** It goes against two of your own distributors, Chartiers and Laurel Ridge, and Chartiers is 41.2% of shipments. Our weights come from cases bought at Chartiers and Laurel Ridge, not cases delivered to schools; the Council must weigh its own. We recommend it because the remedy is in the contract and costs no price. The 40x48 award stands: Lakemont's high density is at weight.

**Sources.** \[01\] shipment file. \[02\] schedule D-26B. \[03\] distributor sell-through and stock. \[04\] call notes. \[05\] case weigh log. \[06\] Lakemont sheet LF-410 and letter. \[07\] Lakemont invoices 62918, 63402. \[08\] Norwell sheet, letter, quotation. \[09\] lab report 26-10-1187. \[10\] schools bid tabulation 27-08. \[11\] resin index; November is preliminary. \[12\] SP-14. Every calculated figure above is listed with its cell in the workbook, sheet Report_figures.
