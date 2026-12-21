# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Charge\_Workbook\_PCB-2603-01.xlsx

[Open the file](output/Charge_Workbook_PCB-2603-01.xlsx) · Excel workbook, 134 KB

**Sheet: Field Notes**

| Central Procurement - Charge Workbook (form PCB-2, rev. 01/2026) |   |
|---|---|
| Cost Detail | One row per receiving log line, including RTV lines. Amounts in dollars. Net = merchandise after any discount on the invoice. Landed Cost = Net + Freight + Tax. Tax includes use tax where we self-assess. |
| Distribution | Upload layout. Do not rename, move or add columns. One row per invoice, PO and account. Credits are negative. Period as YYYY-MM, dates as MM/DD/YYYY. Line Amount = Net Merchandise + Freight + Tax. |
|   | 2235 use tax rows: put the negative amount in Tax, leave Net Merchandise and Freight at 0.00. |
|   | For each invoice the sum of Line Amount must equal the invoice total. The import rejects the whole batch if any invoice is off. |
|   | Line Desc: up to 30 characters, e.g. LINEN MAR BUY. |
| Hotel Summary | One row per hotel and account, with a subtotal for each hotel and a grand total. This is what the hotel controllers receive. Cost accounts only: leave off the 2235 rows. |
| Tie-Out | One row per invoice or credit memo, plus a batch total. Differences must be 0.00. |
| Batch ID | PCB-YYMM-nn. First batch of the month is 01. |

**Sheet: Cost Detail**

| Invoice No | PO No | Receipt No | Item No | Item Description | Hotel No | Req Dept | Account | Qty Rec | Price UOM | Qty in Price UOM | Unit Price | Merchandise | Discount | Net | Freight |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 884213 | CP-260211 | R26317 | BT2754-17W | Bath towel 27x54 17.0# white dobby | 101 | RMS | 101-10-5310 | 9 | DZ | 27 | 62.4 | 1684.8 | -67.392 | 1617.41 | 38.7836 |
| 884213 | CP-260211 | R26317 | HT1630-45W | Hand towel 16x30 4.5# white dobby | 101 | RMS | 101-10-5310 | 4 | DZ | 40 | 17.85 | 714 | -28.56 | 685.44 | 17.2372 |
| 884213 | CP-260211 | R26317 | WC1313-15W | Wash cloth 13x13 1.5# white | 101 | RMS | 101-10-5310 | 3 | DZ | 75 | 6.35 | 476.25 | -19.05 | 457.2 | 12.9279 |
| 884213 | CP-260211 | R26317 | BM2030-07W | Bath mat 20x30 7.0# white | 101 | RMS | 101-10-5310 | 4 | DZ | 20 | 31.2 | 624 | -24.96 | 599.04 | 17.2372 |
| 884213 | CP-260211 | R26317 | SF108110-K | Sheet flat king 108x110 T250 white | 101 | RMS | 101-10-5310 | 6 | DZ | 12 | 148 | 1776 | -71.04 | 1704.96 | 25.8558 |
| 884213 | CP-260211 | R26317 | SC788015-K | Sheet fitted king 78x80x15 T250 white | 101 | RMS | 101-10-5310 | 6 | DZ | 12 | 139.5 | 1674 | -66.96 | 1607.04 | 25.8558 |
| 884213 | CP-260211 | R26317 | SF094110-Q | Sheet flat queen 94x110 T250 white | 101 | RMS | 101-10-5310 | 5 | DZ | 10 | 131 | 1310 | -52.4 | 1257.6 | 21.5465 |
| 884213 | CP-260211 | R26317 | PC4236-STD | Pillowcase std 42x36 T250 white | 101 | RMS | 101-10-5310 | 4 | DZ | 48 | 22.6 | 1084.8 | -43.392 | 1041.41 | 17.2372 |
| 884213 | CP-260211 | R26317 | NAP20-SPBK | Napkin 20x20 spun poly black | 101 | F&amp;B | 101-20-5310 | 4 | DZ | 80 | 8.9 | 712 | -28.48 | 683.52 | 17.2372 |
| 884213 | CP-260211 | R26317 | TC9090-WHT | Tablecloth 90x90 spun poly white | 101 | F&amp;B | 101-20-5310 | 6 | DZ | 6 | 118 | 708 | -28.32 | 679.68 | 25.8558 |
| 884213 | CP-260211 | R26317 | BMP1619-GS | Bar mop 16x19 gold stripe | 101 | F&amp;B | 101-20-5310 | 4 | DZ | 120 | 5.6 | 672 | -26.88 | 645.12 | 17.2372 |
| 884213 | CP-260211 | R26332 | BT2754-17W | Bath towel 27x54 17.0# white dobby | 101 | RMS | 101-10-5310 | 4 | DZ | 12 | 62.4 | 748.8 | -29.952 | 718.848 | 17.2372 |
| 884213 | CP-260211 | R26318 | BT2754-17W | Bath towel 27x54 17.0# white dobby | 104 | RMS | 104-10-5310 | 7 | DZ | 21 | 62.4 | 1310.4 | -52.416 | 1257.98 | 30.1651 |
| 884213 | CP-260211 | R26318 | HT1630-45W | Hand towel 16x30 4.5# white dobby | 104 | RMS | 104-10-5310 | 2 | DZ | 20 | 17.85 | 357 | -14.28 | 342.72 | 8.6186 |
| 884213 | CP-260211 | R26318 | WC1313-15W | Wash cloth 13x13 1.5# white | 104 | RMS | 104-10-5310 | 2 | DZ | 50 | 6.35 | 317.5 | -12.7 | 304.8 | 8.6186 |
| 884213 | CP-260211 | R26318 | BM2030-07W | Bath mat 20x30 7.0# white | 104 | RMS | 104-10-5310 | 2 | DZ | 10 | 31.2 | 312 | -12.48 | 299.52 | 8.6186 |
| 884213 | CP-260211 | R26318 | SC788015-K | Sheet fitted king 78x80x15 T250 white | 104 | RMS | 104-10-5310 | 2 | DZ | 4 | 139.5 | 558 | -22.32 | 535.68 | 8.6186 |
| 884213 | CP-260211 | R26318 | SF094110-Q | Sheet flat queen 94x110 T250 white | 104 | RMS | 104-10-5310 | 4 | DZ | 8 | 131 | 1048 | -41.92 | 1006.08 | 17.2372 |
| 884213 | CP-260211 | R26318 | PC4236-STD | Pillowcase std 42x36 T250 white | 104 | RMS | 104-10-5310 | 2 | DZ | 24 | 22.6 | 542.4 | -21.696 | 520.704 | 8.6186 |
| 884213 | CP-260211 | R26318 | SHC7174-HK | Shower curtain 71x74 hookless white | 104 | RMS | 104-10-5310 | 2 | EA | 24 | 21.4 | 513.6 | 0 | 513.6 | 8.6186 |
| 884213 | CP-260211 | R26319 | BT2754-17W | Bath towel 27x54 17.0# white dobby | 107 | RMS | 107-10-5310 | 8 | DZ | 24 | 62.4 | 1497.6 | -59.904 | 1437.7 | 34.4743 |
| 884213 | CP-260211 | R26319 | HT1630-45W | Hand towel 16x30 4.5# white dobby | 107 | RMS | 107-10-5310 | 3 | DZ | 30 | 17.85 | 535.5 | -21.42 | 514.08 | 12.9279 |
| 884213 | CP-260211 | R26319 | WC1313-15W | Wash cloth 13x13 1.5# white | 107 | RMS | 107-10-5310 | 2 | DZ | 50 | 6.35 | 317.5 | -12.7 | 304.8 | 8.6186 |
| 884213 | CP-260211 | R26319 | BM2030-07W | Bath mat 20x30 7.0# white | 107 | RMS | 107-10-5310 | 2 | DZ | 10 | 31.2 | 312 | -12.48 | 299.52 | 8.6186 |
| 884213 | CP-260211 | R26319 | SF108110-K | Sheet flat king 108x110 T250 white | 107 | RMS | 107-10-5310 | 3 | DZ | 6 | 148 | 888 | -35.52 | 852.48 | 12.9279 |
| 884213 | CP-260211 | R26319 | SC788015-K | Sheet fitted king 78x80x15 T250 white | 107 | RMS | 107-10-5310 | 3 | DZ | 6 | 139.5 | 837 | -33.48 | 803.52 | 12.9279 |
| 884213 | CP-260211 | R26319 | SF094110-Q | Sheet flat queen 94x110 T250 white | 107 | RMS | 107-10-5310 | 4 | DZ | 8 | 131 | 1048 | -41.92 | 1006.08 | 17.2372 |
| 884213 | CP-260211 | R26319 | PC4236-STD | Pillowcase std 42x36 T250 white | 107 | RMS | 107-10-5310 | 2 | DZ | 24 | 22.6 | 542.4 | -21.696 | 520.704 | 8.6186 |
| 884213 | CP-260211 | R26319 | SHC7174-HK | Shower curtain 71x74 hookless white | 107 | RMS | 107-10-5310 | 2 | EA | 24 | 21.4 | 513.6 | 0 | 513.6 | 8.6186 |
| 884213 | CP-260211 | R26320 | BT2754-17W | Bath towel 27x54 17.0# white dobby | 110 | RMS | 110-10-5310 | 7 | DZ | 21 | 62.4 | 1310.4 | -52.416 | 1257.98 | 30.1651 |
| 884213 | CP-260211 | R26320 | HT1630-45W | Hand towel 16x30 4.5# white dobby | 110 | RMS | 110-10-5310 | 4 | DZ | 40 | 17.85 | 714 | -28.56 | 685.44 | 17.2372 |
| 884213 | CP-260211 | R26320 | WC1313-15W | Wash cloth 13x13 1.5# white | 110 | RMS | 110-10-5310 | 2 | DZ | 50 | 6.35 | 317.5 | -12.7 | 304.8 | 8.6186 |
| 884213 | CP-260211 | R26320 | PT3060-12S | Pool towel 30x60 12.0# blue cabana stripe | 110 | RMS | 110-10-5310 | 6 | DZ | 12 | 74.5 | 894 | -35.76 | 858.24 | 25.8558 |
| 884213 | CP-260211 | R26320 | SF108110-K | Sheet flat king 108x110 T250 white | 110 | RMS | 110-10-5310 | 4 | DZ | 8 | 148 | 1184 | -47.36 | 1136.64 | 17.2372 |
| 884213 | CP-260211 | R26320 | SC788015-K | Sheet fitted king 78x80x15 T250 white | 110 | RMS | 110-10-5310 | 3 | DZ | 6 | 139.5 | 837 | -33.48 | 803.52 | 12.9279 |
| 884213 | CP-260211 | R26320 | SF094110-Q | Sheet flat queen 94x110 T250 white | 110 | RMS | 110-10-5310 | 4 | DZ | 8 | 131 | 1048 | -41.92 | 1006.08 | 17.2372 |
| 884213 | CP-260211 | R26320 | PC4236-STD | Pillowcase std 42x36 T250 white | 110 | RMS | 110-10-5310 | 2 | DZ | 24 | 22.6 | 542.4 | -21.696 | 520.704 | 8.6186 |
| 884213 | CP-260211 | R26320 | NAP20-SPBK | Napkin 20x20 spun poly black | 110 | F&amp;B | 110-20-5310 | 4 | DZ | 80 | 8.9 | 712 | -28.48 | 683.52 | 17.2372 |
| 884213 | CP-260211 | R26320 | TC9090-WHT | Tablecloth 90x90 spun poly white | 110 | F&amp;B | 110-20-5310 | 5 | DZ | 5 | 118 | 590 | -23.6 | 566.4 | 21.5465 |
| 884213 | CP-260211 | R26320 | BMP1619-GS | Bar mop 16x19 gold stripe | 110 | F&amp;B | 110-20-5310 | 2 | DZ | 60 | 5.6 | 336 | -13.44 | 322.56 | 8.6186 |
| 884213 | CP-260211 | R26333 | BT2754-17W | Bath towel 27x54 17.0# white dobby | 113 | RMS | 113-10-5310 | 8 | DZ | 24 | 62.4 | 1497.6 | -59.904 | 1437.7 | 34.4743 |
| 884213 | CP-260211 | R26333 | HT1630-45W | Hand towel 16x30 4.5# white dobby | 113 | RMS | 113-10-5310 | 3 | DZ | 30 | 17.85 | 535.5 | -21.42 | 514.08 | 12.9279 |
| 884213 | CP-260211 | R26333 | WC1313-15W | Wash cloth 13x13 1.5# white | 113 | RMS | 113-10-5310 | 2 | DZ | 50 | 6.35 | 317.5 | -12.7 | 304.8 | 8.6186 |
| 884213 | CP-260211 | R26333 | BM2030-07W | Bath mat 20x30 7.0# white | 113 | RMS | 113-10-5310 | 2 | DZ | 10 | 31.2 | 312 | -12.48 | 299.52 | 8.6186 |
| 884213 | CP-260211 | R26333 | SF108110-K | Sheet flat king 108x110 T250 white | 113 | RMS | 113-10-5310 | 5 | DZ | 10 | 148 | 1480 | -59.2 | 1420.8 | 21.5465 |
| 884213 | CP-260211 | R26333 | SC788015-K | Sheet fitted king 78x80x15 T250 white | 113 | RMS | 113-10-5310 | 4 | DZ | 8 | 139.5 | 1116 | -44.64 | 1071.36 | 17.2372 |
| 884213 | CP-260211 | R26333 | SF094110-Q | Sheet flat queen 94x110 T250 white | 113 | RMS | 113-10-5310 | 3 | DZ | 6 | 131 | 786 | -31.44 | 754.56 | 12.9279 |
| 884213 | CP-260211 | R26333 | PC4236-STD | Pillowcase std 42x36 T250 white | 113 | RMS | 113-10-5310 | 2 | DZ | 24 | 22.6 | 542.4 | -21.696 | 520.704 | 8.6186 |
| 884213 | CP-260211 | R26333 | SHC7174-HK | Shower curtain 71x74 hookless white | 113 | RMS | 113-10-5310 | 2 | EA | 24 | 21.4 | 513.6 | 0 | 513.6 | 8.6186 |
| 884213 | CP-260211 | R26333 | NAP20-SPBK | Napkin 20x20 spun poly black | 113 | F&amp;B | 113-20-5310 | 4 | DZ | 80 | 8.9 | 712 | -28.48 | 683.52 | 17.2372 |
| 884213 | CP-260211 | R26333 | TC9090-WHT | Tablecloth 90x90 spun poly white | 113 | F&amp;B | 113-20-5310 | 4 | DZ | 4 | 118 | 472 | -18.88 | 453.12 | 17.2372 |
| 884213 | CP-260211 | R26333 | BMP1619-GS | Bar mop 16x19 gold stripe | 113 | F&amp;B | 113-20-5310 | 2 | DZ | 60 | 5.6 | 336 | -13.44 | 322.56 | 8.6186 |
| 884213 | CP-260211 | R26334 | BT2754-17W | Bath towel 27x54 17.0# white dobby | 116 | RMS | 116-10-5310 | 6 | DZ | 18 | 62.4 | 1123.2 | -44.928 | 1078.27 | 25.8558 |
| 884213 | CP-260211 | R26334 | HT1630-45W | Hand towel 16x30 4.5# white dobby | 116 | RMS | 116-10-5310 | 3 | DZ | 30 | 17.85 | 535.5 | -21.42 | 514.08 | 12.9279 |
| 884213 | CP-260211 | R26334 | WC1313-15W | Wash cloth 13x13 1.5# white | 116 | RMS | 116-10-5310 | 2 | DZ | 50 | 6.35 | 317.5 | -12.7 | 304.8 | 8.6186 |
| 884213 | CP-260211 | R26334 | BM2030-07W | Bath mat 20x30 7.0# white | 116 | RMS | 116-10-5310 | 2 | DZ | 10 | 31.2 | 312 | -12.48 | 299.52 | 8.6186 |
| 884213 | CP-260211 | R26334 | SC788015-K | Sheet fitted king 78x80x15 T250 white | 116 | RMS | 116-10-5310 | 4 | DZ | 8 | 139.5 | 1116 | -44.64 | 1071.36 | 17.2372 |
| 884213 | CP-260211 | R26334 | SF094110-Q | Sheet flat queen 94x110 T250 white | 116 | RMS | 116-10-5310 | 4 | DZ | 8 | 131 | 1048 | -41.92 | 1006.08 | 17.2372 |
| 884213 | CP-260211 | R26334 | PC4236-STD | Pillowcase std 42x36 T250 white | 116 | RMS | 116-10-5310 | 2 | DZ | 24 | 22.6 | 542.4 | -21.696 | 520.704 | 8.6186 |

… (443 more rows and more columns in the original file)

**Sheet: Distribution**

| Batch ID | Period | Entity | Vendor No | Invoice No | Invoice Date | PO No | Account | Net Merchandise | Freight | Tax | Line Amount | Line Desc |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PCB-2603-01 | 2026-03 | LH01 | V10227 | 884213 | 2026-03-09 | CP-260211 | 101-10-5310 | 9688.94 | 193.92 | 716.51 | 10599.4 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH01 | V10227 | 884213 | 2026-03-09 | CP-260211 | 101-20-5310 | 2008.32 | 60.33 | 149.98 | 2218.63 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH04 | V10227 | 884213 | 2026-03-09 | CP-260211 | 104-10-5310 | 4781.09 | 99.11 | 353.81 | 5234.01 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH07 | V10227 | 884213 | 2026-03-09 | CP-260211 | 107-10-5310 | 6252.48 | 124.97 | 462.37 | 6839.82 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH10 | V10227 | 884213 | 2026-03-09 | CP-260211 | 110-10-5310 | 6573.41 | 137.9 | 469.79 | 7181.1 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH10 | V10227 | 884213 | 2026-03-09 | CP-260211 | 110-20-5310 | 1572.48 | 47.4 | 113.39 | 1733.27 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10227 | 884213 | 2026-03-09 | CP-260211 | 113-10-5310 | 6837.12 | 133.59 | 522.8 | 7493.51 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10227 | 884213 | 2026-03-09 | CP-260211 | 113-20-5310 | 1459.2 | 43.09 | 112.67 | 1614.96 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10227 | 884213 | 2026-03-09 | CP-260211 | 116-10-5310 | 5308.42 | 107.73 | 392.67 | 5808.82 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH19 | V10227 | 884213 | 2026-03-09 | CP-260211 | 119-10-5310 | 5382.05 | 107.73 | 370.56 | 5860.34 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH22 | V10227 | 884213 | 2026-03-09 | CP-260211 | 122-10-5310 | 10243.1 | 211.16 | 731.79 | 11186 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH22 | V10227 | 884213 | 2026-03-09 | CP-260211 | 122-20-5310 | 2188.8 | 64.64 | 157.74 | 2411.18 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH22 | V10227 | 884213 | 2026-03-09 | CP-260211 | 122-35-5310 | 2563.27 | 47.4 | 182.75 | 2793.42 | LINEN SPA MAR BUY |
| PCB-2603-01 | 2026-03 | LH25 | V10227 | 884213 | 2026-03-09 | CP-260211 | 125-10-5310 | 9374.35 | 189.61 | 669.48 | 10233.4 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH25 | V10227 | 884213 | 2026-03-09 | CP-260211 | 125-20-5310 | 1562.88 | 47.4 | 112.72 | 1723 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH28 | V10227 | 884213 | 2026-03-09 | CP-260211 | 128-00-1870 | 18801 | 400.77 | 1344.13 | 20545.9 | PREOPEN LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH51 | V10227 | 884213 | 2026-03-09 | CP-260211 | 201-10-5310 | 4766.74 | 90.5 | 340.01 | 5197.25 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH54 | V10227 | 884213 | 2026-03-09 | CP-260211 | 204-10-5310 | 7772.4 | 159.44 | 475.91 | 8407.75 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH54 | V10227 | 884213 | 2026-03-09 | CP-260211 | 204-20-5310 | 1459.2 | 43.09 | 90.14 | 1592.43 | LINEN MAR BUY |
| PCB-2603-01 | 2026-03 | LH00 | V10227 | 884213 | 2026-03-09 | CP-260211 | 900-60-5340 | 463.87 | 8.62 | 34.26 | 506.75 | LINEN SAMPLES MAR BUY |
| PCB-2603-01 | 2026-03 | LH01 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 101-10-5320 | 2266 | 179.05 | 177.26 | 2622.31 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH04 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 104-10-5320 | 1529.8 | 139.04 | 120.99 | 1789.83 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH07 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 107-10-5320 | 1479.4 | 136.67 | 117.17 | 1733.24 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH10 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 110-10-5320 | 1617.3 | 150.75 | 123.76 | 1891.81 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 113-10-5320 | 1528.55 | 139.04 | 125.07 | 1792.66 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 116-10-5320 | 1357.4 | 132.08 | 107.99 | 1597.47 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH19 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 119-10-5320 | 1150.6 | 94.52 | 84.05 | 1329.17 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH22 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 122-10-5320 | 1996.95 | 148.8 | 150.2 | 2295.95 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH25 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 125-10-5320 | 1691.45 | 160.04 | 129.6 | 1981.09 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH28 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 128-00-1870 | 2072.95 | 172.31 | 157.17 | 2402.43 | PREOPEN GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH51 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 201-10-5320 | 1205.95 | 122.55 | 93 | 1421.5 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH54 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 204-10-5320 | 1608.85 | 119.75 | 103.72 | 1832.32 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH00 | V10544 | FGA-0617733 | 2026-03-06 | CP-260212 | 900-60-5340 | 71.2 | 14.85 | 6.24 | 92.29 | AMENITY SAMPLES MAR BUY |
| PCB-2603-01 | 2026-03 | LH22 | V10544 | FGA-0617733 | 2026-03-06 | CP-260218 | 122-35-5320 | 883.5 | 33.6 | 64.2 | 981.3 | GUEST SUPPLIES SPA MAR BUY |
| PCB-2603-01 | 2026-03 | LH01 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 101-10-5320 | 959.7 | 8.09 | 70.16 | 1037.95 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH01 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 101-10-5330 | 787 | 7.03 | 57.57 | 851.6 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH01 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 101-20-5330 | 1178.3 | 7.38 | 85.96 | 1271.64 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH04 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 104-10-5320 | 453.65 | 11.25 | 33.71 | 498.61 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH04 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 104-10-5330 | 445.7 | 11.25 | 33.13 | 490.08 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH07 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 107-10-5320 | 453.65 | 10.76 | 33.67 | 498.08 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH07 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 107-10-5330 | 488.9 | 11.74 | 36.3 | 536.94 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH10 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 110-10-5320 | 691.1 | 8 | 48.94 | 748.04 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH10 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 110-10-5330 | 598 | 7.5 | 42.39 | 647.89 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH10 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 110-20-5330 | 764.65 | 7 | 54.02 | 825.67 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 113-10-5320 | 610.85 | 7.68 | 46.39 | 664.92 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 113-10-5330 | 572.05 | 7.68 | 43.48 | 623.21 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 113-20-5330 | 730.9 | 7.13 | 55.35 | 793.38 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 116-10-5320 | 425.8 | 11.25 | 31.69 | 468.74 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH13 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 116-10-5330 | 347.3 | 11.25 | 25.99 | 384.54 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH19 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 119-10-5320 | 478.2 | 12.38 | 33.11 | 523.69 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH19 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 119-10-5330 | 341.3 | 10.13 | 23.72 | 375.15 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH22 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 122-10-5320 | 666.55 | 7.83 | 47.21 | 721.59 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH22 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 122-10-5330 | 702.5 | 8.8 | 49.79 | 761.09 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH22 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 122-20-5330 | 655.6 | 5.87 | 46.3 | 707.77 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH25 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 125-10-5320 | 795.9 | 8.27 | 56.29 | 860.46 | GUEST SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH25 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 125-10-5330 | 637.95 | 7.35 | 45.17 | 690.47 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH25 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 125-20-5330 | 861.05 | 6.89 | 60.76 | 928.7 | CLEANING SUPPLIES MAR BUY |
| PCB-2603-01 | 2026-03 | LH28 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 128-00-1870 | 1362.1 | 22.49 | 96.9 | 1481.49 | PREOPEN PAPER CLEANING MAR BUY |
| PCB-2603-01 | 2026-03 | LH51 | V10081 | 2603-40418 | 2026-03-11 | CP-260213 | 201-10-5320 | 373.4 | 11.25 | 26.93 | 411.58 | GUEST SUPPLIES MAR BUY |

… (95 more rows in the original file)

**Sheet: Hotel Summary**

| Hotel No | Property | Account | Account Name | Net Merchandise | Freight | Tax | Total Charged |
|---|---|---|---|---|---|---|---|
| 101 | The Dunmore Uptown | 101-00-1560 | FF&amp;E | 2770 | 6.22 | 201.28 | 2977.5 |
| 101 | The Dunmore Uptown | 101-10-5310 | Linen - Rooms | 9688.94 | 193.92 | 716.51 | 10599.4 |
| 101 | The Dunmore Uptown | 101-10-5320 | Guest supplies - Rooms | 4025.7 | 211.14 | 307.16 | 4544 |
| 101 | The Dunmore Uptown | 101-10-5330 | Cleaning supplies - Rooms | 787 | 7.03 | 57.57 | 851.6 |
| 101 | The Dunmore Uptown | 101-10-5340 | Operating supplies - Rooms | 1570 | 19.2 | 115.22 | 1704.42 |
| 101 | The Dunmore Uptown | 101-20-5310 | Linen - F&amp;B | 2008.32 | 60.33 | 149.98 | 2218.63 |
| 101 | The Dunmore Uptown | 101-20-5330 | Cleaning supplies - F&amp;B | 1178.3 | 7.38 | 85.96 | 1271.64 |
| 101 | The Dunmore Uptown | 101-20-5410 | China and glassware - F&amp;B | 2024.4 | 68.43 | 151.73 | 2244.56 |
| 101 | The Dunmore Uptown | 101-20-5420 | Flatware - F&amp;B | 615 | 18.66 | 45.94 | 679.6 |
| 101 | The Dunmore Uptown | 101-20-5430 | Kitchen and banquet smallwares - F&amp;B | 804 | 9.33 | 58.97 | 872.3 |
| 101 | The Dunmore Uptown | 101-70-5610 | Electrical and lighting - POM | 592.7 | 0 | 42.97 | 635.67 |
| 101 | The Dunmore Uptown | 101-70-5620 | HVAC - POM | 466.6 | 0 | 33.83 | 500.43 |
| 101 | The Dunmore Uptown | 101-70-5640 | Locks and keys - POM | 125.28 | 0 | 9.08 | 134.36 |
| 101 | Total The Dunmore Uptown |   | Controller: Linda Pena | 26656.2 | 601.64 | 1976.2 | 29234.1 |
| 104 | Arrowood Suites Charlotte South | 104-10-5310 | Linen - Rooms | 4781.09 | 99.11 | 353.81 | 5234.01 |
| 104 | Arrowood Suites Charlotte South | 104-10-5320 | Guest supplies - Rooms | 2454.45 | 164.69 | 189.89 | 2809.03 |
| 104 | Arrowood Suites Charlotte South | 104-10-5330 | Cleaning supplies - Rooms | 445.7 | 11.25 | 33.13 | 490.08 |
| 104 | Arrowood Suites Charlotte South | 104-10-5340 | Operating supplies - Rooms | 881 | 14.4 | 64.92 | 960.32 |
| 104 | Arrowood Suites Charlotte South | 104-70-5610 | Electrical and lighting - POM | 370.75 | 0 | 26.88 | 397.63 |
| 104 | Arrowood Suites Charlotte South | 104-70-5620 | HVAC - POM | 116.4 | 0 | 8.44 | 124.84 |
| 104 | Arrowood Suites Charlotte South | 104-70-5640 | Locks and keys - POM | 62.64 | 0 | 4.54 | 67.18 |
| 104 | Total Arrowood Suites Charlotte South |   | Controller: Linda Pena | 9112.03 | 289.45 | 681.61 | 10083.1 |
| 107 | University Place Inn &amp; Suites | 107-10-5310 | Linen - Rooms | 6252.48 | 124.97 | 462.37 | 6839.82 |
| 107 | University Place Inn &amp; Suites | 107-10-5320 | Guest supplies - Rooms | 2404.05 | 161.83 | 186.03 | 2751.91 |
| 107 | University Place Inn &amp; Suites | 107-10-5330 | Cleaning supplies - Rooms | 488.9 | 11.74 | 36.3 | 536.94 |
| 107 | University Place Inn &amp; Suites | 107-10-5340 | Operating supplies - Rooms | 1517 | 19.2 | 111.37 | 1647.57 |
| 107 | University Place Inn &amp; Suites | 107-70-5610 | Electrical and lighting - POM | 296.35 | 0 | 21.49 | 317.84 |
| 107 | University Place Inn &amp; Suites | 107-70-5620 | HVAC - POM | 116.4 | 0 | 8.44 | 124.84 |
| 107 | University Place Inn &amp; Suites | 107-70-5640 | Locks and keys - POM | 125.28 | 0 | 9.08 | 134.36 |
| 107 | Total University Place Inn &amp; Suites |   | Controller: Linda Pena | 11200.5 | 317.74 | 835.08 | 12353.3 |
| 110 | Speedway Gateway Hotel | 110-10-5310 | Linen - Rooms | 6573.41 | 137.9 | 469.79 | 7181.1 |
| 110 | Speedway Gateway Hotel | 110-10-5320 | Guest supplies - Rooms | 2779.4 | 173.15 | 206.68 | 3159.23 |
| 110 | Speedway Gateway Hotel | 110-10-5330 | Cleaning supplies - Rooms | 598 | 7.5 | 42.39 | 647.89 |
| 110 | Speedway Gateway Hotel | 110-10-5340 | Operating supplies - Rooms | 1613 | 24 | 114.59 | 1751.59 |
| 110 | Speedway Gateway Hotel | 110-20-5310 | Linen - F&amp;B | 1572.48 | 47.4 | 113.39 | 1733.27 |
| 110 | Speedway Gateway Hotel | 110-20-5330 | Cleaning supplies - F&amp;B | 764.65 | 7 | 54.02 | 825.67 |
| 110 | Speedway Gateway Hotel | 110-20-5410 | China and glassware - F&amp;B | 1854.6 | 59.09 | 133.96 | 2047.65 |
| 110 | Speedway Gateway Hotel | 110-20-5420 | Flatware - F&amp;B | 426.3 | 12.44 | 30.71 | 469.45 |
| 110 | Speedway Gateway Hotel | 110-20-5430 | Kitchen and banquet smallwares - F&amp;B | 1138.8 | 15.55 | 80.8 | 1235.15 |
| 110 | Speedway Gateway Hotel | 110-70-5610 | Electrical and lighting - POM | 473.95 | 0 | 33.18 | 507.13 |
| 110 | Speedway Gateway Hotel | 110-70-5620 | HVAC - POM | 284.1 | 0 | 19.89 | 303.99 |
| 110 | Speedway Gateway Hotel | 110-70-5640 | Locks and keys - POM | 62.64 | 0 | 4.38 | 67.02 |
| 110 | Total Speedway Gateway Hotel |   | Controller: Linda Pena | 18141.3 | 484.03 | 1303.78 | 19929.1 |
| 113 | Bull City Commons Hotel | 113-10-5310 | Linen - Rooms | 6837.12 | 133.59 | 522.8 | 7493.51 |
| 113 | Bull City Commons Hotel | 113-10-5320 | Guest supplies - Rooms | 2610.4 | 161.12 | 207.87 | 2979.39 |
| 113 | Bull City Commons Hotel | 113-10-5330 | Cleaning supplies - Rooms | 572.05 | 7.68 | 43.48 | 623.21 |
| 113 | Bull City Commons Hotel | 113-10-5340 | Operating supplies - Rooms | 977 | 19.2 | 74.72 | 1070.92 |
| 113 | Bull City Commons Hotel | 113-20-5310 | Linen - F&amp;B | 1459.2 | 43.09 | 112.67 | 1614.96 |
| 113 | Bull City Commons Hotel | 113-20-5330 | Cleaning supplies - F&amp;B | 730.9 | 7.13 | 55.35 | 793.38 |
| 113 | Bull City Commons Hotel | 113-20-5410 | China and glassware - F&amp;B | 1193.4 | 40.43 | 92.54 | 1326.37 |
| 113 | Bull City Commons Hotel | 113-20-5420 | Flatware - F&amp;B | 426.3 | 12.44 | 32.91 | 471.65 |
| 113 | Bull City Commons Hotel | 113-20-5430 | Kitchen and banquet smallwares - F&amp;B | 703.4 | 9.33 | 53.45 | 766.18 |
| 113 | Bull City Commons Hotel | 113-70-5610 | Electrical and lighting - POM | 229.2 | 0 | 17.19 | 246.39 |
| 113 | Bull City Commons Hotel | 113-70-5620 | HVAC - POM | 262.4 | 0 | 19.68 | 282.08 |
| 113 | Bull City Commons Hotel | 113-70-5640 | Locks and keys - POM | 62.64 | 0 | 4.7 | 67.34 |
| 113 | Total Bull City Commons Hotel |   | Controller: Steven Kim | 16064 | 434.01 | 1237.36 | 17735.4 |
| 116 | Crabtree Station Suites | 116-10-5310 | Linen - Rooms | 5308.42 | 107.73 | 392.67 | 5808.82 |
| 116 | Crabtree Station Suites | 116-10-5320 | Guest supplies - Rooms | 2254.2 | 157.73 | 174.87 | 2586.8 |
| 116 | Crabtree Station Suites | 116-10-5330 | Cleaning supplies - Rooms | 347.3 | 11.25 | 25.99 | 384.54 |

… (78 more rows in the original file)

**Sheet: Tie-Out**

| Invoice No | Vendor | Invoice Merch. Net of Discount | Invoice Freight | Invoice Tax | Invoice Total | Distributed Net Merch. | Distributed Freight | Distributed Tax | Distributed Total | Difference | Use Tax Accrued (2235) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 884213 | Piedmont Hospitality Textiles, Inc. | 109059 | 2318.4 | 7803.48 | 119181 | 109059 | 2318.4 | 7803.48 | 119181 | 0 | 0 |
| FGA-0617733 | Ferncliff Guest Amenities, Inc. | 20459.9 | 1743.05 | 1560.42 | 23763.4 | 20459.9 | 1743.05 | 1560.42 | 23763.4 | 0 | 0 |
| 2603-40418 | Metrolina Janitorial &amp; Paper Supply Co. | 18883.5 | 270 | 1340.59 | 20494.1 | 18883.5 | 270 | 1340.59 | 20494.1 | 0 | 0 |
| SI-117906 | Sandhills Hotel &amp; Restaurant Supply | 31465 | 684.25 | 2243.63 | 34392.9 | 31465 | 684.25 | 2243.63 | 34392.9 | 0 | 0 |
| QC 55082 | Queen City Lamp &amp; Filter Supply | 8141.47 | 0 | 572.49 | 8713.96 | 8141.47 | 0 | 572.49 | 8713.96 | 0 | 0 |
| 26-1194 | Green Mountain Card &amp; Print | 21650 | 412.8 | 0 | 22062.8 | 21650 | 412.8 | 0 | 22062.8 | 0 | 1547.66 |
| CM-30952 | Piedmont Hospitality Textiles, Inc. | -1071.36 | 0 | -75 | -1146.36 | -1071.36 | 0 | -75 | -1146.36 | 0 | 0 |
| Batch total | PCB-2603-01 | 208588 | 5428.5 | 13445.6 | 227462 | 208588 | 5428.5 | 13445.6 | 227462 | 0 | 1547.66 |
| 26-1194: vendor billed no tax. The use tax charged to the hotels is offset by the 2235 credits, so Distributed Tax nets to 0.00. Column L is the accrual. |   |   |   |   |   |   |   |   |   |   |   |
| Penny adjustments (Charge Guide section 3: adjust the invoice's largest row) |   |   |   |   |   |   |   |   |   |   |   |
| Invoice No | Row adjusted | Net Merch. | Freight | Tax | Total |   |   |   |   |   |   |
| 884213 | Distribution row 17: 128-00-1870 | 0 | 0.01 | 0 | 0.01 |   |   |   |   |   |   |
| FGA-0617733 | Distribution row 22: 101-10-5320 | 0 | 0 | -0.01 | -0.01 |   |   |   |   |   |   |
| 2603-40418 | Distribution row 59: 128-00-1870 | 0 | -0.01 | -0.02 | -0.03 |   |   |   |   |   |   |
| SI-117906 | Distribution row 82: 128-00-1870 | 0 | 0.03 | 0 | 0.03 |   |   |   |   |   |   |
| QC 55082 | Distribution row 113: 128-00-1870 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| 26-1194 | Distribution row 138: 128-00-1870 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| CM-30952 | Distribution row 155: 122-10-5310 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| Hotel Summary check |   |   |   |   |   |   |   |   |   |   |   |
| Distributed total (equals invoices) |   | 227462 |   |   |   |   |   |   |   |   |   |
| Add back use tax accrued to 2235 |   | 1547.66 |   |   |   |   |   |   |   |   |   |
| Cost charged to hotels |   | 229009 |   |   |   |   |   |   |   |   |   |
| Hotel Summary grand total |   | 229009 |   |   |   |   |   |   |   |   |   |
| Difference |   | 0 |   |   |   |   |   |   |   |   |   |
| Cost Detail landed cost (unrounded) |   | 229009 |   |   |   |   |   |   |   |   |   |
| Rounding to cents on Distribution rows |   | 0.05 |   |   |   |   |   |   |   |   |   |
| Cost Detail lines carry fractions of a cent. Cents are rounded once, on each Distribution row, per the Charge Guide. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Invoice Data**

| Invoice Data - keyed from Invoice\_Packet\_March\_2026.pdf |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = keyed from the invoice. Black = formula. Prices are in the vendor price unit; Units per Carton converts cartons received to that unit. |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice No | Type | Vendor | Vendor No | Invoice Date | PO No | Merchandise | Discount | Freight | Tax Billed | Invoice Total | Packet Page |   |
| 884213 | Invoice | Piedmont Hospitality Textiles, Inc. | V10227 | 2026-03-09 | CP-260211 | 113274 | -4214.75 | 2318.4 | 7803.48 | 119181 | 1-2 |   |
| FGA-0617733 | Invoice | Ferncliff Guest Amenities, Inc. | V10544 | 2026-03-06 | CP-260212; CP-260218 | 20459.9 | 0 | 1743.05 | 1560.42 | 23763.4 | 3 |   |
| 2603-40418 | Invoice | Metrolina Janitorial &amp; Paper Supply Co. | V10081 | 2026-03-11 | CP-260213 | 18883.5 | 0 | 270 | 1340.59 | 20494.1 | 4 |   |
| SI-117906 | Invoice | Sandhills Hotel &amp; Restaurant Supply | V10390 | 2026-03-12 | CP-260214 | 31465 | 0 | 684.25 | 2243.63 | 34392.9 | 5 |   |
| QC 55082 | Invoice | Queen City Lamp &amp; Filter Supply | V10163 | 2026-03-10 | CP-260215 | 8141.47 | 0 | 0 | 572.49 | 8713.96 | 6 |   |
| 26-1194 | Invoice | Green Mountain Card &amp; Print | V10871 | 2026-03-13 | CP-260216 | 21650 | 0 | 412.8 | 0 | 22062.8 | 7 |   |
| CM-30952 | Credit memo | Piedmont Hospitality Textiles, Inc. | V10227 | 2026-03-13 | CP-260142 | -1116 | 44.64 | 0 | -75 | -1146.36 | 8 |   |
| Invoice lines |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice No | PO No | Item Description | Item No | Price UOM | Units per Carton | Cartons Billed | Qty Billed | Unit Price | Extension | Disc Code | Discount % | Natural Account |
| 884213 | CP-260211 | Bath towel 27x54 17.0# white dobby | BT2754-17W | DZ | 3 | 119 | 357 | 62.4 | 22276.8 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Hand towel 16x30 4.5# white dobby | HT1630-45W | DZ | 10 | 40 | 400 | 17.85 | 7140 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Wash cloth 13x13 1.5# white | WC1313-15W | DZ | 25 | 31 | 775 | 6.35 | 4921.25 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Bath mat 20x30 7.0# white | BM2030-07W | DZ | 5 | 25 | 125 | 31.2 | 3900 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Pool towel 30x60 12.0# blue cabana stripe | PT3060-12S | DZ | 2 | 23 | 46 | 74.5 | 3427 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Sheet flat king 108x110 T250 white | SF108110-K | DZ | 2 | 49 | 98 | 148 | 14504 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Sheet fitted king 78x80x15 T250 white | SC788015-K | DZ | 2 | 51 | 102 | 139.5 | 14229 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Sheet flat queen 94x110 T250 white | SF094110-Q | DZ | 2 | 52 | 104 | 131 | 13624 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Pillowcase std 42x36 T250 white | PC4236-STD | DZ | 12 | 29 | 348 | 22.6 | 7864.8 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Shower curtain 71x74 hookless white | SHC7174-HK | EA | 12 | 25 | 300 | 21.4 | 6420 | N | 0 | 5310 |
| 884213 | CP-260211 | Napkin 20x20 spun poly black | NAP20-SPBK | DZ | 20 | 33 | 660 | 8.9 | 5874 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Tablecloth 90x90 spun poly white | TC9090-WHT | DZ | 1 | 36 | 36 | 118 | 4248 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Bar mop 16x19 gold stripe | BMP1619-GS | DZ | 30 | 20 | 600 | 5.6 | 3360 | P | 0.04 | 5310 |
| 884213 | CP-260211 | Robe kimono waffle weave one size tan | RB-KIM-TAN | EA | 12 | 5 | 60 | 24.75 | 1485 | N | 0 | 5310 |
| FGA-0617733 | CP-260212 | Bar soap 1.0 oz wrapped oatmeal, 500/cs | FC-1101 | CS | 1 | 61 | 61 | 58.75 | 3583.75 |   | 0 | 5320 |
| FGA-0617733 | CP-260212 | Shampoo dispenser refill 4/1 gal | FC-2204 | CS | 1 | 57 | 57 | 71.2 | 4058.4 |   | 0 | 5320 |
| FGA-0617733 | CP-260212 | Conditioner dispenser refill 4/1 gal | FC-2205 | CS | 1 | 42 | 42 | 74.6 | 3133.2 |   | 0 | 5320 |
| FGA-0617733 | CP-260212 | Body wash dispenser refill 4/1 gal | FC-2206 | CS | 1 | 55 | 55 | 69.8 | 3839 |   | 0 | 5320 |
| FGA-0617733 | CP-260212 | Body lotion 1 oz tube, 300/cs | FC-3310 | CS | 1 | 27 | 27 | 66.4 | 1792.8 |   | 0 | 5320 |
| FGA-0617733 | CP-260212 | Vanity kit boxed, 500/cs | FC-4012 | CS | 1 | 15 | 15 | 47.25 | 708.75 |   | 0 | 5320 |
| FGA-0617733 | CP-260212 | Cup paper hot 10 oz individually wrapped, 900/cs | FC-5120 | CS | 1 | 36 | 36 | 54.3 | 1954.8 |   | 0 | 5320 |
| FGA-0617733 | CP-260212 | Laundry bag poly drawstring, 500/cs | FC-5508 | CS | 1 | 13 | 13 | 38.9 | 505.7 |   | 0 | 5320 |
| FGA-0617733 | CP-260218 | Slipper spa closed toe terry, 100 pr/cs | FC-7701 | CS | 1 | 4 | 4 | 132 | 528 |   | 0 | 5320 |
| FGA-0617733 | CP-260218 | Massage lotion unscented 4/1 gal | FC-7714 | CS | 1 | 3 | 3 | 118.5 | 355.5 |   | 0 | 5320 |
| 2603-40418 | CP-260213 | Toilet tissue 2-ply 500 sht, 96 rl/cs | TT-96500 | CS | 1 | 100 | 100 | 52.4 | 5240 |   | 0 | 5320 |
| 2603-40418 | CP-260213 | Facial tissue 2-ply flat box, 30/cs | FT-30100 | CS | 1 | 67 | 67 | 27.85 | 1865.95 |   | 0 | 5320 |
| 2603-40418 | CP-260213 | Roll towel hardwound white 350 ft, 12/cs | RT-12350 | CS | 1 | 29 | 29 | 41.3 | 1197.7 |   | 0 | 5330 |
| 2603-40418 | CP-260213 | Can liner 24x33 8 mic natural, 1000/cs | LN-2433N | CS | 1 | 43 | 43 | 24.6 | 1057.8 |   | 0 | 5330 |
| 2603-40418 | CP-260213 | Can liner 38x58 1.5 mil black, 100/cs | LN-3858B | CS | 1 | 48 | 48 | 33.75 | 1620 |   | 0 | 5330 |
| 2603-40418 | CP-260213 | Disinfectant cleaner neutral quat 4/1 gal | CH-NDQ4 | CS | 1 | 39 | 39 | 43.2 | 1684.8 |   | 0 | 5330 |
| 2603-40418 | CP-260213 | Bathroom cleaner non-acid 4/1 gal | CH-BTH4 | CS | 1 | 31 | 31 | 39.95 | 1238.45 |   | 0 | 5330 |
| 2603-40418 | CP-260213 | Dish machine detergent solid 4/8 lb | CH-DMD4 | CS | 1 | 24 | 24 | 96.4 | 2313.6 |   | 0 | 5330 |
| 2603-40418 | CP-260213 | Sanitizer quat 2/2.5 gal | CH-SAN2 | CS | 1 | 12 | 12 | 58.1 | 697.2 |   | 0 | 5330 |
| 2603-40418 | CP-260213 | Glove nitrile pwd free large, 10/100 | GL-NIT-L | CS | 1 | 32 | 32 | 61.5 | 1968 |   | 0 | 5330 |
| SI-117906 | CP-260214 | Plate dinner 10-1/4" rolled edge bright white | CH-DP1025 | DZ | 1 | 67 | 67 | 88.2 | 5909.4 |   | 0 | 5410 |
| SI-117906 | CP-260214 | Cup coffee 7.5 oz stacking bright white | CH-CUP75 | DZ | 3 | 13 | 39 | 46.8 | 1825.2 |   | 0 | 5410 |
| SI-117906 | CP-260214 | Goblet water 12 oz stemmed | GW-GOB12 | DZ | 2 | 42 | 84 | 39.6 | 3326.4 |   | 0 | 5410 |
| SI-117906 | CP-260214 | Glass wine 14 oz tall stem | GW-WIN14 | DZ | 2 | 26 | 52 | 57.9 | 3010.8 |   | 0 | 5410 |
| SI-117906 | CP-260214 | Fork dinner 18/8 stainless | FW-DF188 | DZ | 3 | 23 | 69 | 31.45 | 2170.05 |   | 0 | 5420 |
| SI-117906 | CP-260214 | Teaspoon 18/8 stainless | FW-TS188 | DZ | 6 | 16 | 96 | 19.8 | 1900.8 |   | 0 | 5420 |
| SI-117906 | CP-260214 | Sheet pan full size 18 ga alum | SW-SP1826 | EA | 12 | 11 | 132 | 13.95 | 1841.4 |   | 0 | 5430 |
| SI-117906 | CP-260214 | Chafer 8 qt rectangular roll top stainless | SW-CHF8R | EA | 1 | 17 | 17 | 268 | 4556 |   | 0 | 5430 |
| SI-117906 | CP-260214 | Luggage cart birdcage 48" brushed stainless | LC-BC48BR | EA | 1 | 5 | 5 | 1385 | 6925 |   | 0 | 1560 |
| QC 55082 | CP-260215 | Lamp LED A19 9W 2700K E26, 24/cs | LED9A19-27K | CS | 1 | 34 | 34 | 51.6 | 1754.4 |   | 0 | 5610 |
| QC 55082 | CP-260215 | Lamp LED PAR30 11W 3000K, 12/cs | LED11P30-30 | CS | 1 | 12 | 12 | 74.4 | 892.8 |   | 0 | 5610 |
| QC 55082 | CP-260215 | Tube LED T8 15W 4000K bypass, 25/cs | LED15T8-40K | CS | 1 | 11 | 11 | 118.75 | 1306.25 |   | 0 | 5610 |
| QC 55082 | CP-260215 | Filter PTAC washable 15-1/4 x 7-1/2, 10/cs | FLT-PTAC15 | CS | 1 | 43 | 43 | 36.5 | 1569.5 |   | 0 | 5620 |
| QC 55082 | CP-260215 | Filter pleated 20x20x2 MERV 8, 12/cs | FLT-20202 | CS | 1 | 31 | 31 | 58.2 | 1804.2 |   | 0 | 5620 |

… (8 more rows in the original file)

**Sheet: Freight**

| Freight - amount charged to each hotel |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cartons = Qty Rec on Cost Detail (one carton per unit received on every log line). Cost Detail freight = cartons x freight per carton. Queen City freight is included in price; the credit memo has none. |   |   |   |   |   |   |
| Invoice No | Hotel No | Property | How Billed | Cartons Received | Freight to Hotel | Freight per Carton |
| 884213 | 101 | The Dunmore Uptown | One amount, spread by cartons | 59 | 254.248 | 4.3093 |
| 884213 | 104 | Arrowood Suites Charlotte South | One amount, spread by cartons | 23 | 99.1138 | 4.3093 |
| 884213 | 107 | University Place Inn &amp; Suites | One amount, spread by cartons | 29 | 124.969 | 4.3093 |
| 884213 | 110 | Speedway Gateway Hotel | One amount, spread by cartons | 43 | 185.3 | 4.3093 |
| 884213 | 113 | Bull City Commons Hotel | One amount, spread by cartons | 41 | 176.681 | 4.3093 |
| 884213 | 116 | Crabtree Station Suites | One amount, spread by cartons | 25 | 107.732 | 4.3093 |
| 884213 | 119 | Friendly Avenue Hotel | One amount, spread by cartons | 25 | 107.732 | 4.3093 |
| 884213 | 122 | Reems Creek Lodge &amp; Spa | One amount, spread by cartons | 75 | 323.197 | 4.3093 |
| 884213 | 125 | Cape Fear Landing Hotel | One amount, spread by cartons | 55 | 237.011 | 4.3093 |
| 884213 | 128 | Twin City Arts Hotel | One amount, spread by cartons | 93 | 400.764 | 4.3093 |
| 884213 | 201 | Riverwalk Inn Rock Hill | One amount, spread by cartons | 21 | 90.4952 | 4.3093 |
| 884213 | 204 | Reedy River Hotel | One amount, spread by cartons | 47 | 202.537 | 4.3093 |
| 884213 | 900 | Corporate Office - Charlotte | One amount, spread by cartons | 2 | 8.6186 | 4.3093 |
| 884213 |   | Total |   | 538 | 2318.4 |   |
| FGA-0617733 | 101 | The Dunmore Uptown | Billed by location | 35 | 179.05 | 5.1157 |
| FGA-0617733 | 104 | Arrowood Suites Charlotte South | Billed by location | 24 | 139.04 | 5.7933 |
| FGA-0617733 | 107 | University Place Inn &amp; Suites | Billed by location | 23 | 136.67 | 5.9422 |
| FGA-0617733 | 110 | Speedway Gateway Hotel | Billed by location | 25 | 150.75 | 6.03 |
| FGA-0617733 | 113 | Bull City Commons Hotel | Billed by location | 24 | 139.04 | 5.7933 |
| FGA-0617733 | 116 | Crabtree Station Suites | Billed by location | 21 | 132.08 | 6.2895 |
| FGA-0617733 | 119 | Friendly Avenue Hotel | Billed by location | 18 | 94.52 | 5.2511 |
| FGA-0617733 | 122 | Reems Creek Lodge &amp; Spa | Billed by location | 38 | 182.4 | 4.8 |
| FGA-0617733 | 125 | Cape Fear Landing Hotel | Billed by location | 27 | 160.04 | 5.9274 |
| FGA-0617733 | 128 | Twin City Arts Hotel | Billed by location | 33 | 172.31 | 5.2215 |
| FGA-0617733 | 201 | Riverwalk Inn Rock Hill | Billed by location | 19 | 122.55 | 6.45 |
| FGA-0617733 | 204 | Reedy River Hotel | Billed by location | 25 | 119.75 | 4.79 |
| FGA-0617733 | 900 | Corporate Office - Charlotte | Billed by location | 1 | 14.85 | 14.85 |
| FGA-0617733 |   | Total |   | 313 | 1743.05 |   |
| 2603-40418 | 101 | The Dunmore Uptown | Billed by stop, \$22.50 each | 64 | 22.5 | 0.3516 |
| 2603-40418 | 104 | Arrowood Suites Charlotte South | Billed by stop, \$22.50 each | 22 | 22.5 | 1.0227 |
| 2603-40418 | 107 | University Place Inn &amp; Suites | Billed by stop, \$22.50 each | 23 | 22.5 | 0.9783 |
| 2603-40418 | 110 | Speedway Gateway Hotel | Billed by stop, \$22.50 each | 45 | 22.5 | 0.5 |
| 2603-40418 | 113 | Bull City Commons Hotel | Billed by stop, \$22.50 each | 41 | 22.5 | 0.5488 |
| 2603-40418 | 116 | Crabtree Station Suites | Billed by stop, \$22.50 each | 20 | 22.5 | 1.125 |
| 2603-40418 | 119 | Friendly Avenue Hotel | Billed by stop, \$22.50 each | 20 | 22.5 | 1.125 |
| 2603-40418 | 122 | Reems Creek Lodge &amp; Spa | Billed by stop, \$22.50 each | 46 | 22.5 | 0.4891 |
| 2603-40418 | 125 | Cape Fear Landing Hotel | Billed by stop, \$22.50 each | 49 | 22.5 | 0.4592 |
| 2603-40418 | 128 | Twin City Arts Hotel | Billed by stop, \$22.50 each | 30 | 22.5 | 0.75 |
| 2603-40418 | 201 | Riverwalk Inn Rock Hill | Billed by stop, \$22.50 each | 18 | 22.5 | 1.25 |
| 2603-40418 | 204 | Reedy River Hotel | Billed by stop, \$22.50 each | 47 | 22.5 | 0.4787 |
| 2603-40418 |   | Total |   | 425 | 270 |   |
| SI-117906 | 101 | The Dunmore Uptown | One amount, spread by cartons | 33 | 102.638 | 3.1102 |
| SI-117906 | 110 | Speedway Gateway Hotel | One amount, spread by cartons | 28 | 87.0864 | 3.1102 |
| SI-117906 | 113 | Bull City Commons Hotel | One amount, spread by cartons | 20 | 62.2045 | 3.1102 |
| SI-117906 | 122 | Reems Creek Lodge &amp; Spa | One amount, spread by cartons | 32 | 99.5273 | 3.1102 |
| SI-117906 | 125 | Cape Fear Landing Hotel | One amount, spread by cartons | 25 | 77.7557 | 3.1102 |
| SI-117906 | 128 | Twin City Arts Hotel | One amount, spread by cartons | 61 | 189.724 | 3.1102 |
| SI-117906 | 204 | Reedy River Hotel | One amount, spread by cartons | 21 | 65.3148 | 3.1102 |
| SI-117906 |   | Total |   | 220 | 684.25 |   |
| 26-1194 | 101 | The Dunmore Uptown | One amount, spread by cartons | 9 | 43.2 | 4.8 |
| 26-1194 | 104 | Arrowood Suites Charlotte South | One amount, spread by cartons | 6 | 28.8 | 4.8 |
| 26-1194 | 107 | University Place Inn &amp; Suites | One amount, spread by cartons | 7 | 33.6 | 4.8 |
| 26-1194 | 110 | Speedway Gateway Hotel | One amount, spread by cartons | 8 | 38.4 | 4.8 |
| 26-1194 | 113 | Bull City Commons Hotel | One amount, spread by cartons | 7 | 33.6 | 4.8 |
| 26-1194 | 116 | Crabtree Station Suites | One amount, spread by cartons | 5 | 24 | 4.8 |
| 26-1194 | 119 | Friendly Avenue Hotel | One amount, spread by cartons | 5 | 24 | 4.8 |
| 26-1194 | 122 | Reems Creek Lodge &amp; Spa | One amount, spread by cartons | 11 | 52.8 | 4.8 |

… (5 more rows in the original file)

**Sheet: Lookups**

| Lookups - rates and rules used by the formulas |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Source: Property List (updated 03/02/2026) and Charge Guide Rev. 01/05/2026. Blue = keyed from the source document. |   |   |   |   |   |   |   |   |   |   |
| Last receipt date in batch |   |   | 2026-03-17 |   |   |   |   |   |   |   |
| Hotel No | Ship-To Code | Former Code | Property | Entity | County | State | Sales/Use Tax Rate | Opening Date (if not open) | Charge Treatment | Controller |
| 101 | CLTUP |   | The Dunmore Uptown | LH01 | Mecklenburg | NC | 0.0725 |   | Open | Linda Pena |
| 104 | CLTAR |   | Arrowood Suites Charlotte South | LH04 | Mecklenburg | NC | 0.0725 |   | Open | Linda Pena |
| 107 | CLTUN | CLTHB | University Place Inn &amp; Suites | LH07 | Mecklenburg | NC | 0.0725 |   | Open | Linda Pena |
| 110 | USAGW |   | Speedway Gateway Hotel | LH10 | Cabarrus | NC | 0.07 |   | Open | Linda Pena |
| 113 | RDUBC |   | Bull City Commons Hotel | LH13 | Durham | NC | 0.075 |   | Open | Steven Kim |
| 116 | RDUCS |   | Crabtree Station Suites | LH13 | Wake | NC | 0.0725 |   | Open | Steven Kim |
| 119 | GSOFA |   | Friendly Avenue Hotel | LH19 | Guilford | NC | 0.0675 |   | Open | Steven Kim |
| 122 | AVLRC |   | Reems Creek Lodge &amp; Spa | LH22 | Buncombe | NC | 0.07 |   | Open | Brenda Hansen |
| 125 | ILMCF |   | Cape Fear Landing Hotel | LH25 | New Hanover | NC | 0.07 |   | Open | Steven Kim |
| 128 | INTTC |   | Twin City Arts Hotel | LH28 | Forsyth | NC | 0.07 | 2026-04-21 | Pre-opening | Christian Dixon |
| 201 | RKHRW |   | Riverwalk Inn Rock Hill | LH51 | York | SC | 0.07 |   | Open | Brenda Hansen |
| 204 | GSPRR |   | Reedy River Hotel | LH54 | Greenville | SC | 0.06 |   | Open | Brenda Hansen |
| 900 | CORP |   | Corporate Office - Charlotte | LH00 | Mecklenburg | NC | 0.0725 |   | Corporate | Christian Dixon |
| Req Dept | Dept |   | Department |   |   |   |   |   |   |   |
| RMS | 10 |   | Rooms |   |   |   |   |   |   |   |
| F&amp;B | 20 |   | Food &amp; Beverage |   |   |   |   |   |   |   |
| SPA | 35 |   | Spa |   |   |   |   |   |   |   |
| CORP | 60 |   | Administrative &amp; General (A&amp;G) |   |   |   |   |   |   |   |
| POM | 70 |   | Property Operations &amp; Maintenance (POM) |   |   |   |   |   |   |   |
| Natural |   |   | Account Name |   |   |   |   |   |   |   |
| 1560 |   |   | FF&amp;E |   |   |   |   |   |   |   |
| 1870 |   |   | Pre-opening costs |   |   |   |   |   |   |   |
| 2235 |   |   | Accrued use tax |   |   |   |   |   |   |   |
| 5310 |   |   | Linen |   |   |   |   |   |   |   |
| 5320 |   |   | Guest supplies |   |   |   |   |   |   |   |
| 5330 |   |   | Cleaning supplies |   |   |   |   |   |   |   |
| 5340 |   |   | Operating supplies |   |   |   |   |   |   |   |
| 5410 |   |   | China and glassware |   |   |   |   |   |   |   |
| 5420 |   |   | Flatware |   |   |   |   |   |   |   |
| 5430 |   |   | Kitchen and banquet smallwares |   |   |   |   |   |   |   |
| 5610 |   |   | Electrical and lighting |   |   |   |   |   |   |   |
| 5620 |   |   | HVAC |   |   |   |   |   |   |   |
| 5640 |   |   | Locks and keys |   |   |   |   |   |   |   |
