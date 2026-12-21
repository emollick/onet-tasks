# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DH\_Loaner\_Pool.xlsx

[Open the file](output/DH_Loaner_Pool.xlsx) · Excel workbook, 564 KB

**Sheet: Start Here**

| Loaner Pool Checkout |   |
|---|---|
| How to use this workbook at the counter. White cells are for typing. Shaded cells fill in by themselves and are locked. |   |
| Check a device out |   |
| 1  Find a device | Dashboard shows what is available at each site right now. To get a tag, go to Inventory and filter Status to Available. |
| 2  Log the loan | On Checkout Log, go to the first empty row. Enter the next loan number, the asset tag, employee ID, cost center, ticket number, your name, accessories and the checked-out date. Due back fills in. |
| 3  Print the slip | On Loan Slip, pick the loan number and print. The borrower prints their name and signs. You sign Released by. If someone else has the file open, check the loan number before you print, because everyone sees the same slip. |
| If the tag is refused | The device is not in Inventory, or it is on loan, in repair or waiting for a wipe. Look up its Status on Inventory. |
| Extend a loan |   |
| Once only | Find the loan on Checkout Log and enter Y under Extended. Due back moves to the end of a second full loan period. Give the borrower the new date. |
| Take a device back |   |
| 1  Enter the date | On the same Checkout Log row, enter the Returned date. Put anything missing or damaged in Notes. Sign Returned to on the slip. |
| 2  If it is broken | On Inventory, change Service state to In repair. Change it back to In service when it is fixed. |
| Record a wipe |   |
| Wiped on | Laptops, tablets and smartphones show Needs wipe once they are back. After the wipe, enter the Wiped on date on the loan’s row (the blue cell). The device then shows Available. |
| Add or retire a device |   |
| Add | On Inventory, fill in the white cells of the first empty row. Enter the tag as DH- and five digits. Leave Condition blank until the audit. |
| Retire | First make sure the device is back and wiped. On Inventory, select the white cells in its row, columns A to I, and press Delete. Its old loans stay in the log and show Not in Inventory. |
| Good to know |   |
| Privacy | Identify borrowers by employee ID and cost center only. Do not type names, emails or phone numbers, including in Notes. |
| Pasting | The log refuses bad entries when you type them. It cannot stop a paste. After pasting, look at Check this row on Checkout Log, which should be empty. Paste values only. |
| Late loans | 1 to 3 days late is Reminder, 4 to 9 is Manager notice, 10 or more is Report to Security. Dashboard lists them, longest overdue first. |
| Settings | Loan days, wipes, sites, techs and holidays are lists on Settings, with spare lines. The as-of date there must be blank for daily use. Dashboard says so if it is fixed. |
| Protected cells | There is no password. Filters work while a sheet is protected. To sort, use Review &gt; Unprotect Sheet first, then protect it again. |
| Limits | Room for 300 devices and 1,500 loans. |
| © 2025 Gridwell Templates LLC. Equipment Checkout 4.2. Licensed for use within the purchasing organization. |   |

**Sheet: Dashboard**

|   |   |   |   |   |   |   |   | Dunstan &amp; Hale Building Supply - Loaner Pool |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   | As of March 16, 2026 (fixed on Settings) |   |   |   |   |   |   |   |
| Devices |   | Available |   |   | On loan |   | Overdue (part of on loan) |   |   | Needs wipe |   | In repair |   |   |   |
| 128 |   | 67 |   |   | 52 |   | 13 |   |   | 4 |   | 5 |   |   |   |
| Available right now, by device type and site |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Device type | All sites | Portland HQ | Scarborough DC | Bangor | Manchester |   |   |   |   |   |   |   |   |   |   |
| All types | 67 | 24 | 8 | 17 | 18 |   |   |   |   |   |   |   |   |   |   |
| Laptop | 17 | 5 | 2 | 6 | 4 |   |   |   |   |   |   |   |   |   |   |
| Tablet | 9 | 3 | 0 | 5 | 1 |   |   |   |   |   |   |   |   |   |   |
| Smartphone | 8 | 2 | 2 | 2 | 2 |   |   |   |   |   |   |   |   |   |   |
| Mobile hotspot | 11 | 6 | 0 | 2 | 3 |   |   |   |   |   |   |   |   |   |   |
| Projector | 4 | 0 | 0 | 0 | 4 |   |   |   |   |   |   |   |   |   |   |
| Speakerphone | 4 | 2 | 1 | 1 | 0 |   |   |   |   |   |   |   |   |   |   |
| Barcode scanner | 8 | 4 | 1 | 0 | 3 |   |   |   |   |   |   |   |   |   |   |
| Docking station | 6 | 2 | 2 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Overdue loans at each follow-up stage |   |   |   |   |   |   |   |
| By device type |   |   |   |   |   |   |   | Reminder (1 to 3 days) |   |   | Manager notice (4 to 9 days) |   | Report to Security (10 days or more) |   |   |
| Device type | Devices | Available | On loan | Overdue | Needs wipe | In repair |   | 3 |   |   | 6 |   | 4 |   |   |
| All device types | 128 | 67 | 52 | 13 | 4 | 5 |   |   |   |   |   |   |   |   |   |
| Laptop | 43 | 17 | 22 | 4 | 3 | 1 |   | Overdue loans, longest overdue first |   |   |   |   |   |   |   |
| Tablet | 15 | 9 | 3 | 0 | 1 | 2 |   | Loan no. | Asset tag | Device type | Site | Employee ID | Due back | Days late | Follow-up stage |
| Smartphone | 11 | 8 | 3 | 1 | 0 | 0 |   | L26-0143 | DH-20743 | Mobile hotspot | Scarborough DC | 169862 | 2026-02-26 | 18 | Report to Security |
| Mobile hotspot | 17 | 11 | 6 | 2 | 0 | 0 |   | L26-0091 | DH-20775 | Docking station | Scarborough DC | 105113 | 2026-03-02 | 14 | Report to Security |
| Projector | 8 | 4 | 2 | 2 | 0 | 2 |   | L26-0163 | DH-20604 | Speakerphone | Scarborough DC | 124869 | 2026-03-02 | 14 | Report to Security |
| Speakerphone | 9 | 4 | 5 | 3 | 0 | 0 |   | L26-0138 | DH-20563 | Laptop | Scarborough DC | 149660 | 2026-03-03 | 13 | Report to Security |
| Barcode scanner | 12 | 8 | 4 | 0 | 0 | 0 |   | L26-0153 | DH-20390 | Laptop | Scarborough DC | 211389 | 2026-03-09 | 7 | Manager notice |
| Docking station | 13 | 6 | 7 | 1 | 0 | 0 |   | L26-0178 | DH-20386 | Mobile hotspot | Portland HQ | 258341 | 2026-03-09 | 7 | Manager notice |
|   |   |   |   |   |   |   |   | L26-0184 | DH-20779 | Projector | Bangor | 155652 | 2026-03-09 | 7 | Manager notice |
|   |   |   |   |   |   |   |   | L26-0191 | DH-20510 | Projector | Portland HQ | 306525 | 2026-03-09 | 7 | Manager notice |
|   |   |   |   |   |   |   |   | L26-0158 | DH-20776 | Laptop | Portland HQ | 187725 | 2026-03-10 | 6 | Manager notice |
|   |   |   |   |   |   |   |   | L26-0188 | DH-20301 | Speakerphone | Manchester | 315362 | 2026-03-11 | 5 | Manager notice |
| By site |   |   |   |   |   |   |   | L26-0169 | DH-20683 | Laptop | Manchester | 173791 | 2026-03-13 | 3 | Reminder |
| Site | Devices | Available | On loan | Overdue | Needs wipe | In repair |   | L26-0172 | DH-20813 | Smartphone | Portland HQ | 150918 | 2026-03-13 | 3 | Reminder |
| All sites | 128 | 67 | 52 | 13 | 4 | 5 |   | L26-0203 | DH-20157 | Speakerphone | Scarborough DC | 160901 | 2026-03-13 | 3 | Reminder |
| Portland HQ | 52 | 24 | 23 | 4 | 2 | 3 |   |   |   |   |   |   |   |   |   |
| Scarborough DC | 25 | 8 | 17 | 6 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Bangor | 20 | 17 | 3 | 1 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Manchester | 31 | 18 | 9 | 2 | 2 | 2 |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Inventory**

| Inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per device. White cells are for typing. Shaded columns are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset tag | Make and model | Device type | Site | Serial number | Acquired | Warranty end | Condition | Service state | Status | Current borrower (employee ID) | Due back | Available no. | Available tag |
| DH-20135 | Dell WD19S | Docking station | Scarborough DC | 4LBBHS6 | 2022-08-30 | 2025-08-28 |   | In service | On loan | 243669 | 2026-04-15 |   | DH-20158 |
| DH-20138 | Dell Latitude 5430 | Laptop | Scarborough DC | 3FLPFTH | 2022-09-17 | 2025-09-17 |   | In service | On loan | 281964 | 2026-03-27 |   | DH-20178 |
| DH-20157 | Jabra Speak 750 | Speakerphone | Scarborough DC | N36XNK8H48Z | 2022-09-21 | 2023-09-21 |   | In service | On loan | 160901 | 2026-03-13 |   | DH-20213 |
| DH-20158 | Inseego MiFi X PRO 5G | Mobile hotspot | Portland HQ | VWRZNR54FK86 | 2022-09-06 | 2023-09-06 |   | In service | Available |   |   | 1 | DH-20214 |
| DH-20159 | Dell Latitude 5430 | Laptop | Scarborough DC | LG49NQV | 2022-10-01 | 2025-10-01 |   | In service | On loan | 239556 | 2026-03-26 |   | DH-20218 |
| DH-20178 | Dell WD22TB4 | Docking station | Portland HQ | S7BS2QR | 2022-10-23 | 2025-10-23 |   | In service | Available |   |   | 2 | DH-20225 |
| DH-20185 | Apple iPad 9th gen | Tablet | Portland HQ | MFYW69HMZF | 2022-10-27 | 2023-10-27 |   | In service | On loan | 168560 | 2026-03-27 |   | DH-20226 |
| DH-20186 | Zebra DS2278 | Barcode scanner | Manchester | SKHDBFJLR5Z6TZ | 2022-10-31 | 2025-10-28 |   | In service | On loan | 226292 | 2026-03-16 |   | DH-20233 |
| DH-20193 | Epson PowerLite L210W | Projector | Portland HQ | DWTKGJRQGD | 2022-10-31 | 2024-10-28 |   | In repair | In repair |   |   |   | DH-20234 |
| DH-20212 | Jabra Speak 750 | Speakerphone | Scarborough DC | 9VTJBJG4MC8 | 2022-11-21 | 2023-11-21 |   | In service | On loan | 313691 | 2026-03-19 |   | DH-20236 |
| DH-20213 | Zebra DS2278 | Barcode scanner | Portland HQ | KPRHGL2K69YT2R | 2022-11-14 | 2025-11-14 |   | In service | Available |   |   | 3 | DH-20246 |
| DH-20214 | Dell Latitude 5430 | Laptop | Portland HQ | MK42PP3 | 2022-11-17 | 2025-11-17 |   | In service | Available |   |   | 4 | DH-20248 |
| DH-20215 | Inseego MiFi X PRO 5G | Mobile hotspot | Scarborough DC | KJZJGGNLGD2K | 2022-12-12 | 2023-12-12 |   | In service | On loan | 270725 | 2026-03-23 |   | DH-20267 |
| DH-20218 | Inseego MiFi X PRO 5G | Mobile hotspot | Portland HQ | D59B43B2Z6YT | 2022-12-03 | 2023-12-03 |   | In service | Available |   |   | 5 | DH-20285 |
| DH-20225 | Dell Latitude 5430 | Laptop | Bangor | 5KHNLCN | 2022-12-12 | 2025-12-12 |   | In service | Available |   |   | 6 | DH-20293 |
| DH-20226 | Dell Latitude 5430 | Laptop | Portland HQ | WVVPKGL | 2023-01-10 | 2026-01-10 |   | In service | Available |   |   | 7 | DH-20300 |
| DH-20233 | Inseego MiFi X PRO 5G | Mobile hotspot | Bangor | BM6VQQFPRV7V | 2023-01-27 | 2024-01-27 |   | In service | Available |   |   | 8 | DH-20304 |
| DH-20234 | Apple iPhone SE 3rd gen | Smartphone | Manchester | QJKY5GFMCY | 2023-02-06 | 2024-02-06 |   | In service | Available |   |   | 9 | DH-20311 |
| DH-20236 | Epson PowerLite L210W | Projector | Manchester | N59PL7DL4P | 2023-01-14 | 2025-01-14 |   | In service | Available |   |   | 10 | DH-20318 |
| DH-20239 | Inseego MiFi X PRO 5G | Mobile hotspot | Scarborough DC | K5HK3RZD7PS7 | 2023-01-22 | 2024-01-22 |   | In service | On loan | 243647 | 2026-03-18 |   | DH-20325 |
| DH-20246 | Apple iPad 10th gen | Tablet | Bangor | TFTM2LG69W | 2023-01-29 | 2024-01-28 |   | In service | Available |   |   | 11 | DH-20344 |
| DH-20248 | Epson PowerLite L210W | Projector | Manchester | QQRK5TPT9F | 2023-03-12 | 2025-03-12 |   | In service | Available |   |   | 12 | DH-20354 |
| DH-20267 | Apple iPhone 13 | Smartphone | Manchester | 42P554859C | 2023-03-05 | 2024-03-05 |   | In service | Available |   |   | 13 | DH-20355 |
| DH-20270 | Inseego MiFi X PRO 5G | Mobile hotspot | Portland HQ | SJCQHJPJCVLC | 2023-03-06 | 2024-03-06 |   | In service | On loan | 185909 | 2026-03-17 |   | DH-20358 |
| DH-20271 | Apple iPhone SE 3rd gen | Smartphone | Manchester | 54V2GX66GV | 2023-03-25 | 2024-03-25 |   | In service | On loan | 123132 | 2026-03-23 |   | DH-20365 |
| DH-20278 | Dell Latitude 7440 | Laptop | Portland HQ | 8QNJD4C | 2023-04-11 | 2026-04-11 |   | In service | On loan | 244899 | 2026-03-16 |   | DH-20384 |
| DH-20285 | Apple iPhone 13 | Smartphone | Scarborough DC | 3KFXHMMHLS | 2023-04-19 | 2024-04-19 |   | In service | Available |   |   | 14 | DH-20420 |
| DH-20292 | Dell WD22TB4 | Docking station | Portland HQ | MPYQ2LK | 2023-04-16 | 2026-04-16 |   | In service | On loan | 310875 | 2026-03-23 |   | DH-20438 |
| DH-20293 | Dell WD22TB4 | Docking station | Bangor | ZGZX29G | 2023-04-20 | 2026-04-20 |   | In service | Available |   |   | 15 | DH-20441 |
| DH-20300 | Dell WD22TB4 | Docking station | Scarborough DC | YTGZ6WS | 2023-05-14 | 2026-05-14 |   | In service | Available |   |   | 16 | DH-20448 |
| DH-20301 | Jabra Speak 750 | Speakerphone | Manchester | BFXVY4WXKLD | 2023-05-21 | 2024-05-21 |   | In service | On loan | 315362 | 2026-03-11 |   | DH-20463 |
| DH-20303 | Dell Latitude 5440 | Laptop | Portland HQ | H75XLSM | 2023-05-24 | 2026-05-24 |   | In service | On loan | 150640 | 2026-03-18 |   | DH-20470 |
| DH-20304 | Dell Latitude 7440 | Laptop | Bangor | LZCQMQC | 2023-05-15 | 2026-05-15 |   | In service | Available |   |   | 17 | DH-20473 |
| DH-20311 | Apple iPad 10th gen | Tablet | Bangor | N5ZZM3VHZ2 | 2023-05-20 | 2024-05-20 |   | In service | Available |   |   | 18 | DH-20480 |
| DH-20318 | Epson PowerLite 1288 | Projector | Manchester | TRFXR8Y3R9 | 2023-06-22 | 2025-06-22 |   | In service | Available |   |   | 19 | DH-20482 |
| DH-20325 | Zebra DS2278 | Barcode scanner | Manchester | 3QMWSKZMWV649K | 2023-06-15 | 2026-06-15 |   | In service | Available |   |   | 20 | DH-20501 |
| DH-20344 | Apple iPad 10th gen | Tablet | Bangor | RQK8TT66YB | 2023-06-16 | 2024-06-16 |   | In service | Available |   |   | 21 | DH-20506 |
| DH-20351 | Dell WD19S | Docking station | Portland HQ | 3KNVR7Q | 2023-07-03 | 2026-07-03 |   | In service | On loan | 113239 | 2026-04-02 |   | DH-20511 |
| DH-20354 | Dell Latitude 5440 | Laptop | Manchester | SCM3V29 | 2023-07-09 | 2026-07-09 |   | In service | Available |   |   | 22 | DH-20513 |
| DH-20355 | Jabra Speak 750 | Speakerphone | Portland HQ | 46HCKQVZWVD | 2023-07-06 | 2024-07-06 |   | In service | Available |   |   | 23 | DH-20532 |
| DH-20358 | Dell Latitude 5440 | Laptop | Manchester | P4TPXQM | 2023-07-14 | 2026-07-14 |   | In service | Available |   |   | 24 | DH-20539 |
| DH-20365 | Dell WD19S | Docking station | Manchester | L559VVN | 2023-08-01 | 2026-08-01 |   | In service | Available |   |   | 25 | DH-20573 |
| DH-20384 | Zebra DS2278 | Barcode scanner | Portland HQ | 3ZQLTFJ895VTVJ | 2023-07-30 | 2026-07-28 |   | In service | Available |   |   | 26 | DH-20574 |
| DH-20385 | Apple iPad 10th gen | Tablet | Portland HQ | PBPBP2F3ZC | 2023-08-08 | 2024-08-08 |   | In service | On loan | 127637 | 2026-03-18 |   | DH-20593 |
| DH-20386 | Inseego MiFi X PRO 5G | Mobile hotspot | Portland HQ | 6L5FMVB2F58V | 2023-08-20 | 2024-08-20 |   | In service | On loan | 258341 | 2026-03-09 |   | DH-20596 |
| DH-20388 | Apple iPhone 13 | Smartphone | Scarborough DC | B2BTMGBGL9 | 2023-10-06 | 2024-10-06 |   | In service | On loan | 308001 | 2026-03-26 |   | DH-20607 |
| DH-20389 | Dell Latitude 7440 | Laptop | Portland HQ | 8ZS3XC5 | 2023-09-26 | 2026-09-26 |   | In repair | In repair |   |   |   | DH-20626 |
| DH-20390 | Dell Latitude 5440 | Laptop | Scarborough DC | PK9SZC2 | 2023-10-20 | 2026-10-20 |   | In service | On loan | 211389 | 2026-03-09 |   | DH-20653 |
| DH-20392 | Dell WD19S | Docking station | Portland HQ | 88S9TZ2 | 2023-10-19 | 2026-10-19 |   | In service | On loan | 152294 | 2026-04-06 |   | DH-20659 |
| DH-20399 | Dell WD22TB4 | Docking station | Bangor | KHQBCNL | 2023-10-27 | 2026-10-27 |   | In service | On loan | 104672 | 2026-04-13 |   | DH-20679 |
| DH-20400 | Dell Latitude 5440 | Laptop | Portland HQ | MYB7CTJ | 2023-10-14 | 2026-10-14 |   | In service | Needs wipe |   |   |   | DH-20682 |
| DH-20401 | Dell Latitude 5440 | Laptop | Portland HQ | LSP5SJ4 | 2023-11-08 | 2026-11-08 |   | In service | On loan | 123132 | 2026-03-25 |   | DH-20702 |
| DH-20420 | Dell Latitude 5440 | Laptop | Portland HQ | 6LGKG4D | 2023-11-20 | 2026-11-20 |   | In service | Available |   |   | 27 | DH-20721 |
| DH-20421 | Dell Latitude 5440 | Laptop | Scarborough DC | N2YLG3X | 2023-12-01 | 2026-12-01 |   | In service | On loan | 125386 | 2026-03-24 |   | DH-20742 |
| DH-20428 | Dell WD19S | Docking station | Scarborough DC | GNV92H3 | 2023-11-19 | 2026-11-19 |   | In service | On loan | 112570 | 2026-04-08 |   | DH-20745 |
| DH-20435 | Zebra DS2278 | Barcode scanner | Portland HQ | 6TXTG5WMLT9KYJ | 2023-12-07 | 2026-12-07 |   | In service | On loan | 147524 | 2026-04-03 |   | DH-20748 |
| DH-20438 | Apple iPad 10th gen | Tablet | Bangor | GBDMFZMBJ3 | 2023-12-11 | 2024-12-11 |   | In service | Available |   |   | 28 | DH-20756 |

… (243 more rows in the original file)

**Sheet: Checkout Log**

| Checkout Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per loan. White cells are for typing, shaded cells are calculated. Do not type names, emails or phone numbers of borrowers anywhere in this file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loan no. | Asset tag | Make and model | Device type | Employee ID | Cost center | Ticket number | Issued by | Accessories | Checked out | Extended (Y) | Due back | Returned | Wiped on | Notes | Days late |
| L26-0001 | DH-20420 | Dell Latitude 5440 | Laptop | 185909 | 3420 | REQ0481146 | Christopher Hill | charger, bag, mouse | 2026-01-02 |   | 2026-01-16 | 2026-01-19 | 2026-01-21 |   | 3 |
| L26-0002 | DH-20756 | Apple iPad 10th gen | Tablet | 132020 | 3305 | REQ0481156 | Tunde Miller | case | 2026-01-02 |   | 2026-01-16 | 2026-01-13 | 2026-01-15 |   | 0 |
| L26-0003 | DH-20271 | Apple iPhone SE 3rd gen | Smartphone | 135260 | 6030 | REQ0481204 | Emma Moretti | charger, case | 2026-01-02 |   | 2026-01-16 | 2026-01-15 | 2026-01-16 |   | 0 |
| L26-0004 | DH-20358 | Dell Latitude 5440 | Laptop | 126096 | 4455 | REQ0481241 | Emma Moretti | charger | 2026-01-05 | Y | 2026-02-02 | 2026-01-30 | 2026-02-06 |   | 0 |
| L26-0005 | DH-20572 | Dell Latitude 5450 | Laptop | 164785 | 3305 | REQ0481297 | Tunde Miller | charger, bag, mouse | 2026-01-05 |   | 2026-01-19 | 2026-02-17 | 2026-02-18 |   | 29 |
| L26-0006 | DH-20212 | Jabra Speak 750 | Speakerphone | 316330 | 7050 | REQ0481317 | Soo-ah Jensen | USB dongle | 2026-01-05 |   | 2026-01-08 | 2026-01-12 |   |   | 4 |
| L26-0007 | DH-20159 | Dell Latitude 5430 | Laptop | 160054 | 4015 | REQ0481346 | Soo-ah Jensen | charger, bag | 2026-01-05 |   | 2026-01-19 | 2026-01-22 | 2026-01-27 |   | 3 |
| L26-0008 | DH-20541 | Jabra Speak2 75 | Speakerphone | 209035 | 3420 | REQ0481388 | Christopher Hill | USB dongle | 2026-01-05 |   | 2026-01-08 | 2026-01-08 |   |   | 0 |
| L26-0009 | DH-20745 | Apple iPhone 13 | Smartphone | 294271 | 4455 | REQ0481421 | Gary Mejia | charger, case | 2026-01-05 |   | 2026-01-19 | 2026-01-19 | 2026-01-20 |   | 0 |
| L26-0010 | DH-20303 | Dell Latitude 5440 | Laptop | 312808 | 5200 | REQ0481431 | Christopher Hill | charger | 2026-01-06 |   | 2026-01-20 | 2026-01-19 | 2026-01-19 |   | 0 |
| L26-0011 | DH-20857 | Dell Latitude 5450 | Laptop | 166720 | 3420 | REQ0481467 | Emma Moretti | charger | 2026-01-06 |   | 2026-01-20 | 2026-01-19 | 2026-01-21 |   | 0 |
| L26-0012 | DH-20473 | Inseego MiFi X PRO 5G | Mobile hotspot | 135120 | 6030 | REQ0481497 | Gary Mejia | charger, pouch | 2026-01-06 |   | 2026-01-13 | 2026-01-13 |   |   | 0 |
| L26-0013 | DH-20421 | Dell Latitude 5440 | Laptop | 211389 | 6030 | REQ0481527 | Soo-ah Jensen | charger, bag, mouse | 2026-01-06 | Y | 2026-02-03 | 2026-02-02 | 2026-02-05 |   | 0 |
| L26-0014 | DH-20607 | Dell Latitude 5450 | Laptop | 160901 | 6030 | REQ0481551 | Christopher Hill | charger, bag, mouse | 2026-01-07 |   | 2026-01-21 | 2026-01-19 | 2026-01-22 |   | 0 |
| L26-0015 | DH-20318 | Epson PowerLite 1288 | Projector | 111749 | 5200 | REQ0481595 | Emma Moretti | HDMI, power cord, remote | 2026-01-07 |   | 2026-01-12 | 2026-01-12 |   |   | 0 |
| L26-0016 | DH-20178 | Dell WD22TB4 | Docking station | 266370 | 3420 | REQ0481611 | Tunde Miller | power brick | 2026-01-07 |   | 2026-02-06 | 2026-01-30 |   |   | 0 |
| L26-0017 | DH-20386 | Inseego MiFi X PRO 5G | Mobile hotspot | 310424 | 6030 | REQ0481662 | Christopher Hill | charger | 2026-01-07 |   | 2026-01-14 | 2026-01-14 |   |   | 0 |
| L26-0018 | DH-20510 | Epson PowerLite L210W | Projector | 108027 | 4120 | REQ0481695 | Tunde Miller | HDMI, power cord | 2026-01-07 |   | 2026-01-12 | 2026-01-12 |   |   | 0 |
| L26-0019 | DH-20779 | Epson PowerLite 1288 | Projector | 166720 | 3420 | REQ0481710 | Gary Mejia | HDMI, power cord | 2026-01-08 |   | 2026-01-12 | 2026-01-14 |   |   | 2 |
| L26-0020 | DH-20886 | Dell WD22TB4 | Docking station | 125386 | 4455 | REQ0481728 | Soo-ah Jensen | power brick | 2026-01-08 | Y | 2026-03-09 | 2026-03-04 |   |   | 0 |
| L26-0021 | DH-20185 | Apple iPad 9th gen | Tablet | 278381 | 7050 | REQ0481773 | Christopher Hill | case | 2026-01-08 |   | 2026-01-22 | 2026-01-20 | 2026-01-22 |   | 0 |
| L26-0022 | DH-20883 | Apple iPad Air M2 | Tablet | 187725 | 5200 | REQ0481789 | Emma Moretti | charger, case | 2026-01-08 |   | 2026-01-22 | 2026-01-26 | 2026-01-27 |   | 4 |
| L26-0023 | DH-20742 | Dell WD22TB4 | Docking station | 183339 | 3420 | REQ0481823 | Tunde Miller | power brick | 2026-01-09 |   | 2026-02-09 | 2026-03-02 |   | Returned at Bangor, sent back on the truck | 21 |
| L26-0024 | DH-20390 | Dell Latitude 5440 | Laptop | 270725 | 6115 | REQ0481845 | Soo-ah Jensen | charger, bag | 2026-01-09 |   | 2026-01-23 | 2026-01-20 | 2026-01-22 | Bag not returned | 0 |
| L26-0025 | DH-20401 | Dell Latitude 5440 | Laptop | 206954 | 6115 | REQ0481861 | Tunde Miller | charger, bag | 2026-01-09 |   | 2026-01-23 | 2026-01-21 | 2026-01-22 |   | 0 |
| L26-0026 | DH-20301 | Jabra Speak 750 | Speakerphone | 239556 | 7050 | REQ0481886 | Emma Moretti | USB dongle | 2026-01-12 |   | 2026-01-15 | 2026-01-20 |   |   | 5 |
| L26-0027 | DH-20186 | Zebra DS2278 | Barcode scanner | 195335 | 4120 | REQ0481907 | Emma Moretti | cradle | 2026-01-12 |   | 2026-02-11 | 2026-02-11 |   |   | 0 |
| L26-0028 | DH-20604 | Jabra Speak2 75 | Speakerphone | 185909 | 3420 | REQ0481965 | Soo-ah Jensen | USB dongle, pouch | 2026-01-12 | Y | 2026-01-19 | 2026-01-19 |   |   | 0 |
| L26-0029 | DH-20503 | Zebra DS2278 | Barcode scanner | 316777 | 4015 | REQ0482008 | Christopher Hill | cradle, USB cable | 2026-01-12 |   | 2026-02-11 | 2026-02-11 |   |   | 0 |
| L26-0030 | DH-20595 | Dell Latitude 5450 | Laptop | 282402 | 6115 | REQ0482059 | Soo-ah Jensen | charger, bag, mouse | 2026-01-12 |   | 2026-01-26 | 2026-01-23 | 2026-01-23 |   | 0 |
| L26-0031 | DH-20563 | Dell Latitude 5450 | Laptop | 239556 | 7050 | REQ0482073 | Soo-ah Jensen | charger, bag, mouse | 2026-01-12 |   | 2026-01-26 | 2026-01-29 | 2026-01-30 |   | 3 |
| L26-0032 | DH-20344 | Apple iPad 10th gen | Tablet | 209035 | 3420 | REQ0482096 | Gary Mejia | case | 2026-01-13 |   | 2026-01-27 | 2026-01-26 | 2026-01-26 |   | 0 |
| L26-0033 | DH-20645 | Dell Latitude 5450 | Laptop | 308001 | 4455 | REQ0482144 | Tunde Miller | charger, bag | 2026-01-13 |   | 2026-01-27 | 2026-02-09 | 2026-02-09 |   | 13 |
| L26-0034 | DH-20292 | Dell WD22TB4 | Docking station | 250181 | 3310 | REQ0482156 | Christopher Hill | power brick | 2026-01-13 |   | 2026-02-12 | 2026-02-06 |   |   | 0 |
| L26-0035 | DH-20463 | Dell Latitude 5440 | Laptop | 281964 | 6030 | REQ0482172 | Tunde Miller | charger, bag | 2026-01-13 |   | 2026-01-27 | 2026-01-26 | 2026-01-28 |   | 0 |
| L26-0036 | DH-20541 | Jabra Speak2 75 | Speakerphone | 123132 | 3310 | REQ0482211 | Christopher Hill | USB dongle, pouch | 2026-01-14 |   | 2026-01-19 | 2026-01-19 |   |   | 0 |
| L26-0037 | DH-20318 | Epson PowerLite 1288 | Projector | 294271 | 4455 | REQ0482269 | Emma Moretti | HDMI, power cord | 2026-01-14 |   | 2026-01-19 | 2026-01-19 |   |   | 0 |
| L26-0038 | DH-20837 | Dell Latitude 5450 | Laptop | 274193 | 3305 | REQ0482280 | Emma Moretti | charger, bag | 2026-01-15 |   | 2026-01-29 | 2026-01-29 | 2026-02-03 |   | 0 |
| L26-0039 | DH-20441 | Epson PowerLite L210W | Projector | 270725 | 6115 | REQ0482295 | Emma Moretti | HDMI, power cord, remote | 2026-01-15 |   | 2026-01-19 | 2026-01-23 |   |   | 4 |
| L26-0040 | DH-20593 | Dell Latitude 5450 | Laptop | 160183 | 6030 | REQ0482341 | Gary Mejia | charger, bag, mouse | 2026-01-15 | Y | 2026-02-12 | 2026-02-09 | 2026-02-09 |   | 0 |
| L26-0041 | DH-20748 | Inseego MiFi X PRO 5G | Mobile hotspot | 219154 | 4120 | REQ0482382 | Emma Moretti | charger, pouch | 2026-01-15 |   | 2026-01-22 | 2026-01-27 |   |   | 5 |
| L26-0042 | DH-20400 | Dell Latitude 5440 | Laptop | 310424 | 6030 | REQ0482412 | Tunde Miller | charger | 2026-01-16 |   | 2026-01-30 | 2026-01-29 | 2026-01-29 |   | 0 |
| L26-0043 | DH-20560 | Dell Latitude 5450 | Laptop | 226292 | 3305 | REQ0482422 | Emma Moretti | charger, bag, mouse | 2026-01-16 | Y | 2026-02-13 | 2026-02-13 | 2026-02-17 |   | 0 |
| L26-0044 | DH-20656 | Dell Latitude 5450 | Laptop | 230971 | 4015 | REQ0482444 | Christopher Hill | charger, bag | 2026-01-16 | Y | 2026-02-13 | 2026-02-11 | 2026-02-11 |   | 0 |
| L26-0045 | DH-20213 | Zebra DS2278 | Barcode scanner | 159650 | 7050 | REQ0482492 | Christopher Hill | cradle, USB cable | 2026-01-19 |   | 2026-02-18 | 2026-02-23 |   |   | 5 |
| L26-0046 | DH-20435 | Zebra DS2278 | Barcode scanner | 264021 | 6030 | REQ0482543 | Tunde Miller | cradle | 2026-01-19 |   | 2026-02-18 | 2026-02-09 |   |   | 0 |
| L26-0047 | DH-20882 | Dell Latitude 5450 | Laptop | 300280 | 7050 | REQ0482555 | Tunde Miller | charger | 2026-01-19 |   | 2026-02-02 | 2026-02-02 | 2026-02-02 |   | 0 |
| L26-0048 | DH-20271 | Apple iPhone SE 3rd gen | Smartphone | 149660 | 4120 | REQ0482599 | Emma Moretti | charger | 2026-01-19 |   | 2026-02-02 | 2026-02-02 | 2026-02-02 |   | 0 |
| L26-0049 | DH-20541 | Jabra Speak2 75 | Speakerphone | 226873 | 3420 | REQ0482627 | Christopher Hill | USB dongle, pouch | 2026-01-20 |   | 2026-01-23 | 2026-01-27 |   |   | 4 |
| L26-0050 | DH-20778 | Jabra Speak2 75 | Speakerphone | 195319 | 3310 | REQ0482670 | Gary Mejia | USB dongle | 2026-01-20 | Y | 2026-01-26 | 2026-01-26 |   |   | 0 |
| L26-0051 | DH-20226 | Dell Latitude 5430 | Laptop | 206954 | 6115 | REQ0482690 | Christopher Hill | charger, bag | 2026-01-20 |   | 2026-02-03 | 2026-02-02 | 2026-02-03 |   | 0 |
| L26-0052 | DH-20780 | Apple iPhone SE 3rd gen | Smartphone | 282402 | 6115 | REQ0482740 | Tunde Miller | charger, case | 2026-01-20 |   | 2026-02-03 | 2026-02-02 | 2026-02-03 |   | 0 |
| L26-0053 | DH-20214 | Dell Latitude 5430 | Laptop | 244899 | 3310 | REQ0482773 | Christopher Hill | charger | 2026-01-21 |   | 2026-02-04 | 2026-02-02 | 2026-02-04 |   | 0 |
| L26-0054 | DH-20659 | Dell Latitude 5450 | Laptop | 124869 | 4015 | REQ0482784 | Gary Mejia | charger, bag | 2026-01-21 |   | 2026-02-04 | 2026-02-02 | 2026-02-02 |   | 0 |
| L26-0055 | DH-20507 | Dell Latitude 7440 | Laptop | 170817 | 3305 | REQ0482813 | Christopher Hill | charger, bag, mouse | 2026-01-21 | Y | 2026-02-18 | 2026-02-17 | 2026-02-18 |   | 0 |
| L26-0056 | DH-20857 | Dell Latitude 5450 | Laptop | 244899 | 3310 | REQ0482861 | Emma Moretti | charger, bag, mouse | 2026-01-21 |   | 2026-02-04 | 2026-02-02 | 2026-02-04 |   | 0 |
| L26-0057 | DH-20420 | Dell Latitude 5440 | Laptop | 294271 | 4455 | REQ0482887 | Tunde Miller | charger, bag | 2026-01-21 | Y | 2026-02-18 | 2026-03-09 | 2026-03-16 |   | 19 |

… (1,443 more rows and more columns in the original file)

**Sheet: Loan Slip**

| Equipment loan slip |   |   |   |
|---|---|---|---|
| IT Service Desk, Loaner Pool  \|  loaners@dunstanhale.com |   |   |   |
| Loan no. | L26-0188 |   |   |
| Device |   |   |   |
| Asset tag | DH-20301 | Device type | Speakerphone |
| Make and model | Jabra Speak 750 | Serial number | BFXVY4WXKLD |
| Accessories | USB dongle, pouch |   |   |
| Loan |   |   |   |
| Employee ID | 315362 | Cost center | 4455 |
| Ticket | REQ0487187 | Issued by | Emma Moretti |
| Checked out | 2026-03-05 | Due back | 2026-03-11 |
| Terms |   |   |   |
| 1.  This device belongs to Dunstan &amp; Hale Building Supply and is lent to me for company work. |   |   |   |
| 2.  I will return it with its accessories to the IT Service Desk by the due date. I may ask for one extension before that date. |   |   |   |
| 3.  I will not lend it to anyone else, remove its asset tag or change its security settings. |   |   |   |
| 4.  If it is lost or stolen I will call the IT Service Desk the same day. |   |   |   |
| 5.  I understand that laptops, tablets and smartphones are wiped when they come back, and that I must save my files to the network before I return one. |   |   |   |
| Borrower name (print) |   |   |   |
| Borrower signature |   | Date |   |
| Released by |   | Date |   |
| Returned to |   | Date |   |

**Sheet: Settings**

| Settings |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| White cells are for typing. No formulas need changing. Fill each list from the top, without gaps. |   |   |   |   |   |   |   |   |
| Organization |   | Device type | Loan days | Wipe after return | Sites | Techs | Office holidays | Conditions |
| Organization name | Dunstan &amp; Hale Building Supply | Laptop | 14 | Yes | Portland HQ | Tunde Miller | 2026-01-01 | New |
| Department | IT Service Desk, Loaner Pool | Tablet | 14 | Yes | Scarborough DC | Christopher Hill | 2026-02-16 | Good |
| Contact email | loaners@dunstanhale.com | Smartphone | 14 | Yes | Bangor | Soo-ah Jensen | 2026-04-20 | Fair |
|   |   | Mobile hotspot | 7 | No | Manchester | Gary Mejia | 2026-05-25 | Needs repair |
| Dates |   | Projector | 3 | No |   | Emma Moretti | 2026-06-19 |   |
| As-of date (blank = today) | 2026-03-16 | Speakerphone | 3 | No |   |   | 2026-07-03 |   |
| As-of date in use | 2026-03-16 | Barcode scanner | 30 | No |   |   | 2026-09-07 |   |
|   |   | Docking station | 30 | No |   |   | 2026-11-26 |   |
|   |   |   |   |   |   |   | 2026-11-27 |   |
| Follow-up stage | Starts at days late |   |   |   |   |   | 2026-12-25 |   |
| Reminder | 1 |   |   |   |   |   | 2027-01-01 |   |
| Manager notice | 4 |   |   |   |   |   |   |   |
| Report to Security | 10 |   |   |   |   |   |   |   |
| Before you change a list |   |   |   |   |   |   |   |   |
| Loan days: a change applies to every loan of that type, including loans that are out now. |   |   |   |   |   |   |   |   |
| Wipe after return: if you turn it on, returned devices of that type show Needs wipe until a wipe is entered. |   |   |   |   |   |   |   |   |
| Device types and sites: if you rename one, change it on Inventory as well. |   |   |   |   |   |   |   |   |
| Holidays: add next year’s dates before loans start to fall due then. |   |   |   |   |   |   |   |   |
