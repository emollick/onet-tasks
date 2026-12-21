# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Juniper\_Flat\_bulk\_order\_load.xlsx

[Open the file](output/Juniper_Flat_bulk_order_load.xlsx) · Excel workbook, 44 KB

**Sheet: Field guide**

| Field | Format | Use |
|---|---|---|
| ORDERS tab: one row per order |   |   |
| ext\_order\_ref | Text, 8 | JF + park number + dash + two digits, e.g. JF305-01. Never reused. |
| customer\_acct | Text | C-40881 for Juniper Flat. |
| ship\_to\_id | Text | From the ship-to export. Use the park the goods are for. |
| po\_number | Text | One PO per order. |
| dc | FRS, SLC, MEM | One DC per order. The order is rejected if any line is over what that DC has available on the release date. |
| ship\_method | PGR, PGD, LTL | One method per order, and every SKU on the order must carry that method in the item list. |
| release\_date | Date | A DC working day. |
| est\_ship\_date | Date |   |
| est\_delivery\_date | Date | The day the site will receive it. |
| invoice\_trigger | S, D, M | S: invoice posts at ship confirm (default if blank). D: invoice posts at carrier delivery scan. M: invoice posts when someone releases it by hand. |
| accessorials | Codes, \| between | LGT liftgate at delivery. LAD limited access location. RES residence. APT delivery appointment or call ahead. INS inside delivery. LTL orders only. |
| ovr\_name, ovr\_addr1, ovr\_city, ovr\_state, ovr\_zip | Text | Fill all five to send the order somewhere other than the address on the ship-to record. ZIP is five characters, stored as text. |
| order\_note | Text, 60 | Prints on the label and packing list. |
| LINES tab: one row per SKU per order |   |   |
| ext\_order\_ref, line\_no |   | Line numbers start at 1 on each order. |
| sku |   | Active SKUs only. Enter a kit as the kit SKU, not its components. |
| qty, uom | Whole number | In the UOM on the item list. |
| unit\_price, ext\_price | 2 decimals |   |
| sub\_for\_sku |   | The SKU the customer asked for, when a different item is shipped in its place. Not needed for a discontinued SKU and its listed replacement. |
| INVOICES tab: one row per order |   |   |
| ext\_order\_ref, park\_no, po\_number |   | The system makes one invoice per order. |
| invoice\_date | Date | Expected date the invoice posts. |
| merch\_amount | 2 decimals | Before tax. Tax is worked out by the system when the invoice posts. |
| due\_date | Date | From the customer's terms. |
| NOT LOADED tab: anything asked for that is not on an order |   |   |
| park\_no, sku, qty |   |   |
| reason, next\_step | Text |   |

**Sheet: ORDERS**

| ext\_order\_ref | customer\_acct | ship\_to\_id | po\_number | dc | ship\_method | release\_date | est\_ship\_date | est\_delivery\_date | invoice\_trigger | accessorials | ovr\_name | ovr\_addr1 | ovr\_city | ovr\_state | ovr\_zip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JF101-01 | C-40881 | JF-101 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-21 | D |   |   |   |   |   |   |
| JF101-02 | C-40881 | JF-101 | JF-26-0417 | FRS | LTL | 2026-12-21 | 2026-12-23 | 2026-12-28 | D | LAD |   |   |   |   |   |
| JF101-03 | C-40881 | JF-101 | JF-27-0032 | FRS | PGD | 2027-01-20 | 2027-01-22 | 2027-01-25 | D |   |   |   |   |   |   |
| JF102-01 | C-40881 | JF-102 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-21 | D |   | Juniper Flat - Oakhurst Pines | 41775 HIGHWAY 41 | OAKHURST | CA | 93644 |
| JF102-02 | C-40881 | JF-102 | JF-26-0417 | FRS | PGD | 2026-12-17 | 2026-12-21 | 2026-12-22 | D |   | Juniper Flat - Oakhurst Pines | 41775 HIGHWAY 41 | OAKHURST | CA | 93644 |
| JF102-03 | C-40881 | JF-102 | JF-26-0417 | FRS | LTL | 2026-12-22 | 2026-12-28 | 2026-12-29 | D | LAD | Juniper Flat - Oakhurst Pines | 41775 HIGHWAY 41 | OAKHURST | CA | 93644 |
| JF103-01 | C-40881 | JF-103 | JF-26-0417 | FRS | PGD | 2026-12-17 | 2026-12-21 | 2026-12-22 | D |   |   |   |   |   |   |
| JF103-02 | C-40881 | JF-103 | JF-26-0417 | FRS | LTL | 2026-12-21 | 2026-12-23 | 2026-12-28 | D | LGT\|LAD\|APT |   |   |   |   |   |
| JF103-03 | C-40881 | JF-103 | JF-27-0032 | FRS | PGR | 2027-01-04 | 2027-01-05 | 2027-01-06 | D |   |   |   |   |   |   |
| JF104-01 | C-40881 | JF-104 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-21 | D |   |   |   |   |   |   |
| JF104-02 | C-40881 | JF-104 | JF-27-0032 | SLC | PGR | 2027-01-15 | 2027-01-18 | 2027-01-21 | D |   |   |   |   |   |   |
| JF104-03 | C-40881 | JF-104 | JF-27-0032 | FRS | PGD | 2027-01-20 | 2027-01-22 | 2027-01-25 | D |   |   |   |   |   |   |
| JF104-04 | C-40881 | JF-104 | JF-27-0032 | MEM | LTL | 2027-02-10 | 2027-02-12 | 2027-02-19 | D | LAD |   |   |   |   |   |
| JF105-01 | C-40881 | JF-105 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-22 | D |   |   |   |   |   |   |
| JF105-02 | C-40881 | JF-105 | JF-26-0417 | FRS | PGD | 2026-12-17 | 2026-12-21 | 2026-12-23 | D |   |   |   |   |   |   |
| JF105-03 | C-40881 | JF-105 | JF-27-0032 | SLC | LTL | 2027-01-21 | 2027-01-25 | 2027-01-28 | D | LGT\|LAD |   |   |   |   |   |
| JF106-01 | C-40881 | JF-106 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-21 | D |   |   |   |   |   |   |
| JF106-02 | C-40881 | JF-106 | JF-27-0032 | FRS | PGD | 2027-01-20 | 2027-01-22 | 2027-01-25 | D |   |   |   |   |   |   |
| JF106-03 | C-40881 | JF-106 | JF-27-0032 | MEM | LTL | 2027-02-10 | 2027-02-12 | 2027-02-19 | D | LAD |   |   |   |   |   |
| JF107-01 | C-40881 | JF-107 | JF-27-0032 | MEM | LTL | 2027-04-05 | 2027-04-07 | 2027-04-15 | D | LGT\|LAD | Juniper Flat - Feather River | 70250 HIGHWAY 70 | QUINCY | CA | 95971 |
| JF107-02 | C-40881 | JF-107 | JF-27-0032 | FRS | PGD | 2027-04-09 | 2027-04-13 | 2027-04-15 | D |   | Juniper Flat - Feather River | 70250 HIGHWAY 70 | QUINCY | CA | 95971 |
| JF107-03 | C-40881 | JF-107 | JF-27-0032 | FRS | PGR | 2027-04-12 | 2027-04-13 | 2027-04-15 | D |   | Juniper Flat - Feather River | 70250 HIGHWAY 70 | QUINCY | CA | 95971 |
| JF108-01 | C-40881 | JF-108 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-22 | D |   |   |   |   |   |   |
| JF108-02 | C-40881 | JF-108 | JF-26-0417 | FRS | PGD | 2026-12-17 | 2026-12-21 | 2026-12-23 | D |   |   |   |   |   |   |
| JF108-03 | C-40881 | JF-108 | JF-27-0032 | SLC | LTL | 2027-01-21 | 2027-01-25 | 2027-01-28 | D | LGT\|LAD |   |   |   |   |   |
| JF109-01 | C-40881 | JF-109 | JF-26-0417 | FRS | PGD | 2026-12-17 | 2026-12-21 | 2026-12-23 | D |   |   |   |   |   |   |
| JF109-02 | C-40881 | JF-109 | JF-27-0032 | FRS | PGR | 2027-01-04 | 2027-01-05 | 2027-01-07 | D |   |   |   |   |   |   |
| JF109-03 | C-40881 | JF-109 | JF-27-0032 | MEM | LTL | 2027-02-10 | 2027-02-12 | 2027-02-22 | D | LGT\|LAD |   |   |   |   |   |
| JF110-01 | C-40881 | JF-110 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-22 | D |   |   |   |   |   |   |
| JF110-02 | C-40881 | JF-110 | JF-26-0417 | SLC | LTL | 2026-12-17 | 2026-12-21 | 2026-12-28 | D | LAD |   |   |   |   |   |
| JF110-03 | C-40881 | JF-110 | JF-27-0032 | FRS | PGR | 2027-01-04 | 2027-01-05 | 2027-01-07 | D |   |   |   |   |   |   |
| JF110-04 | C-40881 | JF-110 | JF-27-0032 | SLC | PGR | 2027-01-15 | 2027-01-18 | 2027-01-21 | D |   |   |   |   |   |   |
| JF110-05 | C-40881 | JF-110 | JF-27-0032 | FRS | PGD | 2027-01-20 | 2027-01-22 | 2027-01-26 | D |   |   |   |   |   |   |
| JF111-01 | C-40881 | JF-111 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-23 | D |   | Juniper Flat - Borrego Palms | 2190 BORREGO SPRINGS RD | BORREGO SPRINGS | CA | 92004 |
| JF111-02 | C-40881 | JF-111 | JF-26-0417 | FRS | LTL | 2026-12-17 | 2026-12-21 | 2026-12-23 | D | LGT\|LAD\|APT | Juniper Flat - Borrego Palms | 2190 BORREGO SPRINGS RD | BORREGO SPRINGS | CA | 92004 |
| JF112-01 | C-40881 | JF-112 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-21 | D |   |   |   |   |   |   |
| JF112-02 | C-40881 | JF-112 | JF-26-0417 | FRS | LTL | 2026-12-22 | 2026-12-28 | 2026-12-29 | D | LGT\|LAD |   |   |   |   |   |
| JF112-03 | C-40881 | JF-112 | JF-27-0032 | FRS | PGD | 2027-01-20 | 2027-01-22 | 2027-01-25 | D |   |   |   |   |   |   |
| JF113-01 | C-40881 | JF-113 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-23 | D |   |   |   |   |   |   |
| JF113-02 | C-40881 | JF-113 | JF-27-0032 | FRS | PGD | 2027-04-27 | 2027-04-29 | 2027-05-03 | D |   |   |   |   |   |   |
| JF113-03 | C-40881 | JF-113 | JF-27-0032 | FRS | LTL | 2027-04-27 | 2027-04-29 | 2027-05-03 | D | LGT\|LAD |   |   |   |   |   |
| JF114-01 | C-40881 | JF-114 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-21 | D |   |   |   |   |   |   |
| JF114-02 | C-40881 | JF-114 | JF-27-0032 | FRS | PGD | 2027-01-20 | 2027-01-22 | 2027-01-25 | D |   |   |   |   |   |   |
| JF114-03 | C-40881 | JF-114 | JF-27-0032 | SLC | LTL | 2027-01-21 | 2027-01-25 | 2027-01-28 | D | LGT\|LAD |   |   |   |   |   |
| JF201-01 | C-40881 | JF-201 | JF-26-0417 | SLC | PGR | 2026-12-17 | 2026-12-18 | 2026-12-23 | D |   |   |   |   |   |   |
| JF201-02 | C-40881 | JF-201 | JF-26-0417 | FRS | PGR | 2026-12-24 | 2026-12-28 | 2026-12-31 | D |   |   |   |   |   |   |
| JF201-03 | C-40881 | JF-201 | JF-27-0032 | FRS | LTL | 2026-12-24 | 2026-12-29 | 2027-01-05 | D | LAD |   |   |   |   |   |
| JF201-04 | C-40881 | JF-201 | JF-27-0032 | FRS | PGD | 2027-01-20 | 2027-01-22 | 2027-01-27 | D |   |   |   |   |   |   |
| JF202-01 | C-40881 | JF-202 | JF-26-0417 | FRS | PGD | 2026-12-17 | 2026-12-21 | 2026-12-24 | D |   |   |   |   |   |   |
| JF202-02 | C-40881 | JF-202 | JF-26-0417 | FRS | LTL | 2026-12-17 | 2026-12-21 | 2026-12-28 | D | LGT\|LAD |   |   |   |   |   |
| JF202-03 | C-40881 | JF-202 | JF-27-0032 | SLC | PGR | 2027-01-04 | 2027-01-05 | 2027-01-08 | D |   |   |   |   |   |   |
| JF203-01 | C-40881 | JF-203 | JF-26-0417 | SLC | PGR | 2026-12-17 | 2026-12-18 | 2026-12-22 | D |   |   |   |   |   |   |
| JF203-02 | C-40881 | JF-203 | JF-26-0417 | SLC | LTL | 2026-12-17 | 2026-12-21 | 2026-12-24 | D | LAD\|APT |   |   |   |   |   |
| JF203-03 | C-40881 | JF-203 | JF-26-0417 | FRS | PGD | 2026-12-23 | 2026-12-28 | 2026-12-31 | D |   |   |   |   |   |   |
| JF203-04 | C-40881 | JF-203 | JF-27-0032 | MEM | PGD | 2027-01-13 | 2027-01-15 | 2027-01-26 | D |   |   |   |   |   |   |
| JF204-01 | C-40881 | JF-204 | JF-26-0417 | FRS | PGR | 2026-12-17 | 2026-12-18 | 2026-12-22 | D |   |   |   |   |   |   |
| JF204-02 | C-40881 | JF-204 | JF-26-0417 | FRS | LTL | 2026-12-17 | 2026-12-21 | 2026-12-28 | D | LGT\|LAD |   |   |   |   |   |
| JF204-03 | C-40881 | JF-204 | JF-27-0032 | MEM | LTL | 2026-12-18 | 2026-12-22 | 2027-01-05 | D | LGT\|LAD |   |   |   |   |   |
| JF204-04 | C-40881 | JF-204 | JF-27-0032 | FRS | PGD | 2027-01-20 | 2027-01-22 | 2027-01-26 | D |   |   |   |   |   |   |

… (97 more rows and more columns in the original file)

**Sheet: LINES**

| ext\_order\_ref | line\_no | sku | qty | uom | unit\_price | ext\_price | sub\_for\_sku |
|---|---|---|---|---|---|---|---|
| JF101-01 | 1 | EL-8110 | 4 | EA | 72 | 288 |   |
| JF101-01 | 2 | GK-1500 | 1 | PK | 58 | 58 |   |
| JF101-01 | 3 | JN-9022 | 7 | CS | 52.8 | 369.6 |   |
| JF101-01 | 4 | PL-3440 | 6 | EA | 41.5 | 249 |   |
| JF101-01 | 5 | SF-5210 | 10 | EA | 39.75 | 397.5 |   |
| JF101-01 | 6 | ST-2200 | 3 | PK | 96 | 288 |   |
| JF101-01 | 7 | ST-2400 | 4 | EA | 109 | 436 |   |
| JF101-01 | 8 | ST-2404 | 4 | CS | 44 | 176 |   |
| JF101-02 | 1 | ST-2010 | 12 | EA | 118 | 1416 |   |
| JF101-02 | 2 | ST-2050 | 8 | EA | 389 | 3112 |   |
| JF101-03 | 1 | JN-9105 | 3 | CS | 52 | 156 |   |
| JF101-03 | 2 | SF-4410 | 8 | EA | 46.5 | 372 |   |
| JF102-01 | 1 | CS-1310 | 6 | EA | 19.5 | 117 |   |
| JF102-01 | 2 | GK-1500 | 1 | PK | 58 | 58 |   |
| JF102-01 | 3 | JN-9010 | 4 | CS | 36 | 144 |   |
| JF102-01 | 4 | JN-9022 | 4 | CS | 52.8 | 211.2 |   |
| JF102-01 | 5 | JN-9040 | 3 | CS | 68 | 204 |   |
| JF102-01 | 6 | PL-3120 | 1 | PK | 57 | 57 |   |
| JF102-01 | 7 | PL-3410 | 3 | CS | 38 | 114 |   |
| JF102-01 | 8 | SF-5204 | 8 | EA | 14.2 | 113.6 |   |
| JF102-01 | 9 | SF-5210 | 14 | EA | 39.75 | 556.5 |   |
| JF102-01 | 10 | ST-2400 | 3 | EA | 109 | 327 |   |
| JF102-01 | 11 | ST-2404 | 1 | CS | 44 | 44 |   |
| JF102-02 | 1 | JN-9130 | 2 | CS | 64 | 128 |   |
| JF102-03 | 1 | ST-2010 | 14 | EA | 118 | 1652 |   |
| JF102-03 | 2 | ST-2050 | 10 | EA | 389 | 3890 |   |
| JF103-01 | 1 | CS-1201 | 4 | CS | 71 | 284 |   |
| JF103-02 | 1 | ST-2105 | 8 | EA | 146 | 1168 |   |
| JF103-03 | 1 | CS-1310 | 6 | EA | 19.5 | 117 |   |
| JF103-03 | 2 | GK-1500 | 1 | PK | 58 | 58 |   |
| JF103-03 | 3 | JN-9010 | 2 | CS | 36 | 72 |   |
| JF103-03 | 4 | JN-9022 | 5 | CS | 52.8 | 264 |   |
| JF103-03 | 5 | JN-9040 | 1 | CS | 68 | 68 |   |
| JF103-03 | 6 | PL-3205 | 12 | EA | 43 | 516 |   |
| JF103-03 | 7 | ST-2404 | 4 | CS | 44 | 176 |   |
| JF104-01 | 1 | JN-9010 | 4 | CS | 36 | 144 |   |
| JF104-01 | 2 | JN-9022 | 4 | CS | 52.8 | 211.2 |   |
| JF104-01 | 3 | PL-3205 | 6 | EA | 43 | 258 |   |
| JF104-01 | 4 | SF-6100 | 2 | EA | 58 | 116 |   |
| JF104-01 | 5 | ST-2404 | 4 | CS | 44 | 176 |   |
| JF104-02 | 1 | PL-3325 | 10 | EA | 84 | 840 |   |
| JF104-03 | 1 | JN-9130 | 2 | CS | 64 | 128 |   |
| JF104-03 | 2 | SF-4410 | 12 | EA | 46.5 | 558 |   |
| JF104-04 | 1 | ST-2050 | 12 | EA | 428 | 5136 |   |
| JF104-04 | 2 | ST-2105 | 12 | EA | 161 | 1932 |   |
| JF104-04 | 3 | ST-2310 | 4 | EA | 142 | 568 |   |
| JF105-01 | 1 | JN-9010 | 6 | CS | 36 | 216 |   |
| JF105-01 | 2 | JN-9022 | 3 | CS | 52.8 | 158.4 |   |
| JF105-01 | 3 | PL-3205 | 6 | EA | 43 | 258 |   |
| JF105-01 | 4 | PL-3325 | 10 | EA | 84 | 840 |   |
| JF105-01 | 5 | PL-3440 | 10 | EA | 41.5 | 415 |   |
| JF105-01 | 6 | SF-5210 | 12 | EA | 39.75 | 477 |   |
| JF105-01 | 7 | SF-6100 | 1 | EA | 58 | 58 |   |
| JF105-01 | 8 | ST-2200 | 4 | PK | 96 | 384 |   |
| JF105-01 | 9 | ST-2400 | 2 | EA | 109 | 218 |   |
| JF105-01 | 10 | ST-2404 | 3 | CS | 44 | 132 |   |
| JF105-02 | 1 | SF-4425 | 14 | EA | 46.5 | 651 | SF-4410 |
| JF105-03 | 1 | ST-2010 | 10 | EA | 131 | 1310 |   |
| JF105-03 | 2 | ST-2050 | 6 | EA | 428 | 2568 |   |

… (529 more rows in the original file)

**Sheet: INVOICES**

| ext\_order\_ref | park\_no | po\_number | invoice\_date | merch\_amount | due\_date |
|---|---|---|---|---|---|
| JF101-01 | 101 | JF-26-0417 | 2026-12-21 | 2262.1 | 2027-02-04 |
| JF101-02 | 101 | JF-26-0417 | 2026-12-28 | 4528 | 2027-02-11 |
| JF101-03 | 101 | JF-27-0032 | 2027-01-25 | 528 | 2027-03-11 |
| JF102-01 | 102 | JF-26-0417 | 2026-12-21 | 1946.3 | 2027-02-04 |
| JF102-02 | 102 | JF-26-0417 | 2026-12-22 | 128 | 2027-02-05 |
| JF102-03 | 102 | JF-26-0417 | 2026-12-29 | 5542 | 2027-02-12 |
| JF103-01 | 103 | JF-26-0417 | 2026-12-22 | 284 | 2027-02-05 |
| JF103-02 | 103 | JF-26-0417 | 2026-12-28 | 1168 | 2027-02-11 |
| JF103-03 | 103 | JF-27-0032 | 2027-01-06 | 1271 | 2027-02-20 |
| JF104-01 | 104 | JF-26-0417 | 2026-12-21 | 905.2 | 2027-02-04 |
| JF104-02 | 104 | JF-27-0032 | 2027-01-21 | 840 | 2027-03-07 |
| JF104-03 | 104 | JF-27-0032 | 2027-01-25 | 686 | 2027-03-11 |
| JF104-04 | 104 | JF-27-0032 | 2027-02-19 | 7636 | 2027-04-05 |
| JF105-01 | 105 | JF-26-0417 | 2026-12-22 | 3156.4 | 2027-02-05 |
| JF105-02 | 105 | JF-26-0417 | 2026-12-23 | 651 | 2027-02-06 |
| JF105-03 | 105 | JF-27-0032 | 2027-01-28 | 3878 | 2027-03-14 |
| JF106-01 | 106 | JF-26-0417 | 2026-12-21 | 1510.4 | 2027-02-04 |
| JF106-02 | 106 | JF-27-0032 | 2027-01-25 | 621 | 2027-03-11 |
| JF106-03 | 106 | JF-27-0032 | 2027-02-19 | 8776 | 2027-04-05 |
| JF107-01 | 107 | JF-27-0032 | 2027-04-15 | 2140 | 2027-05-30 |
| JF107-02 | 107 | JF-27-0032 | 2027-04-15 | 832 | 2027-05-30 |
| JF107-03 | 107 | JF-27-0032 | 2027-04-15 | 1942.6 | 2027-05-30 |
| JF108-01 | 108 | JF-26-0417 | 2026-12-22 | 2328.2 | 2027-02-05 |
| JF108-02 | 108 | JF-26-0417 | 2026-12-23 | 1300 | 2027-02-06 |
| JF108-03 | 108 | JF-27-0032 | 2027-01-28 | 3616 | 2027-03-14 |
| JF109-01 | 109 | JF-26-0417 | 2026-12-23 | 156 | 2027-02-06 |
| JF109-02 | 109 | JF-27-0032 | 2027-01-07 | 568 | 2027-02-21 |
| JF109-03 | 109 | JF-27-0032 | 2027-02-22 | 3856 | 2027-04-08 |
| JF110-01 | 110 | JF-26-0417 | 2026-12-22 | 1006 | 2027-02-05 |
| JF110-02 | 110 | JF-26-0417 | 2026-12-28 | 6700 | 2027-02-11 |
| JF110-03 | 110 | JF-27-0032 | 2027-01-07 | 623 | 2027-02-21 |
| JF110-04 | 110 | JF-27-0032 | 2027-01-21 | 1008 | 2027-03-07 |
| JF110-05 | 110 | JF-27-0032 | 2027-01-26 | 651 | 2027-03-12 |
| JF111-01 | 111 | JF-26-0417 | 2026-12-23 | 1248 | 2027-02-06 |
| JF111-02 | 111 | JF-26-0417 | 2026-12-23 | 1460 | 2027-02-06 |
| JF112-01 | 112 | JF-26-0417 | 2026-12-21 | 1043 | 2027-02-04 |
| JF112-02 | 112 | JF-26-0417 | 2026-12-29 | 2584 | 2027-02-12 |
| JF112-03 | 112 | JF-27-0032 | 2027-01-25 | 1092 | 2027-03-11 |
| JF113-01 | 113 | JF-26-0417 | 2026-12-23 | 1045.2 | 2027-02-06 |
| JF113-02 | 113 | JF-27-0032 | 2027-05-03 | 1232 | 2027-06-17 |
| JF113-03 | 113 | JF-27-0032 | 2027-05-03 | 2568 | 2027-06-17 |
| JF114-01 | 114 | JF-26-0417 | 2026-12-21 | 1819.2 | 2027-02-04 |
| JF114-02 | 114 | JF-27-0032 | 2027-01-25 | 1733 | 2027-03-11 |
| JF114-03 | 114 | JF-27-0032 | 2027-01-28 | 4996 | 2027-03-14 |
| JF201-01 | 201 | JF-26-0417 | 2026-12-23 | 2647.3 | 2027-02-06 |
| JF201-02 | 201 | JF-26-0417 | 2026-12-31 | 672 | 2027-02-14 |
| JF201-03 | 201 | JF-27-0032 | 2027-01-05 | 6346 | 2027-02-19 |
| JF201-04 | 201 | JF-27-0032 | 2027-01-27 | 372 | 2027-03-13 |
| JF202-01 | 202 | JF-26-0417 | 2026-12-24 | 220 | 2027-02-07 |
| JF202-02 | 202 | JF-26-0417 | 2026-12-28 | 5460 | 2027-02-11 |
| JF202-03 | 202 | JF-27-0032 | 2027-01-08 | 717 | 2027-02-22 |
| JF203-01 | 203 | JF-26-0417 | 2026-12-22 | 1147.2 | 2027-02-05 |
| JF203-02 | 203 | JF-26-0417 | 2026-12-24 | 3514 | 2027-02-07 |
| JF203-03 | 203 | JF-26-0417 | 2026-12-31 | 232.5 | 2027-02-14 |
| JF203-04 | 203 | JF-27-0032 | 2027-01-26 | 278.5 | 2027-03-12 |
| JF204-01 | 204 | JF-26-0417 | 2026-12-22 | 1875.6 | 2027-02-05 |
| JF204-02 | 204 | JF-26-0417 | 2026-12-28 | 944 | 2027-02-11 |
| JF204-03 | 204 | JF-27-0032 | 2027-01-05 | 3738 | 2027-02-19 |
| JF204-04 | 204 | JF-27-0032 | 2027-01-26 | 279 | 2027-03-12 |

… (97 more rows in the original file)

**Sheet: NOT LOADED**

| park\_no | sku | qty | reason | next\_step |
|---|---|---|---|---|
| 103 | PL-3325 | 8 | Asked for as PL-3320. No room left on JF-27-0032. Hoses are to sell in the store and the park says it does not freeze. | Cheryl to decide. 120 arrive Jan 14, so they can ship if room opens on JF-27-0032. |
| 111 | PL-3325 | 8 | Asked for as PL-3320. No room left on JF-27-0032. Hoses are only to have a few on the shelf; the park is in the desert. | Cheryl to decide. 120 arrive Jan 14, so they can ship if room opens on JF-27-0032. |
| 102 | JN-9010 | 2 | Park already ordered these in December on SO-773431, due Dec 16. | None. Counts toward the park's request. |
| 102 | JN-9022 | 3 | Park already ordered these in December on SO-773431, due Dec 16. Counted by rolls (96 per case) against the request for 60-roll cases. | None. Counts toward the park's request. |
| 201 | PL-3325 | 6 | Park already ordered these in December on SO-773015, due Dec 18. | None. Counts toward the park's request. |
| 201 | PL-3432 | 2 | Park already ordered these in December on SO-773015, due Dec 18. | None. Counts toward the park's request. |
| 205 | SF-5210 | 6 | Park already ordered these in December on SO-773588, due Dec 22. | None. Counts toward the park's request. |
| 205 | ST-2010 | 4 | Park already ordered these in December on SO-773588, due Dec 22. | None. Counts toward the park's request. |
| 304 | ST-2105 | 4 | Park already ordered these in December on SO-772803, due Dec 21. | None. Counts toward the park's request. |
| 304 | ST-2404 | 2 | Park already ordered these in December on SO-772803, due Dec 21. | None. Counts toward the park's request. |
| 307 | PL-3325 | 4 | Park already ordered these in December on SO-773266, due Dec 18. | None. Counts toward the park's request. |
| 307 | PL-3410 | 1 | Park already ordered these in December on SO-773266, due Dec 18. | None. Counts toward the park's request. |
| 401 | KT-7001 | 4 | Park already ordered these in December on SO-772118, due Dec 17. | None. Counts toward the park's request. |
| 401 | PL-3325 | 4 | Park already ordered these in December on SO-772118, due Dec 17. | None. Counts toward the park's request. |
| 405 | ST-2010 | 4 | Park already ordered these in December on SO-771904, due Dec 18. | None. Counts toward the park's request. |
| 405 | ST-2050 | 2 | Park already ordered these in December on SO-771904, due Dec 18. | None. Counts toward the park's request. |
| 504 | JN-9022 | 2 | Park already ordered these in December on SO-772377, due Dec 18. Counted by rolls (96 per case) against the request for 60-roll cases. | None. Counts toward the park's request. |
| 504 | SF-4410 | 4 | Park already ordered these in December on SO-772377, due Dec 18. | None. Counts toward the park's request. |

## Note\_to\_Cheryl\_Welch.docx

[Open the file](output/Note_to_Cheryl_Welch.docx) · Word document, 40 KB

**To:** Cheryl Welch, Purchasing, Juniper Flat RV Resorts  
**From:** Andrea Gonzalez, Orders Desk, Tollhouse Trade Supply  
**Date:** December 14, 2026  
**Subject:** Your park order on JF-26-0417 and JF-27-0032

Cheryl, everything on your list is on an order except 16 store hoses. JF-26-0417 is used to within \$1.25 and JF-27-0032 to within \$11.40. **I need your go-ahead by end of day Wednesday, December 16.** Orders then leave our warehouses from Thursday. One day later and Loon Valley's cabin kits miss their last delivery day before Christmas.

##### What I need from you by Wednesday

1.  **Your OK to release** the orders in the workbook.

2.  **The 16 store hoses.** I left off Estero Bay's 8 and Borrego Palms' 8 (\$1,344.00). Neither needs them for freezing, and the new PO doesn't have room for even one. If you want them on, tell me what to take off.

3.  **Two extinguisher counts.** Owens Valley asked for 14, but the note lists 14 pedestals plus the laundry. Humboldt Junction asked for 9, but the note lists 9 sites plus the pump house. I loaded 14 and 9. If either is one short, I would take it from Powder River, which has only the caretaker there.

4.  **No more park orders on JF-26-0417 this month.** One more would put it over, and Teresa would have to send that invoice back.

5.  **A fallback for late trucks.** \$60,409.50 of JF-26-0417 is due December 29 to 31. Anything that slips into January can't be billed to it. May I move it to JF-27-0032 and cut the remaining store hoses (\$4,032.00) to make room? If it is more than that, I'll call you with choices.

6.  **Smoke alarms in California.** Oakhurst Pines, Delta Lodi and Kern River asked for 9-volt alarms (24). I believe California now expects sealed 10-year batteries in battery alarms. Please check with them. I can send our sealed alarm, SF-5208, at the same \$14.20.

##### What's going on each PO

|                                              | **JF-26-0417**         | **JF-27-0032**        |
|----------------------------------------------|------------------------|-----------------------|
| PO limit, before tax                         | \$412,000.00           | \$152,000.00          |
| Invoiced so far, less credits                | \$221,007.55           | \$0.00                |
| Parks' own December orders, not yet invoiced | \$4,050.10             | \$0.00                |
| **This load** (87 orders / 69 orders)        | **\$186,941.10**       | **\$151,988.60**      |
| Left over                                    | \$1.25                 | \$11.40               |
| Deliveries                                   | Dec 21 to Dec 31, 2026 | Jan 5 to May 17, 2027 |

**Your \$191K** was right for what's been invoiced. The managers' own orders take it down to \$186,942.35.

**I can't bill January deliveries in December.** JF-26-0417 pays only for goods received by December 31, so those invoices would come back. Every order bills on delivery instead. You lose nothing, because goods that can arrive in time use up the PO.

**JF-27-0032 is now spoken for.** There is nothing left on it for the rest of 2027. Tables, rings and grills go up about 10% on January 1, so I'm shipping some of them by December 30 for January delivery. That saves you \$2,532.00.

##### Safety first: parks with bare walls or an inspector coming

These parks get first call on every extinguisher we have. They need 165, loose and in kits, and we can ship 164 this year. The last one ships from January stock.

| **Arrives** | **Extinguishers**                                                                | **Cabin kits**                                                     |
|-------------|----------------------------------------------------------------------------------|--------------------------------------------------------------------|
| Wed Dec 23  | Owens Valley 14 (reinspection Jan 6), Aransas Bay 12 (due Jan 8), Palo Duro 6    | Shasta View 12                                                     |
| Thu Dec 24  | Mesa Verde 2 of 6                                                                | Loon Valley 14, Moab Rim 12, Glen Canyon 10, Arkansas Headwaters 8 |
| Mon Dec 28  | Icicle Creek 12 (due Jan 8)                                                      | Olympic Strait 8 (New Year guests)                                 |
| Wed Dec 30  | Quartzsite Flats 10, Humboldt Junction 9 (photos due Jan 11)                     |                                                                    |
| Thu Dec 31  | Route 66 Williams 10, Dinosaur Country 8, Powder River 5 of 6, Mesa Verde last 4 |                                                                    |
| Wed Jan 6   | Matanuska 8 (inspector back Jan 15)                                              |                                                                    |

Powder River's sixth arrives January 26. **Heated hoses:** every open park that freezes has all of its hoses by December 31. Deschutes Rim, Route 66 Williams, Moab Rim, Humboldt Junction and Glen Canyon get some by December 22 and the rest December 30 or 31.

##### What I swapped

| **Asked for**                                      | **Sending**                              | **Where**                                                        | **You pay**          |
|----------------------------------------------------|------------------------------------------|------------------------------------------------------------------|----------------------|
| SF-4410 extinguisher, 4 lb                         | SF-4425, 5 lb, higher fire rating        | Owens Valley 14, Icicle Creek 4                                  | 4 lb price, \$46.50  |
| PL-3320 heated hose, 25 ft                         | PL-3350, 50 ft, same drinking water type | Great Basin 10, Dinosaur Country 10, Glen Canyon 4               | 25 ft price, \$84.00 |
| JN-9020 tissue, 60 rolls a case                    | JN-9022, 96 rolls a case                 | All parks. Matched by rolls and rounded up, so 10 cases became 7 | \$52.80 a case       |
| PL-3320 hose, SF-6099 first aid kit, ST-2051 table | PL-3325, SF-6100, ST-2050                | All other requests. These are the current replacements           | Contract price       |

I did not offer four cheaper stand-ins because they aren't as good: the B:C-only and 2.5 lb extinguishers, the farm hose (not for drinking water), pine tables, and fire rings with no grate.

##### Who's waiting and why

[TABLE]

Eight parks have only a PO box in our system. I used the street addresses from your directory. The workbook has the delivery and invoice date for every order.
