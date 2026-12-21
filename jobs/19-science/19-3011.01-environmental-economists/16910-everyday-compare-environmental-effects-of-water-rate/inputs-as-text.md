# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RP-2025-07\_price\_response.docx

[Open the file](inputs/RP-2025-07_price_response.docx) · Word document, 38 KB

#### Customer response to water rates: values for planning use

Great Miami Basin Water Authority, Resource Planning  
Prepared by Selam Henry \| Technical note RP-2025-07 \| September 18, 2025

##### What this note gives

Price elasticities of demand by customer class and season, estimated from our own billing records. Staff should use these values whenever a rate change is carried into a volume estimate, so that different pieces of work agree with each other.

##### Adopted values

| Class                     | Code | Oct-May central | Oct-May low | Oct-May high | Jun-Sep central | Jun-Sep low | Jun-Sep high |
|---------------------------|------|-----------------|-------------|--------------|-----------------|-------------|--------------|
| Single-family residential | SFR  | −0.11           | −0.05       | −0.17        | −0.34           | −0.22       | −0.46        |
| Multi-family              | MF   | −0.06           | −0.02       | −0.10        | −0.10           | −0.03       | −0.17        |
| Commercial                | COM  | −0.14           | −0.06       | −0.22        | −0.26           | −0.14       | −0.38        |
| Public / institutional    | PUB  | −0.10           | −0.03       | −0.17        | −0.41           | −0.18       | −0.64        |
| Industrial                | IND  | −0.22           | −0.08       | −0.36        | −0.22           | −0.08       | −0.36        |

Low and high are the ends of the 95% confidence interval, rounded. "Low" means the weaker response. For a range on a system total, move all classes and seasons to the low end together, then to the high end together. That overstates the range a little and we accept that.

##### How they were estimated

Fixed-effects panel regression, log of monthly use on log of commodity rate, January 2014 to December 2024, with account effects, month effects, temperature, rainfall and county employment. The period covers five rate changes. The sample was 9,400 residential accounts and all large accounts. Identification comes from the rate steps and from three member cities that joined our schedule in 2017 at different starting rates.

The price variable is our own commodity rate at the margin: the dollars per CCF on the last unit of the bill. Base charges were tested and had no measurable effect on use (coefficient −0.004, standard error 0.011). Sewer charges are set by the member cities and entered as a control.

##### How to apply them

- Use the constant-elasticity form: new use = old use × (new rate ÷ old rate) raised to the elasticity. Compare the posted rates directly, without an inflation adjustment.

- Values are for the first full year after a change. Longer-run response, as fixtures and landscapes turn over, is likely to be larger. We have not estimated it.

- The values hold for increases and decreases alike. Both occurred in the record.

- For rates with blocks, work bill by bill. The rate that matters is the one for the block in which the bill ends. If the response would carry a bill across a block edge, hold it at the edge. Residential use has many small bills and a few large ones, so a class-average bill will give the wrong answer.

- Wholesale customers buy under contract and were not part of the estimate. Treat their volume as unchanged by retail rates.

##### Limits

The largest single rate step in the record was 14%. The Authority has never had block or seasonal rates, so their use here rests on customers responding to the margin as they have to uniform rates. Public accounts are few, and their summer value is the least certain in the table.

## billing\_control\_totals\_2025.xlsx

[Open the file](inputs/billing_control_totals_2025.xlsx) · Excel workbook, 8 KB

**Sheet: Billed volume**

| Billed volume by class and service month, 2025 (CCF) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All accounts. From the billing system year-end close, report BR-41, run February 11, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Code | 2025-01 | 2025-02 | 2025-03 | 2025-04 | 2025-05 | 2025-06 | 2025-07 | 2025-08 | 2025-09 | 2025-10 | 2025-11 | 2025-12 | Total |
| Single-family residential | SFR | 514499 | 467215 | 523118 | 510271 | 650057 | 820750 | 943302 | 906268 | 764187 | 586730 | 498108 | 518514 | 7703019 |
| Multi-family | MF | 293653 | 262049 | 290694 | 284846 | 311759 | 312110 | 332563 | 333894 | 309456 | 303636 | 288574 | 301568 | 3624802 |
| Commercial | COM | 300441 | 269562 | 298116 | 296768 | 338659 | 391861 | 425966 | 432429 | 376604 | 327962 | 296176 | 303473 | 4058017 |
| Public / institutional | PUB | 91900 | 86687 | 92747 | 97949 | 146737 | 209740 | 233154 | 237933 | 200609 | 121934 | 90786 | 94073 | 1704249 |
| Industrial | IND | 299863 | 268224 | 304797 | 297130 | 305350 | 324626 | 346478 | 340391 | 325114 | 315842 | 289767 | 295885 | 3713467 |
| Wholesale (contract) | WHL | 120158 | 111533 | 121801 | 122561 | 132002 | 146884 | 158292 | 157388 | 137023 | 128968 | 119142 | 121184 | 1576936 |
| All classes |   | 1620514 | 1465270 | 1631273 | 1609525 | 1884564 | 2205971 | 2439755 | 2408303 | 2112993 | 1785072 | 1582553 | 1634697 | 22380490 |

**Sheet: Sample**

| Account sample behind billing\_sample\_2025.csv |   |   |   |   |
|---|---|---|---|---|
| Simple random draw within class, seed and draw list kept by Billing Systems (B. Hart) |   |   |   |   |
| Class | Code | Accounts on system | Accounts in sample | Accounts per sample account |
| Single-family residential | SFR | 112400 | 1200 | 93.6667 |
| Multi-family | MF | 3910 | 150 | 26.0667 |
| Commercial | COM | 8640 | 240 | 36 |
| Public / institutional | PUB | 785 | 90 | 8.7222 |
| Industrial | IND | 46 | 46 | 1 |
| Wholesale (contract) | WHL | 5 | 5 | 1 |
| Industrial and wholesale are complete. For the other classes the expanded sample lands within about 2% of billed volume in any month; scale to the billed volume sheet when you need totals. |   |   |   |   |

**Sheet: Fields**

| Field guide for billing\_sample\_2025.csv |   |
|---|---|
| One row per bill, except where a bill was cancelled |   |
| Field | Meaning |
| acct\_id | Masked account number. Same account, same number all year. |
| class | SFR, MF, COM, PUB, IND, WHL. Names on the Billed volume sheet. |
| meter\_in | Meter size in inches. 0.625 is the 5/8-inch residential meter. |
| svc\_month | Month the water was used (reads are prorated to calendar months). |
| usage\_ccf | Billed use, whole CCF. |
| read\_type | A actual read. E estimated read. X cancellation, carries the negative of the bill it cancels. R rebill that replaces a cancelled bill. Add the rows for an account and month to get the final bill. |
| (missing months) | Account opened or closed during 2025. |

## billing\_sample\_2025.csv

[Open the file](inputs/billing_sample_2025.csv) · CSV table, 588 KB

| acct\_id | class | meter\_in | svc\_month | usage\_ccf | read\_type |
|---|---|---|---|---|---|
| X100894 | SFR | 0.625 | 2025-01 | 4 | E |
| X100894 | SFR | 0.625 | 2025-02 | 4 | A |
| X100894 | SFR | 0.625 | 2025-03 | 4 | A |
| X100894 | SFR | 0.625 | 2025-04 | 3 | A |
| X100894 | SFR | 0.625 | 2025-05 | 5 | A |
| X100894 | SFR | 0.625 | 2025-06 | 7 | A |
| X100894 | SFR | 0.625 | 2025-07 | 9 | A |
| X100894 | SFR | 0.625 | 2025-08 | 8 | A |
| X100894 | SFR | 0.625 | 2025-09 | 6 | A |
| X100894 | SFR | 0.625 | 2025-10 | 5 | A |
| X100894 | SFR | 0.625 | 2025-11 | 4 | A |
| X100894 | SFR | 0.625 | 2025-12 | 4 | E |
| X101667 | SFR | 0.625 | 2025-01 | 3 | A |
| X101667 | SFR | 0.625 | 2025-02 | 3 | A |
| X101667 | SFR | 0.625 | 2025-03 | 3 | A |
| X101667 | SFR | 0.625 | 2025-04 | 3 | A |
| X101667 | SFR | 0.625 | 2025-05 | 4 | A |
| X101667 | SFR | 0.625 | 2025-06 | 4 | A |
| X101667 | SFR | 0.625 | 2025-07 | 3 | A |
| X101667 | SFR | 0.625 | 2025-08 | 3 | A |
| X101667 | SFR | 0.625 | 2025-09 | 4 | A |
| X101667 | SFR | 0.625 | 2025-10 | 3 | A |
| X101667 | SFR | 0.625 | 2025-11 | 3 | A |
| X101667 | SFR | 0.625 | 2025-12 | 3 | E |
| X102813 | SFR | 0.625 | 2025-01 | 2 | A |
| X102813 | SFR | 0.625 | 2025-02 | 2 | A |
| X102813 | SFR | 0.625 | 2025-03 | 2 | A |
| X102813 | SFR | 0.625 | 2025-04 | 2 | A |
| X102813 | SFR | 0.625 | 2025-05 | 2 | A |
| X102813 | SFR | 0.625 | 2025-06 | 3 | A |
| X102813 | SFR | 0.625 | 2025-07 | 3 | A |
| X102813 | SFR | 0.625 | 2025-08 | 3 | E |
| X102813 | SFR | 0.625 | 2025-09 | 3 | A |
| X102813 | SFR | 0.625 | 2025-10 | 3 | A |
| X102813 | SFR | 0.625 | 2025-11 | 3 | A |
| X102813 | SFR | 0.625 | 2025-12 | 3 | A |
| X103073 | SFR | 0.625 | 2025-01 | 2 | A |
| X103073 | SFR | 0.625 | 2025-02 | 2 | A |
| X103073 | SFR | 0.625 | 2025-03 | 2 | A |
| X103073 | SFR | 0.625 | 2025-04 | 2 | A |
| X103073 | SFR | 0.625 | 2025-05 | 5 | A |
| X103073 | SFR | 0.625 | 2025-06 | 7 | A |
| X103073 | SFR | 0.625 | 2025-07 | 8 | A |
| X103073 | SFR | 0.625 | 2025-08 | 11 | A |
| X103073 | SFR | 0.625 | 2025-09 | 8 | A |
| X103073 | SFR | 0.625 | 2025-10 | 4 | A |
| X103073 | SFR | 0.625 | 2025-11 | 2 | A |
| X103073 | SFR | 0.625 | 2025-12 | 2 | A |
| X104271 | SFR | 0.625 | 2025-01 | 3 | A |
| X104271 | SFR | 0.625 | 2025-02 | 4 | A |
| X104271 | SFR | 0.625 | 2025-03 | 5 | A |
| X104271 | SFR | 0.625 | 2025-04 | 4 | A |
| X104271 | SFR | 0.625 | 2025-05 | 4 | A |
| X104271 | SFR | 0.625 | 2025-06 | 4 | A |
| X104271 | SFR | 0.625 | 2025-07 | 4 | A |
| X104271 | SFR | 0.625 | 2025-08 | 5 | A |
| X104271 | SFR | 0.625 | 2025-09 | 5 | A |
| X104271 | SFR | 0.625 | 2025-10 | 4 | A |
| X104271 | SFR | 0.625 | 2025-11 | 4 | A |

… (20,458 more rows in the original file)

## emission\_factors\_2026.pdf

[Open the file](inputs/emission_factors_2026.pdf) · PDF, 3 KB

```
Great Miami Basin Water Authority  |  Sustainability Office  |  SO-EF-2026
Page 1
Planning emission factors, 2026
Sheet SO-EF-2026. Issued January 30, 2026 by Kwame Hanson, Sustainability Office. Replaces
SO-EF-2024.
These are the Authority's adopted planning values, rounded. They are for internal comparisons
and the annual greenhouse gas inventory. They are not for permit or regulatory filings.
Purchased electricity, RFC West grid region
Pollutant
Total output rate, lb per MWh
Non-baseload rate, lb per MWh
CO2e
940
1,620
NOx
0.48
0.86
SO2
0.50
0.94
Total output rate. The average of all generation in the region. Use it for the annual inventory,
where the question is our share of the grid.
Non-baseload rate. The plants that turn up and down with load. Use it when a project or policy
raises or lowers our electricity use.
Rates are per MWh generated. Our meters read delivered power. Grid losses in the region are
4.8% of generation, so divide metered MWh by 0.952 before applying a rate.
Treatment chemicals
Material
Upstream CO2e, tons per ton
delivered
Note
Quicklime (CaO)
1.20
Kiln fuel, calcination and haul from
northern Ohio
Carbon dioxide, liquid
0.35
Recarbonation; by-product source
Sodium hypochlorite, 12.5%
0.62
As delivered
Fluorosilicic acid, 23%
0.31
As delivered
Lime is the only chemical with a footprint large enough to matter in planning comparisons. The
other three together are under 4% of chemical emissions. Report lime separately from electricity,
since the first is upstream (scope 3) and the second is purchased power (scope 2).
Units
Ton means short ton, 2,000 lb, throughout. CO2e uses 100-year warming potentials from the
IPCC Fifth Assessment Report.
```

## operations\_record\_2023-2025.xlsx

[Open the file](inputs/operations_record_2023-2025.xlsx) · Excel workbook, 21 KB

**Sheet: Monthly 2023-25**

| Monthly operating record, 2023-2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Water Operations, G. Payne. Electricity is by utility meter account, calendarized |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Days | Eastbank Wellfield, MG | Stillwater Wellfield, MG | Total withdrawal, MG | Finished water to system, MG | Heating degree days (Dayton airport) | Well pumps, kWh | Treatment plant, kWh | High-service pumps, kWh | Booster stations, kWh | Shops and offices, kWh | Quicklime, tons | Lime residuals, dry tons |
| 2023-01-01 | 31 | 865.7 | 656.7 | 1522.4 | 1488.6 | 1119 | 751300 | 477600 | 1160200 | 210900 | 145000 | 1268 | 2872 |
| 2023-02-01 | 28 | 811.8 | 586.3 | 1398.1 | 1363.8 | 873 | 690400 | 427400 | 1082300 | 196000 | 134800 | 1133 | 2459 |
| 2023-03-01 | 31 | 890.5 | 638.5 | 1529 | 1495.9 | 686 | 749800 | 414700 | 1189700 | 204000 | 126900 | 1339 | 3057 |
| 2023-04-01 | 30 | 847.8 | 615.5 | 1463.3 | 1425.7 | 399 | 711900 | 388400 | 1121300 | 193700 | 107600 | 1231 | 2643 |
| 2023-05-01 | 31 | 991 | 725.8 | 1716.8 | 1675.1 | 175 | 846400 | 386300 | 1311700 | 220800 | 101100 | 1459 | 3022 |
| 2023-06-01 | 30 | 1157.2 | 835.5 | 1992.7 | 1946.2 | 18 | 957200 | 383300 | 1495700 | 243300 | 103600 | 1749 | 3969 |
| 2023-07-01 | 31 | 1294 | 912.4 | 2206.4 | 2155.9 | 1 | 1067200 | 400300 | 1679600 | 257900 | 108900 | 1824 | 4010 |
| 2023-08-01 | 31 | 1182.6 | 840.4 | 2023 | 1973.6 | 4 | 986600 | 389700 | 1518800 | 243600 | 109700 | 1710 | 3755 |
| 2023-09-01 | 30 | 1140.3 | 814 | 1954.3 | 1906.6 | 85 | 939900 | 388400 | 1492200 | 241000 | 101800 | 1629 | 3468 |
| 2023-10-01 | 31 | 951.4 | 656.4 | 1607.8 | 1570.3 | 333 | 791600 | 386100 | 1210900 | 203000 | 106600 | 1361 | 2926 |
| 2023-11-01 | 30 | 826.9 | 621 | 1447.9 | 1414.9 | 724 | 718800 | 416800 | 1134400 | 196000 | 126000 | 1222 | 2667 |
| 2023-12-01 | 31 | 890.3 | 651 | 1541.3 | 1506.2 | 899 | 756700 | 451900 | 1188300 | 207900 | 132800 | 1326 | 2991 |
| 2024-01-01 | 31 | 887 | 634.7 | 1521.7 | 1487 | 1182 | 742900 | 480400 | 1163100 | 214000 | 151100 | 1312 | 2891 |
| 2024-02-01 | 29 | 833.3 | 606.3 | 1439.6 | 1403.3 | 876 | 700000 | 432400 | 1089300 | 199800 | 134700 | 1203 | 2704 |
| 2024-03-01 | 31 | 877.5 | 636.4 | 1513.9 | 1478.9 | 676 | 733600 | 426300 | 1142600 | 206300 | 123800 | 1245 | 2775 |
| 2024-04-01 | 30 | 839.1 | 615.6 | 1454.7 | 1419.9 | 439 | 712500 | 394400 | 1129200 | 190900 | 111300 | 1239 | 2765 |
| 2024-05-01 | 31 | 899.6 | 643.8 | 1543.4 | 1507.6 | 190 | 739000 | 367300 | 1182500 | 197900 | 103700 | 1276 | 2805 |
| 2024-06-01 | 30 | 1124.1 | 840.7 | 1964.8 | 1917.1 | 17 | 961800 | 383200 | 1506700 | 237700 | 103000 | 1626 | 3536 |
| 2024-07-01 | 31 | 1267 | 877.1 | 2144.1 | 2094 | 1 | 1032000 | 389300 | 1615100 | 256000 | 112700 | 1806 | 3970 |
| 2024-08-01 | 31 | 1217.7 | 844.3 | 2062 | 2013.2 | 4 | 996000 | 393500 | 1569400 | 244200 | 105500 | 1721 | 3601 |
| 2024-09-01 | 30 | 1032.4 | 733.1 | 1765.5 | 1725.1 | 77 | 855500 | 370700 | 1335200 | 225200 | 97500 | 1478 | 3412 |
| 2024-10-01 | 31 | 928.8 | 666.5 | 1595.3 | 1556.2 | 372 | 775400 | 390100 | 1211600 | 209100 | 103900 | 1366 | 3033 |
| 2024-11-01 | 30 | 839.8 | 615.6 | 1455.4 | 1421.4 | 695 | 701100 | 421800 | 1114800 | 203300 | 119800 | 1229 | 2607 |
| 2024-12-01 | 31 | 878.3 | 646.6 | 1524.9 | 1490.3 | 1011 | 750500 | 452400 | 1164300 | 209000 | 143200 | 1293 | 2895 |
| 2025-01-01 | 31 | 878.3 | 636.7 | 1515 | 1480.2 | 1305 | 733500 | 484700 | 1151500 | 206200 | 154100 | 1253 | 2769 |
| 2025-02-01 | 28 | 798 | 577.3 | 1375.3 | 1341.6 | 963 | 664600 | 438300 | 1062000 | 189500 | 135200 | 1152 | 2638 |
| 2025-03-01 | 31 | 866 | 629.6 | 1495.6 | 1459.5 | 784 | 719600 | 425900 | 1156700 | 205500 | 129300 | 1296 | 2962 |
| 2025-04-01 | 30 | 836.9 | 601.8 | 1438.7 | 1404.7 | 434 | 701200 | 392500 | 1097100 | 193700 | 107100 | 1220 | 2708 |
| 2025-05-01 | 31 | 957.7 | 701.1 | 1658.8 | 1621.4 | 171 | 806700 | 381800 | 1255100 | 214500 | 100400 | 1397 | 2853 |
| 2025-06-01 | 30 | 1095.1 | 800.1 | 1895.2 | 1851.6 | 17 | 922000 | 375700 | 1437200 | 229600 | 103200 | 1653 | 3568 |
| 2025-07-01 | 31 | 1213.9 | 879.9 | 2093.8 | 2042 | 1 | 1026900 | 393900 | 1570200 | 252500 | 111300 | 1797 | 4077 |
| 2025-08-01 | 31 | 1191.2 | 865.8 | 2057 | 2005.9 | 4 | 992200 | 390100 | 1556000 | 252200 | 105000 | 1740 | 3731 |
| 2025-09-01 | 30 | 1057.9 | 761.7 | 1819.6 | 1777.9 | 78 | 877400 | 386700 | 1383700 | 222100 | 101600 | 1501 | 3378 |
| 2025-10-01 | 31 | 920 | 663.8 | 1583.8 | 1547.4 | 364 | 766200 | 389300 | 1211500 | 206500 | 105300 | 1315 | 2842 |
| 2025-11-01 | 30 | 830.8 | 599.3 | 1430.1 | 1394.2 | 676 | 699700 | 407000 | 1095500 | 201200 | 123900 | 1216 | 2672 |
| 2025-12-01 | 31 | 881.2 | 633.7 | 1514.9 | 1476.6 | 900 | 745800 | 444400 | 1154400 | 208600 | 137900 | 1283 | 2793 |

**Sheet: Daily 2025**

| Daily groundwater withdrawal, 2025 (million gallons) |   |   |   |
|---|---|---|---|
| Wellfield master meters |   |   |   |
| Date | Eastbank | Stillwater | Combined |
| 2025-01-01 | 27.59 | 21.48 | 49.07 |
| 2025-01-02 | 28.68 | 20.43 | 49.11 |
| 2025-01-03 | 27.85 | 20.77 | 48.62 |
| 2025-01-04 | 28.41 | 20.53 | 48.94 |
| 2025-01-05 | 27.76 | 20.26 | 48.02 |
| 2025-01-06 | 27.87 | 20.89 | 48.76 |
| 2025-01-07 | 28.65 | 20.69 | 49.34 |
| 2025-01-08 | 29.33 | 20.67 | 50 |
| 2025-01-09 | 30.67 | 20.19 | 50.86 |
| 2025-01-10 | 29 | 21.42 | 50.42 |
| 2025-01-11 | 29.28 | 20.97 | 50.25 |
| 2025-01-12 | 29.41 | 20.17 | 49.58 |
| 2025-01-13 | 27.69 | 21.39 | 49.08 |
| 2025-01-14 | 28.34 | 20.85 | 49.19 |
| 2025-01-15 | 27.97 | 20.94 | 48.91 |
| 2025-01-16 | 27.7 | 20.44 | 48.14 |
| 2025-01-17 | 26.65 | 20.71 | 47.36 |
| 2025-01-18 | 28.42 | 19 | 47.42 |
| 2025-01-19 | 27.56 | 19.34 | 46.9 |
| 2025-01-20 | 27.22 | 20.23 | 47.45 |
| 2025-01-21 | 28.65 | 19.92 | 48.57 |
| 2025-01-22 | 27.34 | 20.95 | 48.29 |
| 2025-01-23 | 27.09 | 21.59 | 48.68 |
| 2025-01-24 | 27.78 | 21.66 | 49.44 |
| 2025-01-25 | 28.37 | 20.14 | 48.51 |
| 2025-01-26 | 28.48 | 20.35 | 48.83 |
| 2025-01-27 | 28.21 | 21.18 | 49.39 |
| 2025-01-28 | 30.04 | 18.97 | 49.01 |
| 2025-01-29 | 28.22 | 19.92 | 48.14 |
| 2025-01-30 | 29.64 | 20.29 | 49.93 |
| 2025-01-31 | 28.46 | 20.34 | 48.8 |
| 2025-02-01 | 27.98 | 20.54 | 48.52 |
| 2025-02-02 | 26.99 | 21.07 | 48.06 |
| 2025-02-03 | 27.99 | 20.44 | 48.43 |
| 2025-02-04 | 28.33 | 21.43 | 49.76 |
| 2025-02-05 | 29 | 20.91 | 49.91 |
| 2025-02-06 | 28.79 | 20.91 | 49.7 |
| 2025-02-07 | 28.61 | 20.29 | 48.9 |
| 2025-02-08 | 28.45 | 20.45 | 48.9 |
| 2025-02-09 | 29.57 | 20.21 | 49.78 |
| 2025-02-10 | 29.03 | 21.27 | 50.3 |
| 2025-02-11 | 28.79 | 21.19 | 49.98 |
| 2025-02-12 | 28.41 | 21.11 | 49.52 |
| 2025-02-13 | 29.42 | 20.04 | 49.46 |
| 2025-02-14 | 27.76 | 21.91 | 49.67 |
| 2025-02-15 | 29.09 | 20.55 | 49.64 |
| 2025-02-16 | 29.07 | 21.07 | 50.14 |
| 2025-02-17 | 29.41 | 20.83 | 50.24 |
| 2025-02-18 | 28.93 | 20.99 | 49.92 |
| 2025-02-19 | 28.67 | 20.45 | 49.12 |
| 2025-02-20 | 27.57 | 20.59 | 48.16 |
| 2025-02-21 | 27.83 | 20.22 | 48.05 |
| 2025-02-22 | 27.92 | 19.78 | 47.7 |
| 2025-02-23 | 28.74 | 19.46 | 48.2 |
| 2025-02-24 | 28.67 | 20 | 48.67 |
| 2025-02-25 | 29.67 | 19.16 | 48.83 |
| 2025-02-26 | 27.55 | 20.14 | 47.69 |

… (308 more rows in the original file)

**Sheet: Water audit 2025**

| 2025 water audit summary (million gallons) |   |   |
|---|---|---|
| From the annual audit filed March 2026 |   |   |
| Line | MG | Basis |
| Finished water to system | 19403 | High-service discharge meters |
| Billed, retail and wholesale | 16741.8 | Billing system |
| Unbilled authorized use | 158 | Hydrant flushing, fire service, main disinfection |
| Apparent losses | 312 | Meter under-registration and billing error, estimated |
| Real losses | 2191.2 | Background leakage, main and service breaks, by difference |

**Sheet: Notes**

- Operating notes for data users
- Plant use (filter backwash, softener blowdown, sampling) is the difference between withdrawal and finished water. It runs at about 2.4% of finished water in every season.
- Leakage follows system pressure and winter breaks. We have not seen it move with customer demand.
- Well, high-service and booster electricity follows flow. The treatment plant and the shops carry a good deal of load that does not: building heat, lighting, controls, residuals dewatering on a fixed schedule.
- No pumps or drives were replaced and no pressure zones were changed in 2023-2025, so the three years can be read together.
- October 2024 booster account: two of eleven stations were estimated by the power company.
- Summer 2025 was close to normal: May-September rain at the airport was 3% under the 30-year mean.
- Contact: Gregory Payne, Water Operations. Updated April 10, 2026.

## rate\_options\_2027\_rev\_Apr8.xlsx

[Open the file](inputs/rate_options_2027_rev_Apr8.xlsx) · Excel workbook, 10 KB

**Sheet: Options**

| 2027 Retail Water Rate Options |   |   |   |   |
|---|---|---|---|---|
| Great Miami Basin Water Authority  \|  Linden &amp; Voss Utility Advisors, project 25-118  \|  Revised draft, April 8, 2026 |   |   |   |   |
| No. | Option | What changes | Test-year revenue (\$000) | Change from current |
| Current | Current rates | Rates in effect since January 1, 2024. Same commodity rate all year, all usage. | 75009 |   |
| 1 | Across-the-board | Base charges and commodity rates for every retail class rise 9%. | 81697 | 0.0892 |
| 2 | Base charge | Base charges rise about 48%. Commodity rates for every retail class fall 4%. | 81726 | 0.0895 |
| 3 | Residential blocks | Single-family residential moves to three blocks per monthly bill. Base charges, and all other classes, as Option 1. | 81698 | 0.0892 |
| 4 | Summer rate | Commodity rates about 21% higher for June-September service, every retail class. October-May commodity rates stay at current. Base charges as Option 1. | 81692 | 0.0891 |
| Notes |   |   |   |   |
| 1. Every option is built to the same test-year revenue, within rounding of rates to the cent. Test year is calendar 2025 retail billed volume and year-end 2025 meters, with no customer response. |   |   |   |   |
| 2. Proposed effective date for all options is January 1, 2027, in one step. |   |   |   |   |
| 3. Wholesale contracts (5 customers) carry their own rate schedule through 2029 and are not part of any option. |   |   |   |   |
| 4. Commodity rates are \$ per CCF (1 CCF = 748 gallons). Bills are monthly. Sewer service is billed by the member cities on their own schedules and is not shown here. |   |   |   |   |
| 5. Authority staff have asked that calendar 2025 also serve as the base year for volume comparisons. |   |   |   |   |

**Sheet: Commodity rates**

| Commodity rates, \$ per CCF |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All service months unless shown |   |   |   |   |   |   |
| Class | Current | Opt 1 Across-the-board | Opt 2 Base charge | Opt 3 Residential blocks | Opt 4 Summer rate, Oct-May | Opt 4 Summer rate, Jun-Sep |
| Single-family residential | 2.94 | 3.2 | 2.82 | see blocks below | 2.94 | 3.57 |
| Multi-family | 2.71 | 2.95 | 2.6 | 2.95 | 2.71 | 3.29 |
| Commercial | 2.71 | 2.95 | 2.6 | 2.95 | 2.71 | 3.29 |
| Public / institutional | 2.71 | 2.95 | 2.6 | 2.95 | 2.71 | 3.29 |
| Industrial | 2.18 | 2.38 | 2.09 | 2.38 | 2.18 | 2.65 |
| Opt 3 single-family blocks | Monthly use, CCF | \$ per CCF | Share of test-year class volume |   |   |   |
| Block 1 | first 5 | 2.8 | 0.7256 |   |   |   |
| Block 2 | next 5 (over 5 to 10) | 3.9 | 0.1999 |   |   |   |
| Block 3 | over 10 | 5.22 | 0.0745 |   |   |   |

**Sheet: Base charges**

| Monthly base charge by meter size, \$ per month |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Opt 3 and Opt 4 use the Opt 1 base charges |   |   |   |   |   |   |   |   |
| Meter size, in. | Current | Opt 1, 3, 4 | Opt 2 | Single-family residential meters | Multi-family meters | Commercial meters | Public / institutional meters | Industrial meters |
| 5/8 | 9.6 | 10.46 | 14.2 | 107342 | 0 | 2952 | 0 | 0 |
| 1 | 17.5 | 19.08 | 25.85 | 5058 | 0 | 2916 | 140 | 0 |
| 1 1/2 | 32 | 34.88 | 47.25 | 0 | 991 | 1728 | 218 | 0 |
| 2 | 50 | 54.5 | 73.85 | 0 | 2293 | 972 | 235 | 0 |
| 3 | 96 | 104.64 | 141.8 | 0 | 626 | 72 | 148 | 13 |
| 4 | 160 | 174.4 | 236.3 | 0 | 0 | 0 | 44 | 14 |
| 6 | 320 | 348.8 | 472.6 | 0 | 0 | 0 | 0 | 12 |
| 8 | 510 | 555.9 | 753.25 | 0 | 0 | 0 | 0 | 7 |
| Total |   |   |   | 112400 | 3910 | 8640 | 785 | 46 |

**Sheet: Revenue proof**

| Test-year revenue by class, \$000 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 2025 billed volume, 2025 meters, no customer response. Values only. |   |   |   |   |   |   |
| Class | 2025 billed volume, CCF | Current | Opt 1 | Opt 2 | Opt 3 | Opt 4 |
| Single-family residential | 7703019 | 36075 | 39281 | 41583 | 39283 | 39442 |
| Multi-family | 3624802 | 12301 | 13394 | 13084 | 13394 | 13271 |
| Commercial | 4058017 | 13279 | 14459 | 13922 | 14459 | 14428 |
| Public / institutional | 1704249 | 5128 | 5582 | 5183 | 5582 | 5685 |
| Industrial | 3713467 | 8226 | 8981 | 7954 | 8981 | 8866 |
| Retail total | 20803554 | 75009 | 81697 | 81726 | 81698 | 81692 |

## wellfield\_protection\_plan\_sec5.pdf

[Open the file](inputs/wellfield_protection_plan_sec5.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Wellfield Protection Plan, 2024 edition, Section 5 (record table updated January 2026)
Page 1
Wellfield Protection Plan
Section 5. Operating limits tied to withdrawal
Plan owner: Diana Rahman, Source Water Protection
5.1 Why withdrawal matters here
Both wellfields draw from the buried valley aquifer, the sole source of supply for the Authority's
customers. The sand and gravel is highly productive and is recharged mostly by the rivers. Supply
in an average year is not the constraint. The concern is the shape of the cone of depression in hot,
dry weeks, when recharge is lowest and pumping is highest.
A solvent plume from a former plating works lies about 2,800 feet southeast of the Eastbank
Wellfield. At ordinary pumping rates the gradient carries it past the field toward the river. Modeling
in 2022 and water levels at sentinel wells MW-31 through MW-36 show the gradient turning toward
the field when the southern wells run.
5.2 The 68 MGD trigger
Wells E-1 through E-8 and the Stillwater Wellfield together can supply 68 million gallons in a day.
When combined withdrawal for a day is above 68 MG, Operations must bring on southern wells
E-9 through E-12. Each such day is logged as a trigger day. Sentinel wells are sampled within
five days of the first trigger day in any week.
Trigger days are the plan's main yearly indicator of pressure on the Eastbank Wellfield. The goal is
fewer than 20 in a calendar year.
5.3 Record
Year
Trigger days
Highest day, MG
Comment
2021
17
73.9
Wet July
2022
26
76.2
2023
45
80.4
Dry June and July; MW-33 detection, below action
level
2024
34
77.0
2025
29
78.1
4 in June, 15 in July, 10 in August
5.4 Using the indicator in planning
When a program is expected to change demand, estimate trigger days by applying the expected
percentage change in each month's withdrawal to the daily record of the base year and counting
the days still above 68 MG. This assumes hot days and mild days in a month respond alike. We
have no local evidence for a different assumption.

--- page 2 of 2 ---
Wellfield Protection Plan, 2024 edition, Section 5 (record table updated January 2026)
Page 2
5.5 Other measures
Annual withdrawal is reported to the Ohio Department of Natural Resources under the Water
Withdrawal Facility Registration program. June through September withdrawal is tracked
separately because river stage, and therefore induced recharge, is lowest in those months.
```
