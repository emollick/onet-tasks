# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Stock\_Ledger\_2026-01.xlsx

[Open the file](output/Stock_Ledger_2026-01.xlsx) · Excel workbook, 62 KB

**Sheet: Posting Notes**

| Manchester Litho &amp; Mailing, Inc. |   |
|---|---|
| Stock ledger - posting notes (rev. 10/2025) |   |
| POSTING |   |
| 1 | One ledger line per transaction line. Quantities are always in the stocking unit (SH, EA, LB). Cartons, boxes, cans and pails convert on the pack in Item Master. |
| 2 | Post in date order. Same day: receipts, then stock memos, then returns to stock, then issues in req. number order. Count adjustments go last. |
| 3 | Date of the transaction decides the month, not the date the report was run. Voided reqs are not posted. |
| 4 | Types: BF balance forward / RC receipt / RV return to vendor / TR recut / SC scrap / RT return to stock / IS issue / CT count adjustment. |
| COST |   |
| 5 | Moving average by stock code. Average = balance value / balance quantity after each posting. Do not round the average; round each extension to the cent. |
| 6 | Receipts go in at the invoice price on the receiving report. If the invoice isn't in yet, use the PO price. Paper is bought by the CWT: extend on the M weight in Item Master. |
| 7 | Inbound freight and fuel surcharges are not stock cost. A/P codes them to 5150. |
| 8 | Issues, returns to stock, scrap and count adjustments all move at the average in effect when they are posted. |
| 9 | Returns to vendor come out at the price they went in at (the receiving report price). |
| 10 | Recuts: the dollars follow the paper. What comes off the parent sheet goes onto the cut size; no gain or loss. Cutter time is not added. |
| 11 | Customer-owned stock (C- codes) is kept for quantity only. No dollars, and not in the Recap. |
| COUNTS |   |
| 12 | Every item on the count sheet gets a CT line bringing the book to the count, including a zero line when it agrees. If there is a second count, the second count stands. |
| CHARGES |   |
| 13 | Issues less returns are charged to the job (1400). Department draws: DEPT-10 Front office 6410, DEPT-30 Pressroom 5240, DEPT-40 Bindery 5250. Scrap and count adjustments 5290. |
| 14 | The month-end entry covers issues, returns to stock, scrap and counts. Receipts and vendor returns reach the G/L through A/P. |
| STOCK STATUS |   |
| 15 | Flag ORDER when on hand is at or below the reorder point. Flag NO MVMT when nothing but counts has been posted for more than 12 months at month end. Last Activity ignores counts. |
| 16 | Jobs on the Job Charges tab run in job number order; departments at the bottom. |

**Sheet: Item Master**

| Manchester Litho &amp; Mailing, Inc. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Item Master |   |   |   |   |   |   |   |   |   |   |   |
| January 2026 |   |   |   |   |   |   |   |   |   |   |   |
| Stock Code | Description | Class | Inv. Acct | Stock Unit | Cost Per | M Weight (lb) | Pack Qty | Pack | Bin | Reorder Point | Usual Vendor |
| GT080-2335 | 80# Gloss Text 23x35 | Coated text | 1310 | SH | M | 136 | 1000 | CTN | A-01 | 12000 | Appomattox Paper Co. |
| GT100-2335 | 100# Gloss Text 23x35 | Coated text | 1310 | SH | M | 169 | 800 | CTN | A-02 | 20000 | Appomattox Paper Co. |
| GT100-2840 | 100# Gloss Text 28x40 | Coated text | 1310 | SH | M | 236 | 500 | CTN | A-04 | 14000 | Appomattox Paper Co. |
| GT100-2028 | 100# Gloss Text 20x28 | Coated text | 1310 | SH | M | 118 | 1200 | CTN | A-05 | 5000 | Appomattox Paper Co. |
| ST080-2335 | 80# Silk Text 23x35 | Coated text | 1310 | SH | M | 136 | 1000 | CTN | A-07 | 8000 | Seaboard Fine Papers |
| ST100-2335 | 100# Silk Text 23x35 | Coated text | 1310 | SH | M | 169 | 800 | CTN | A-08 | 12000 | Seaboard Fine Papers |
| GC100-2840 | 100# Gloss Cover 28x40 | Coated cover | 1310 | SH | M | 431 | 300 | CTN | B-01 | 4500 | Appomattox Paper Co. |
| GC100-2028 | 100# Gloss Cover 20x28 | Coated cover | 1310 | SH | M | 215 | 600 | CTN | B-02 | 2500 | Appomattox Paper Co. |
| SC100-2840 | 100# Silk Cover 28x40 | Coated cover | 1310 | SH | M | 431 | 300 | CTN | B-03 | 4000 | Seaboard Fine Papers |
| BD14-2840 | 14pt C2S 28x40 | Coated cover | 1310 | SH | M | 494 | 300 | CTN | B-05 | 4500 | Seaboard Fine Papers |
| BD18-2840 | 18pt C1S 28x40 | Coated cover | 1310 | SH | M | 557 | 250 | CTN | B-06 |   | Seaboard Fine Papers |
| OF050-2335 | 50# Offset White 23x35 | Uncoated | 1310 | SH | M | 85 | 1800 | CTN | C-01 | 7000 | Appomattox Paper Co. |
| OF060-2335 | 60# Offset White 23x35 | Uncoated | 1310 | SH | M | 102 | 1500 | CTN | C-02 | 15000 | Appomattox Paper Co. |
| OF070-2335 | 70# Offset White 23x35 | Uncoated | 1310 | SH | M | 119 | 1200 | CTN | C-03 | 10000 | Appomattox Paper Co. |
| OF070N-2335 | 70# Offset Natural 23x35 | Uncoated | 1310 | SH | M | 119 | 1200 | CTN | C-04 |   | Appomattox Paper Co. |
| OP080-2335 | 80# Opaque Text Smooth 23x35 | Uncoated | 1310 | SH | M | 136 | 1000 | CTN | C-06 | 6000 | Seaboard Fine Papers |
| OC080-2335 | 80# Opaque Cover Smooth 23x35 | Uncoated | 1310 | SH | M | 248 | 500 | CTN | C-07 | 2000 | Seaboard Fine Papers |
| DT100-1319 | 100# Silk Digital Text 13x19 | Digital | 1310 | SH | M | 52 | 1500 | CTN | D-01 | 5000 | Seaboard Fine Papers |
| DC100-1319 | 100# Silk Digital Cover 13x19 | Digital | 1310 | SH | M | 95 | 700 | CTN | D-02 | 4000 | Seaboard Fine Papers |
| DC130-1319 | 130# Silk Digital Cover 13x19 | Digital | 1310 | SH | M | 124 | 500 | CTN | D-03 | 2500 | Seaboard Fine Papers |
| BW024-0811 | 24# White Laser Bond 8.5x11 | Digital | 1310 | SH | M | 12 | 5000 | CTN | D-06 | 20000 | Appomattox Paper Co. |
| EN10R | #10 Regular 24# White | Envelopes | 1320 | EA | M |   | 2500 | CTN | E-01 | 20000 | Piedmont Envelope Mfg. |
| EN10W | #10 Window 24# White | Envelopes | 1320 | EA | M |   | 2500 | CTN | E-02 | 30000 | Piedmont Envelope Mfg. |
| EN10S | #10 Window Security Tint | Envelopes | 1320 | EA | M |   | 2500 | CTN | E-03 | 20000 | Piedmont Envelope Mfg. |
| EN09R | #9 Reply 24# White | Envelopes | 1320 | EA | M |   | 2500 | CTN | E-04 | 20000 | Piedmont Envelope Mfg. |
| EN69B | 6x9 Booklet 24# White | Envelopes | 1320 | EA | M |   | 1000 | CTN | E-06 | 8000 | Piedmont Envelope Mfg. |
| EN912B | 9x12 Booklet 28# White | Envelopes | 1320 | EA | M |   | 500 | CTN | E-07 | 6000 | Piedmont Envelope Mfg. |
| ENA7 | A-7 Announcement 70# White | Envelopes | 1320 | EA | M |   | 1000 | CTN | E-08 | 2000 | Piedmont Envelope Mfg. |
| EN10W-RC | #10 Window 30% Recycled (old indicia) | Envelopes | 1320 | EA | M |   | 2500 | CTN | E-10 |   | Piedmont Envelope Mfg. |
| PL40 | CTP Plate 1030x800 .012 (40" press) | Plates &amp; ink | 1330 | EA | EA |   | 50 | BX | F-01 | 200 | Graphic Supply of Virginia |
| PL29 | CTP Plate 745x605 .012 (29" press) | Plates &amp; ink | 1330 | EA | EA |   | 50 | BX | F-02 | 80 | Graphic Supply of Virginia |
| INK-K | Process Black, sheetfed | Plates &amp; ink | 1330 | LB | LB |   | 5 | CAN | F-05 | 60 | Graphic Supply of Virginia |
| INK-C | Process Cyan, sheetfed | Plates &amp; ink | 1330 | LB | LB |   | 5 | CAN | F-06 | 50 | Graphic Supply of Virginia |
| INK-M | Process Magenta, sheetfed | Plates &amp; ink | 1330 | LB | LB |   | 5 | CAN | F-07 | 50 | Graphic Supply of Virginia |
| INK-Y | Process Yellow, sheetfed | Plates &amp; ink | 1330 | LB | LB |   | 5 | CAN | F-08 | 50 | Graphic Supply of Virginia |
| COAT-AQ | Aqueous Coating, Gloss | Plates &amp; ink | 1330 | LB | LB |   | 45 | PAIL | F-10 | 180 | Graphic Supply of Virginia |
| C-FCH-01 | Falling Creek Hospice letterhead shells 8.5x11 | Customer-owned | C/O | SH | - |   | 5000 | CTN | G-01 |   | Supplied by customer |
| C-TCU-02 | Tuckahoe Comm. CU buckslip insert | Customer-owned | C/O | EA | - |   | 10000 | CTN | G-02 |   | Supplied by customer |

**Sheet: Ledger**

| Manchester Litho &amp; Mailing, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stock Ledger |   |   |   |   |   |   |   |   |   |   |   |   |   |
| January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stock Code | Acct | Date | Type | Ref | Job / PO | Customer / Vendor / Note | Qty In | Qty Out | Amount In | Amount Out | Balance Qty | Balance Value | Avg Cost (per M, EA or LB) |
| GT080-2335 | 1310 | 2026-01-01 | BF |   |   | Balance forward |   |   |   |   | 21400 | 2748.65 | 128.442 |
| GT080-2335 | 1310 | 2026-01-02 | IS | 48195-1 | 26-0007 | Chickahominy Elec Coop |   | 6500 |   | 834.87 | 14900 | 1913.78 | 128.442 |
| GT080-2335 | 1310 | 2026-01-06 | RT | 48201-1 | 26-0007 | Chickahominy Elec Coop | 450 |   | 57.8 |   | 15350 | 1971.58 | 128.442 |
| GT080-2335 | 1310 | 2026-01-08 | IS | 48213-1 | 26-0020 | Blackwell Insurance Agcy |   | 2150 |   | 276.15 | 13200 | 1695.43 | 128.442 |
| GT080-2335 | 1310 | 2026-01-13 | RC | RR-5242 | PO 8859 | Appomattox Paper Co. | 24000 |   | 3186.64 |   | 37200 | 4882.07 | 131.238 |
| GT080-2335 | 1310 | 2026-01-22 | IS | 48261-1 | 26-0057 | Church Hill Dental Assoc |   | 6650 |   | 872.74 | 30550 | 4009.33 | 131.238 |
| GT080-2335 | 1310 | 2026-01-22 | IS | 48262-1 | 26-0057 | Church Hill Dental Assoc |   | 500 |   | 65.62 | 30050 | 3943.71 | 131.238 |
| GT100-2335 | 1310 | 2026-01-01 | BF |   |   | Balance forward |   |   |   |   | 24025 | 3816.61 | 158.86 |
| GT100-2335 | 1310 | 2026-01-07 | IS | 48207-1 | 26-0016 | Three Chopt Orthopaedics |   | 5500 |   | 873.73 | 18525 | 2942.88 | 158.86 |
| GT100-2335 | 1310 | 2026-01-09 | IS | 48219-1 | 26-0027 | Blackwell Insurance Agcy |   | 4000 |   | 635.44 | 14525 | 2307.44 | 158.86 |
| GT100-2335 | 1310 | 2026-01-09 | IS | 48220-1 | 26-0027 | Blackwell Insurance Agcy |   | 400 |   | 63.54 | 14125 | 2243.9 | 158.86 |
| GT100-2335 | 1310 | 2026-01-13 | RC | RR-5242 | PO 8859 | Appomattox Paper Co. | 40000 |   | 6599.79 |   | 54125 | 8843.69 | 163.394 |
| GT100-2335 | 1310 | 2026-01-14 | IS | 48234-1 | 26-0038 | Southside Literacy Council |   | 2000 |   | 326.79 | 52125 | 8516.9 | 163.394 |
| GT100-2335 | 1310 | 2026-01-16 | IS | 48246-1 | 26-0044 | St. Catharine Parish |   | 5000 |   | 816.97 | 47125 | 7699.93 | 163.394 |
| GT100-2335 | 1310 | 2026-01-29 | IS | 48288-1 | 26-0078 | Ashland Tractor &amp; Equip |   | 4150 |   | 678.08 | 42975 | 7021.85 | 163.394 |
| GT100-2335 | 1310 | 2026-01-30 | IS | 48290-1 | 26-0079 | Three Chopt Orthopaedics |   | 6250 |   | 1021.21 | 36725 | 6000.64 | 163.394 |
| GT100-2335 | 1310 | 2026-01-31 | CT | CT 013126 |   | Count adjustment |   | 275 |   | 44.93 | 36450 | 5955.71 | 163.394 |
| GT100-2840 | 1310 | 2026-01-01 | BF |   |   | Balance forward |   |   |   |   | 24900 | 5568.13 | 223.62 |
| GT100-2840 | 1310 | 2026-01-06 | IS | 48203-1 | 26-0013 | Rockett's Landing Yacht Club |   | 4000 |   | 894.48 | 20900 | 4673.65 | 223.62 |
| GT100-2840 | 1310 | 2026-01-07 | IS | 48209-1 | 26-0017 | Tuckahoe Community CU |   | 8000 |   | 1788.96 | 12900 | 2884.69 | 223.619 |
| GT100-2840 | 1310 | 2026-01-08 | TR | SM-26-01 |   | Recut to GT100-2028 |   | 4000 |   | 894.48 | 8900 | 1990.21 | 223.619 |
| GT100-2840 | 1310 | 2026-01-13 | RC | RR-5242 | PO 8859 | Appomattox Paper Co. | 20000 |   | 4608.14 |   | 28900 | 6598.35 | 228.317 |
| GT100-2840 | 1310 | 2026-01-22 | IS | 48263-1 | 26-0059 | Westhampton Day School |   | 5250 |   | 1198.66 | 23650 | 5399.69 | 228.317 |
| GT100-2840 | 1310 | 2026-01-22 | IS | 48264-1 | 26-0059 | Westhampton Day School |   | 500 |   | 114.16 | 23150 | 5285.53 | 228.317 |
| GT100-2840 | 1310 | 2026-01-23 | IS | 48271-1 | 26-0061 | Varina Growers Co-op |   | 4500 |   | 1027.42 | 18650 | 4258.11 | 228.317 |
| GT100-2840 | 1310 | 2026-01-31 | CT | CT 013126 |   | Count adjustment (agrees) | 0 |   | 0 |   | 18650 | 4258.11 | 228.317 |
| GT100-2028 | 1310 | 2026-01-01 | BF |   |   | Balance forward |   |   |   |   | 7650 | 866.59 | 113.28 |
| GT100-2028 | 1310 | 2026-01-02 | IS | 48192-1 | 26-0005 | Tuckahoe Community CU |   | 1450 |   | 164.26 | 6200 | 702.33 | 113.279 |
| GT100-2028 | 1310 | 2026-01-07 | IS | 48210-1 | 26-0018 | Midlothian Auto Group |   | 1300 |   | 147.26 | 4900 | 555.07 | 113.28 |
| GT100-2028 | 1310 | 2026-01-08 | TR | SM-26-01 |   | Recut from GT100-2840 | 8000 |   | 894.48 |   | 12900 | 1449.55 | 112.368 |
| GT100-2028 | 1310 | 2026-01-23 | IS | 48273-1 | 26-0064 | Varina Growers Co-op |   | 1400 |   | 157.32 | 11500 | 1292.23 | 112.368 |
| GT100-2028 | 1310 | 2026-01-28 | IS | 48283-1 | 26-0072 | Carytown Merchants Assn |   | 1300 |   | 146.08 | 10200 | 1146.15 | 112.368 |
| ST080-2335 | 1310 | 2026-01-01 | BF |   |   | Balance forward |   |   |   |   | 14600 | 1926.03 | 131.92 |
| ST080-2335 | 1310 | 2026-01-12 | IS | 48222-1 | 26-0028 | Falling Creek Hospice |   | 3150 |   | 415.55 | 11450 | 1510.48 | 131.92 |
| ST080-2335 | 1310 | 2026-01-29 | IS | 48287-1 | 26-0076 | Rockett's Landing Yacht Club |   | 3500 |   | 461.72 | 7950 | 1048.76 | 131.919 |
| ST100-2335 | 1310 | 2026-01-01 | BF |   |   | Balance forward |   |   |   |   | 14450 | 2368.79 | 163.93 |
| ST100-2335 | 1310 | 2026-01-02 | IS | 48193-1 | 26-0006 | St. Catharine Parish |   | 3000 |   | 491.79 | 11450 | 1877 | 163.93 |
| ST100-2335 | 1310 | 2026-01-02 | IS | 48194-1 | 26-0006 | St. Catharine Parish |   | 500 |   | 81.97 | 10950 | 1795.03 | 163.93 |
| ST100-2335 | 1310 | 2026-01-08 | RC | RR-5239 | PO 8850 | Seaboard Fine Papers | 24000 |   | 3991.1 |   | 34950 | 5786.13 | 165.554 |
| ST100-2335 | 1310 | 2026-01-08 | IS | 48214-1 | 26-0022 | Three Chopt Orthopaedics |   | 4650 |   | 769.83 | 30300 | 5016.3 | 165.554 |
| ST100-2335 | 1310 | 2026-01-15 | RT | 48236-1 | 26-0022 | Three Chopt Orthopaedics | 300 |   | 49.67 |   | 30600 | 5065.97 | 165.555 |
| ST100-2335 | 1310 | 2026-01-21 | IS | 48259-1 | 26-0055 | Chickahominy Elec Coop (SM-26-04) |   | 9000 |   | 1489.99 | 21600 | 3575.98 | 165.555 |
| ST100-2335 | 1310 | 2026-01-23 | IS | 48272-1 | 26-0062 | Commonwealth Retirees Assn |   | 2500 |   | 413.89 | 19100 | 3162.09 | 165.554 |
| ST100-2335 | 1310 | 2026-01-26 | IS | 48276-1 | 26-0067 | Blackwell Insurance Agcy |   | 4500 |   | 745 | 14600 | 2417.09 | 165.554 |
| ST100-2335 | 1310 | 2026-01-27 | IS | 48279-1 | 26-0069 | Blackwell Insurance Agcy |   | 7000 |   | 1158.88 | 7600 | 1258.21 | 165.554 |
| ST100-2335 | 1310 | 2026-01-29 | RT | 48285-1 | 26-0067 | Blackwell Insurance Agcy | 450 |   | 74.5 |   | 8050 | 1332.71 | 165.554 |
| ST100-2335 | 1310 | 2026-01-31 | CT | CT 013126 |   | Count adjustment | 120 |   | 19.87 |   | 8170 | 1352.58 | 165.554 |
| GC100-2840 | 1310 | 2026-01-01 | BF |   |   | Balance forward |   |   |   |   | 9790 | 4493.76 | 459.015 |
| GC100-2840 | 1310 | 2026-01-02 | IS | 48193-2 | 26-0006 | St. Catharine Parish |   | 525 |   | 240.98 | 9265 | 4252.78 | 459.016 |
| GC100-2840 | 1310 | 2026-01-06 | IS | 48203-2 | 26-0013 | Rockett's Landing Yacht Club |   | 650 |   | 298.36 | 8615 | 3954.42 | 459.016 |
| GC100-2840 | 1310 | 2026-01-06 | IS | 48205-1 | 26-0015 | Falling Creek Hospice |   | 1300 |   | 596.72 | 7315 | 3357.7 | 459.016 |
| GC100-2840 | 1310 | 2026-01-15 | IS | 48240-1 | 26-0041 | Hanover Symphony League |   | 2950 |   | 1354.1 | 4365 | 2003.6 | 459.015 |
| GC100-2840 | 1310 | 2026-01-23 | IS | 48272-2 | 26-0062 | Commonwealth Retirees Assn |   | 500 |   | 229.51 | 3865 | 1774.09 | 459.014 |
| GC100-2840 | 1310 | 2026-01-27 | RC | RR-5249 | PO 8865 | Appomattox Paper Co. | 9000 |   | 4313.84 |   | 12865 | 6087.93 | 473.216 |
| GC100-2840 | 1310 | 2026-01-27 | IS | 48279-2 | 26-0069 | Blackwell Insurance Agcy |   | 600 |   | 283.93 | 12265 | 5804 | 473.216 |
| GC100-2840 | 1310 | 2026-01-30 | IS | 48291-1 | 26-0081 | Carytown Merchants Assn |   | 1000 |   | 473.22 | 11265 | 5330.78 | 473.216 |

… (211 more rows in the original file)

**Sheet: Stock Status**

| Manchester Litho &amp; Mailing, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stock Status at January 31, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stock Code | Description | Class | Acct | Unit | Beginning Qty | Received | Issued (net of returns) | Recut / Scrap / Vendor Ret. | Count Adj. | On Hand | Avg Cost (per M, EA or LB) | Value | Reorder Point | Flag | Last Activity |
| GT080-2335 | 80# Gloss Text 23x35 | Coated text | 1310 | SH | 21400 | 24000 | 15350 | 0 | 0 | 30050 | 131.238 | 3943.71 | 12000 |   | 2026-01-22 |
| GT100-2335 | 100# Gloss Text 23x35 | Coated text | 1310 | SH | 24025 | 40000 | 27300 | 0 | -275 | 36450 | 163.394 | 5955.71 | 20000 |   | 2026-01-30 |
| GT100-2840 | 100# Gloss Text 28x40 | Coated text | 1310 | SH | 24900 | 20000 | 22250 | -4000 | 0 | 18650 | 228.317 | 4258.11 | 14000 |   | 2026-01-23 |
| GT100-2028 | 100# Gloss Text 20x28 | Coated text | 1310 | SH | 7650 | 0 | 5450 | 8000 | 0 | 10200 | 112.368 | 1146.15 | 5000 |   | 2026-01-28 |
| ST080-2335 | 80# Silk Text 23x35 | Coated text | 1310 | SH | 14600 | 0 | 6650 | 0 | 0 | 7950 | 131.919 | 1048.76 | 8000 | ORDER | 2026-01-29 |
| ST100-2335 | 100# Silk Text 23x35 | Coated text | 1310 | SH | 14450 | 24000 | 30400 | 0 | 120 | 8170 | 165.554 | 1352.58 | 12000 | ORDER | 2026-01-29 |
| GC100-2840 | 100# Gloss Cover 28x40 | Coated cover | 1310 | SH | 9790 | 9000 | 7525 | 0 | -45 | 11220 | 473.217 | 5309.49 | 4500 |   | 2026-01-30 |
| GC100-2028 | 100# Gloss Cover 20x28 | Coated cover | 1310 | SH | 4725 | 0 | 2250 | 0 | 0 | 2475 | 231.127 | 572.04 | 2500 | ORDER | 2026-01-26 |
| SC100-2840 | 100# Silk Cover 28x40 | Coated cover | 1310 | SH | 2050 | 14400 | 5100 | 0 | 0 | 11350 | 481.986 | 5470.54 | 4000 |   | 2026-01-29 |
| BD14-2840 | 14pt C2S 28x40 | Coated cover | 1310 | SH | 2875 | 9000 | 5950 | 0 | -85 | 5840 | 576.041 | 3364.08 | 4500 |   | 2026-01-30 |
| BD18-2840 | 18pt C1S 28x40 | Coated cover | 1310 | SH | 1375 | 0 | 0 | 0 | 0 | 1375 | 648.902 | 892.24 |   | NO MVMT | 2025-01-14 |
| OF050-2335 | 50# Offset White 23x35 | Uncoated | 1310 | SH | 4150 | 18000 | 21450 | 0 | 0 | 700 | 78.6857 | 55.08 | 7000 | ORDER | 2026-01-29 |
| OF060-2335 | 60# Offset White 23x35 | Uncoated | 1310 | SH | 48000 | 0 | 14250 | -1150 | -400 | 32200 | 92.4304 | 2976.26 | 15000 |   | 2026-01-21 |
| OF070-2335 | 70# Offset White 23x35 | Uncoated | 1310 | SH | 11800 | 24000 | 14750 | 0 | 0 | 21050 | 110.681 | 2329.84 | 10000 |   | 2026-01-23 |
| OF070N-2335 | 70# Offset Natural 23x35 | Uncoated | 1310 | SH | 2150 | 0 | 0 | 0 | 0 | 2150 | 112.456 | 241.78 |   |   | 2025-05-22 |
| OP080-2335 | 80# Opaque Text Smooth 23x35 | Uncoated | 1310 | SH | 7850 | 14000 | 8950 | 0 | 0 | 12900 | 143.221 | 1847.55 | 6000 |   | 2026-01-27 |
| OC080-2335 | 80# Opaque Cover Smooth 23x35 | Uncoated | 1310 | SH | 2650 | 4000 | 2725 | 0 | 0 | 3925 | 281.144 | 1103.49 | 2000 |   | 2026-01-27 |
| DT100-1319 | 100# Silk Digital Text 13x19 | Digital | 1310 | SH | 9625 | 12000 | 5000 | 0 | 0 | 16625 | 64.1907 | 1067.17 | 5000 |   | 2026-01-29 |
| DC100-1319 | 100# Silk Digital Cover 13x19 | Digital | 1310 | SH | 3800 | 8400 | 1725 | 0 | 0 | 10475 | 123.858 | 1297.41 | 4000 |   | 2026-01-16 |
| DC130-1319 | 130# Silk Digital Cover 13x19 | Digital | 1310 | SH | 4850 | 4000 | 3175 | 0 | 0 | 5675 | 166.645 | 945.71 | 2500 |   | 2026-01-29 |
| BW024-0811 | 24# White Laser Bond 8.5x11 | Digital | 1310 | SH | 29000 | 50000 | 19500 | 0 | 0 | 59500 | 11.961 | 711.68 | 20000 |   | 2026-01-22 |
| EN10R | #10 Regular 24# White | Envelopes | 1320 | EA | 51500 | 60000 | 52500 | 0 | 0 | 59000 | 25.9697 | 1532.21 | 20000 |   | 2026-01-21 |
| EN10W | #10 Window 24# White | Envelopes | 1320 | EA | 60000 | 80000 | 60000 | -10000 | -500 | 69500 | 29.4957 | 2049.95 | 30000 |   | 2026-01-29 |
| EN10S | #10 Window Security Tint | Envelopes | 1320 | EA | 54250 | 50000 | 47500 | 0 | 250 | 57000 | 32.0335 | 1825.91 | 20000 |   | 2026-01-21 |
| EN09R | #9 Reply 24# White | Envelopes | 1320 | EA | 46250 | 100000 | 107500 | 0 | 0 | 38750 | 24.5966 | 953.12 | 20000 |   | 2026-01-29 |
| EN69B | 6x9 Booklet 24# White | Envelopes | 1320 | EA | 10700 | 15000 | 5000 | 0 | 0 | 20700 | 47.4251 | 981.7 | 8000 |   | 2026-01-28 |
| EN912B | 9x12 Booklet 28# White | Envelopes | 1320 | EA | 12350 | 12000 | 7000 | 0 | 0 | 17350 | 90.083 | 1562.94 | 6000 |   | 2026-01-28 |
| ENA7 | A-7 Announcement 70# White | Envelopes | 1320 | EA | 2950 | 6000 | 3250 | 0 | 0 | 5700 | 62.4035 | 355.7 | 2000 |   | 2026-01-27 |
| EN10W-RC | #10 Window 30% Recycled (old indicia) | Envelopes | 1320 | EA | 8250 | 0 | 0 | 0 | 0 | 8250 | 33.1503 | 273.49 |   | NO MVMT | 2024-09-17 |
| PL40 | CTP Plate 1030x800 .012 (40" press) | Plates &amp; ink | 1330 | EA | 224 | 500 | 471 | 0 | -9 | 244 | 9.1941 | 2243.37 | 200 |   | 2026-01-30 |
| PL29 | CTP Plate 745x605 .012 (29" press) | Plates &amp; ink | 1330 | EA | 151 | 0 | 46 | 0 | 0 | 105 | 5.06 | 531.3 | 80 |   | 2026-01-28 |
| INK-K | Process Black, sheetfed | Plates &amp; ink | 1330 | LB | 75 | 120 | 30 | 0 | 0 | 165 | 5.25 | 866.25 | 60 |   | 2026-01-29 |
| INK-C | Process Cyan, sheetfed | Plates &amp; ink | 1330 | LB | 65 | 80 | 40 | 0 | 0 | 105 | 7.178 | 753.69 | 50 |   | 2026-01-26 |
| INK-M | Process Magenta, sheetfed | Plates &amp; ink | 1330 | LB | 52.5 | 80 | 40 | 0 | 0 | 92.5 | 7.721 | 714.19 | 50 |   | 2026-01-29 |
| INK-Y | Process Yellow, sheetfed | Plates &amp; ink | 1330 | LB | 65 | 80 | 10 | 0 | 0 | 135 | 6.8185 | 920.5 | 50 |   | 2026-01-23 |
| COAT-AQ | Aqueous Coating, Gloss | Plates &amp; ink | 1330 | LB | 225 | 360 | 90 | 0 | 0 | 495 | 1.6636 | 823.5 | 180 |   | 2026-01-30 |
| C-FCH-01 | Falling Creek Hospice letterhead shells 8.5x11 | Customer-owned | C/O | SH | 37350 | 0 | 4200 | 0 | 0 | 33150 |   |   |   |   | 2026-01-05 |
| C-TCU-02 | Tuckahoe Comm. CU buckslip insert | Customer-owned | C/O | EA | 2300 | 30000 | 0 | 0 | 0 | 32300 |   |   |   |   | 2026-01-12 |
|   | Total |   |   |   |   |   |   |   |   |   |   | 62277.2 |   |   |   |

**Sheet: Job Charges**

| Manchester Litho &amp; Mailing, Inc. |   |   |   |   |   |
|---|---|---|---|---|---|
| Stock charged to jobs and departments (issues less returns) |   |   |   |   |   |
| January 2026 |   |   |   |   |   |
| Job | Customer | Paper (1310) | Envelopes (1320) | Plates &amp; Ink (1330) | Total |
| 26-0005 | Tuckahoe Community CU | 164.26 | 0 | 40.48 | 204.74 |
| 26-0006 | St. Catharine Parish | 814.74 | 0 | 214.56 | 1029.3 |
| 26-0007 | Chickahominy Elec Coop | 777.07 | 0 | 71.52 | 848.59 |
| 26-0009 | Rockett's Landing Yacht Club | 383.59 | 623.73 | 71.52 | 1078.84 |
| 26-0010 | Three Chopt Orthopaedics | 0 | 139.5 | 5.06 | 144.56 |
| 26-0011 | Falling Creek Hospice | 0 | 146.83 | 0 | 146.83 |
| 26-0013 | Rockett's Landing Yacht Club | 1192.84 | 0 | 214.56 | 1407.4 |
| 26-0014 | Varina Growers Co-op | 417.03 | 997.96 | 71.52 | 1486.51 |
| 26-0015 | Falling Creek Hospice | 596.72 | 0 | 71.52 | 668.24 |
| 26-0016 | Three Chopt Orthopaedics | 873.73 | 0 | 71.52 | 945.25 |
| 26-0017 | Tuckahoe Community CU | 1788.96 | 0 | 71.52 | 1860.48 |
| 26-0018 | Midlothian Auto Group | 147.26 | 0 | 40.48 | 187.74 |
| 26-0019 | Blackwell Insurance Agcy | 58.83 | 0 | 0 | 58.83 |
| 26-0020 | Blackwell Insurance Agcy | 276.15 | 0 | 89.4 | 365.55 |
| 26-0022 | Three Chopt Orthopaedics | 720.16 | 0 | 71.52 | 791.68 |
| 26-0024 | Southside Literacy Council | 54.06 | 76.25 | 0 | 130.31 |
| 26-0025 | Ginter Arts Council | 1036.87 | 0 | 45.97 | 1082.84 |
| 26-0026 | Rockett's Landing Yacht Club | 426.02 | 473.1 | 73.55 | 972.67 |
| 26-0027 | Blackwell Insurance Agcy | 698.98 | 0 | 73.55 | 772.53 |
| 26-0028 | Falling Creek Hospice | 415.55 | 0 | 73.55 | 489.1 |
| 26-0029 | Westhampton Day School | 344.1 | 0 | 73.55 | 417.65 |
| 26-0030 | Falling Creek Hospice | 0 | 397.13 | 5.06 | 402.19 |
| 26-0031 | Powhatan Realty Group | 666.69 | 0 | 110.33 | 777.02 |
| 26-0032 | Westhampton Day School | 1008.07 | 0 | 45.97 | 1054.04 |
| 26-0033 | Goochland Savings Bank | 389.5 | 394.25 | 18.39 | 802.14 |
| 26-0034 | Commonwealth Retirees Assn | 37.16 | 0 | 0 | 37.16 |
| 26-0036 | Three Chopt Orthopaedics | 109.43 | 0 | 0 | 109.43 |
| 26-0037 | Bellona Museum Fdn | 46.56 | 0 | 0 | 46.56 |
| 26-0038 | Southside Literacy Council | 326.79 | 0 | 91.94 | 418.73 |
| 26-0039 | Powhatan Realty Group | 633.7 | 811.24 | 73.55 | 1518.49 |
| 26-0040 | Chickahominy Elec Coop | 443.66 | 630.8 | 36.78 | 1111.24 |
| 26-0041 | Hanover Symphony League | 1354.1 | 0 | 73.55 | 1427.65 |
| 26-0042 | Three Chopt Orthopaedics | 117.67 | 0 | 0 | 117.67 |
| 26-0044 | St. Catharine Parish | 816.97 | 0 | 91.94 | 908.91 |
| 26-0046 | Goochland Savings Bank | 405.27 | 0 | 110.33 | 515.6 |
| 26-0047 | Church Hill Dental Assoc | 149.69 | 0 | 0 | 149.69 |
| 26-0048 | Falling Creek Hospice | 64.02 | 0 | 0 | 64.02 |
| 26-0049 | Varina Growers Co-op | 0 | 220.62 | 10.12 | 230.74 |
| 26-0051 | Bellona Museum Fdn | 1442.14 | 0 | 73.55 | 1515.69 |
| 26-0053 | Bellona Museum Fdn | 199.59 | 0 | 0 | 199.59 |
| 26-0054 | St. Catharine Parish | 531.27 | 1081.47 | 73.55 | 1686.29 |
| 26-0055 | Chickahominy Elec Coop | 1850.53 | 0 | 367.77 | 2218.3 |
| 26-0056 | Midlothian Auto Group | 489.88 | 1010.95 | 36.78 | 1537.61 |
| 26-0057 | Church Hill Dental Assoc | 938.36 | 0 | 73.55 | 1011.91 |
| 26-0059 | Westhampton Day School | 1601.25 | 0 | 294.21 | 1895.46 |
| 26-0060 | Southside Literacy Council | 41.58 | 62.4 | 0 | 103.98 |
| 26-0061 | Varina Growers Co-op | 1387.96 | 0 | 220.66 | 1608.62 |
| 26-0062 | Commonwealth Retirees Assn | 643.4 | 0 | 220.66 | 864.06 |
| 26-0064 | Varina Growers Co-op | 157.32 | 0 | 40.48 | 197.8 |
| 26-0065 | Church Hill Dental Assoc | 112.61 | 0 | 0 | 112.61 |
| 26-0066 | Chickahominy Elec Coop | 95.16 | 0 | 0 | 95.16 |
| 26-0067 | Blackwell Insurance Agcy | 670.5 | 0 | 73.55 | 744.05 |
| 26-0068 | Bellona Museum Fdn | 520.03 | 0 | 40.48 | 560.51 |
| 26-0069 | Blackwell Insurance Agcy | 1442.81 | 0 | 367.77 | 1810.58 |
| 26-0070 | Midlothian Auto Group | 83.16 | 62.4 | 0 | 145.56 |
| 26-0071 | Westhampton Day School | 618.78 | 0 | 110.33 | 729.11 |

… (14 more rows in the original file)

**Sheet: Recap**

| Manchester Litho &amp; Mailing, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inventory Recap - January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Acct | Account | Beginning | Receipts | Vendor Returns | Recuts (net) | Issues | Returns to Stock | Scrap | Count Adj. | Ending | Per Stock Status | Difference |
| 1310 | Inventory - Paper | 36689.2 | 45183.4 | 0 | 0 | -36145.1 | 400.44 | -106.29 | -132.28 | 45889.4 | 45889.4 | 0 |
| 1320 | Inventory - Envelopes | 7954.99 | 10188.1 | -296 | 0 | -8305.33 | 0 | 0 | -6.74 | 9535.02 | 9535.02 | 0 |
| 1330 | Inventory - Plates &amp; Ink | 4810.12 | 7621.8 | 0 | 0 | -5496.37 | 0 | 0 | -82.75 | 6852.8 | 6852.8 | 0 |
|   | Total | 49454.3 | 62993.3 | -296 | 0 | -49946.8 | 400.44 | -106.29 | -221.77 | 62277.2 | 62277.2 | 0 |
| Month-end entry - stock usage, 1/31/26 |   |   |   |   |   |   |   |   |   |   |   |   |
| Acct | Account | Debit | Credit |   |   |   |   |   |   |   |   |   |
| 1400 | Work in Process - Stock | 48418.9 |   |   |   |   |   |   |   |   |   |   |
| 5240 | Pressroom Supplies | 962.17 |   |   |   |   |   |   |   |   |   |   |
| 5250 | Bindery Supplies | 47.21 |   |   |   |   |   |   |   |   |   |   |
| 6410 | Office Supplies | 118 |   |   |   |   |   |   |   |   |   |   |
| 5290 | Inventory Adjustments | 328.06 |   |   |   |   |   |   |   |   |   |   |
| 1310 | Inventory - Paper |   | 35983.2 |   |   |   |   |   |   |   |   |   |
| 1320 | Inventory - Envelopes |   | 8312.07 |   |   |   |   |   |   |   |   |   |
| 1330 | Inventory - Plates &amp; Ink |   | 5579.12 |   |   |   |   |   |   |   |   |   |
|   | Total | 49874.4 | 49874.4 |   |   |   |   |   |   |   |   |   |
