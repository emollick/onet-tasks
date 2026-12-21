# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## stock\_review\_20260112.xlsx

[Open the file](output/stock_review_20260112.xlsx) · Excel workbook, 32 KB

**Sheet: Stock position**

| Stock position, Monday January 12, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Position = sellable + on order - open sales orders. Weeks of cover = position / weekly usage. Reorder point = weekly usage x (lead time + 1 + safety weeks). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sellable excludes QA, DMG and past-cutoff lots (see Watch list). Usage is the 13 weeks ended 1/11/26; the Note column says where a week or quantity was taken out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Vendor | ABC | Item master status | UOM | Sellable stock | On order | Open sales orders | Position | Weekly usage | Weeks of cover | Lead time (wks) | Safety (wks) | Reorder point | Status |
| MB-1001 | 2-Row Brewers Malt 1.8L, 50 lb | RCM | A | A | BG | 350 | 320 | 51 | 619 | 93.8462 | 6.5959 | 2 | 2 | 469.231 | OK |
| MB-1002 | Pilsen Malt 1.2L, 50 lb | RCM | A | A | BG | 238 | 80 | 138 | 180 | 38.6154 | 4.6614 | 2 | 2 | 193.077 | ORDER |
| MB-1003 | Pale Ale Malt 3.5L, 50 lb | RCM | A | A | BG | 165 | 0 | 16 | 149 | 33.1538 | 4.4942 | 2 | 2 | 165.769 | ORDER |
| MB-1004 | White Wheat Malt 2.5L, 50 lb | RCM | A | A | BG | 78 | 80 | 13 | 145 | 23.8462 | 6.0806 | 2 | 2 | 119.231 | OK |
| MB-1005 | Red Wheat Malt 2.3L, 50 lb | RCM | C | A | BG | 30 | 0 | 3 | 27 | 4.1538 | 6.5 | 2 | 1 | 16.6154 | OK |
| MB-1006 | Munich Malt 10L, 50 lb | RCM | B | A | BG | 55 | 0 | 5 | 50 | 12.6923 | 3.9394 | 2 | 1.5 | 57.1154 | ORDER |
| MB-1007 | Vienna Malt 3.5L, 50 lb | RCM | B | A | BG | 58 | 0 | 4 | 54 | 8.4615 | 6.3818 | 2 | 1.5 | 38.0769 | OK |
| MB-1008 | Rye Malt 3.7L, 50 lb | RCM | C | A | BG | 27 | 0 | 2 | 25 | 3.4615 | 7.2222 | 2 | 1 | 13.8462 | OK |
| MB-1011 | Caramel Malt 10L, 50 lb | RCM | C | A | BG | 26 | 0 | 2 | 24 | 3.9231 | 6.1176 | 2 | 1 | 15.6923 | OK |
| MB-1012 | Caramel Malt 20L, 50 lb | RCM | B | A | BG | 37 | 0 | 2 | 35 | 6 | 5.8333 | 2 | 1.5 | 27 | OK |
| MB-1013 | Caramel Malt 40L, 50 lb | RCM | B | A | BG | 39 | 0 | 4 | 35 | 8.4615 | 4.1364 | 2 | 1.5 | 38.0769 | ORDER |
| MB-1014 | Caramel Malt 60L, 50 lb | RCM | B | A | BG | 29 | 40 | 3 | 66 | 9 | 7.3333 | 2 | 1.5 | 40.5 | OK |
| MB-1015 | Caramel Malt 80L, 50 lb | RCM | C | A | BG | 31 | 0 | 2 | 29 | 3.9231 | 7.3922 | 2 | 1 | 15.6923 | OK |
| MB-1016 | Caramel Malt 120L, 50 lb | RCM | C | A | BG | 57 | 0 | 0 | 57 | 1.8462 | 30.875 | 2 | 1 | 7.3846 | OVER |
| MB-1017 | Dextrin Malt 1.5L, 50 lb | RCM | B | A | BG | 44 | 0 | 3 | 41 | 6.6923 | 6.1264 | 2 | 1.5 | 30.1154 | OK |
| MB-1018 | Biscuit Malt 28L, 50 lb | RCM | C | A | BG | 27 | 0 | 1 | 26 | 3.3077 | 7.8605 | 2 | 1 | 13.2308 | OK |
| MB-1021 | Chocolate Malt 350L, 50 lb | RCM | B | A | BG | 21 | 0 | 2 | 19 | 5 | 3.8 | 2 | 1.5 | 22.5 | ORDER |
| MB-1022 | Black Malt 500L, 50 lb | RCM | C | A | BG | 21 | 0 | 1 | 20 | 2.1538 | 9.2857 | 2 | 1 | 8.6154 | OK |
| MB-1023 | Roasted Barley 300L, 50 lb | RCM | C | A | BG | 14 | 0 | 2 | 12 | 3.6154 | 3.3191 | 2 | 1 | 14.4615 | ORDER |
| MF-1101 | Flaked Oats, 50 lb | RCM | A | A | BG | 0 | 0 | 31 | -31 | 19.0909 | -1.6238 | 2 | 2 | 95.4545 | ORDER |
| MF-1102 | Flaked Corn, 50 lb | RCM | B | A | BG | 63 | 0 | 5 | 58 | 8.7692 | 6.614 | 2 | 1.5 | 39.4615 | OK |
| MF-1103 | Flaked Barley, 50 lb | RCM | C | A | BG | 22 | 0 | 1 | 21 | 3 | 7 | 2 | 1 | 12 | OK |
| MF-1104 | Flaked Wheat, 50 lb | RCM | C | A | BG | 28 | 0 | 3 | 25 | 4.6154 | 5.4167 | 2 | 1 | 18.4615 | OK |
| MF-1110 | Rice Hulls, 50 lb | RCM | B | A | BG | 27 | 40 | 5 | 62 | 9.7692 | 6.3465 | 2 | 1.5 | 43.9615 | OK |
| MI-1201 | German Pilsner Malt, 25 kg | HMU | A | A | BG | 85 | 200 | 21 | 264 | 35.1538 | 7.5098 | 3 | 2 | 210.923 | OK |
| MI-1202 | German Munich I, 25 kg | HMU | B | A | BG | 42 | 0 | 4 | 38 | 7.5385 | 5.0408 | 3 | 1.5 | 41.4615 | ORDER |
| MI-1203 | German Munich II, 25 kg | HMU | C | A | BG | 27 | 0 | 2 | 25 | 3.0769 | 8.125 | 3 | 1 | 15.3846 | OK |
| MI-1204 | German Vienna, 25 kg | HMU | B | A | BG | 34 | 0 | 3 | 31 | 6.8462 | 4.5281 | 3 | 1.5 | 37.6538 | ORDER |
| MI-1205 | German Pale Wheat, 25 kg | HMU | B | A | BG | 54 | 0 | 2 | 52 | 8.6923 | 5.9823 | 3 | 1.5 | 47.8077 | PULL |
| MI-1206 | Koelsch Malt, 25 kg | HMU | C | A | BG | 34 | 0 | 2 | 32 | 4.1538 | 7.7037 | 3 | 1 | 20.7692 | OK |
| MI-1207 | Acidulated Malt, 25 kg | HMU | C | A | BG | 23 | 0 | 1 | 22 | 3.5385 | 6.2174 | 3 | 1 | 17.6923 | PULL |
| MI-1208 | Melanoidin Malt, 25 kg | HMU | C | A | BG | 17 | 0 | 0 | 17 | 1.6923 | 10.0455 | 3 | 1 | 8.4615 | OK |
| MI-1209 | Dehusked Black Malt, 25 kg | HMU | C | A | BG | 22 | 0 | 1 | 21 | 2.3846 | 8.8065 | 3 | 1 | 11.9231 | OK |
| HP-2001 | Cascade T90, 11 lb foil | YCH | A | A | FL | 52 | 0 | 4 | 48 | 10.5385 | 4.5547 | 2 | 2 | 52.6923 | ORDER |
| HP-2002 | Centennial T90, 11 lb foil | YCH | B | A | FL | 46 | 0 | 5 | 41 | 7.2308 | 5.6702 | 2 | 1.5 | 32.5385 | OK |
| HP-2003 | Citra T90, 11 lb foil | YCH | A | A | FL | 27 | 48 | 7 | 68 | 16.8182 | 4.0432 | 2 | 2 | 84.0909 | ORDER |
| HP-2004 | Mosaic T90, 11 lb foil | YCH | A | A | FL | 46 | 32 | 6 | 72 | 11.9231 | 6.0387 | 2 | 2 | 59.6154 | OK |
| HP-2005 | Simcoe T90, 11 lb foil | YCH | B | A | FL | 30 | 0 | 3 | 27 | 6.6154 | 4.0814 | 2 | 1.5 | 29.7692 | ORDER |
| HP-2006 | CTZ (Columbus) T90, 11 lb foil | YCH | B | A | FL | 40 | 0 | 2 | 38 | 5.6154 | 6.7671 | 2 | 1.5 | 25.2692 | OK |
| HP-2007 | Chinook T90, 11 lb foil | YCH | C | A | FL | 23 | 0 | 2 | 21 | 2.8462 | 7.3784 | 2 | 1 | 11.3846 | OK |
| HP-2008 | Amarillo T90, 11 lb foil | YCH | C | A | FL | 21 | 0 | 2 | 19 | 3.4615 | 5.4889 | 2 | 1 | 13.8462 | OK |
| HP-2009 | Magnum T90, 11 lb foil | YCH | B | A | FL | 21 | 0 | 3 | 18 | 5 | 3.6 | 2 | 1.5 | 22.5 | ORDER |
| HP-2010 | Hallertau Mfr. T90, 11 lb foil | YCH | C | A | FL | 19 | 0 | 1 | 18 | 3 | 6 | 2 | 1 | 12 | OK |
| HP-2011 | Saaz T90, 11 lb foil | YCH | C | A | FL | 37 | 0 | 0 | 37 | 1.7692 | 20.913 | 2 | 1 | 7.0769 | OVER |
| HP-2015 | Nelson Sauvin T90, 11 lb foil | YCH | C | S | FL | 0 | 0 | 6 | -6 | 0 | n/a | 2 | 1 | 0 | ORDER |
| YN-3001 | Dry Yeast American Ale, 500 g | NFP | A | A | EA | 41 | 0 | 9 | 32 | 14.5385 | 2.2011 | 1 | 2 | 58.1538 | ORDER |
| YN-3002 | Dry Yeast English Ale, 500 g | NFP | B | A | EA | 29 | 0 | 2 | 27 | 6 | 4.5 | 1 | 1.5 | 21 | OK |
| YN-3003 | Dry Yeast German Lager, 500 g | NFP | A | A | EA | 36 | 20 | 3 | 53 | 9.1538 | 5.7899 | 1 | 2 | 36.6154 | OK |
| YN-3004 | Dry Yeast Bavarian Wheat, 500 g | NFP | C | A | EA | 18 | 0 | 1 | 17 | 3.1538 | 5.3902 | 1 | 1 | 9.4615 | OK |
| YN-3005 | Dry Yeast Belgian Saison, 500 g | NFP | C | A | EA | 25 | 0 | 1 | 24 | 1.3077 | 18.3529 | 1 | 1 | 3.9231 | OVER |
| YN-3006 | Dry Yeast Kveik, 500 g | NFP | C | N | EA | 9 | 0 | 1 | 8 | 3.1429 | 2.5455 | 1 | 1 | 9.4286 | ORDER |
| YN-3101 | Kettle Fining Tablets, 5 lb tub | NFP | B | A | TB | 22 | 0 | 2 | 20 | 3.8462 | 5.2 | 1 | 1.5 | 13.4615 | OK |
| YN-3102 | Yeast Nutrient, 5 lb tub | NFP | C | A | TB | 18 | 0 | 1 | 17 | 3.0769 | 5.525 | 1 | 1 | 9.2308 | OK |
| YN-3110 | Gypsum, 50 lb | NFP | C | A | BG | 11 | 0 | 2 | 9 | 3.9231 | 2.2941 | 1 | 1 | 11.7692 | ORDER |
| YN-3111 | Calcium Chloride, 50 lb | NFP | B | A | BG | 28 | 0 | 3 | 25 | 5.1538 | 4.8507 | 1 | 1.5 | 18.0385 | OK |
| YN-3120 | Lactic Acid 88%, 5 gal pail | NFP | B | A | PL | 14 | 0 | 2 | 12 | 3.8462 | 3.12 | 1 | 1.5 | 13.4615 | ORDER |

… (14 more rows and more columns in the original file)

**Sheet: Buy list**

| Buy list, POs dated Tuesday January 13, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Deliver to 1470 Kiln Yard Rd, dock 2, weekdays 7:00 to 2:30. Costs are item master standard cost, not quotes. |   |   |   |   |   |   |   |   |   |   |
| Vendor |   | Order size |   | Minimum | Against minimum | PO total | Expected | Before you send |   |   |
| Red Cedar Malting Co. (RCM) |   | 18.5 |   | 10 | Met | 23718 | 2026-01-27 | CALL FIRST: can they ship the oats (MF-1101)? They closed the last oats PO short on 1/6. 18.5 pallets fits one truck. |   |   |
| Hochfeld Malz USA (HMU) |   | 3 |   | 3 | Met | 5340 | 2026-02-03 | Two items pulled ahead to reach the 3-pallet minimum. Ask for a firm date on PO 20426 (German Pilsner), which we run short of before it lands. |   |   |
| Yakima Crest Hops (YCH) |   | 50 |   | 10 | Met | 32278.4 | 2026-01-27 | Show boxes on the PO. Get tracking on PO 20414 (Citra), already late, and confirm 1/27 holds for the Nelson Sauvin (customer order). |   |   |
| Northfork Process Supply (NFP) |   | 11373 |   | 1500 | Met | 11373 | 2026-01-20 | CHECK FIRST: is YN-3001 lot NF41882 still on QA hold? If it has been released, leave YN-3001 off. The PO would be \$4,308.00, still over the minimum. |   |   |
| Tri-River Chemical (TRC) |   | 36 |   | 8 | Met | 4032 | 2026-01-20 | Nothing outstanding. |   |   |
| Miami Valley Can &amp; Closure (MVC) |   | No order |   |   |   |   |   | Nothing is at its reorder point, so skipped this week. |   |   |
| All five POs |   |   |   |   |   | 76741.4 |   |   |   |   |
| Red Cedar Malting Co. (RCM)   PO date 1/13/26   Expected 1/27/26   Minimum: 10 pallets; 20 max per truck |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Quantity | UOM | Pallets or boxes | Unit cost | Line cost | Expected | Write on the PO line | Status | Why (not for the PO) |
| MB-1002 | Pilsen Malt 1.2L, 50 lb | 200 | BG | 5 | 28.9 | 5780 | 2026-01-27 | (none) | ORDER | Position 180, reorder point 193.1. Due because of the 120 booked for Franklinton 2/9. |
| MB-1003 | Pale Ale Malt 3.5L, 50 lb | 160 | BG | 4 | 28.65 | 4584 | 2026-01-27 | (none) | ORDER | Position 149, reorder point 165.8. |
| MB-1006 | Munich Malt 10L, 50 lb | 60 | BG | 1.5 | 31.2 | 1872 | 2026-01-27 | (none) | ORDER | Position 50, reorder point 57.1. |
| MB-1013 | Caramel Malt 40L, 50 lb | 40 | BG | 1 | 33.4 | 1336 | 2026-01-27 | (none) | ORDER | Position 35, reorder point 38.1. |
| MB-1021 | Chocolate Malt 350L, 50 lb | 40 | BG | 1 | 36.8 | 1472 | 2026-01-27 | (none) | ORDER | Position 19, reorder point 22.5. |
| MB-1023 | Roasted Barley 300L, 50 lb | 20 | BG | 0.5 | 34.95 | 699 | 2026-01-27 | (none) | ORDER | Position 12, reorder point 14.5. |
| MF-1101 | Flaked Oats, 50 lb | 220 | BG | 5.5 | 36.25 | 7975 | 2026-01-27 | (none) | ORDER | Position -31, reorder point 95.5. Out of stock, 31 on backorder. Confirm supply before sending. |
| Red Cedar Malting Co. total |   | 740 |   | 18.5 |   | 23718 |   | Minimum met (10 pallets) |   |   |
| Hochfeld Malz USA (HMU)   PO date 1/13/26   Expected 2/3/26   Minimum: 3 pallets; 20 max |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Quantity | UOM | Pallets or boxes | Unit cost | Line cost | Expected | Write on the PO line | Status | Why (not for the PO) |
| MI-1202 | German Munich I, 25 kg | 40 | BG | 1 | 42.75 | 1710 | 2026-02-03 | (none) | ORDER | Position 38, reorder point 41.5. |
| MI-1204 | German Vienna, 25 kg | 40 | BG | 1 | 42.75 | 1710 | 2026-02-03 | (none) | ORDER | Position 31, reorder point 37.7. Keep even if the 12 on QA hold clear. Without it the order is under the minimum. |
| MI-1205 | German Pale Wheat, 25 kg | 20 | BG | 0.5 | 43.6 | 872 | 2026-02-03 | (none) | PULL | Pulled ahead, 0.5 weeks above reorder point. |
| MI-1207 | Acidulated Malt, 25 kg | 20 | BG | 0.5 | 52.4 | 1048 | 2026-02-03 | (none) | PULL | Pulled ahead, 1.2 weeks above reorder point. |
| Hochfeld Malz USA total |   | 120 |   | 3 |   | 5340 |   | Minimum met (3 pallets) |   |   |
| Yakima Crest Hops (YCH)   PO date 1/13/26   Expected 1/27/26   Minimum: 10 boxes |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Quantity | UOM | Pallets or boxes | Unit cost | Line cost | Expected | Write on the PO line | Status | Why (not for the PO) |
| HP-2001 | Cascade T90, 11 lb foil | 48 | FL | 12 | 96.8 | 4646.4 | 2026-01-27 | 12 BOXES (44 LB) | ORDER | Position 48, reorder point 52.7. |
| HP-2003 | Citra T90, 11 lb foil | 84 | FL | 21 | 203.5 | 17094 | 2026-01-27 | 21 BOXES (44 LB) | ORDER | Position 68, reorder point 84.1. On top of the 48 due 1/23 (PO 20414). |
| HP-2005 | Simcoe T90, 11 lb foil | 32 | FL | 8 | 176 | 5632 | 2026-01-27 | 8 BOXES (44 LB) | ORDER | Position 27, reorder point 29.8. |
| HP-2009 | Magnum T90, 11 lb foil | 28 | FL | 7 | 104.5 | 2926 | 2026-01-27 | 7 BOXES (44 LB) | ORDER | Position 18, reorder point 22.5. |
| HP-2015 | Nelson Sauvin T90, 11 lb foil | 8 | FL | 2 | 247.5 | 1980 | 2026-01-27 | 2 BOXES (44 LB) | ORDER | For SO 70614, Linden Street, 6 FL. Ships week ending 2/6. 2 FL will be left over. |
| Yakima Crest Hops total |   | 200 |   | 50 |   | 32278.4 |   | Minimum met (10 boxes) |   |   |
| Northfork Process Supply (NFP)   PO date 1/13/26   Expected 1/20/26   Minimum: \$1,500 at our cost |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Quantity | UOM | Pallets or boxes | Unit cost | Line cost | Expected | Write on the PO line | Status | Why (not for the PO) |
| YN-3001 | Dry Yeast American Ale, 500 g | 90 | EA | n/a | 78.5 | 7065 | 2026-01-20 | SHIP COLD PACK, MONDAY TO WEDNESDAY ONLY | ORDER | Position 32, reorder point 58.2. Leave off if the 40 on QA hold are released before you send. |
| YN-3006 | Dry Yeast Kveik, 500 g | 20 | EA | n/a | 99 | 1980 | 2026-01-20 | SHIP COLD PACK, MONDAY TO WEDNESDAY ONLY | ORDER | Position 8, reorder point 9.4. New item. |
| YN-3110 | Gypsum, 50 lb | 20 | BG | n/a | 22.4 | 448 | 2026-01-20 | (none) | ORDER | Position 9, reorder point 11.8. |
| YN-3120 | Lactic Acid 88%, 5 gal pail | 20 | PL | n/a | 94 | 1880 | 2026-01-20 | PROTECT FROM FREEZE | ORDER | Position 12, reorder point 13.5. |
| Northfork Process Supply total |   |   |   |   |   | 11373 |   | Minimum met (\$1,500 at our cost) |   |   |
| Tri-River Chemical (TRC)   PO date 1/13/26   Expected 1/20/26   Minimum: 8 pails |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Quantity | UOM | Pallets or boxes | Unit cost | Line cost | Expected | Write on the PO line | Status | Why (not for the PO) |
| CH-6003 | Peracetic Acid 15%, 5 gal pail | 36 | PL | n/a | 112 | 4032 | 2026-01-20 | PROTECT FROM FREEZE | ORDER | Position 26, reorder point 29.8. |
| Tri-River Chemical total |   | 36 |   |   |   | 4032 |   | Minimum met (8 pails) |   |   |

**Sheet: Watch list**

| Watch list, Monday January 12, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run-out dates take all open orders off sellable stock first, then normal weekly usage. Costs are item master standard cost. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Shorts: runs out before the next receipt |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Sellable | Open orders | Weekly usage | Runs out | Arrives | What is coming | Short by then | Who is waiting | Next step | Owner |
| MF-1101 | Flaked Oats, 50 lb | 0 | 31 | 19.1 | Out since 12/30 | 2026-01-27 | 220 on the new Red Cedar PO | 72 | Clintonville Ale Works 8 (SO 70615)<br>Licking Valley Ales 6 (SO 70618)<br>Merion Village Brewing 12 (SO 70619)<br>Olde Towne Lager House 5 (SO 70623, due to ship today) | Call Red Cedar before the PO goes: can they ship oats, and can 200 bags (5 pallets) ride the 1/20 truck? It carries 15 pallets of 20, counting the MB-1014 balance. If yes, key 200 for 1/20 and 20 for 1/27. If they cannot supply, look for another source.<br>Call all four customers today, Olde Towne … | Christine (vendor)<br>Reggie (calls) |
| HP-2003 | Citra T90, 11 lb foil | 27 | 7 | 16.8 | 2026-01-20 | 2026-01-23 | 48 on PO 20414, late. Then 84 on the new PO, 1/27 | 7 | Paint Valley Brewing 7 (SO 70653, ships 1/20). Covered if 7 are set aside now. | Set aside 7 for Paint Valley. Get tracking from Yakima today; 1/23 is already a revised date. Until it lands, promise Citra on new orders only from what is on the shelf; offer the rest after 1/23. | Reggie<br>Christine (tracking) |
| MI-1201 | German Pilsner Malt, 25 kg | 85 | 21 | 35.2 | 2026-01-24 | 2026-02-02 | 200 on PO 20426, waiting on container | 42 | Zane Trace Brewing 21 (SO 70624, ships today). Covered from stock. No other open orders; the shortage falls on normal repeat business. | A new order will not help: it would land 2/3. Ask Hochfeld for a firm container date. Call the regular German Pilsner buyers for their needs through 2/2 and share out the 64 bags left after Zane Trace. Offer Red Cedar Pilsen (MB-1002) where the brewer agrees: about 46 bags would cover the gap, and … | Reggie<br>Christine (vendor) |
| 2. At risk: sellable now, but will not sell through before its cutoff |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Lot | Location | Qty in lot | Best by | Stop selling | Weekly usage | Expect left | How we got there | Next step | Owner |
| MF-1103 | Flaked Barley, 50 lb | RC25133-5 | D-01-3 | 15 | 2026-04-03 | 2026-02-02 | 3 | 6 | 3.0 weeks x 3.00 a week sells about 9 of 15. The 6 left cost \$203.40. | Pick this lot first, starting with the 1 for Linden Street (SO 70622, ships today). Hold RC25363-4 until it is gone. Offer it to the four oat customers when Reggie calls. Three weeks left, so move it this week. | Reggie<br>Scott |
| YN-3005 | Dry Yeast Belgian Saison, 500 g | NF36672 | CLR-12-1 | 17 | 2026-06-05 | 2026-03-07 | 1.3 | 7 | 7.7 weeks x 1.31 a week sells about 10 of 17. The 7 left cost \$728.00. | Pick this lot first, starting with the 1 for Hocking Ridge (SO 70631, ships 1/14). Hold NF26967. Offer the extra to saison brewers for spring batches; Christine to OK any price cut. | Reggie<br>Scott |
| HP-2011 | Saaz T90, 11 lb foil | OR24-3261 | CLR-02-2 | 26 | 2026-06-19 | 2026-03-21 | 1.8 | 9 | 9.7 weeks x 1.77 a week sells about 17 of 26. The 9 left cost \$1,435.50. | Pick this lot first. Hold WA25-8268. Offer full boxes (4 foils) to lager brewers at a price Christine agrees. | Reggie<br>Scott |
| MB-1016 | Caramel Malt 120L, 50 lb | RC24346-6 | A-09-3 | 52 | 2026-05-29 | 2026-03-30 | 1.8 | 32 | 11.0 weeks x 1.85 a week sells about 20 of 52. The 32 left cost \$1,094.40. | Pick this lot first. Hold RC25357-6. Usage will not clear it since Darby Plains dropped their barleywine. Offer 20-bag lots to dark-beer customers now; Christine to set the price. If it has not moved by 3/2, decide on a write-down. | Reggie<br>Christine |
| 3. Off sale: QA, DMG or past cutoff |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Lot | Location | Qty | Best by | Stop selling | Status | Lot at cost | Why it is off sale | Next step | Owner |
| MB-1005 | Red Wheat Malt 2.3L, 50 lb | RC24268-8 | A-10-4 | 18 | 2026-02-27 | 2025-12-29 | Past cutoff | 535.5 | System still says OK, in a pick location. Malt stops selling 60 days before best-by. | Today: change the status and move it to QA. Pick Zane Trace's 3 (SO 70624, ships today) from RC25325-7. Then ask Christine to approve a write-off. | Scott<br>Christine |
| HP-2009 | Magnum T90, 11 lb foil | WA23-7053 | CLR-06-1 | 8 | 2026-03-31 | 2025-12-31 | Past cutoff | 836 | System still says OK, in a pick location. Hops stop selling 90 days before best-by. | Today: change the status and move it to QA. Pick Little Miami 2 (SO 70633) and Paint Valley 1 (SO 70653) from WA25-1121. Then ask Christine to approve a write-off. | Scott<br>Christine |
| CH-6003 | Peracetic Acid 15%, 5 gal pail | TR-2503-14 | CHEM-04 | 5 | 2026-02-20 | 2025-12-22 | Past cutoff | 560 | System still says OK, in a pick location. Chemicals stop selling 60 days before best-by. | Today: change the status and set it apart, staying in chemical storage. Pick Mohican Fork 2 (SO 70637) and Mad River 2 (SO 70652) from TR-2512-43. Ask Tri-River about take-back. If not, dispose of it as hazardous waste per the SDS. | Scott<br>Christine |
| YN-3001 | Dry Yeast American Ale, 500 g | NF41882 | QA-01 | 40 | 2027-08-15 | 2027-05-17 | QA | 3140 | Arrived warm 1/7, temperature logger over. Waiting on Northfork's lab result. | Chase Northfork for the result before the PO goes Tuesday. Pass: release it and leave YN-3001 off the PO. Fail or no answer: keep it on hold, send the PO as listed, and claim credit for the 40. | Christine (vendor)<br>Scott (status) |
| MI-1204 | German Vienna, 25 kg | H511273 | QA-01 | 12 | 2027-03-30 | 2027-01-29 | QA | 513 | Roof drip 1/2. Moisture check still open after 10 days. | Finish the moisture check this week. Dry: release. Wet or musty: change to DMG and write off. Confirm the roof is fixed and look at the lots around the drip. | Scott |
| MB-1003 | Pale Ale Malt 3.5L, 50 lb | RC25352-2 | QA-02 | 14 | 2027-04-29 | 2027-02-28 | DMG | 401.1 | Forklift, torn bags. Claim not filed. Received 12/18. | Photograph it and settle who tore the bags. If carrier or vendor, file the claim this week. If us, write it off. Do not rebag for sale. | Scott<br>Christine |
| HP-2001 | Cascade T90, 11 lb foil | ID25-2915 | QA-02 | 3 | 2028-09-18 | 2028-06-20 | DMG | 290.4 | Foil seal broken. Received 10/30. | Ask Yakima for credit, with photos and the lot number. If they refuse, write it off. Do not reseal for sale. | Scott<br>Christine |
