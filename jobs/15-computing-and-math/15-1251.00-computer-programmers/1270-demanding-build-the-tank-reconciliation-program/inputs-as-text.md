# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-114\_tankrec\_specification.docx

[Open the file](inputs/TR-114_tankrec_specification.docx) · Word document, 39 KB

**Plateau Creek Oil Company**

**Program Specification TR-114: Tank Reconciliation (tankrec)**

| Item      | Detail                                        |
|-----------|-----------------------------------------------|
| Owner     | Marvin Gonzales, Fuel Compliance Manager      |
| Issued by | Debra George, Director of Information Systems |
| Version   | 1.2, June 29, 2026                            |
| Replaces  | Excel tank sheets, retired March 31, 2026     |

#### 1. Purpose

The program keeps the daily and monthly inventory record for the 29 underground tanks at our nine sites. For every tank it compares what should be there with what the tank console says is there. It stores the history so that any tank and any day can be looked up later. The record is used by Fuel Compliance for release detection and by Accounting for inventory.

#### 2. Where it runs

- Python 3.11 or later on the office Windows server. Standard library and openpyxl only.

- History is held in one SQLite database file.

- It runs each night from Task Scheduler with nobody watching. It must write a log and end with exit code 0 only when the run was good.

#### 3. Input files

Interface files are delivered to one folder. April through June 2026 are supplied now. Later files will have the same layouts and similar names, such as pump_totals_202607.csv. Files can arrive late, more than once, or in any order.

| File                    | Contents                                                                                                                                                                                                                               |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| atg_polls\_\*.zip       | One text capture per site per night of the console in-tank inventory report (I201) and delivery report (I202). A complete capture ends with a POLL COMPLETE line. The delivery report repeats the last three deliveries for each tank. |
| pump_totals\_\*.csv     | Meter totalizer for each nozzle grade at each dispenser, read nightly by the store controller. Gallons and tenths. The totalizer turns over at 1,000,000.                                                                              |
| bol_lines\_\*.csv       | Bills of lading, one line per product, keyed by the office. load_dt is when the truck left the rack. entered is when the office keyed it. The time of the drop is not recorded.                                                        |
| site_tank_master.xlsx   | Sites, tanks and dispensers.                                                                                                                                                                                                           |
| tank_charts.csv         | Manufacturer’s chart for each tank: gallons at each inch of product height.                                                                                                                                                            |
| service_log_2026Q2.xlsx | Technicians’ tickets. Free text. The program is not expected to read it. Entries that affect inventory are to be put in as described in section 5.                                                                                     |

On the console report, VOLUME is gallons in the tank as it stands, not counting water. TC VOLUME is the same fuel at 60 °F. ULLAGE is the room left to full. HEIGHT and WATER are inches. TEMP is °F.

Rack codes: GJ is Grand Junction, SLC is Salt Lake City.

#### 4. Processing rules

| Rule                 | Requirement                                                                                                                                                                                                                                                     |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.1 Business day     | Midnight to midnight, local time. A poll taken before 1:00 AM belongs to the day before. If a day has more than one poll, the last complete one is used.                                                                                                        |
| 4.2 Month            | Opens with the reading at the end of the last day of the month before. Closes with the reading at the end of the last day.                                                                                                                                      |
| 4.3 Units            | All quantities in the reconciliation are in gallons at 60 °F.                                                                                                                                                                                                   |
| 4.4 Receipts         | The quantity comes from the bill of lading, never from the console’s delivery report, which also has sales running through it. A higher rev replaces a lower one. VOID lines are ignored. A receipt counts on the day, and in the tank, where the fuel went in. |
| 4.5 Sales            | Difference between successive totalizer readings, charged to the tank or tanks the fuel came from.                                                                                                                                                              |
| 4.6 Missing readings | If a poll or a totalizer reading is missing, the activity is carried to the next good reading. Nothing is estimated. The gap is reported.                                                                                                                       |
| 4.7 Other movements  | Meter-test product put back in a tank, and tank-to-tank transfers, are shown in their own column.                                                                                                                                                               |
| 4.8 Variance         | Book = opening + receipts - sales + other. Variance = physical - book. A shortage is negative.                                                                                                                                                                  |
| 4.9 Monthly test     | Each tank is tested each month against the federal standard for inventory control, 40 CFR 280.43(a). The report shows the limit and Pass or Fail.                                                                                                               |

#### 5. Corrections

When a source record is shown to be wrong, or an event is known only from a service ticket, the correction is entered as data. Source files are not edited and the program is not changed. Each correction carries the original value where there is one, the corrected value, the reason, the evidence, who entered it and when. Any figure that depends on a correction is marked on the report.

#### 6. Closing a month

Mr. Gonzales closes a month after review. The figures of a closed month do not change after that, whatever is loaded later. If later data would have changed a closed month, the next report says so and gives the difference for each tank affected.

#### 7. Commands

| Command                                       | Action                                                 |
|-----------------------------------------------|--------------------------------------------------------|
| python tankrec.py load FOLDER                 | Loads every interface file found in FOLDER.            |
| python tankrec.py report YYYY-MM --out FOLDER | Writes tankrec_YYYY-MM.xlsx.                           |
| python tankrec.py close YYYY-MM               | Closes the month.                                      |
| python tankrec.py show SITE TANK FROM TO      | Lists the daily record for one tank between two dates. |

Every command accepts --db PATH for the database file. Without it the program uses tankrec.db in its own folder.

#### 8. Monthly workbook

| Sheet      | Contents                                                                                                                                                                                 |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Summary    | One row for each tank, or for tanks that are reconciled together: site, tank, product, opening, receipts, sales, other, book, physical, variance, limit, result, corrected (Y or blank). |
| Daily      | The same quantities for every tank and day of the month.                                                                                                                                 |
| Exceptions | Gaps, records not used, records that could not be matched, and corrections applied, each with enough detail to find the source record.                                                   |

## atg\_polls\_2026Q2.zip

[Open the file](inputs/atg_polls_2026Q2.zip) · ZIP archive, 741 KB

```
S01_20260331.txt  (895 bytes)
S02_20260331.txt  (882 bytes)
S03_20260331.txt  (1,326 bytes)
S04_20260331.txt  (884 bytes)
S05_20260331.txt  (1,094 bytes)
S06_20260331.txt  (878 bytes)
S07_20260331.txt  (890 bytes)
S08_20260331.txt  (904 bytes)
S09_20260331.txt  (679 bytes)
S01_20260401.txt  (1,074 bytes)
S02_20260401.txt  (882 bytes)
S03_20260401.txt  (1,505 bytes)
S04_20260401.txt  (1,063 bytes)
S05_20260401.txt  (1,273 bytes)
S06_20260401.txt  (1,057 bytes)
S07_20260401.txt  (890 bytes)
S08_20260401.txt  (904 bytes)
S09_20260401.txt  (679 bytes)
S01_20260402.txt  (1,469 bytes)
S02_20260402.txt  (1,061 bytes)
S03_20260402.txt  (1,684 bytes)
S04_20260402.txt  (1,279 bytes)
S05_20260402.txt  (1,273 bytes)
S06_20260402.txt  (1,452 bytes)
S07_20260402.txt  (1,427 bytes)
S08_20260402.txt  (904 bytes)
S09_20260402.txt  (679 bytes)
S01_20260403.txt  (1,685 bytes)
S02_20260403.txt  (1,851 bytes)
S03_20260403.txt  (2,690 bytes)
S04_20260403.txt  (1,853 bytes)
S05_20260403.txt  (1,884 bytes)
S06_20260403.txt  (1,631 bytes)
S07_20260403.txt  (1,643 bytes)
S08_20260403.txt  (1,262 bytes)
S09_20260403.txt  (679 bytes)
S01_20260404.txt  (1,864 bytes)
S02_20260404.txt  (2,067 bytes)
S03_20260404.txt  (2,690 bytes)
S04_20260404.txt  (1,853 bytes)
S05_20260404.txt  (1,884 bytes)
S06_20260404.txt  (1,847 bytes)
S07_20260404.txt  (1,859 bytes)
S08_20260404.txt  (1,262 bytes)
S09_20260404.txt  (858 bytes)
S01_20260405.txt  (2,080 bytes)
S02_20260405.txt  (2,067 bytes)
S03_20260405.txt  (3,338 bytes)
S04_20260405.txt  (1,853 bytes)
S05_20260405.txt  (2,279 bytes)
S06_20260405.txt  (1,847 bytes)
S07_20260405.txt  (2,291 bytes)
S08_20260405.txt  (1,262 bytes)
S09_20260405.txt  (858 bytes)
S01_20260406.txt  (2,080 bytes)
S02_20260406.txt  (2,067 bytes)
S03_20260406.txt  (3,338 bytes)
S04_20260406.txt  (1,853 bytes)
S05_20260406.txt  (2,279 bytes)
S06_20260406.txt  (1,847 bytes)
S07_20260406.txt  (2,507 bytes)
S08_20260406.txt  (1,262 bytes)
S09_20260406.txt  (858 bytes)
S01_20260407.txt  (2,080 bytes)
S02_20260407.txt  (2,067 bytes)
S03_20260407.txt  (3,554 bytes)
S04_20260407.txt  (1,853 bytes)
S05_20260407.txt  (2,458 bytes)
S06_20260407.txt  (2,063 bytes)
S07_20260407.txt  (2,507 bytes)
S08_20260407.txt  (1,478 bytes)
S09_20260407.txt  (858 bytes)
S01_20260408.txt  (2,080 bytes)
S02_20260408.txt  (2,283 bytes)
S03_20260408.txt  (3,733 bytes)
S04_20260408.txt  (2,285 bytes)
S05_20260408.txt  (2,674 bytes)
S06_20260408.txt  (2,063 bytes)
S07_20260408.txt  (2,507 bytes)
S08_20260408.txt  (1,478 bytes)
S09_20260408.txt  (858 bytes)
S01_20260409.txt  (2,512 bytes)
S02_20260409.txt  (2,499 bytes)
S03_20260409.txt  (3,733 bytes)
S04_20260409.txt  (2,285 bytes)
S06_20260409.txt  (2,279 bytes)
S07_20260409.txt  (2,507 bytes)
S08_20260409.txt  (1,478 bytes)
S09_20260409.txt  (1,253 bytes)
S01_20260410.txt  (2,512 bytes)
S02_20260410.txt  (2,499 bytes)
S03_20260410.txt  (3,733 bytes)
S04_20260410.txt  (2,285 bytes)
S05_20260410.txt  (2,674 bytes)
S06_20260410.txt  (2,279 bytes)
S07_20260410.txt  (2,723 bytes)
S08_20260410.txt  (1,478 bytes)
S09_20260410.txt  (1,253 bytes)
S01_20260411.txt  (2,512 bytes)
S02_20260411.txt  (2,499 bytes)
S03_20260411.txt  (3,733 bytes)
S04_20260411.txt  (2,285 bytes)
S05_20260411.txt  (2,674 bytes)
S06_20260411.txt  (2,495 bytes)
S07_20260411.txt  (2,723 bytes)
S08_20260411.txt  (2,305 bytes)
S09_20260411.txt  (1,253 bytes)
S01_20260412.txt  (2,512 bytes)
S02_20260412.txt  (2,715 bytes)
S03_20260412.txt  (3,949 bytes)
S04_20260412.txt  (2,285 bytes)
S05_20260412.txt  (2,674 bytes)
S06_20260412.txt  (2,495 bytes)
S07_20260412.txt  (2,723 bytes)
S08_20260412.txt  (2,305 bytes)
S09_20260412.txt  (1,253 bytes)
S01_20260413.txt  (2,512 bytes)
S02_20260413.txt  (2,715 bytes)
S03_20260413.txt  (3,949 bytes)
S04_20260413.txt  (2,717 bytes)
S05_20260413.txt  (2,890 bytes)
S06_20260413.txt  (2,495 bytes)
S07_20260413.txt  (2,723 bytes)
S08_20260413.txt  (2,305 bytes)
S09_20260413.txt  (1,469 bytes)
S01_20260414.txt  (2,728 bytes)
S02_20260414.txt  (2,715 bytes)
S03_20260414.txt  (3,949 bytes)
S04_20260414.txt  (2,717 bytes)
S05_20260414.txt  (2,890 bytes)
S06_20260414.txt  (2,495 bytes)
S07_20260414.txt  (2,723 bytes)
S08_20260414.txt  (2,305 bytes)
S09_20260414.txt  (1,469 bytes)
S01_20260415.txt  (2,728 bytes)
S02_20260415.txt  (2,715 bytes)
S03_20260415.txt  (3,949 bytes)
S04_20260415.txt  (2,717 bytes)
S05_20260415.txt  (3,106 bytes)
S06_20260415.txt  (2,711 bytes)
S07_20260415.txt  (2,723 bytes)
S08_20260415.txt  (2,305 bytes)
S09_20260415.txt  (1,469 bytes)
S01_20260416.txt  (2,728 bytes)
S02_20260416.txt  (2,715 bytes)
S03_20260416.txt  (3,949 bytes)
S04_20260416.txt  (2,717 bytes)
S05_20260416.txt  (3,106 bytes)
S06_20260416.txt  (2,711 bytes)
S07_20260416.txt  (2,723 bytes)
S08_20260416.txt  (2,305 bytes)
S09_20260416.txt  (1,469 bytes)
S01_20260417.txt  (2,728 bytes)
S02_20260417.txt  (2,715 bytes)
S03_20260417.txt  (3,949 bytes)
S04_20260417.txt  (2,717 bytes)
S05_20260417.txt  (3,106 bytes)
S06_20260417.txt  (2,711 bytes)
S07_20260417.txt  (2,723 bytes)
S08_20260417.txt  (2,305 bytes)
S09_20260417.txt  (1,469 bytes)
S01_20260418.txt  (2,728 bytes)
S02_20260418.txt  (2,715 bytes)
S03_20260418.txt  (3,949 bytes)
S04_20260418.txt  (2,717 bytes)
S05_20260418.txt  (3,106 bytes)
S06_20260418.txt  (2,711 bytes)
S07_20260418.txt  (2,723 bytes)
S08_20260418.txt  (2,305 bytes)
S09_20260418.txt  (1,469 bytes)
S01_20260419.txt  (2,728 bytes)
S02_20260419.txt  (2,715 bytes)
S03_20260419.txt  (3,949 bytes)
S04_20260419.txt  (2,717 bytes)
S05_20260419.txt  (3,322 bytes)
S06_20260419.txt  (2,711 bytes)
S07_20260419.txt  (2,723 bytes)
S08_20260419.txt  (2,305 bytes)
S09_20260419.txt  (1,469 bytes)
S01_20260420.txt  (2,728 bytes)
S02_20260420.txt  (2,715 bytes)
S03_20260420.txt  (3,949 bytes)
S04_20260420.txt  (2,717 bytes)
S05_20260420.txt  (3,322 bytes)
S06_20260420.txt  (2,711 bytes)
S07_20260420.txt  (2,723 bytes)
S08_20260420.txt  (2,305 bytes)
S09_20260420.txt  (1,469 bytes)
S01_20260421.txt  (2,728 bytes)
S02_20260421.txt  (2,715 bytes)
S03_20260421.txt  (4,165 bytes)
S04_20260421.txt  (2,717 bytes)
S05_20260421.txt  (3,538 bytes)
S06_20260421.txt  (2,711 bytes)
S07_20260421.txt  (2,723 bytes)
S08_20260421.txt  (2,305 bytes)
S01_20260422.txt  (2,728 bytes)
S02_20260422.txt  (2,715 bytes)
S03_20260422.txt  (4,165 bytes)
S04_20260422.txt  (2,717 bytes)
S05_20260422.txt  (3,538 bytes)
S06_20260422.txt  (2,711 bytes)
S07_20260422.txt  (2,723 bytes)
S08_20260422.txt  (2,305 bytes)
S09_20260422.txt  (1,685 bytes)
S01_20260423.txt  (2,728 bytes)
S02_20260423.txt  (2,715 bytes)
S03_20260423.txt  (4,165 bytes)
S04_20260423.txt  (2,717 bytes)
S05_20260423.txt  (3,538 bytes)
S06_20260423.txt  (2,711 bytes)
S07_20260423.txt  (2,723 bytes)
S08_20260423.txt  (2,305 bytes)
S09_20260423.txt  (1,685 bytes)
S01_20260424.txt  (2,728 bytes)
S02_20260424.txt  (2,715 bytes)
S03_20260424.txt  (4,165 bytes)
S04_20260424.txt  (2,717 bytes)
S05_20260424.txt  (3,538 bytes)
S06_20260424.txt  (2,711 bytes)
S07_20260424.txt  (2,723 bytes)
S08_20260424.txt  (2,305 bytes)
S09_20260424.txt  (1,685 bytes)
S01_20260425.txt  (2,728 bytes)
S02_20260425.txt  (2,715 bytes)
S03_20260425.txt  (4,165 bytes)
S04_20260425.txt  (2,717 bytes)
S05_20260425.txt  (3,538 bytes)
S06_20260425.txt  (2,711 bytes)
S07_20260425.txt  (2,723 bytes)
S08_20260425.txt  (2,305 bytes)
S09_20260425.txt  (1,685 bytes)
S01_20260426.txt  (2,728 bytes)
S02_20260426.txt  (2,715 bytes)
S03_20260426.txt  (4,165 bytes)
S04_20260426.txt  (2,717 bytes)
S05_20260426.txt  (3,538 bytes)
S06_20260426.txt  (2,711 bytes)
S07_20260426.txt  (348 bytes)
S07_20260426_R.txt  (2,723 bytes)
S08_20260426.txt  (2,305 bytes)
S09_20260426.txt  (1,685 bytes)
S01_20260427.txt  (2,728 bytes)
S02_20260427.txt  (2,715 bytes)
S03_20260427.txt  (4,165 bytes)
S04_20260427.txt  (2,717 bytes)
S05_20260427.txt  (3,538 bytes)
S06_20260427.txt  (2,711 bytes)
S07_20260427.txt  (2,723 bytes)
S08_20260427.txt  (2,305 bytes)
S09_20260427.txt  (1,685 bytes)

… (the rest is in the original file)
```

## bol\_lines\_2026Q2.csv

[Open the file](inputs/bol_lines_2026Q2.csv) · CSV table, 89 KB

| bol\_no | rev | load\_dt | rack | site | product | gross\_gal | temp\_f | api | net\_gal\_60 | truck | driver | entered | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GJ441246 | 0 | 04/01/2026 05:29 | GJ | 01 | E10 85 OCT | 3308 | 53.3 | 58.0 | 3323 | T-21 | KV | 04/02/2026 |   |
| GJ441263 | 0 | 04/01/2026 05:30 | GJ | 03 | E10 85 OCT | 6196 | 53.1 | 58.4 | 6225 | T-22 | BT | 04/02/2026 |   |
| GJ441281 | 0 | 04/01/2026 05:58 | GJ | 04 | E10 85 OCT | 4296 | 57.3 | 57.7 | 4304 | T-22 | BT | 04/02/2026 |   |
| GJ441306 | 0 | 04/01/2026 12:30 | GJ | 05 | E10 85 OCT | 4505 | 58.8 | 58.0 | 4509 | T-21 | KV | 04/02/2026 |   |
| GJ441338 | 0 | 04/01/2026 06:05 | GJ | 06 | E10 85 OCT | 3493 | 59.7 | 59.4 | 3494 | T-17 | DLS | 04/02/2026 |   |
| GJ441357 | 0 | 04/02/2026 05:37 | GJ | 02 | E10 85 OCT | 5894 | 57.6 | 58.3 | 5904 | T-17 | DLS | 04/03/2026 |   |
| GJ441390 | 0 | 04/02/2026 07:20 | GJ | 07 | E10 85 OCT | 7798 | 57.8 | 59.3 | 7810 | T-14 | JM | 04/03/2026 |   |
| GJ441394 | 0 | 04/02/2026 07:35 | GJ | 07 | E10 91 OCT | 4008 | 55.7 | 58.4 | 4020 | T-14 | JM | 04/03/2026 |   |
| GJ441394 | 0 | 04/02/2026 07:35 | GJ | 07 | ULSD #2 CLEAR | 4612 | 56.6 | 36.9 | 4619 | T-14 | JM | 04/03/2026 |   |
| SLC90817736 | 0 | 04/01/2026 20:09 | SLC | 01 | E10 85 OCT | 4193 | 54.5 | 58.6 | 4209 | T-12 | RH | 04/03/2026 |   |
| SLC90817736 | 0 | 04/01/2026 20:09 | SLC | 01 | ULSD #2 CLEAR | 4396 | 54.0 | 37.2 | 4408 | T-12 | RH | 04/03/2026 |   |
| SLC90817772 | 0 | 04/01/2026 21:01 | SLC | 03 | E10 91 OCT | 3891 | 53.6 | 57.8 | 3908 | T-17 | DLS | 04/03/2026 |   |
| SLC90817792 | 0 | 04/01/2026 21:14 | SLC | 04 | E10 85 OCT | 3701 | 53.8 | 59.3 | 3717 | T-14 | JM | 04/03/2026 |   |
| GJ441369 | 0 | 04/02/2026 16:19 | GJ | 06 | E10 85 OCT | 2593 | 53.5 | 57.5 | 2605 | T-17 | DLS | 04/06/2026 |   |
| GJ441369 | 0 | 04/02/2026 16:19 | GJ | 06 | ULSD #2 CLEAR | 5004 | 54.0 | 36.6 | 5018 | T-17 | DLS | 04/06/2026 |   |
| GJ441420 | 0 | 04/03/2026 06:09 | GJ | 01 | E10 85 OCT | 4294 | 56.6 | 57.9 | 4304 | T-22 | BT | 04/06/2026 |   |
| GJ441439 | 0 | 04/03/2026 05:37 | GJ | 02 | E10 85 OCT | 3094 | 56.2 | 58.1 | 3102 | T-14 | JM | 04/06/2026 |   |
| GJ441439 | 0 | 04/03/2026 05:37 | GJ | 02 | E10 91 OCT | 2906 | 55.6 | 58.6 | 2915 | T-14 | JM | 04/06/2026 |   |
| GJ441439 | 0 | 04/03/2026 05:37 | GJ | 02 | ULSD #2 CLEAR | 2592 | 57.8 | 37.7 | 2595 | T-14 | JM | 04/06/2026 |   |
| GJ441464 | 0 | 04/03/2026 07:12 | GJ | 02 | ULSD #2 CLEAR | 2201 | 58.7 | 36.8 | 2202 | T-14 | JM | 04/06/2026 |   |
| GJ441486 | 0 | 04/03/2026 07:16 | GJ | 03 | E10 85 OCT | 8507 | 55.4 | 58.5 | 8534 | T-17 | DLS | 04/06/2026 |   |
| GJ441499 | 0 | 04/03/2026 08:16 | GJ | 03 | ULSD #2 CLEAR | 8513 | 55.5 | 36.9 | 8531 | T-14 | JM | 04/06/2026 |   |
| GJ441502 | 0 | 04/03/2026 08:02 | GJ | 03 | ULSD #2 CLEAR | 8401 | 60.6 | 37.1 | 8399 | T-17 | DLS | 04/06/2026 |   |
| GJ441509 | 0 | 04/03/2026 03:39 | GJ | 04 | E10 85 OCT | 3711 | 57.9 | 58.3 | 3716 | T-21 | KV | 04/06/2026 |   |
| GJ441509 | 0 | 04/03/2026 03:39 | GJ | 04 | E10 91 OCT | 3703 | 57.6 | 59.2 | 3709 | T-21 | KV | 04/06/2026 |   |
| GJ441534 | 0 | 04/03/2026 04:51 | GJ | 04 | ULSD #2 CLEAR | 4704 | 53.5 | 37.2 | 4718 | T-17 | DLS | 04/06/2026 |   |
| GJ441563 | 0 | 04/03/2026 06:06 | GJ | 05 | E10 85 OCT | 5713 | 60.5 | 57.6 | 5711 | T-21 | KV | 04/06/2026 |   |
| GJ441563 | 0 | 04/03/2026 06:06 | GJ | 05 | ULSD #2 CLEAR | 2902 | 59.1 | 37.4 | 2903 | T-21 | KV | 04/06/2026 |   |
| GJ441600 | 0 | 04/03/2026 07:52 | GJ | 05 | ULSD #2 CLEAR | 1707 | 57.1 | 37.1 | 1709 | T-21 | KV | 04/06/2026 |   |
| GJ441638 | 0 | 04/03/2026 05:45 | GJ | 06 | E10 91 OCT | 3011 | 58.0 | 58.1 | 3015 | T-21 | KV | 04/06/2026 |   |
| GJ441653 | 0 | 04/03/2026 11:06 | GJ | 07 | E10 85 OCT | 4699 | 53.3 | 58.6 | 4721 | T-12 | RH | 04/06/2026 |   |
| GJ441673 | 0 | 04/04/2026 05:29 | GJ | 01 | E10 85 OCT | 4607 | 57.2 | 58.5 | 4616 | T-21 | KV | 04/06/2026 |   |
| GJ441673 | 0 | 04/04/2026 05:29 | GJ | 01 | E10 91 OCT | 4006 | 58.0 | 58.8 | 4012 | T-21 | KV | 04/06/2026 |   |
| GJ441692 | 0 | 04/04/2026 07:20 | GJ | 02 | E10 85 OCT | 4092 | 60.0 | 57.7 | 4092 | T-14 | JM | 04/06/2026 |   |
| GJ441733 | 0 | 04/03/2026 18:19 | GJ | 04 | E10 85 OCT | 4396 | 59.6 | 58.5 | 4397 | T-12 | RH | 04/06/2026 |   |
| GJ441746 | 0 | 04/04/2026 05:27 | GJ | 06 | E10 85 OCT | 5391 | 58.2 | 58.7 | 5398 | T-12 | RH | 04/06/2026 |   |
| GJ441779 | 0 | 04/04/2026 12:18 | GJ | 07 | E10 85 OCT | 4713 | 59.3 | 58.2 | 4715 | T-14 | JM | 04/06/2026 |   |
| GJ441799 | 0 | 04/05/2026 05:03 | GJ | 01 | E10 85 OCT | 3999 | 53.3 | 58.5 | 4017 | T-14 | JM | 04/06/2026 |   |
| GJ441799 | 0 | 04/05/2026 05:03 | GJ | 01 | ULSD #2 CLEAR | 4597 | 54.1 | 37.1 | 4609 | T-14 | JM | 04/06/2026 |   |
| GJ441837 | 0 | 04/05/2026 07:17 | GJ | 03 | E10 85 OCT | 8099 | 55.8 | 58.7 | 8122 | T-14 | JM | 04/06/2026 |   |
| GJ441872 | 0 | 04/05/2026 08:09 | GJ | 03 | ULSD #2 CLEAR | 8497 | 58.9 | 36.3 | 8501 | T-14 | JM | 04/06/2026 |   |
| GJ441883 | 0 | 04/05/2026 07:40 | GJ | 03 | ULSD #2 CLEAR | 8413 | 56.8 | 37.8 | 8425 | T-21 | KV | 04/06/2026 |   |
| GJ441913 | 0 | 04/05/2026 07:15 | GJ | 05 | E10 85 OCT | 6492 | 57.5 | 58.8 | 6503 | T-14 | JM | 04/06/2026 |   |
| GJ441949 | 0 | 04/05/2026 08:04 | GJ | 05 | E10 87 OCT | 4109 | 56.9 | 58.3 | 4118 | T-22 | BT | 04/06/2026 |   |
| GJ441974 | 0 | 04/05/2026 07:16 | GJ | 07 | E10 85 OCT | 4403 | 58.4 | 58.6 | 4408 | T-14 | JM | 04/06/2026 |   |
| GJ441974 | 0 | 04/05/2026 07:16 | GJ | 07 | ULSD #2 CLEAR | 4207 | 58.5 | 36.9 | 4210 | T-14 | JM | 04/06/2026 |   |
| GJ442010 | 0 | 04/05/2026 09:22 | GJ | 07 | ULSD #2 CLEAR | 1692 | 59.9 | 37.7 | 1692 | T-17 | DLS | 04/06/2026 |   |
| SLC90817820 | 0 | 04/02/2026 18:26 | SLC | 08 | ULSD #2 CLEAR | 7710 | 64.5 | 37.7 | 7694 | T-14 | JM | 04/06/2026 |   |
| SLC90817844 | 0 | 04/02/2026 19:14 | SLC | 08 | E10 85 OCT | 4904 | 55.9 | 58.2 | 4918 | T-22 | BT | 04/06/2026 |   |
| SLC90817865 | 0 | 04/03/2026 19:54 | SLC | 09 | ULSD #2 CLEAR | 7203 | 61.9 | 37.4 | 7197 | T-12 | RH | 04/06/2026 |   |
| SLC90817887 | 0 | 04/04/2026 18:44 | SLC | 02 | E10 85 OCT | 4014 | 58.5 | 59.3 | 4018 | T-14 | JM | 04/06/2026 |   |
| SLC90817915 | 0 | 04/04/2026 20:08 | SLC | 04 | E10 85 OCT | 4408 | 55.5 | 58.7 | 4422 | T-14 | JM | 04/06/2026 |   |
| SLC90817945 | 0 | 04/04/2026 21:09 | SLC | 06 | E10 85 OCT | 3095 | 53.5 | 59.1 | 3109 | T-12 | RH | 04/06/2026 |   |
| GJ442021 | 0 | 04/06/2026 05:26 | GJ | 01 | E10 85 OCT | 3303 | 51.5 | 58.0 | 3322 | T-21 | KV | 04/07/2026 |   |
| GJ442049 | 0 | 04/06/2026 06:01 | GJ | 04 | E10 85 OCT | 3508 | 56.7 | 58.2 | 3516 | T-21 | KV | 04/07/2026 |   |
| GJ442087 | 0 | 04/06/2026 05:52 | GJ | 07 | E10 91 OCT | 3994 | 53.9 | 58.8 | 4011 | T-17 | DLS | 04/07/2026 |   |
| GJ442123 | 0 | 04/06/2026 21:45 | GJ | 01 | E10 85 OCT | 4000 | 54.0 | 58.9 | 4017 | T-17 | DLS | 04/08/2026 |   |
| GJ442143 | 0 | 04/07/2026 06:32 | GJ | 02 | E10 85 OCT | 6006 | 63.6 | 58.8 | 5991 | T-14 | JM | 04/08/2026 |   |
| GJ442166 | 0 | 04/07/2026 06:08 | GJ | 03 | E10 85 OCT | 7504 | 59.4 | 59.3 | 7507 | T-17 | DLS | 04/08/2026 |   |

… (967 more rows in the original file)

## email\_second\_quarter\_tanks.eml

[Open the file](inputs/email_second_quarter_tanks.eml) · email, 2 KB

```
From: Marvin Gonzales <mgonzales@plateaucreekoil.com>
To: Miguel Lawrence <mlawrence@plateaucreekoil.com>, Tammy Ortega <tortega@plateaucreekoil.com>
Cc: Debra George <dgeorge@plateaucreekoil.com>, Isabella Choi <ichoi@plateaucreekoil.com>
Date: Thu, 02 Jul 2026 16:22:10 -0600
Subject: RE: RE: Second quarter tanks

Miguel, Tammy,

I will not call anyone on the strength of store sticks. Debra's group is building
the new reconciliation from TR-114 and it will give us all three months at once.
If Fruita diesel fails two months running there, I expect that is the one I will
be reporting to the state, and I would rather do it with figures in hand.

Please keep everything as it is at Fruita until then.

Marvin Gonzales
Fuel Compliance Manager
Plateau Creek Oil Company

-----Original Message-----
From: Tammy Ortega
Sent: Thursday, July 2, 2026 1:47 PM
To: Miguel Lawrence; Marvin Gonzales
Cc: Debra George; Isabella Choi
Subject: RE: Second quarter tanks

Miguel,

Fruita: I was out there June 22 and adjusted the truck lanes. Ticket is in the
log. I did not see anything wet in the sumps.

Montrose: the console has been steady since I set it up again after the storm in
May. All three probes are reading. I can go down again but I don't know what I
would look for.

Tammy

-----Original Message-----
From: Miguel Lawrence
Sent: Thursday, July 2, 2026 9:05 AM
To: Marvin Gonzales; Tammy Ortega
Cc: Debra George; Isabella Choi
Subject: Second quarter tanks

Marvin,

Two things the managers have raised while we have been without the tank sheets.

1. Fruita diesel has come up short since spring. The drivers have decided it is
   leaking. If it is, I want it shut down before the holiday weekend.
2. Montrose diesel has more in it than we have paid for, according to Melissa
   Little's count.

Palisade reopened June 18 and volume is back to normal. I have heard nothing
from the other sites.

Isabella needs to know what we own at June 30 for the quarter.

Miguel Lawrence
Retail Operations Manager
```

## pump\_totals\_2026Q2.csv

[Open the file](inputs/pump_totals_2026Q2.csv) · CSV table, 394 KB

| site | disp | grade | read\_dt | totalizer\_gal |
|---|---|---|---|---|
| 01 | 1 | 85 | 03/31/2026 23:58 | 495908.1 |
| 01 | 1 | 87 | 03/31/2026 23:58 | 232333.5 |
| 01 | 1 | 91 | 03/31/2026 23:58 | 335195.9 |
| 01 | 1 | DSL | 03/31/2026 23:58 | 299670.0 |
| 01 | 2 | 85 | 03/31/2026 23:58 | 287941.6 |
| 01 | 2 | 87 | 03/31/2026 23:58 | 285066.4 |
| 01 | 2 | 91 | 03/31/2026 23:58 | 282430.9 |
| 01 | 2 | DSL | 03/31/2026 23:58 | 349280.2 |
| 01 | 3 | 85 | 03/31/2026 23:58 | 263735.5 |
| 01 | 3 | 87 | 03/31/2026 23:58 | 258843.4 |
| 01 | 3 | 91 | 03/31/2026 23:58 | 520761.6 |
| 01 | 4 | 85 | 03/31/2026 23:58 | 547700.9 |
| 01 | 4 | 87 | 03/31/2026 23:58 | 166972.6 |
| 01 | 4 | 91 | 03/31/2026 23:58 | 532468.2 |
| 01 | 5 | 85 | 03/31/2026 23:58 | 50430.6 |
| 01 | 5 | 87 | 03/31/2026 23:58 | 211560.8 |
| 01 | 5 | 91 | 03/31/2026 23:58 | 507317.5 |
| 01 | 6 | 85 | 03/31/2026 23:58 | 126253.3 |
| 01 | 6 | 87 | 03/31/2026 23:58 | 387222.1 |
| 01 | 6 | 91 | 03/31/2026 23:58 | 556917.0 |
| 02 | 1 | 85 | 03/31/2026 23:58 | 357462.8 |
| 02 | 1 | 87 | 03/31/2026 23:58 | 277870.9 |
| 02 | 1 | 91 | 03/31/2026 23:58 | 53916.9 |
| 02 | 1 | DSL | 03/31/2026 23:58 | 273444.2 |
| 02 | 2 | 85 | 03/31/2026 23:58 | 280151.1 |
| 02 | 2 | 87 | 03/31/2026 23:58 | 449747.2 |
| 02 | 2 | 91 | 03/31/2026 23:58 | 241765.4 |
| 02 | 2 | DSL | 03/31/2026 23:58 | 458596.2 |
| 02 | 3 | 85 | 03/31/2026 23:58 | 249519.1 |
| 02 | 3 | 87 | 03/31/2026 23:58 | 369645.4 |
| 02 | 3 | 91 | 03/31/2026 23:58 | 434066.8 |
| 02 | 4 | 85 | 03/31/2026 23:58 | 974218.6 |
| 02 | 4 | 87 | 03/31/2026 23:58 | 535731.4 |
| 02 | 4 | 91 | 03/31/2026 23:58 | 272960.8 |
| 03 | 1 | 85 | 03/31/2026 23:58 | 457887.0 |
| 03 | 1 | 87 | 03/31/2026 23:58 | 526807.6 |
| 03 | 1 | 91 | 03/31/2026 23:58 | 121967.2 |
| 03 | 2 | 85 | 03/31/2026 23:58 | 309170.8 |
| 03 | 2 | 87 | 03/31/2026 23:58 | 381905.5 |
| 03 | 2 | 91 | 03/31/2026 23:58 | 533525.8 |
| 03 | 3 | 85 | 03/31/2026 23:58 | 330117.1 |
| 03 | 3 | 87 | 03/31/2026 23:58 | 315330.7 |
| 03 | 3 | 91 | 03/31/2026 23:58 | 440791.4 |
| 03 | 4 | 85 | 03/31/2026 23:58 | 449679.7 |
| 03 | 4 | 87 | 03/31/2026 23:58 | 409770.6 |
| 03 | 4 | 91 | 03/31/2026 23:58 | 362969.4 |
| 03 | 11 | DSL | 03/31/2026 23:58 | 461501.1 |
| 03 | 12 | DSL | 03/31/2026 23:58 | 59964.2 |
| 03 | 13 | DSL | 03/31/2026 23:58 | 438607.5 |
| 03 | 14 | DSL | 03/31/2026 23:58 | 154054.2 |
| 03 | 15 | DSL | 03/31/2026 23:58 | 222503.8 |
| 03 | 16 | DSL | 03/31/2026 23:58 | 243504.7 |
| 03 | 17 | DYE | 03/31/2026 23:58 | 309404.1 |
| 04 | 1 | 85 | 03/31/2026 23:58 | 288309.7 |
| 04 | 1 | 87 | 03/31/2026 23:58 | 545695.2 |
| 04 | 1 | 91 | 03/31/2026 23:58 | 336133.8 |
| 04 | 1 | DSL | 03/31/2026 23:58 | 309373.2 |
| 04 | 2 | 85 | 03/31/2026 23:58 | 149497.9 |
| 04 | 2 | 87 | 03/31/2026 23:58 | 152857.9 |

… (11,407 more rows in the original file)

## service\_log\_2026Q2.xlsx

[Open the file](inputs/service_log_2026Q2.xlsx) · Excel workbook, 8 KB

**Sheet: Service log**

| ticket | date | site | tech | equipment | work done |
|---|---|---|---|---|---|
| 26207 | 2026-04-01 | 02 | S. Castro | Dispenser 1 | Receipt printer jammed. Cleared, new roll. |
| 26210 | 2026-04-03 | 05 | S. Castro | Card reader | Disp 2 card reader slow. Cleaned, rebooted. |
| 26211 | 2026-04-06 | 01 | T. Ortega | Sumps | Quarterly sump inspection, T1 to T3. Dry. No action. |
| 26215 | 2026-04-07 | 07 | S. Castro | Nozzle | Replaced 91 nozzle and swivel, disp 4. |
| 26217 | 2026-04-09 | 03 | T. Ortega | Filters | Changed filters on lanes 11, 12, 13, 14. Lanes 15 and 16 done in February. |
| 26218 | 2026-04-10 | 05 | S. Castro | Modem | Console did not answer the 04/09 poll. Modem power cycled. Polling OK. |
| 26220 | 2026-04-14 | 04 | T. Ortega | Meters | Annual meter check, all nozzles, 10 gal through each (2 x 5 gal can). As found per 5 gal: -3 cu in on every 85 and 87 nozzle, 0 on 91, +1 on diesel. Inside tolerance, left as is. 85 and 87 product put back in T1, 91 in T2, diesel in T3. |
| 26221 | 2026-04-16 | 06 | S. Castro | Canopy | Two canopy lights out. Replaced ballasts. |
| 26224 | 2026-04-20 | 08 | S. Castro | Keypad | Pump 3 keypad membrane replaced. |
| 26228 | 2026-04-22 | 09 | S. Castro | Modem | No answer on 04/21 poll. Phone line fault cleared by carrier. |
| 26230 | 2026-04-23 | 02 | T. Ortega | Vapor caps | Replaced T2 vapor cap gasket. |
| 26234 | 2026-04-27 | 07 | S. Castro | Modem | 04/26 poll dropped partway. Re-polled, OK. |
| 26235 | 2026-04-28 | 04 | T. Ortega | Console | Console lost its SLD option after a power dip. Leak test menu gone, last result on file is 04/27. Inventory and deliveries read normal. Board quoted, PO 26-0418. |
| 26237 | 2026-04-30 | 03 | S. Castro | Nozzle | Breakaway replaced, lane 13. |
| 26238 | 2026-05-04 | 01 | S. Castro | Dispenser 6 | Display segment out on 87 side. Replaced display. |
| 26240 | 2026-05-06 | 02 | T. Ortega | Meters | Annual meter check, all nozzles, 10 gal through each. As found within +/- 1 cu in. No adjustment. 85 and 87 product put back in T1, 91 in T2, diesel in T3. |
| 26244 | 2026-05-08 | 06 | S. Castro | Hose | Replaced diesel hose, disp 1. |
| 26247 | 2026-05-12 | 07 | T. Ortega | Console | Lightning overnight. Console came up cold and empty at 9:40 AM. Re-keyed tank setup from the sheet in the cabinet and restarted. All three probes reading, time set. Earlier delivery history is gone. |
| 26249 | 2026-05-13 | 07 | S. Castro | Card reader | Disp 1 and 2 readers replaced after the storm. |
| 26253 | 2026-05-15 | 05 | T. Ortega | Sumps | Pumped rainwater from disp 3 sump. No product. |
| 26255 | 2026-05-18 | 01 | S. Castro | Modem | Console did not answer 05/16 and 05/17. Replaced modem. |
| 26256 | 2026-05-20 | 08 | T. Ortega | Meters | Rust showing in pumps 1 and 2. Ran 25 gal clear diesel through each to the waste drum and changed strainers. Product not returned. |
| 26258 | 2026-05-20 | 05 | S. Castro | Modem | 05/19 poll dropped partway. Re-polled, OK. |
| 26262 | 2026-05-22 | 03 | S. Castro | Canopy | Reset GFCI, lane 16. |
| 26264 | 2026-05-26 | 03 | S. Castro | Modem | No answer 05/25. OK on retry next night. |
| 26266 | 2026-05-27 | 08 | T. Ortega | Fill pipe | Pumped 1,150 gal dyed (truck meter, gross) out of T2 for the fill pipe repair. Same load dropped into S09 T2 at 2:12 PM. No bill of lading cut. |
| 26267 | 2026-05-29 | 02 | S. Castro | Poller | Poll of 05/28 ran late, after midnight. Server was patching. |
| 26268 | 2026-06-02 | 06 | S. Castro | Printer | New receipt printer, disp 3. |
| 26270 | 2026-06-03 | 05 | T. Ortega | Meters | Annual meter check, all nozzles, 10 gal through each. As found 0 to +1 cu in. No adjustment. 85 returned to T1, 87 to T2, 91 to T3, diesel to T4. |
| 26272 | 2026-06-05 | 04 | T. Ortega | Site | Met paving contractor. Pumps locked off from close 06/07 to open 06/18. Consoles and modem stay powered. |
| 26274 | 2026-06-10 | 06 | S. Castro | Modem | No answer 06/09. Replaced surge strip. |
| 26276 | 2026-06-11 | 01 | T. Ortega | Dispenser 3 | Dispenser 3 hit by a trailer. Swapped complete head late morning. Final totals old head: 85 306852.0, 87 267638.4, 91 527731.9. Starting totals new head: 85 1.0, 87 4.8, 91 1.1. Meters sealed by the shop, not tested on site. |
| 26279 | 2026-06-13 | 02 | S. Castro | Modem | 06/12 poll dropped partway. Not re-polled. |
| 26282 | 2026-06-16 | 07 | S. Castro | Nozzle | Replaced 85 nozzle, disp 5. |
| 26284 | 2026-06-18 | 04 | T. Ortega | Site | Unlocked pumps at 5:00 AM. All nozzles flowing. No alarms on console. |
| 26286 | 2026-06-21 | 08 | S. Castro | Modem | No answer 06/20. OK next night. |
| 26288 | 2026-06-22 | 03 | T. Ortega | Meters | Meter check on truck lanes at request of M. Lawrence. As found per 5 gal: lane 11 +31, 12 +28, 13 +35, 14 +26, 15 +1, 16 +1 cu in. Adjusted 11 to 14 to within +1, resealed, done by 11:00 AM. 60 gal through each of 11 to 14, 20 gal through 15 and 16. All put back in T3. |
| 26290 | 2026-06-24 | 04 | T. Ortega | Console | SLD board still on back order, now promised for August. |
| 26294 | 2026-06-25 | 09 | S. Castro | Poller | Poll of 06/24 ran late, after midnight. |
| 26297 | 2026-06-26 | 01 | S. Castro | Canopy | Price sign module replaced. |
| 26298 | 2026-06-29 | 05 | T. Ortega | Sumps | Quarterly sump inspection. Dry. |

## site\_tank\_master.xlsx

[Open the file](inputs/site_tank_master.xlsx) · Excel workbook, 9 KB

**Sheet: Sites**

| site | name | address | town | hours | console |
|---|---|---|---|---|---|
| 01 | Horizon Drive | 741 Horizon Dr | Grand Junction, CO | 5:00 AM - 11:30 PM | TLS-350 |
| 02 | Clifton | 3214 I-70 Business Loop | Clifton, CO | 5:00 AM - 11:30 PM | TLS-350 |
| 03 | Fruita Travel Center | 1180 Jurassic Ave | Fruita, CO | 24 hours | TLS-350 |
| 04 | Palisade | 588 Elberta Ave | Palisade, CO | 5:00 AM - 11:30 PM | TLS-350 |
| 05 | Rifle | 1409 Airport Rd | Rifle, CO | 5:00 AM - 11:30 PM | TLS-350 |
| 06 | Delta | 870 Main St | Delta, CO | 5:00 AM - 11:30 PM | TLS-350 |
| 07 | Montrose South | 2120 S Townsend Ave | Montrose, CO | 5:00 AM - 11:30 PM | TLS-350 |
| 08 | Business Loop Cardlock | 2448 I-70 Business Loop | Grand Junction, CO | 24 hours, unattended | TLS-350 |
| 09 | Parachute Cardlock | 215 Cardinal Way | Parachute, CO | 24 hours, unattended | TLS-350 |

**Sheet: Tanks**

| site | tank | product | capacity\_gal | diameter\_in | construction | installed | release detection of record | remarks |
|---|---|---|---|---|---|---|---|---|
| 01 | 1 | Unleaded 85 (E10) | 12000 | 120 | SW steel, STI-P3 | 06/1998 | Console SLD, monthly |   |
| 01 | 2 | Premium 91 (E10) | 8000 | 96 | SW steel, STI-P3 | 06/1998 | Console SLD, monthly |   |
| 01 | 3 | ULSD #2 clear | 10000 | 96 | SW steel, STI-P3 | 06/1998 | Console SLD, monthly |   |
| 02 | 1 | Unleaded 85 (E10) | 12000 | 120 | SW steel, STI-P3 | 09/1997 | Console SLD, monthly |   |
| 02 | 2 | Premium 91 (E10) | 6000 | 96 | SW steel, STI-P3 | 09/1997 | Console SLD, monthly |   |
| 02 | 3 | ULSD #2 clear | 10000 | 96 | SW steel, STI-P3 | 09/1997 | Console SLD, monthly |   |
| 03 | 1 | Unleaded 85 (E10) | 15000 | 120 | DW fiberglass | 04/2008 | Console SLD, monthly |   |
| 03 | 2 | Premium 91 (E10) | 8000 | 96 | DW fiberglass | 04/2008 | Console SLD, monthly |   |
| 03 | 3 | ULSD #2 clear | 20000 | 120 | DW fiberglass | 04/2008 | Console SLD, monthly | STP in T3. T3-T4 siphon bar. |
| 03 | 4 | ULSD #2 clear | 20000 | 120 | DW fiberglass | 04/2008 | Console SLD, monthly | No pump. T3-T4 siphon bar. |
| 03 | 5 | ULSD #2 dyed | 10000 | 96 | DW fiberglass | 04/2008 | Console SLD, monthly |   |
| 04 | 1 | Unleaded 85 (E10) | 12000 | 120 | SW steel, STI-P3 | 08/1996 | Console SLD, monthly |   |
| 04 | 2 | Premium 91 (E10) | 8000 | 96 | SW steel, STI-P3 | 08/1996 | Console SLD, monthly |   |
| 04 | 3 | ULSD #2 clear | 10000 | 96 | SW steel, STI-P3 | 08/1996 | Console SLD, monthly |   |
| 05 | 1 | Unleaded 85 (E10) | 12000 | 120 | SW steel, STI-P3 | 05/2003 | Console SLD, monthly |   |
| 05 | 2 | Midgrade 87 (E10) | 8000 | 96 | SW steel, STI-P3 | 05/2003 | Console SLD, monthly | Own midgrade tank. |
| 05 | 3 | Premium 91 (E10) | 8000 | 96 | SW steel, STI-P3 | 05/2003 | Console SLD, monthly |   |
| 05 | 4 | ULSD #2 clear | 10000 | 96 | SW steel, STI-P3 | 05/2003 | Console SLD, monthly |   |
| 06 | 1 | Unleaded 85 (E10) | 10000 | 96 | SW steel, STI-P3 | 10/1998 | Console SLD, monthly |   |
| 06 | 2 | Premium 91 (E10) | 6000 | 96 | SW steel, STI-P3 | 10/1998 | Console SLD, monthly |   |
| 06 | 3 | ULSD #2 clear | 10000 | 96 | SW steel, STI-P3 | 10/1998 | Console SLD, monthly |   |
| 07 | 1 | Unleaded 85 (E10) | 15000 | 120 | DW fiberglass | 07/2005 | Console SLD, monthly |   |
| 07 | 2 | Premium 91 (E10) | 8000 | 96 | DW fiberglass | 07/2005 | Console SLD, monthly |   |
| 07 | 3 | ULSD #2 clear | 12000 | 120 | DW fiberglass | 07/2005 | Console SLD, monthly |   |
| 08 | 1 | ULSD #2 clear | 15000 | 120 | SW steel, STI-P3 | 11/1999 | Console SLD, monthly |   |
| 08 | 2 | ULSD #2 dyed | 10000 | 96 | SW steel, STI-P3 | 11/1999 | Console SLD, monthly | Fill pipe repaired 05/2026. |
| 08 | 3 | Unleaded 85 (E10) | 10000 | 96 | SW steel, STI-P3 | 11/1999 | Console SLD, monthly |   |
| 09 | 1 | ULSD #2 clear | 12000 | 120 | DW fiberglass | 03/2011 | Console SLD, monthly |   |
| 09 | 2 | ULSD #2 dyed | 8000 | 96 | DW fiberglass | 03/2011 | Console SLD, monthly |   |

**Sheet: Dispensers**

| site | disp | grades | remarks |
|---|---|---|---|
| 01 | 1 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 01 | 2 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 01 | 3 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 01 | 4 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 01 | 5 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 01 | 6 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 02 | 1 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 02 | 2 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 02 | 3 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 02 | 4 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 03 | 1 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 03 | 2 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 03 | 3 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 03 | 4 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 03 | 11 | DSL | High-flow truck lane |
| 03 | 12 | DSL | High-flow truck lane |
| 03 | 13 | DSL | High-flow truck lane |
| 03 | 14 | DSL | High-flow truck lane |
| 03 | 15 | DSL | High-flow truck lane |
| 03 | 16 | DSL | High-flow truck lane |
| 03 | 17 | DYE |   |
| 04 | 1 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 04 | 2 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 04 | 3 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 04 | 4 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 05 | 1 | 85 / 87 / 91 / DSL | 87 drawn from T2 |
| 05 | 2 | 85 / 87 / 91 / DSL | 87 drawn from T2 |
| 05 | 3 | 85 / 87 / 91 | 87 drawn from T2 |
| 05 | 4 | 85 / 87 / 91 | 87 drawn from T2 |
| 06 | 1 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 06 | 2 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 06 | 3 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 06 | 4 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 07 | 1 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 07 | 2 | 85 / 87 / 91 / DSL | Blender. 87 made from the 85 and 91 tanks. |
| 07 | 3 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 07 | 4 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 07 | 5 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 07 | 6 | 85 / 87 / 91 | Blender. 87 made from the 85 and 91 tanks. |
| 08 | 1 | DSL |   |
| 08 | 2 | DSL / DYE |   |
| 08 | 3 | DSL / 85 |   |
| 08 | 4 | 85 |   |
| 09 | 1 | DSL |   |
| 09 | 2 | DSL / DYE |   |
| 09 | 3 | DSL |   |

## tank\_charts.csv

[Open the file](inputs/tank_charts.csv) · CSV table, 42 KB

| site | tank | height\_in | gallons |
|---|---|---|---|
| 01 | 1 | 0 | 0 |
| 01 | 1 | 1 | 15 |
| 01 | 1 | 2 | 44 |
| 01 | 1 | 3 | 80 |
| 01 | 1 | 4 | 123 |
| 01 | 1 | 5 | 171 |
| 01 | 1 | 6 | 224 |
| 01 | 1 | 7 | 282 |
| 01 | 1 | 8 | 344 |
| 01 | 1 | 9 | 409 |
| 01 | 1 | 10 | 478 |
| 01 | 1 | 11 | 550 |
| 01 | 1 | 12 | 625 |
| 01 | 1 | 13 | 702 |
| 01 | 1 | 14 | 783 |
| 01 | 1 | 15 | 866 |
| 01 | 1 | 16 | 951 |
| 01 | 1 | 17 | 1039 |
| 01 | 1 | 18 | 1129 |
| 01 | 1 | 19 | 1221 |
| 01 | 1 | 20 | 1315 |
| 01 | 1 | 21 | 1410 |
| 01 | 1 | 22 | 1508 |
| 01 | 1 | 23 | 1607 |
| 01 | 1 | 24 | 1709 |
| 01 | 1 | 25 | 1811 |
| 01 | 1 | 26 | 1915 |
| 01 | 1 | 27 | 2021 |
| 01 | 1 | 28 | 2128 |
| 01 | 1 | 29 | 2236 |
| 01 | 1 | 30 | 2346 |
| 01 | 1 | 31 | 2457 |
| 01 | 1 | 32 | 2569 |
| 01 | 1 | 33 | 2682 |
| 01 | 1 | 34 | 2796 |
| 01 | 1 | 35 | 2912 |
| 01 | 1 | 36 | 3028 |
| 01 | 1 | 37 | 3145 |
| 01 | 1 | 38 | 3263 |
| 01 | 1 | 39 | 3382 |
| 01 | 1 | 40 | 3501 |
| 01 | 1 | 41 | 3622 |
| 01 | 1 | 42 | 3743 |
| 01 | 1 | 43 | 3865 |
| 01 | 1 | 44 | 3987 |
| 01 | 1 | 45 | 4110 |
| 01 | 1 | 46 | 4234 |
| 01 | 1 | 47 | 4358 |
| 01 | 1 | 48 | 4482 |
| 01 | 1 | 49 | 4607 |
| 01 | 1 | 50 | 4733 |
| 01 | 1 | 51 | 4858 |
| 01 | 1 | 52 | 4984 |
| 01 | 1 | 53 | 5111 |
| 01 | 1 | 54 | 5237 |
| 01 | 1 | 55 | 5364 |
| 01 | 1 | 56 | 5491 |
| 01 | 1 | 57 | 5618 |
| 01 | 1 | 58 | 5745 |

… (3,018 more rows in the original file)
