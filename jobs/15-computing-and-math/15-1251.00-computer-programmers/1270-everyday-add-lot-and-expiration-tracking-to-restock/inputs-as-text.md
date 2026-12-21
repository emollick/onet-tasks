# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2026-014\_Lot\_Tracking.docx

[Open the file](inputs/CR-2026-014_Lot_Tracking.docx) · Word document, 40 KB

#### Change Request CR-2026-014: Lot and expiration tracking in Restock

[TABLE]

##### 1. Why

Restock knows how many of an item we have but not which lots. In February a lot of IV catheters was recalled and it took us two days of phone calls to find which stations had it. Short-dated stock goes out to stations and expires on the rigs. And when we run short, the program fills stations in number order, so Tehachapi and Taft get nothing.

##### 2. Lots in central supply

- Stock is kept by item, lot number and expiration date. An item's on-hand is the sum of its lots. It must not be kept in a second place that can disagree.

- Olivia's purchasing workbook reads stock (item_no, qty_on_hand) from supply.db over ODBC. That name and those two columns must keep working, with one row for every item, zeros included.

- Where a package shows only month and year, it is good through the last day of that month.

- Items with dated = 'N' in the items table have no lot or expiration. Carry them as lot NOLOT with a blank expiration. They never expire.

- We receive, count and store in whole issue packs, so every lot quantity is a multiple of the item's issue pack.

##### 3. Loading the starting lots

A separate one-time program, load_lots.py, takes the lot count workbook as its argument, sets up whatever the database needs for 3.0 and loads the lots. We will recount on the morning of March 16 in the same layout, and the same program will load that count.

- The count is right. Where it differs from the system quantity, use the count and list the item in lot_differences.csv: item_no, descr, system_qty, count_qty, difference (count less system), sorted by item. Only items that differ.

- A lot can be on two lines when some of it is on the overflow shelf. Add them together.

- It loads everything or nothing, and refuses to run a second time against the same database.

##### 4. Receiving

The receiving tablet already sends two more columns, lot_no and exp_date (see receipts_2026-03-10.csv). Receive must add each line to its lot and keep the lot and expiration with the receipt. If a dated item comes without a lot or expiration, or a lot comes in with a different expiration from the one on file for that item, report the line and load nothing from the file.

##### 5. Which lots may be issued

A lot may be issued only if its expiration date is at least this many days after the run date. Michelle reviews these numbers twice a year, so they belong in a table in supply.db, not in the program.

| **Category** | **Covers**                    | **Minimum days left** |
|--------------|-------------------------------|-----------------------|
| AIR          | Airway and oxygen             | 30                    |
| IVS          | IV supplies and fluids        | 60                    |
| MED          | Medications                   | 90                    |
| CAR          | Cardiac                       | 30                    |
| DIA          | Diagnostics                   | 45                    |
| WND          | Wound care and immobilization | 30                    |
| PPE          | Protective equipment          | 30                    |
| CLN          | Cleaning and linen            | 0                     |

Issue the earliest expiration first; for the same expiration, the lower lot number first. Lots are handed out to stations in station number order. A station can get one item from two lots; that is two pick lines.

##### 6. When there is not enough

How need is worked out does not change: par less on hand, rounded up to the issue pack. If the stock that may be issued covers every station's need, every station gets its need. If not, for that item:

1.  Bring stations up to min_qty (rounded up to the issue pack), one station at a time, longest drive_min first, until the stock runs out.

2.  Give out what is left one issue pack at a time. Each pack goes to the station that is lowest as a percent of par, counting what it has on hand plus what it has been given so far. On a tie, the lower station number. No station gets more than its need.

A station that sends no count gets nothing, same as now. All the other count handling stays as it is in 2.4.

##### 7. Files from the night run

CSV, named with the run date as now. Expiration dates are written YYYY-MM-DD.

| **File**             | **Columns, in order**                                                           | **Contents and sort**                                                                                                                                                                                                                                                |
|----------------------|---------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| picklist\_\<date\>   | station_no, station_name, bin, item_no, descr, uom, lot_no, exp_date, qty, flag | One line per station, item and lot. Sort by station, bin, item, expiration. CRIT flag as now.                                                                                                                                                                        |
| shorts\_\<date\>     | No change                                                                       | No change                                                                                                                                                                                                                                                            |
| pull\_\<date\> (new) | bin, item_no, descr, lot_no, exp_date, days_left, qty, status                   | Every lot still in central supply that may not be issued on the run date, including items no longer active. Status is EXPIRED if the expiration is before the run date, otherwise SHORT DATED. days_left is expiration less run date. Sort by bin, item, expiration. |
| reorder\_\<date\>    | item_no, descr, uom, usable_qty, on_hand, reorder_pt, order_qty                 | Active items where the usable quantity after the run is at or below the reorder point. Usable means it may be issued on the run date. On_hand is all lots. Sort by item.                                                                                             |

##### 8. Looking things up

- onhand \[item_no\]: show each lot with quantity on hand, its expiration and the item total.

- trace item_no lot_no (new): show when the lot was received and on what PO, every issue of it (date, station, quantity) and how much is left in central supply. Pick history from before 3.0 stays in the database with no lot.

##### 9. Not in this change

Taking pulled stock off the books (that is CR-2026-015), lots on the rigs and at the stations, and the tablet forms.

## Central\_Supply\_Lot\_Count\_2026-03-10.xlsx

[Open the file](inputs/Central_Supply_Lot_Count_2026-03-10.xlsx) · Excel workbook, 13 KB

**Sheet: Lot count**

| PANORAMA AMBULANCE SERVICE - CENTRAL SUPPLY |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Lot count, all bins |   |   |   |   |   |   |   |   |
| Counted Tue 3/10/2026, 06:15 - 10:40, after the 3/9 picks left and before any deliveries |   |   |   |   |   |   |   |   |
| Counted by: JW = Jacob White, AP = Aaron Pierce     Checked: M. Luna |   |   |   |   |   |   |   |   |
| Bin | Item # | Description | UOM | Lot # | Exp | Qty | By | Note |
| A01 | 1010 | OPA airway kit, 6 sizes | KT |   |   | 0 | JW | empty |
| A01 | 1015 | NPA airway kit w/ lube | KT | 72D2358399 | 2027-03-31 | 4 | JW |   |
| A02 | 1021 | ET tube 6.5 cuffed | EA | 74C2469429 | 2027-04-30 | 1 | JW |   |
| A02 | 1021 | ET tube 6.5 cuffed | EA | 73J2540309 | 2028-02-29 | 7 | JW |   |
| A02 | 1022 | ET tube 7.0 cuffed | EA | 71B2408860 | 2026-09-21 | 12 | JW |   |
| A02 | 1023 | ET tube 7.5 cuffed | EA | 71E2527742 | 2027-01-31 | 23 | JW |   |
| A02 | 1024 | ET tube 8.0 cuffed | EA | 72K2541512 | 2026-09-15 | 3 | JW |   |
| A02 | 1024 | ET tube 8.0 cuffed | EA | 74A2317153 | 2027-06-18 | 3 | JW |   |
| A03 | 1030 | i-gel supraglottic size 3 | EA | 71L2541942 | 2026-10-31 | 4 | JW |   |
| A03 | 1030 | i-gel supraglottic size 3 | EA | 202304 | 2027-08-25 | 6 | JW |   |
| A03 | 1031 | i-gel supraglottic size 4 | EA | 71A2546249 | 2027-04-30 | 2 | JW |   |
| A03 | 1032 | i-gel supraglottic size 5 | EA | 71G2543205 | 2026-11-30 | 8 | JW |   |
| A04 | 1040 | Nasal cannula adult 7 ft | EA | 202428 | 2026-10-24 | 25 | JW |   |
| A04 | 1040 | Nasal cannula adult 7 ft | EA | 74H2559374 | 2027-02-28 | 115 | JW |   |
| A04 | 1041 | Nasal cannula w/ EtCO2 adult | EA | 202438 | 2026-07-14 | 10 | JW |   |
| A04 | 1041 | Nasal cannula w/ EtCO2 adult | EA | 202451 | 2028-05-03 | 90 | JW |   |
| A05 | 1045 | Non-rebreather mask adult | EA | 71B2355622 | 2026-09-30 | 10 | JW |   |
| A05 | 1046 | Non-rebreather mask pediatric | EA | 202364 | 2027-05-02 | 3 | JW |   |
| A05 | 1046 | Non-rebreather mask pediatric | EA | 71J2465422 | 2027-12-31 | 2 | JW |   |
| A05 | 1046 | Non-rebreather mask pediatric | EA | 202496 | 2028-10-18 | 26 | JW |   |
| A05 | 1050 | Nebulizer w/ T-piece | EA | 74J2458180 | 2027-01-08 | 20 | JW |   |
| A06 | 1055 | BVM resuscitator adult | EA | 72C2484900 | 2026-04-09 | 3 | JW |   |
| A06 | 1055 | BVM resuscitator adult | EA | 72K2587719 | 2028-06-12 | 15 | JW |   |
| A06 | 1056 | BVM resuscitator pediatric | EA | 202548 | 2027-04-08 | 6 | JW |   |
| A06 | 1058 | BVM resuscitator infant, old style | EA | 202459 | 2025-10-14 | 4 | JW | discontinued |
| A07 | 1060 | CPAP circuit w/ mask, adult lg | EA | 71F2532762 | 2026-09-23 | 5 | JW |   |
| A08 | 1070 | Suction canister 1200 mL | EA |   |   | 26 | JW |   |
| A08 | 1071 | Suction tubing w/ Yankauer | EA | 71H2376607 | 2028-01-20 | 9 | JW |   |
| B01 | 2010 | IV catheter 14 ga x 1.75 in | EA | C763929 | 03/2027 | 5 | JW |   |
| B01 | 2010 | IV catheter 14 ga x 1.75 in | EA | 4094510 | 07/2027 | 5 | JW |   |
| B01 | 2010 | IV catheter 14 ga x 1.75 in | EA | 5546801 | 10/2027 | 20 | JW |   |
| B01 | 2011 | IV catheter 16 ga x 1.25 in | EA | Y693077 | 2027-03-31 | 15 | JW |   |
| B01 | 2011 | IV catheter 16 ga x 1.25 in | EA | Y830197 | 2028-01-31 | 20 | JW |   |
| B01 | 2012 | IV catheter 18 ga x 1.25 in | EA | C923062 | 02/2027 | 30 | JW |   |
| B01 | 2012 | IV catheter 18 ga x 1.25 in | EA | C471861 | 11/2027 | 50 | JW |   |
| B01 | 2013 | IV catheter 20 ga x 1.0 in | EA | P829802 | 2027-04-30 | 60 | JW |   |
| B01 | 2013 | IV catheter 20 ga x 1.0 in | EA | Y716192 | 2028-01-31 | 220 | JW |   |
| B01 | 2014 | IV catheter 22 ga x 1.0 in | EA | 4878769 | 10/2026 | 40 | JW |   |
| B01 | 2015 | IV catheter 24 ga x 0.75 in | EA | 4814287 | 2027-03-31 | 15 | JW |   |
| B01 | 2015 | IV catheter 24 ga x 0.75 in | EA | 5247215 | 2028-01-14 | 5 | JW |   |
| B01 | 2015 | IV catheter 24 ga x 0.75 in | EA | 5072064 | 2028-09-30 | 10 | JW |   |
| B02 | 2020 | IV start kit w/ Tegaderm | EA | C726786 | 2026-12-31 | 60 | JW |   |
| B03 | 2025 | IV admin set 10 gtt, 92 in | EA | 5210328 | 12/2026 | 60 | JW |   |
| B03 | 2025 | IV admin set 10 gtt, 92 in | EA | C474627 | 05/2027 | 115 | JW |   |
| B03 | 2026 | IV admin set 60 gtt | EA | P445152 | 2027-02-28 | 5 | JW |   |
| B03 | 2030 | Saline lock extension set | EA | 4211466 | 2026-05-02 | 35 | JW |   |
| B03 | 2030 | Saline lock extension set | EA | P310127 | 2027-11-30 | 115 | JW |   |
| B04 | 2050 | Saline flush 10 mL syringe | EA | 5281329 | 2026-06-30 | 60 | JW |   |
| B04 | 2050 | Saline flush 10 mL syringe | EA | J195219 | 2026-08-31 | 20 | JW |   |
| B04 | 2050 | Saline flush 10 mL syringe | EA | 4980856 | 2027-09-30 | 200 | JW |   |
| B04 | 2050 | Saline flush 10 mL syringe | EA | 4980856 | 2027-09-30 | 130 | JW | overflow shelf |
| B05 | 2040 | Sodium chloride 0.9% 1000 mL bag | BG |   |   | 0 | JW | empty |
| B05 | 2041 | Sodium chloride 0.9% 250 mL bag | BG | Y663836 | 04/2026 | 14 | JW |   |
| B05 | 2041 | Sodium chloride 0.9% 250 mL bag | BG | C643489 | 05/2027 | 42 | JW |   |
| B06 | 2045 | Dextrose 10% 250 mL bag | BG | P287697 | 06/2026 | 3 | JW |   |

… (80 more rows in the original file)

## picklist\_2026-03-09.csv

[Open the file](inputs/picklist_2026-03-09.csv) · CSV table, 16 KB

| station\_no | station\_name | bin | item\_no | descr | uom | qty | flag |
|---|---|---|---|---|---|---|---|
| 1 | Truxtun Ave (HQ) | A01 | 1010 | OPA airway kit, 6 sizes | KT | 4 |   |
| 1 | Truxtun Ave (HQ) | A02 | 1022 | ET tube 7.0 cuffed | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | A03 | 1031 | i-gel supraglottic size 4 | EA | 2 |   |
| 1 | Truxtun Ave (HQ) | A03 | 1032 | i-gel supraglottic size 5 | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | A05 | 1045 | Non-rebreather mask adult | EA | 5 |   |
| 1 | Truxtun Ave (HQ) | A07 | 1060 | CPAP circuit w/ mask, adult lg | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | A08 | 1070 | Suction canister 1200 mL | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | A08 | 1071 | Suction tubing w/ Yankauer | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | B01 | 2011 | IV catheter 16 ga x 1.25 in | EA | 5 |   |
| 1 | Truxtun Ave (HQ) | B01 | 2012 | IV catheter 18 ga x 1.25 in | EA | 10 |   |
| 1 | Truxtun Ave (HQ) | B01 | 2013 | IV catheter 20 ga x 1.0 in | EA | 10 |   |
| 1 | Truxtun Ave (HQ) | B03 | 2025 | IV admin set 10 gtt, 92 in | EA | 5 |   |
| 1 | Truxtun Ave (HQ) | B03 | 2030 | Saline lock extension set | EA | 5 |   |
| 1 | Truxtun Ave (HQ) | B04 | 2050 | Saline flush 10 mL syringe | EA | 10 |   |
| 1 | Truxtun Ave (HQ) | B06 | 2045 | Dextrose 10% 250 mL bag | BG | 2 |   |
| 1 | Truxtun Ave (HQ) | B07 | 2061 | IO needle set 45 mm | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | C01 | 3010 | Adenosine 6 mg/2 mL vial | VL | 3 |   |
| 1 | Truxtun Ave (HQ) | C01 | 3018 | Amiodarone 150 mg/3 mL vial | VL | 1 |   |
| 1 | Truxtun Ave (HQ) | C04 | 3046 | Glucose oral gel 15 g | TB | 2 |   |
| 1 | Truxtun Ave (HQ) | C05 | 3055 | Lidocaine 2% 100 mg/5 mL syringe | SY | 2 |   |
| 1 | Truxtun Ave (HQ) | C05 | 3060 | Naloxone 2 mg/2 mL syringe | SY | 2 |   |
| 1 | Truxtun Ave (HQ) | C06 | 3071 | Ondansetron 4 mg/2 mL vial | VL | 1 |   |
| 1 | Truxtun Ave (HQ) | C06 | 3075 | Sodium bicarbonate 50 mEq/50 mL syr | SY | 2 |   |
| 1 | Truxtun Ave (HQ) | D01 | 4010 | ECG electrode, adult, pk 4 | PK | 15 |   |
| 1 | Truxtun Ave (HQ) | D01 | 4011 | ECG electrode, pediatric, pk 3 | PK | 1 |   |
| 1 | Truxtun Ave (HQ) | D02 | 4015 | Defib pads adult, multifunction | PR | 1 |   |
| 1 | Truxtun Ave (HQ) | D03 | 4020 | ECG paper 100 mm roll | RL | 3 |   |
| 1 | Truxtun Ave (HQ) | D04 | 4031 | Lancets, safety, box 100 | BX | 2 |   |
| 1 | Truxtun Ave (HQ) | E01 | 5010 | Gauze sponge 4x4 sterile, pk 2 | PK | 25 |   |
| 1 | Truxtun Ave (HQ) | E01 | 5015 | Roller gauze 4.5 in sterile | RL | 5 |   |
| 1 | Truxtun Ave (HQ) | E02 | 5020 | Trauma dressing 10x30 | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | E02 | 5025 | Occlusive chest seal, vented, pr | PR | 2 |   |
| 1 | Truxtun Ave (HQ) | E02 | 5030 | Tourniquet CAT gen 7 | EA | 2 |   |
| 1 | Truxtun Ave (HQ) | E03 | 5040 | Burn sheet sterile 60x90 | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | E04 | 5050 | Tape, silk 2 in | RL | 4 |   |
| 1 | Truxtun Ave (HQ) | F01 | 6011 | Nitrile gloves M, box 100 | BX | 5 |   |
| 1 | Truxtun Ave (HQ) | F01 | 6013 | Nitrile gloves XL, box 100 | BX | 2 |   |
| 1 | Truxtun Ave (HQ) | F02 | 6020 | N95 respirator, regular, box 20 | BX | 1 |   |
| 1 | Truxtun Ave (HQ) | G01 | 7010 | Disinfectant wipes, tub 160 | TB | 2 |   |
| 1 | Truxtun Ave (HQ) | G01 | 7015 | Sharps container 1 qt | EA | 1 |   |
| 1 | Truxtun Ave (HQ) | G02 | 7020 | Red bag, biohazard 10 gal, roll 25 | RL | 1 |   |
| 1 | Truxtun Ave (HQ) | G03 | 7030 | Cot sheet, disposable, fitted | EA | 10 |   |
| 1 | Truxtun Ave (HQ) | G03 | 7031 | Blanket, disposable | EA | 5 |   |
| 2 | Oildale | A01 | 1010 | OPA airway kit, 6 sizes | KT | 2 |   |
| 2 | Oildale | A02 | 1021 | ET tube 6.5 cuffed | EA | 1 |   |
| 2 | Oildale | A02 | 1023 | ET tube 7.5 cuffed | EA | 1 |   |
| 2 | Oildale | A03 | 1030 | i-gel supraglottic size 3 | EA | 1 |   |
| 2 | Oildale | A03 | 1031 | i-gel supraglottic size 4 | EA | 1 |   |
| 2 | Oildale | A04 | 1041 | Nasal cannula w/ EtCO2 adult | EA | 5 |   |
| 2 | Oildale | A05 | 1046 | Non-rebreather mask pediatric | EA | 1 |   |
| 2 | Oildale | A08 | 1070 | Suction canister 1200 mL | EA | 1 |   |
| 2 | Oildale | B02 | 2020 | IV start kit w/ Tegaderm | EA | 10 |   |
| 2 | Oildale | B04 | 2050 | Saline flush 10 mL syringe | EA | 10 |   |
| 2 | Oildale | B05 | 2041 | Sodium chloride 0.9% 250 mL bag | BG | 2 |   |
| 2 | Oildale | B06 | 2045 | Dextrose 10% 250 mL bag | BG | 1 |   |
| 2 | Oildale | B07 | 2061 | IO needle set 45 mm | EA | 1 |   |
| 2 | Oildale | C01 | 3010 | Adenosine 6 mg/2 mL vial | VL | 1 |   |
| 2 | Oildale | C02 | 3030 | Calcium chloride 1 g/10 mL syringe | SY | 1 |   |
| 2 | Oildale | C03 | 3041 | Epinephrine 1 mg/mL 1 mL vial | VL | 1 |   |

… (243 more rows in the original file)

## receipts\_2026-03-10.csv

[Open the file](inputs/receipts_2026-03-10.csv) · CSV table, 1 KB

| po\_no | item\_no | qty | rcv\_date | lot\_no | exp\_date |
|---|---|---|---|---|---|
| PO-41342 | 3070 | 60 | 2026-03-10 | 24-318-DK | 2027-02-28 |
| PO-41358 | 6012 | 72 | 2026-03-10 | L25214B | 2030-07-31 |
| PO-41420 | 4030 | 12 | 2026-03-10 | 25288-4 | 2027-01-31 |
| PO-41425 | 5035 | 12 | 2026-03-10 | C25190A | 2028-07-09 |
| PO-41482 | 3040 | 20 | 2026-03-10 | H71406 | 2027-05-31 |
| PO-41482 | 3040 | 10 | 2026-03-10 | H70988 | 2026-12-31 |
| PO-41534 | 2040 | 40 | 2026-03-10 | Y512846 | 2027-07-31 |
| PO-41623 | 2026 | 50 | 2026-03-10 | J447102 | 2028-03-31 |
| PO-41631 | 3018 | 30 | 2026-03-10 | 634718 | 2027-08-31 |
| PO-41634 | 3025 | 30 | 2026-03-10 | D40277 | 2027-04-30 |
| PO-41641 | 4011 | 40 | 2026-03-10 | KR25301A | 2027-10-28 |
| PO-41647 | 7020 | 24 | 2026-03-10 |   |   |
| PO-41650 | 1045 | 150 | 2026-03-10 | 73K2533418 | 2030-09-30 |
| PO-41651 | 1056 | 12 | 2026-03-10 | 202548 | 2027-04-08 |
| PO-41656 | 5030 | 30 | 2026-03-10 |   |   |

## restock.py

[Open the file](inputs/restock.py) · Python code, 9 KB

```
#!/usr/bin/env python3
"""
restock.py - nightly station restock, central supply
Panorama Ambulance Service, Inc.

Usage (run from the folder that holds supply.db):

    python restock.py receive receipts_2026-03-09.csv
    python restock.py run --date 2026-03-09 --counts station_counts_2026-03-09.csv
    python restock.py onhand [item_no]

"run" reads the evening station counts, works out what each station needs to
get back to par, issues it from central supply and writes
    picklist_<date>.csv   what the night tech pulls
    shorts_<date>.csv     what we could not fill
    reorder_<date>.csv    items at or below reorder point, for Purchasing

Change history
  1.0  2017-08  R. Gibson   first version, replaced the Access database
  2.0  2020-04  R. Gibson   moved to SQLite, added issue packs
  2.1  2021-01  R. Gibson   last count wins when a station sends a recount
  2.2  2022-11  I. Walsh    CRIT flag on the pick list
  2.3  2024-02  I. Walsh    reorder file for Purchasing
  2.4  2025-06  I. Walsh    receipts kept in their own table
"""

import argparse
import csv
import sqlite3
import sys
from datetime import date, datetime

VERSION = "2.4"
DB_FILE = "supply.db"


def open_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def stop(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def write_csv(name, header, rows):
    with open(name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("  wrote %s (%d lines)" % (name, len(rows)))


def round_up(qty, pack):
    """Round qty up to a whole number of issue packs."""
    return -(-qty // pack) * pack


# ------------------------------------------------------------------ receive

def cmd_receive(args):
    conn = open_db()
    items = {r["item_no"] for r in conn.execute("SELECT item_no FROM items")}
    with open(args.file, newline="", encoding="utf-8-sig") as f:
        lines = list(csv.DictReader(f))

    for n, r in enumerate(lines, start=2):
        if r["item_no"] not in items:
            stop("line %d: item %s not on file, nothing loaded" % (n, r["item_no"]))
        if not r["qty"].isdigit() or int(r["qty"]) == 0:
            stop("line %d: bad quantity '%s', nothing loaded" % (n, r["qty"]))

    if conn.execute("SELECT 1 FROM receipt WHERE source_file = ? LIMIT 1",
                    (args.file,)).fetchone():
        stop("%s has already been loaded" % args.file)

    with conn:
        for r in lines:
            conn.execute(
                "INSERT INTO receipt (po_no, item_no, qty, rcv_date, source_file)"
                " VALUES (?,?,?,?,?)",
                (r["po_no"], r["item_no"], int(r["qty"]), r["rcv_date"], args.file))
            conn.execute(
                "UPDATE stock SET qty_on_hand = qty_on_hand + ? WHERE item_no = ?",
                (int(r["qty"]), r["item_no"]))
    print("%d receipt lines loaded from %s" % (len(lines), args.file))


# ---------------------------------------------------------------------- run

def load_counts(conn, filename, stations, items, par):
    """Return {(station_no, item_no): on_hand}. A later count replaces an earlier one."""
    counts = {}
    stamp = {}
    with open(filename, newline="", encoding="utf-8-sig") as f:
        for n, r in enumerate(csv.DictReader(f), start=2):
            key = (int(r["station_no"]), r["item_no"])
            if key[0] not in stations:
                print("  line %d: station %d not active, skipped" % (n, key[0]))
                continue
            if key[1] not in items:
                print("  line %d: item %s not active, skipped" % (n, key[1]))
                continue
            if key not in par:
                print("  line %d: item %s has no par at station %d, skipped"
                      % (n, key[1], key[0]))
                continue
            when = datetime.strptime(r["counted_at"], "%Y-%m-%d %H:%M")
            if key in stamp and when < stamp[key]:
                continue
            stamp[key] = when
            counts[key] = int(r["on_hand"])

    for st in sorted(stations):
        missing = [i for (s, i) in par if s == st and (s, i) not in counts]
        expected = [i for (s, i) in par if s == st]
        if len(missing) == len(expected):
            print("  NO COUNT from station %d %s - nothing will be issued to it"
                  % (st, stations[st]["name"]))
        else:
            for i in sorted(missing):
                print("  station %d did not count item %s - not issued" % (st, i))
    return counts


def cmd_run(args):
    run_date = datetime.strptime(args.date, "%Y-%m-%d").date()
    conn = open_db()
    if conn.execute("SELECT 1 FROM run_log WHERE run_date = ?",
                    (run_date.isoformat(),)).fetchone():
        stop("restock for %s has already been run" % run_date)

    print("Restock %s  run date %s" % (VERSION, run_date))
    stations = {r["station_no"]: r for r in conn.execute(
        "SELECT * FROM stations WHERE active = 'Y'")}
    items = {r["item_no"]: r for r in conn.execute(
        "SELECT * FROM items WHERE active = 'Y'")}
    par = {(r["station_no"], r["item_no"]): r for r in conn.execute("SELECT * FROM par")
           if r["station_no"] in stations and r["item_no"] in items}
    counts = load_counts(conn, args.counts, stations, items, par)
    stock = {r["item_no"]: r["qty_on_hand"] for r in conn.execute("SELECT * FROM stock")}

    picks, shorts = [], []
    for item_no in sorted(items):
        it = items[item_no]
        pack = it["issue_pack"]
        for st in sorted(stations):
            if (st, item_no) not in counts:
                continue
            p = par[(st, item_no)]
            have = counts[(st, item_no)]
            if have >= p["par_qty"]:
                continue
            need = round_up(p["par_qty"] - have, pack)
            give = min(need, stock[item_no] // pack * pack)
            if give > 0:
                stock[item_no] -= give
                picks.append((st, item_no, give, "CRIT" if have < p["min_qty"] else ""))
            if give < need:
                shorts.append((item_no, it["descr"], st, have, p["min_qty"],
                               p["par_qty"], need, give, need - give))

    with conn:
        for st, item_no, qty, flag in picks:
            conn.execute("INSERT INTO pick (run_date, station_no, item_no, qty)"
                         " VALUES (?,?,?,?)", (run_date.isoformat(), st, item_no, qty))
            conn.execute("UPDATE stock SET qty_on_hand = qty_on_hand - ? WHERE item_no = ?",
                         (qty, item_no))
        conn.execute("INSERT INTO run_log (run_date, run_at, version, pick_lines, units)"
                     " VALUES (?,?,?,?,?)",
                     (run_date.isoformat(), datetime.now().strftime("%Y-%m-%d %H:%M"),
                      VERSION, len(picks), sum(p[2] for p in picks)))

    d = run_date.isoformat()
    picks.sort(key=lambda p: (p[0], items[p[1]]["bin"], p[1]))
    write_csv("picklist_%s.csv" % d,
              ["station_no", "station_name", "bin", "item_no", "descr", "uom", "qty", "flag"],
              [(st, stations[st]["name"], items[i]["bin"], i, items[i]["descr"],
                items[i]["uom"], qty, flag) for st, i, qty, flag in picks])
    write_csv("shorts_%s.csv" % d,
              ["item_no", "descr", "station_no", "on_hand", "min_qty", "par_qty",
               "need", "issued", "short"], shorts)
    write_csv("reorder_%s.csv" % d,
              ["item_no", "descr", "uom", "on_hand", "reorder_pt", "order_qty"],
              [(i, items[i]["descr"], items[i]["uom"], stock[i],
                items[i]["reorder_pt"], items[i]["reorder_qty"])
               for i in sorted(items) if stock[i] <= items[i]["reorder_pt"]])
    print("Done. %d pick lines, %d units." % (len(picks), sum(p[2] for p in picks)))


# ------------------------------------------------------------------- onhand

def cmd_onhand(args):
    conn = open_db()
    sql = ("SELECT i.item_no, i.descr, i.uom, i.bin, s.qty_on_hand"
           " FROM items i JOIN stock s ON s.item_no = i.item_no")
    parms = ()
    if args.item_no:
        sql += " WHERE i.item_no = ?"
        parms = (args.item_no,)
    for r in conn.execute(sql + " ORDER BY i.item_no", parms):
        print("%-6s %-44s %-3s %-6s %6d" % tuple(r))


def main():
    ap = argparse.ArgumentParser(description="Central supply restock " + VERSION)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("receive", help="load a receipts file")
    p.add_argument("file")
    p.set_defaults(func=cmd_receive)
    p = sub.add_parser("run", help="nightly restock")
    p.add_argument("--date", default=date.today().isoformat())
    p.add_argument("--counts", required=True)
    p.set_defaults(func=cmd_run)
    p = sub.add_parser("onhand", help="list central supply stock")
    p.add_argument("item_no", nargs="?")
    p.set_defaults(func=cmd_onhand)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
```

## station\_counts\_2026-03-10.csv

[Open the file](inputs/station_counts_2026-03-10.csv) · CSV table, 25 KB

| station\_no | item\_no | on\_hand | counted\_by | counted\_at |
|---|---|---|---|---|
| 1 | 1010 | 8 | TLM | 2026-03-10 18:33 |
| 1 | 1015 | 8 | TLM | 2026-03-10 18:33 |
| 1 | 1021 | 7 | TLM | 2026-03-10 18:33 |
| 1 | 1022 | 9 | TLM | 2026-03-10 18:34 |
| 1 | 1023 | 10 | TLM | 2026-03-10 18:34 |
| 1 | 1024 | 8 | TLM | 2026-03-10 18:34 |
| 1 | 1030 | 5 | TLM | 2026-03-10 18:35 |
| 1 | 1031 | 8 | TLM | 2026-03-10 18:35 |
| 1 | 1032 | 6 | TLM | 2026-03-10 18:35 |
| 1 | 1040 | 52 | TLM | 2026-03-10 18:36 |
| 1 | 1041 | 26 | TLM | 2026-03-10 18:36 |
| 1 | 1045 | 41 | TLM | 2026-03-10 18:36 |
| 1 | 1046 | 8 | TLM | 2026-03-10 18:37 |
| 1 | 1050 | 20 | TLM | 2026-03-10 18:37 |
| 1 | 1055 | 8 | TLM | 2026-03-10 18:37 |
| 1 | 1056 | 6 | TLM | 2026-03-10 18:38 |
| 1 | 1060 | 6 | TLM | 2026-03-10 18:38 |
| 1 | 1070 | 8 | TLM | 2026-03-10 18:38 |
| 1 | 1071 | 10 | TLM | 2026-03-10 18:39 |
| 1 | 2010 | 23 | TLM | 2026-03-10 18:39 |
| 1 | 2011 | 21 | TLM | 2026-03-10 18:39 |
| 1 | 2012 | 80 | TLM | 2026-03-10 18:40 |
| 1 | 2013 | 85 | TLM | 2026-03-10 18:40 |
| 1 | 2014 | 33 | TLM | 2026-03-10 18:40 |
| 1 | 2015 | 20 | TLM | 2026-03-10 18:41 |
| 1 | 2020 | 92 | TLM | 2026-03-10 18:41 |
| 1 | 2025 | 45 | TLM | 2026-03-10 18:41 |
| 1 | 2026 | 18 | TLM | 2026-03-10 18:42 |
| 1 | 2030 | 61 | TLM | 2026-03-10 18:42 |
| 1 | 2040 | 32 | TLM | 2026-03-10 18:42 |
| 1 | 2041 | 23 | TLM | 2026-03-10 18:43 |
| 1 | 2045 | 12 | TLM | 2026-03-10 18:43 |
| 1 | 2050 | 116 | TLM | 2026-03-10 18:43 |
| 1 | 2060 | 6 | TLM | 2026-03-10 18:44 |
| 1 | 2061 | 6 | TLM | 2026-03-10 18:44 |
| 1 | 3010 | 11 | TLM | 2026-03-10 18:44 |
| 1 | 3015 | 48 | TLM | 2026-03-10 18:45 |
| 1 | 3018 | 12 | TLM | 2026-03-10 18:45 |
| 1 | 3020 | 8 | TLM | 2026-03-10 18:45 |
| 1 | 3025 | 12 | TLM | 2026-03-10 18:46 |
| 1 | 3030 | 6 | TLM | 2026-03-10 18:46 |
| 1 | 3035 | 10 | TLM | 2026-03-10 18:46 |
| 1 | 3040 | 9 | TLM | 2026-03-10 18:47 |
| 1 | 3041 | 13 | TLM | 2026-03-10 18:47 |
| 1 | 3045 | 4 | TLM | 2026-03-10 18:47 |
| 1 | 3046 | 14 | TLM | 2026-03-10 18:48 |
| 1 | 3050 | 21 | TLM | 2026-03-10 18:48 |
| 1 | 3055 | 7 | TLM | 2026-03-10 18:48 |
| 1 | 3060 | 18 | TLM | 2026-03-10 18:49 |
| 1 | 3065 | 8 | TLM | 2026-03-10 18:49 |
| 1 | 3070 | 0 | TLM | 2026-03-10 18:49 |
| 1 | 3071 | 15 | TLM | 2026-03-10 18:50 |
| 1 | 3075 | 7 | TLM | 2026-03-10 18:50 |
| 1 | 4010 | 116 | TLM | 2026-03-10 18:50 |
| 1 | 4011 | 12 | TLM | 2026-03-10 18:51 |
| 1 | 4015 | 10 | TLM | 2026-03-10 18:51 |
| 1 | 4016 | 5 | TLM | 2026-03-10 18:51 |
| 1 | 4020 | 11 | TLM | 2026-03-10 18:52 |
| 1 | 4030 | 1 | TLM | 2026-03-10 18:52 |

… (764 more rows in the original file)

## supply.db

[Open the file](inputs/supply.db) · SQLite database, 484 KB

**Table: items** (85 rows)

| item\_no | descr | uom | category | bin | issue\_pack | dated | reorder\_pt | reorder\_qty | active |
|---|---|---|---|---|---|---|---|---|---|
| 1010 | OPA airway kit, 6 sizes | KT | AIR | A01 | 1 | Y | 15 | 20 | Y |
| 1015 | NPA airway kit w/ lube | KT | AIR | A01 | 1 | Y | 15 | 20 | Y |
| 1021 | ET tube 6.5 cuffed | EA | AIR | A02 | 1 | Y | 15 | 20 | Y |
| 1022 | ET tube 7.0 cuffed | EA | AIR | A02 | 1 | Y | 19 | 20 | Y |
| 1023 | ET tube 7.5 cuffed | EA | AIR | A02 | 1 | Y | 19 | 20 | Y |
| 1024 | ET tube 8.0 cuffed | EA | AIR | A02 | 1 | Y | 15 | 20 | Y |
| 1030 | i-gel supraglottic size 3 | EA | AIR | A03 | 1 | Y | 13 | 12 | Y |
| 1031 | i-gel supraglottic size 4 | EA | AIR | A03 | 1 | Y | 15 | 12 | Y |
| 1032 | i-gel supraglottic size 5 | EA | AIR | A03 | 1 | Y | 13 | 12 | Y |
| 1040 | Nasal cannula adult 7 ft | EA | AIR | A04 | 5 | Y | 95 | 250 | Y |
| 1041 | Nasal cannula w/ EtCO2 adult | EA | AIR | A04 | 5 | Y | 65 | 100 | Y |
| 1045 | Non-rebreather mask adult | EA | AIR | A05 | 5 | Y | 75 | 150 | Y |
| 1046 | Non-rebreather mask pediatric | EA | AIR | A05 | 1 | Y | 15 | 30 | Y |
| 1050 | Nebulizer w/ T-piece | EA | AIR | A05 | 5 | Y | 40 | 50 | Y |
| 1055 | BVM resuscitator adult | EA | AIR | A06 | 1 | Y | 15 | 24 | Y |

… (70 more rows in the original file)

**Table: stations** (12 rows)

| station\_no | name | drive\_min | active |
|---|---|---|---|
| 1 | Truxtun Ave (HQ) | 4 | Y |
| 2 | Oildale | 14 | Y |
| 3 | Rosedale | 17 | Y |
| 4 | East Niles | 12 | Y |
| 5 | Lamont | 22 | Y |
| 6 | Arvin | 29 | Y |
| 7 | Shafter | 27 | Y |
| 8 | Wasco | 37 | Y |
| 9 | Delano | 41 | Y |
| 10 | McFarland | 35 | N |
| 11 | Tehachapi | 52 | Y |
| 12 | Taft | 48 | Y |

**Table: par** (981 rows)

| station\_no | item\_no | min\_qty | par\_qty |
|---|---|---|---|
| 1 | 1010 | 3 | 8 |
| 1 | 1015 | 3 | 8 |
| 1 | 1021 | 3 | 8 |
| 1 | 1022 | 4 | 10 |
| 1 | 1023 | 4 | 10 |
| 1 | 1024 | 3 | 8 |
| 1 | 1030 | 2 | 6 |
| 1 | 1031 | 3 | 8 |
| 1 | 1032 | 2 | 6 |
| 1 | 1040 | 20 | 50 |
| 1 | 1041 | 12 | 30 |
| 1 | 1045 | 16 | 40 |
| 1 | 1046 | 4 | 10 |
| 1 | 1050 | 8 | 20 |
| 1 | 1055 | 3 | 8 |

… (966 more rows in the original file)

**Table: stock** (85 rows)

| item\_no | qty\_on\_hand |
|---|---|
| 1010 | 0 |
| 1015 | 4 |
| 1021 | 8 |
| 1022 | 12 |
| 1023 | 23 |
| 1024 | 6 |
| 1030 | 10 |
| 1031 | 2 |
| 1032 | 8 |
| 1040 | 145 |
| 1041 | 100 |
| 1045 | 10 |
| 1046 | 31 |
| 1050 | 20 |
| 1055 | 18 |

… (70 more rows in the original file)

**Table: receipt** (228 rows)

| id | po\_no | item\_no | qty | rcv\_date | source\_file |
|---|---|---|---|---|---|
| 1 | PO-41181 | 6030 | 150 | 2026-02-12 | receipts\_2026-02-12.csv |
| 2 | PO-41182 | 1046 | 30 | 2026-02-16 | receipts\_2026-02-16.csv |
| 3 | PO-41184 | 2045 | 48 | 2026-02-16 | receipts\_2026-02-16.csv |
| 4 | PO-41186 | 7030 | 600 | 2026-02-16 | receipts\_2026-02-16.csv |
| 5 | PO-41188 | 7031 | 150 | 2026-02-16 | receipts\_2026-02-16.csv |
| 6 | PO-41190 | 2014 | 100 | 2026-02-16 | receipts\_2026-02-16.csv |
| 7 | PO-41193 | 2025 | 200 | 2026-02-16 | receipts\_2026-02-16.csv |
| 8 | PO-41195 | 2026 | 50 | 2026-02-16 | receipts\_2026-02-16.csv |
| 9 | PO-41198 | 2030 | 200 | 2026-02-16 | receipts\_2026-02-16.csv |
| 10 | PO-41199 | 3030 | 20 | 2026-02-16 | receipts\_2026-02-16.csv |
| 11 | PO-41201 | 5020 | 50 | 2026-02-16 | receipts\_2026-02-16.csv |
| 12 | PO-41204 | 1071 | 50 | 2026-02-16 | receipts\_2026-02-16.csv |
| 13 | PO-41205 | 2013 | 300 | 2026-02-16 | receipts\_2026-02-16.csv |
| 14 | PO-41209 | 3025 | 30 | 2026-02-16 | receipts\_2026-02-16.csv |
| 15 | PO-41210 | 3050 | 60 | 2026-02-16 | receipts\_2026-02-16.csv |

… (213 more rows in the original file)

**Table: pick** (7,663 rows)

| id | run\_date | station\_no | item\_no | qty |
|---|---|---|---|---|
| 1 | 2026-02-09 | 1 | 1010 | 1 |
| 2 | 2026-02-09 | 3 | 1010 | 1 |
| 3 | 2026-02-09 | 4 | 1010 | 1 |
| 4 | 2026-02-09 | 1 | 1015 | 1 |
| 5 | 2026-02-09 | 4 | 1015 | 1 |
| 6 | 2026-02-09 | 9 | 1015 | 1 |
| 7 | 2026-02-09 | 1 | 1021 | 2 |
| 8 | 2026-02-09 | 2 | 1021 | 2 |
| 9 | 2026-02-09 | 9 | 1021 | 1 |
| 10 | 2026-02-09 | 1 | 1022 | 2 |
| 11 | 2026-02-09 | 2 | 1022 | 1 |
| 12 | 2026-02-09 | 3 | 1022 | 1 |
| 13 | 2026-02-09 | 11 | 1022 | 1 |
| 14 | 2026-02-09 | 2 | 1023 | 2 |
| 15 | 2026-02-09 | 2 | 1024 | 1 |

… (7,648 more rows in the original file)

**Table: run\_log** (29 rows)

| run\_date | run\_at | version | pick\_lines | units |
|---|---|---|---|---|
| 2026-02-09 | 2026-02-09 20:29 | 2.4 | 390 | 1829 |
| 2026-02-10 | 2026-02-10 20:19 | 2.4 | 275 | 760 |
| 2026-02-11 | 2026-02-11 20:23 | 2.4 | 250 | 703 |
| 2026-02-12 | 2026-02-12 20:20 | 2.4 | 266 | 754 |
| 2026-02-13 | 2026-02-13 20:23 | 2.4 | 275 | 920 |
| 2026-02-14 | 2026-02-14 20:25 | 2.4 | 280 | 828 |
| 2026-02-15 | 2026-02-15 20:07 | 2.4 | 258 | 784 |
| 2026-02-16 | 2026-02-16 20:26 | 2.4 | 298 | 908 |
| 2026-02-17 | 2026-02-17 20:15 | 2.4 | 278 | 853 |
| 2026-02-18 | 2026-02-18 20:24 | 2.4 | 274 | 866 |
| 2026-02-19 | 2026-02-19 20:29 | 2.4 | 256 | 691 |
| 2026-02-20 | 2026-02-20 20:15 | 2.4 | 272 | 854 |
| 2026-02-21 | 2026-02-21 20:23 | 2.4 | 234 | 751 |
| 2026-02-22 | 2026-02-22 20:14 | 2.4 | 219 | 737 |
| 2026-02-23 | 2026-02-23 20:29 | 2.4 | 338 | 1064 |

… (14 more rows in the original file)
