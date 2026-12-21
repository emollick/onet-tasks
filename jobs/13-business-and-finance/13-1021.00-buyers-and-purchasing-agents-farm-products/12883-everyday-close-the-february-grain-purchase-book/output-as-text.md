# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Grain\_Book\_Feb2026.xlsx

[Open the file](output/Grain_Book_Feb2026.xlsx) · Excel workbook, 46 KB

**Sheet: Notes**

- Guilds Lake Milling Co. - Grain Book, crop year 2025-26
- Kept by Grain Procurement. How we keep it:
- New month, new tabs: Jrnl, Inv and OWC. Suppliers and Contracts are running tabs - add lines and an Applied column. Earlier months stay in the file as closed.
- JOURNAL. Every inbound ticket gets a line, in ticket order. Voids and rejects stay on at zero with the reason. Toll tickets get pounds and grades but no dollars. Outbound tickets are not purchases; they go in the Shipped column on the Inv tab.
- SETTLEMENT. Scale net less dockage = settle lb, to the whole pound. Settle bu on the standard weight (Codes tab), 2 decimals. Net price = contract price plus or minus the Discount Schedule. Dollars to the cent by line.
- SPLITS. When a load runs past the contract balance and the seller has another open contract for the same grain, the A line fills the old contract to the exact bushel and the B line takes the rest at the new contract price. Scale lb on the A line is its settle lb grossed back up for dockage; the B line is the remainder. Both lines carry the same grades and add back to the ticket. With no other contract, the load stays whole.
- OREGON WHEAT COMMISSION. We are first purchaser on wheat we buy direct from Oregon growers, all classes, organic included. Withhold 5 cents per settle bu, to the cent by line. Elevator and co-op wheat was assessed when they bought it, so nothing from us. Report by grower and class each month; report and check go out by the end of the following month. A split ticket counts as one load.
- CONTRACT STATUS. Open = balance left and still in the delivery period. Filled = balance within 50 bu of zero either way. Past period = delivery period ended on or before the position date with more than 50 bu undelivered; say so in Remarks.
- INVENTORY. Kept in scale pounds, dockage in, because the grind log weighs grain ahead of the cleaning house. Book rolls forward on book; we true up to measure once a year, at June 30. Over/(short) is measured less book. Anything outside 1.0% of closing book gets a note.
- NASS STOCKS. Quarterly, as of the 1st of Mar, Jun, Sep and Dec. Use the bin measure, not book. All whole grain in our bins goes in, whoever owns it. Whole bushels.

**Sheet: Codes**

| Code | Grain | Std lb/bu | Bins |
|---|---|---|---|
| SWW | Soft white winter wheat | 60 | 1, 2, 3 |
| DNS | Dark northern spring wheat | 60 | 4, 5, 6 |
| HRW | Hard red winter wheat | 60 | 7, 8 |
| OHR | Organic hard red winter wheat | 60 | 9 |
| OHT | Organic HRW, customer-owned (toll) | 60 | 10 |
| DUR | Durum wheat | 60 | 11 |
| BLY | Barley, food grade | 48 | 12 |
| OAT | Oats, milling | 32 | 13 |
| COR | Yellow corn, food grade | 56 | 14 |

**Sheet: Suppliers**

| ID | Name | Type | State | County |
|---|---|---|---|---|
| G01 | Fulton Canyon Farms LLC | Grower | OR | Sherman |
| G02 | Juniper Flat Wheat LLC | Grower | OR | Wasco |
| G03 | Eightmile Ranch Inc. | Grower | OR | Wasco |
| G04 | Rock Creek Land &amp; Grain | Grower | OR | Gilliam |
| G05 | Butter Creek Farms | Grower | OR | Morrow |
| G06 | Cold Springs Organic Farm LLC | Grower | OR | Umatilla |
| G07 | Wild Horse Ridge Organics | Grower | OR | Umatilla |
| G08 | Mud Springs Ranch | Grower | OR | Gilliam |
| E01 | Condon Plateau Grain Growers (co-op) | Elevator | OR | Gilliam |
| E02 | Hi-Line Prairie Elevators | Elevator | MT |   |
| E03 | Flathead Bench Grain Co. | Elevator | MT |   |
| E04 | Royal Slope Grain LLC | Elevator | WA |   |
| T01 | Burnside Bakehouse Group | Toll customer | OR |   |

**Sheet: Contracts**

| Purchase contracts - position at February 28, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Contract | Date | Supp ID | Supplier | Grain | Contract bu | Price \$/bu | Protein base | Delivery from | Delivery thru | Applied thru 12/31 | Applied Jan | Applied Feb | Balance 2/28 | Status | Remarks |
| P-25-112 | 2025-10-14 | G01 | Fulton Canyon Farms LLC | SWW | 6000 | 5.86 | 10.5 max | 2025-11-01 | 2026-01-31 | 3209.85 | 2790.15 | 0 | 0 | Filled | Filled 1/13, balance of load to P-25-118 |
| P-25-118 | 2025-11-06 | G01 | Fulton Canyon Farms LLC | SWW | 12000 | 5.92 | 10.5 max | 2025-11-01 | 2026-03-31 | 0 | 5095.86 | 4430.08 | 2474.06 | Open | Delivery extended from 2/28 to 3/31, Amendment 1, 2/19/26 |
| P-25-121 | 2025-11-12 | G02 | Juniper Flat Wheat LLC | SWW | 8000 | 5.88 | 10.5 max | 2025-12-01 | 2026-02-28 | 1876.65 | 3383 | 2740.35 | 0 | Filled | Filled 2/11, balance of load to P-26-009 |
| P-25-124 | 2025-11-20 | E01 | Condon Plateau Grain Growers (co-op) | SWW | 10000 | 6.02 | 10.5 max | 2025-12-01 | 2026-03-31 | 394.41 | 3390.97 | 4505.32 | 1709.3 | Open |   |
| P-25-126 | 2025-10-30 | E02 | Hi-Line Prairie Elevators | DNS | 42000 | 7.18 | 14.0 | 2025-11-01 | 2026-03-31 | 9623.36 | 13985.6 | 14057.1 | 4333.92 | Open |   |
| P-25-129 | 2025-11-24 | G05 | Butter Creek Farms | HRW | 15000 | 6.04 | 12.0 | 2025-12-01 | 2026-02-28 | 1406.42 | 5747.3 | 6815.8 | 1030.48 | Past period | 1,030.48 bu undelivered at 2/28, end of delivery period |
| P-25-131 | 2025-12-02 | G06 | Cold Springs Organic Farm LLC | OHR | 10000 | 11.6 | 12.0 | 2025-12-01 | 2026-03-31 | 398.57 | 4505.03 | 3409.94 | 1686.46 | Open |   |
| P-25-133 | 2025-12-04 | E02 | Hi-Line Prairie Elevators | DUR | 7000 | 7.4 |   | 2026-01-01 | 2026-02-28 | 0 | 3483.57 | 3502.95 | 13.48 | Filled | Filled 2/6, 13.48 bu under |
| P-25-134 | 2025-12-05 | E01 | Condon Plateau Grain Growers (co-op) | BLY | 9000 | 5.35 |   | 2025-12-01 | 2026-03-31 | 373.68 | 2837.38 | 2791.75 | 2997.19 | Open |   |
| P-25-136 | 2025-11-03 | E03 | Flathead Bench Grain Co. | OAT | 20000 | 5.1 |   | 2025-11-01 | 2026-04-30 | 5027.22 | 5060.28 | 5049.25 | 4863.25 | Open |   |
| P-25-137 | 2025-12-09 | E04 | Royal Slope Grain LLC | COR | 10000 | 5.65 |   | 2025-12-01 | 2026-03-31 | 2613.54 | 2398.29 | 3606.38 | 1381.79 | Open |   |
| P-26-003 | 2026-01-07 | G04 | Rock Creek Land &amp; Grain | DNS | 4000 | 7.05 | 14.0 | 2026-01-01 | 2026-03-31 | 0 | 1130.92 | 2287.12 | 581.96 | Open |   |
| P-26-005 | 2026-01-13 | G03 | Eightmile Ranch Inc. | HRW | 8000 | 6.1 | 12.0 | 2026-01-01 | 2026-04-30 | 0 | 2213.4 | 3359.47 | 2427.13 | Open |   |
| P-26-006 | 2026-01-27 | G07 | Wild Horse Ridge Organics | OHR | 6000 | 11.45 | 12.0 | 2026-02-01 | 2026-05-31 | 0 | 0 | 2306.92 | 3693.08 | Open |   |
| P-26-009 | 2026-02-04 | G02 | Juniper Flat Wheat LLC | SWW | 6000 | 5.96 | 10.5 max | 2026-02-01 | 2026-04-30 | 0 | 0 | 2922.2 | 3077.8 | Open |   |
| P-26-010 | 2026-02-09 | G08 | Mud Springs Ranch | SWW | 5000 | 5.94 | 10.5 max | 2026-02-01 | 2026-03-31 | 0 | 0 | 2268.54 | 2731.46 | Open |   |
| P-26-011 | 2026-02-24 | E02 | Hi-Line Prairie Elevators | DNS | 28000 | 7.24 | 14.0 | 2026-03-01 | 2026-05-31 | 0 | 0 | 0 | 28000 | Open | No deliveries yet, delivery starts 3/1 |
| Contracts filled before January 1 are in the 2025 file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Jrnl Jan**

| Grain purchase journal - January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Ticket | Supp ID | Supplier | Contract | Grain | Scale net lb | Moist % | Dock % | Test wt | Prot % | FN | Settle lb | Settle bu | Contract price | Prot adj |
| 2026-01-05 | 49811 | G05 | Butter Creek Farms | P-25-129 | HRW | 69520 | 11.3 | 0.9 | 59.4 | 12.8 | 316 | 68894 | 1148.23 | 6.04 | 0.12 |
| 2026-01-05 | 49812 | G01 | Fulton Canyon Farms LLC | P-25-112 | SWW | 69100 | 11.4 | 1.2 | 60.5 | 10.1 | 388 | 68271 | 1137.85 | 5.86 | 0 |
| 2026-01-06 | 49813 | E02 | Hi-Line Prairie Elevators | P-25-126 | DNS | 211400 | 10.1 | 0.2 | 62.2 | 13.8 | 369 | 210977 | 3516.28 | 7.18 | -0.06 |
| 2026-01-06 | 49814 | G02 | Juniper Flat Wheat LLC | P-25-121 | SWW | 69520 | 11.5 | 0.1 | 60.2 | 10.4 | 351 | 69450 | 1157.5 | 5.88 | 0 |
| 2026-01-07 | 49815 | E01 | Condon Plateau Grain Growers (co-op) | P-25-124 | SWW | 69280 | 10.3 | 0.1 | 59.9 | 10.6 | 371 | 69211 | 1153.52 | 6.02 | -0.05 |
| 2026-01-07 | 49816 | E04 | Royal Slope Grain LLC | P-25-137 | COR | 67800 | 13 | 0.6 | 56.1 |   |   | 67393 | 1203.45 | 5.65 | 0 |
| 2026-01-08 | 49817 | G06 | Cold Springs Organic Farm LLC | P-25-131 | OHR | 66620 | 12.3 | 0.7 | 60.5 | 12.4 | 326 | 66154 | 1102.57 | 11.6 | 0.06 |
| 2026-01-08 | 49818 | G01 | Fulton Canyon Farms LLC | P-25-112 | SWW | 67600 | 10.3 | 0.9 | 59.8 | 9.8 | 347 | 66992 | 1116.53 | 5.86 | 0 |
| 2026-01-09 | 49819 | G05 | Butter Creek Farms | P-25-129 | HRW | 69920 | 11 | 0.2 | 61 | 12.5 | 331 | 69780 | 1163 | 6.04 | 0.06 |
| 2026-01-09 | 49820 | E01 | Condon Plateau Grain Growers (co-op) | P-25-134 | BLY | 0 |   |   |   |   |   | 0 | 0 |   |   |
| 2026-01-09 | 49821 | E01 | Condon Plateau Grain Growers (co-op) | P-25-134 | BLY | 69280 | 12.9 | 0.3 | 48.3 |   |   | 69072 | 1439 | 5.35 | 0 |
| 2026-01-12 | 49822 | T01 | Burnside Bakehouse Group | TOLL | OHT | 67400 | 11.4 | 0.5 | 61.3 | 12.3 | 351 | 67063 | 1117.72 |   |   |
| 2026-01-12 | 49823 | E02 | Hi-Line Prairie Elevators | P-25-126 | DNS | 208900 | 12 | 0.7 | 60.5 | 14 | 347 | 207438 | 3457.3 | 7.18 | 0 |
| 2026-01-13 | 49824A | G01 | Fulton Canyon Farms LLC | P-25-112 | SWW | 32275 | 11.4 | 0.4 | 59.2 | 9.9 | 372 | 32146 | 535.77 | 5.86 | 0 |
| 2026-01-13 | 49824B | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 36565 | 11.4 | 0.4 | 59.2 | 9.9 | 372 | 36419 | 606.98 | 5.92 | 0 |
| 2026-01-13 | 49825 | G06 | Cold Springs Organic Farm LLC | P-25-131 | OHR | 67360 | 9.8 | 0.5 | 60.1 | 12.3 | 351 | 67023 | 1117.05 | 11.6 | 0.03 |
| 2026-01-14 | 49826 | G02 | Juniper Flat Wheat LLC | P-25-121 | SWW | 66760 | 11.2 | 0.2 | 60.7 | 10.3 | 368 | 66626 | 1110.43 | 5.88 | 0 |
| 2026-01-14 | 49827 | E02 | Hi-Line Prairie Elevators | P-25-133 | DUR | 210700 | 12.8 | 0.8 | 61.3 | 13.3 | 311 | 209014 | 3483.57 | 7.4 | 0 |
| 2026-01-15 | 49828 | G04 | Rock Creek Land &amp; Grain | P-26-003 | DNS | 68540 | 10 | 1 | 61 | 13.9 | 338 | 67855 | 1130.92 | 7.05 | -0.06 |
| 2026-01-15 | 49829 | G05 | Butter Creek Farms | P-25-129 | HRW | 69140 | 9.5 | 0.9 | 59 | 12.5 | 315 | 68518 | 1141.97 | 6.04 | 0.06 |
| 2026-01-16 | 49830 | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 67940 | 11 | 0.1 | 61.5 | 9.6 | 371 | 67872 | 1131.2 | 5.92 | 0 |
| 2026-01-16 | 49831 | E03 | Flathead Bench Grain Co. | P-25-136 | OAT | 163400 | 13.4 | 0.9 | 37.9 |   |   | 161929 | 5060.28 | 5.1 | 0 |
| 2026-01-19 | 49832 | E01 | Condon Plateau Grain Growers (co-op) | P-25-124 | SWW | 67380 | 10.5 | 0.9 | 59.9 | 9.8 | 342 | 66774 | 1112.9 | 6.02 | 0 |
| 2026-01-20 | 49833 | E02 | Hi-Line Prairie Elevators | P-25-126 | DNS | 213600 | 12 | 0.8 | 61.3 | 13.8 | 347 | 211891 | 3531.52 | 7.18 | -0.06 |
| 2026-01-20 | 49834 | G03 | Eightmile Ranch Inc. | P-26-005 | HRW | 66700 | 11.2 | 0.7 | 62.4 | 12.3 | 313 | 66233 | 1103.88 | 6.1 | 0.03 |
| 2026-01-21 | 49835 | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 67280 | 10.9 | 0.2 | 60.1 | 10 | 404 | 67145 | 1119.08 | 5.92 | 0 |
| 2026-01-21 | 49836 | G05 | Butter Creek Farms | P-25-129 | HRW | 0 | 10.9 | 0.6 | 60.4 | 13.3 | 236 | 0 | 0 |   |   |
| 2026-01-21 | 49837 | E01 | Condon Plateau Grain Growers (co-op) | P-25-134 | BLY | 67800 | 11.8 | 1 | 49.4 |   |   | 67122 | 1398.38 | 5.35 | 0 |
| 2026-01-22 | 49838 | G06 | Cold Springs Organic Farm LLC | P-25-131 | OHR | 70580 | 10.8 | 0.2 | 59.5 | 12.8 | 369 | 70439 | 1173.98 | 11.6 | 0.12 |
| 2026-01-22 | 49839 | G02 | Juniper Flat Wheat LLC | P-25-121 | SWW | 67240 | 11.4 | 0.5 | 58.8 | 9.6 | 326 | 66904 | 1115.07 | 5.88 | 0 |
| 2026-01-23 | 49840 | G05 | Butter Creek Farms | P-25-129 | HRW | 69660 | 10.1 | 0.8 | 60.8 | 12.4 | 353 | 69103 | 1151.72 | 6.04 | 0.06 |
| 2026-01-23 | 49841 | E04 | Royal Slope Grain LLC | P-25-137 | COR | 67180 | 13.2 | 0.4 | 57.5 |   |   | 66911 | 1194.84 | 5.65 | 0 |
| 2026-01-26 | 49842 | E01 | Condon Plateau Grain Growers (co-op) | P-25-124 | SWW | 67880 | 10.5 | 0.6 | 59.8 | 9.8 | 347 | 67473 | 1124.55 | 6.02 | 0 |
| 2026-01-27 | 49843 | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 66800 | 11.5 | 0.7 | 60.7 | 9.3 | 361 | 66332 | 1105.53 | 5.92 | 0 |
| 2026-01-27 | 49844 | G06 | Cold Springs Organic Farm LLC | P-25-131 | OHR | 67360 | 10.7 | 1 | 59.4 | 11.8 | 342 | 66686 | 1111.43 | 11.6 | -0.04 |
| 2026-01-28 | 49845 | E02 | Hi-Line Prairie Elevators | P-25-126 | DNS | 210300 | 12.2 | 0.7 | 61.2 | 14.7 | 330 | 208828 | 3480.47 | 7.18 | 0.12 |
| 2026-01-28 | 49846 | G03 | Eightmile Ranch Inc. | P-26-005 | HRW | 67040 | 12.6 | 0.7 | 60 | 12.4 | 370 | 66571 | 1109.52 | 6.1 | 0.06 |
| 2026-01-29 | 49848 | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 68120 | 12.4 | 0.2 | 60.5 | 10 | 318 | 67984 | 1133.07 | 5.92 | 0 |
| 2026-01-30 | 49849 | G05 | Butter Creek Farms | P-25-129 | HRW | 68680 | 10.7 | 0.2 | 60.9 | 11.6 | 315 | 68543 | 1142.38 | 6.04 | -0.08 |
| Total purchases |   |   |   |   |   | 3195220 |   |   |   |   |   | 3175973 | 56021.7 |   |   |

… (more columns in the original file)

**Sheet: Inv Jan**

| Grain inventory - January 2026 (close of business January 31) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Grain | Description | Opening book lb | Receipts lb | Ground lb | Shipped lb | Closing book lb | Closing book bu | Measured bu | Over / (short) bu | Over / (short) % | Note |
| SWW | Soft white winter wheat | 839720 | 883740 | 962040 | 0 | 761420 | 12690 | 12687 | -3 | -0.0002 |   |
| DNS | Dark northern spring wheat | 945900 | 912740 | 1023980 | 0 | 834660 | 13911 | 13896 | -15 | -0.0011 |   |
| HRW | Hard red winter wheat | 528740 | 480660 | 521960 | 67460 | 419980 | 7000 | 6996 | -4 | -0.0006 | Shipped: S-26-001, Tualatin Plains Feed |
| OHR | Organic hard red winter wheat | 316560 | 271920 | 322000 | 0 | 266480 | 4441 | 4415 | -26 | -0.0059 |   |
| OHT | Organic HRW, customer-owned (toll) | 75340 | 67400 | 76000 | 0 | 66740 | 1112 | 1104 | -8 | -0.0072 |   |
| DUR | Durum wheat | 176500 | 210700 | 181000 | 0 | 206200 | 3437 | 3429 | -8 | -0.0023 |   |
| BLY | Barley, food grade | 131620 | 137080 | 119480 | 0 | 149220 | 3109 | 3097 | -12 | -0.0039 |   |
| OAT | Oats, milling | 207300 | 163400 | 182020 | 0 | 188680 | 5896 | 5870 | -26 | -0.0044 |   |
| COR | Yellow corn, food grade | 174680 | 134980 | 163000 | 0 | 146660 | 2619 | 2614 | -5 | -0.0019 |   |
| Total |   | 3396360 | 3262620 | 3551480 | 67460 | 3040040 | 54215 | 54108 | -107 | -0.002 |   |

**Sheet: OWC Jan**

| First Purchaser Assessment Report - Oregon Wheat Commission |   |   |   |   |   |
|---|---|---|---|---|---|
| First purchaser | Guilds Lake Milling Co. |   |   |   |   |
| Address | 4417 NW Saint Helens Court, Portland, OR 97210 |   |   |   |   |
| Period | January 2026 |   |   |   |   |
| Rate | \$0.05 per bushel, Oregon-grown wheat |   |   |   |   |
| Grower | County | Class | Loads | Bushels | Assessment withheld \$ |
| Fulton Canyon Farms LLC | Sherman | SWW | 7 | 7886.01 | 394.3 |
| Juniper Flat Wheat LLC | Wasco | SWW | 3 | 3383 | 169.15 |
| Eightmile Ranch Inc. | Wasco | HRW | 2 | 2213.4 | 110.67 |
| Rock Creek Land &amp; Grain | Gilliam | DNS | 1 | 1130.92 | 56.55 |
| Butter Creek Farms | Morrow | HRW | 5 | 5747.3 | 287.37 |
| Cold Springs Organic Farm LLC | Umatilla | OHR | 4 | 4505.03 | 225.25 |
| Total |   |   | 22 | 24865.7 | 1243.29 |
| Prepared by | Kai Weaver, Grain Buyer |   |   |   |   |
| Date prepared | February 5, 2026 |   |   |   |   |
| Check no. | To be entered by Accounts Payable |   |   |   |   |

**Sheet: NASS Dec 1**

| USDA NASS off-farm grain stocks - worksheet for the quarterly survey |   |   |
|---|---|---|
| Stocks in our bins as of | December 1, 2025 |   |
| Source | Bin measure, close of business November 30, 2025 |   |
| Survey line | Our codes | Bushels |
| Corn | COR | 2648 |
| Durum wheat | DUR | 2356 |
| All other wheat | SWW, DNS, HRW, OHR, OHT | 44417 |
| Barley | BLY | 2462 |
| Oats | OAT | 6906 |
| Sorghum | none | 0 |
| Soybeans | none | 0 |
| Storage capacity | Bins 1-14 (asked in December only) | 124000 |
| Entered online | D. Cox, 12/09/25 |   |

**Sheet: Jrnl Feb**

| Grain purchase journal - February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Ticket | Supp ID | Supplier | Contract | Grain | Scale net lb | Moist % | Dock % | Test wt | Prot % | FN | Settle lb | Settle bu | Contract price | Prot adj |
| 2026-02-02 | 49850 | E02 | Hi-Line Prairie Elevators | P-25-126 | DNS | 212800 | 11.4 | 0.7 | 62.5 | 14.1 | 340 | 211310 | 3521.83 | 7.18 | 0 |
| 2026-02-03 | 49851 | E04 | Royal Slope Grain LLC | P-25-137 | COR | 67980 | 12.6 | 0.3 | 56.2 |   |   | 67776 | 1210.29 | 5.65 | 0 |
| 2026-02-03 | 49852 | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 65700 | 9.9 | 0.2 | 60.6 | 10 | 353 | 65569 | 1092.82 | 5.92 | 0 |
| 2026-02-03 | 49853 | G05 | Butter Creek Farms | P-25-129 | HRW | 69100 | 11.3 | 1.1 | 61.2 | 11.8 | 315 | 68340 | 1139 | 6.04 | -0.04 |
| 2026-02-04 | 49854 | G06 | Cold Springs Organic Farm LLC | P-25-131 | OHR | 69040 | 12.1 | 0.3 | 60 | 13.1 | 365 | 68833 | 1147.22 | 11.6 | 0.15 |
| 2026-02-04 | 49855 | G02 | Juniper Flat Wheat LLC | P-25-121 | SWW | 67620 | 9.1 | 0.9 | 61.8 | 9.6 | 316 | 67011 | 1116.85 | 5.88 | 0 |
| 2026-02-05 | 49856 | E01 | Condon Plateau Grain Growers (co-op) | P-25-124 | SWW | 66300 | 10.8 | 0.5 | 61.2 | 10.2 | 356 | 65969 | 1099.48 | 6.02 | 0 |
| 2026-02-05 | 49857 | G03 | Eightmile Ranch Inc. | P-26-005 | HRW | 68180 | 10.7 | 0.9 | 61.5 | 12.2 | 316 | 67566 | 1126.1 | 6.1 | 0.03 |
| 2026-02-06 | 49858 | G05 | Butter Creek Farms | P-25-129 | HRW | 68260 | 12 | 0.6 | 59.9 | 12.2 | 401 | 67850 | 1130.83 | 6.04 | 0.03 |
| 2026-02-06 | 49859 | G02 | Juniper Flat Wheat LLC | P-25-121 | SWW | 69480 | 11.1 | 0.6 | 60.7 | 10.5 | 346 | 69063 | 1151.05 | 5.88 | 0 |
| 2026-02-06 | 49860 | E02 | Hi-Line Prairie Elevators | P-25-133 | DUR | 212300 | 10.1 | 1 | 60.3 | 13.5 | 340 | 210177 | 3502.95 | 7.4 | 0 |
| 2026-02-09 | 49861 | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 67180 | 9.4 | 0.9 | 59.8 | 10 | 349 | 66575 | 1109.58 | 5.92 | 0 |
| 2026-02-09 | 49862 | T01 | Burnside Bakehouse Group | TOLL | OHT | 68420 | 11.8 | 0.7 | 60.8 | 12.5 | 309 | 67941 | 1132.35 |   |   |
| 2026-02-10 | 49863 | E01 | Condon Plateau Grain Growers (co-op) | P-25-134 | BLY | 68420 | 13.1 | 0.6 | 49.6 |   |   | 68009 | 1416.85 | 5.35 | 0 |
| 2026-02-10 | 49864 | E02 | Hi-Line Prairie Elevators | P-25-126 | DNS | 209700 | 11.2 | 0.2 | 61.1 | 13.9 | 340 | 209281 | 3488.02 | 7.18 | -0.06 |
| 2026-02-10 | 49865 | G05 | Butter Creek Farms | P-25-129 | HRW | 68080 | 10.1 | 0.7 | 60.5 | 12 | 331 | 67603 | 1126.72 | 6.04 | 0 |
| 2026-02-11 | 49866 | G06 | Cold Springs Organic Farm LLC | P-25-131 | OHR | 69280 | 11.4 | 0.5 | 59.1 | 12.6 | 315 | 68934 | 1148.9 | 11.6 | 0.09 |
| 2026-02-11 | 49867A | G02 | Juniper Flat Wheat LLC | P-25-121 | SWW | 28432 | 9.1 | 0.3 | 60.3 | 9.3 | 327 | 28347 | 472.45 | 5.88 | 0 |
| 2026-02-11 | 49867B | G02 | Juniper Flat Wheat LLC | P-26-009 | SWW | 40208 | 9.1 | 0.3 | 60.3 | 9.3 | 327 | 40087 | 668.12 | 5.96 | 0 |
| 2026-02-12 | 49868 | E01 | Condon Plateau Grain Growers (co-op) | P-25-124 | SWW | 68460 | 11 | 0.3 | 61.1 | 9.7 | 340 | 68255 | 1137.58 | 6.02 | 0 |
| 2026-02-12 | 49869 | G04 | Rock Creek Land &amp; Grain | P-26-003 | DNS | 67820 | 13 | 0.9 | 60.8 | 14.6 | 313 | 67210 | 1120.17 | 7.05 | 0.12 |
| 2026-02-13 | 49870 | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 66680 | 10.8 | 0.5 | 60.4 | 9.1 | 329 | 66347 | 1105.78 | 5.92 | 0 |
| 2026-02-13 | 49871 | G03 | Eightmile Ranch Inc. | P-26-005 | HRW | 0 |   |   |   |   |   | 0 | 0 |   |   |
| 2026-02-13 | 49872 | G03 | Eightmile Ranch Inc. | P-26-005 | HRW | 66600 | 10.8 | 0.9 | 60.4 | 12.4 | 342 | 66001 | 1100.02 | 6.1 | 0.06 |
| 2026-02-13 | 49873 | G02 | Juniper Flat Wheat LLC | P-26-009 | SWW | 0 | 14.7 | 0.4 | 60.5 | 8.8 | 360 | 0 | 0 |   |   |
| 2026-02-13 | 49874 | E04 | Royal Slope Grain LLC | P-25-137 | COR | 66300 | 13 | 0.3 | 56.2 |   |   | 66101 | 1180.38 | 5.65 | 0 |
| 2026-02-16 | 49875 | G05 | Butter Creek Farms | P-25-129 | HRW | 69300 | 11.5 | 1.1 | 61 | 11.6 | 368 | 68538 | 1142.3 | 6.04 | -0.08 |
| 2026-02-16 | 49876 | G07 | Wild Horse Ridge Organics | P-26-006 | OHR | 69440 | 10.9 | 0.8 | 59.9 | 11.8 | 341 | 68884 | 1148.07 | 11.45 | -0.04 |
| 2026-02-17 | 49877 | G08 | Mud Springs Ranch | P-26-010 | SWW | 67620 | 11.3 | 0.3 | 60.9 | 10 | 401 | 67417 | 1123.62 | 5.94 | 0 |
| 2026-02-17 | 49878 | E02 | Hi-Line Prairie Elevators | P-25-126 | DNS | 214100 | 10.4 | 0.5 | 60.3 | 13.4 | 377 | 213030 | 3550.5 | 7.18 | -0.18 |
| 2026-02-18 | 49879 | E03 | Flathead Bench Grain Co. | P-25-136 | OAT | 161900 | 12.4 | 0.2 | 38.3 |   |   | 161576 | 5049.25 | 5.1 | 0 |
| 2026-02-18 | 49880 | G02 | Juniper Flat Wheat LLC | P-26-009 | SWW | 68280 | 11.2 | 0.3 | 59.3 | 9.7 | 367 | 68075 | 1134.58 | 5.96 | 0 |
| 2026-02-19 | 49881 | E01 | Condon Plateau Grain Growers (co-op) | P-25-124 | SWW | 68920 | 11.9 | 1 | 61.1 | 10 | 314 | 68231 | 1137.18 | 6.02 | 0 |
| 2026-02-19 | 49882 | G06 | Cold Springs Organic Farm LLC | P-25-131 | OHR | 67300 | 11.4 | 0.7 | 60.6 | 13 | 327 | 66829 | 1113.82 | 11.6 | 0.15 |
| 2026-02-20 | 49884 | G05 | Butter Creek Farms | P-25-129 | HRW | 68820 | 12.1 | 0.9 | 60.7 | 11.9 | 276 | 68201 | 1136.68 | 6.04 | -0.04 |
| 2026-02-20 | 49885 | G01 | Fulton Canyon Farms LLC | P-25-118 | SWW | 67720 | 10.9 | 0.6 | 60.3 | 10.5 | 294 | 67314 | 1121.9 | 5.92 | 0 |
| 2026-02-23 | 49886 | E01 | Condon Plateau Grain Growers (co-op) | P-25-134 | BLY | 66460 | 11.9 | 0.7 | 46.2 |   |   | 65995 | 1374.9 | 5.35 | 0 |
| 2026-02-23 | 49887 | G04 | Rock Creek Land &amp; Grain | P-26-003 | DNS | 70440 | 12.1 | 0.6 | 61 | 14.1 | 388 | 70017 | 1166.95 | 7.05 | 0 |
| 2026-02-24 | 49888 | G08 | Mud Springs Ranch | P-26-010 | SWW | 69040 | 12.5 | 0.5 | 60.2 | 10.2 | 364 | 68695 | 1144.92 | 5.94 | 0 |
| 2026-02-24 | 49889 | E02 | Hi-Line Prairie Elevators | P-25-126 | DNS | 211500 | 11.5 | 0.8 | 61.5 | 14.1 | 298 | 209808 | 3496.8 | 7.18 | 0 |
| 2026-02-25 | 49890 | G03 | Eightmile Ranch Inc. | P-26-005 | HRW | 68480 | 10.6 | 0.7 | 61.6 | 11.6 | 364 | 68001 | 1133.35 | 6.1 | -0.08 |
| 2026-02-25 | 49891 | G02 | Juniper Flat Wheat LLC | P-26-009 | SWW | 67440 | 11.8 | 0.4 | 61.5 | 9.5 | 337 | 67170 | 1119.5 | 5.96 | 0 |
| 2026-02-26 | 49892 | G05 | Butter Creek Farms | P-25-129 | HRW | 68760 | 10.4 | 0.5 | 61 | 12.6 | 279 | 68416 | 1140.27 | 6.04 | 0.09 |
| 2026-02-26 | 49893 | E04 | Royal Slope Grain LLC | P-25-137 | COR | 68560 | 12.3 | 0.7 | 58.3 |   |   | 68080 | 1215.71 | 5.65 | 0 |
| 2026-02-26 | 49894 | E01 | Condon Plateau Grain Growers (co-op) | P-25-124 | SWW | 68620 | 11 | 1.1 | 60.8 | 9.7 | 324 | 67865 | 1131.08 | 6.02 | 0 |
| 2026-02-27 | 49895 | G07 | Wild Horse Ridge Organics | P-26-006 | OHR | 69880 | 12 | 0.5 | 60.9 | 12 | 345 | 69531 | 1158.85 | 11.45 | 0 |
| Total purchases |   |   |   |   |   | 3676500 |   |   |   |   |   | 3653887 | 64053.2 |   |   |

… (more columns in the original file)

**Sheet: Inv Feb**

| Grain inventory - February 2026 (close of business February 28) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Grain | Description | Opening book lb | Receipts lb | Ground lb | Shipped lb | Closing book lb | Closing book bu | Measured bu | Over / (short) bu | Over / (short) % | Note |
| SWW | Soft white winter wheat | 761420 | 1017700 | 946040 | 0 | 833080 | 13885 | 13844 | -41 | -0.003 |   |
| DNS | Dark northern spring wheat | 834660 | 986360 | 968020 | 0 | 853000 | 14217 | 14159 | -58 | -0.0041 |   |
| HRW | Hard red winter wheat | 419980 | 615580 | 547980 | 69080 | 418500 | 6975 | 6960 | -15 | -0.0022 | Shipped: S-26-004, Tualatin Plains Feed |
| OHR | Organic hard red winter wheat | 266480 | 344940 | 335980 | 0 | 275440 | 4591 | 4567 | -24 | -0.0052 |   |
| OHT | Organic HRW, customer-owned (toll) | 66740 | 68420 | 70020 | 0 | 65140 | 1086 | 1087 | 1 | 0.0009 |   |
| DUR | Durum wheat | 206200 | 212300 | 175980 | 0 | 242520 | 4042 | 4024 | -18 | -0.0045 |   |
| BLY | Barley, food grade | 149220 | 134880 | 121000 | 0 | 163100 | 3398 | 3303 | -95 | -0.028 | Bin 12 measures 95 bu under book. Luis's remark: barley hung up on the north wall with a cone at the draw, depth could be off a foot either way (1 ft in this bin is about 170 bu). He will re-tape when the bin is drawn down. Book not changed. |
| OAT | Oats, milling | 188680 | 161900 | 171000 | 0 | 179580 | 5612 | 5580 | -32 | -0.0057 |   |
| COR | Yellow corn, food grade | 146660 | 202840 | 176020 | 0 | 173480 | 3098 | 3091 | -7 | -0.0023 |   |
| Total |   | 3040040 | 3744920 | 3512040 | 69080 | 3203840 | 56904 | 56615 | -289 | -0.0051 |   |

**Sheet: OWC Feb**

| First Purchaser Assessment Report - Oregon Wheat Commission |   |   |   |   |   |
|---|---|---|---|---|---|
| First purchaser | Guilds Lake Milling Co. |   |   |   |   |
| Address | 4417 NW Saint Helens Court, Portland, OR 97210 |   |   |   |   |
| Period | February 2026 |   |   |   |   |
| Rate | \$0.05 per bushel, Oregon-grown wheat |   |   |   |   |
| Grower | County | Class | Loads | Bushels | Assessment withheld \$ |
| Fulton Canyon Farms LLC | Sherman | SWW | 4 | 4430.08 | 221.51 |
| Juniper Flat Wheat LLC | Wasco | SWW | 5 | 5662.55 | 283.13 |
| Eightmile Ranch Inc. | Wasco | HRW | 3 | 3359.47 | 167.98 |
| Rock Creek Land &amp; Grain | Gilliam | DNS | 2 | 2287.12 | 114.36 |
| Butter Creek Farms | Morrow | HRW | 6 | 6815.8 | 340.79 |
| Cold Springs Organic Farm LLC | Umatilla | OHR | 3 | 3409.94 | 170.5 |
| Wild Horse Ridge Organics | Umatilla | OHR | 2 | 2306.92 | 115.34 |
| Mud Springs Ranch | Gilliam | SWW | 2 | 2268.54 | 113.43 |
| Total |   |   | 27 | 30540.4 | 1527.04 |
| Prepared by | Kai Weaver, Grain Buyer |   |   |   |   |
| Date prepared | March 3, 2026 |   |   |   |   |
| Check no. |   |   |   |   |   |

**Sheet: NASS Mar 1**

| USDA NASS off-farm grain stocks - worksheet for the quarterly survey |   |   |
|---|---|---|
| Stocks in our bins as of | March 1, 2026 |   |
| Source | Bin measure, close of business February 28, 2026 |   |
| Survey line | Our codes | Bushels |
| Corn | COR | 3091 |
| Durum wheat | DUR | 4024 |
| All other wheat | SWW, DNS, HRW, OHR, OHT | 40617 |
| Barley | BLY | 3303 |
| Oats | OAT | 5580 |
| Sorghum | none | 0 |
| Soybeans | none | 0 |
| Storage capacity | Bins 1-14 (asked in December only) | not asked |
| Entered online |   |   |

## OWC\_Report\_Feb2026.pdf

[Open the file](output/OWC_Report_Feb2026.pdf) · PDF, 23 KB

```
First Purchaser Assessment Report - Oregon Wheat Commission
First purchaser
Guilds Lake Milling Co.
Address
4417 NW Saint Helens Court, Portland, OR 97210
Period
February 2026
Rate
$0.05 per bushel, Oregon-grown wheat
Grower
County
Class
Loads
Bushels
Fulton Canyon Farms LLC
Sherman
SWW
4
4,430.08
221.51
Juniper Flat Wheat LLC
Wasco
SWW
5
5,662.55
283.13
Eightmile Ranch Inc.
Wasco
HRW
3
3,359.47
167.98
Rock Creek Land & Grain
Gilliam
DNS
2
2,287.12
114.36
Butter Creek Farms
Morrow
HRW
6
6,815.80
340.79
Cold Springs Organic Farm LLC
Umatilla
OHR
3
3,409.94
170.50
Wild Horse Ridge Organics
Umatilla
OHR
2
2,306.92
115.34
Mud Springs Ranch
Gilliam
SWW
2
2,268.54
113.43
Total
27
30,540.42
1,527.04
Prepared by
Kai Weaver, Grain Buyer
Date prepared
March 3, 2026
Check no.
Assessment 
withheld $
```
