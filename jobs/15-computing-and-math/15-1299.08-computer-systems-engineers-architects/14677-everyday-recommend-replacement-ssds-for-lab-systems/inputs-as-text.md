# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-STD-06\_drive\_selection\_rev3.docx

[Open the file](inputs/IT-STD-06_drive_selection_rev3.docx) · Word document, 37 KB

Box Springs Emissions Laboratory, Inc. \| IT-STD-06, rev 3 \| Effective January 12, 2026 \| Owner: Andre Vandenberg

#### Scope

Data drives in the test cell DAQ hosts, SQL1 and ARC1. OS mirrors and office PCs are not covered.

#### Requirements

| No. | Item                  | Requirement                                                                                                                                                                                                                                                                                                         |
|-----|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Service life          | Five years. Manufacturer warranty must run the full five years.                                                                                                                                                                                                                                                     |
| 2   | Endurance             | Start from the average daily host writes per drive over the latest quarterly SMART log. Use that rate for year 1, then add 10% each year for test volume. Multiply the five-year total by 1.25. The result must not exceed the rated TBW. If drive count or RAID layout changes, rework the per-drive figure first. |
| 3   | Power-loss protection | Capacitor-backed protection of data in flight is required in DAQ hosts and SQL1. Preferred in ARC1.                                                                                                                                                                                                                 |
| 4   | Capacity              | Forecast use at the end of year five must be no more than 80% of usable capacity.                                                                                                                                                                                                                                   |
| 5   | Performance           | The highest 10-second write peak per drive, in both MB/s and write IOPS, must be no more than 70% of the datasheet sustained (steady-state) figure.                                                                                                                                                                 |
| 6   | Fit                   | Must work with the existing trays, backplane and controller. No new HBAs, cages or backplanes in the 2026 budget.                                                                                                                                                                                                   |
| 7   | Temperature           | Rated maximum operating temperature at least 5 C above the highest drive temperature logged.                                                                                                                                                                                                                        |
| 8   | Spares                | One cold spare on the shelf for every eight installed drives of a model, rounded up.                                                                                                                                                                                                                                |

#### Notes

- Size the DAQ hosts on the busiest cell. All four get the same drive.

- Between drives that meet every requirement, buy the lowest total cost including spares. If there is a reason to spend more, write it down.

- A drive that misses a requirement needs a written exception signed by the General Manager.

#### Revision history

| Rev | Date       | Change                                                         |
|-----|------------|----------------------------------------------------------------|
| 1   | 2021-05-03 | First issue                                                    |
| 2   | 2023-02-20 | Added temperature requirement after SC03 cell was commissioned |
| 3   | 2026-01-12 | Power-loss protection now required in DAQ hosts after STO-124  |

## iostat\_2026-06-22\_to\_07-05.csv

[Open the file](inputs/iostat_2026-06-22_to_07-05.csv) · CSV table, 511 KB

| interval\_start | host | device | r\_s | rMB\_s | w\_s | wMB\_s | w\_s\_max10s | wMB\_s\_max10s | w\_await\_ms | util\_pct |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-22 06:00 | ARC1 | sdb | 70.8 | 6.71 | 3.3 | 0.3 | 6 | 0.6 | 0.5 | 2.1 |
| 2026-06-22 06:00 | DAQ-1 | md0 | 35.9 | 3.84 | 94.0 | 13.7 | 480 | 79.2 | 5.79 | 40.8 |
| 2026-06-22 06:00 | DAQ-2 | md0 | 10.1 | 1.0 | 21.9 | 2.95 | 80 | 12.6 | 1.25 | 11.3 |
| 2026-06-22 06:00 | DAQ-3 | md0 | 84.5 | 9.19 | 227.6 | 31.68 | 967 | 141.6 | 6.61 | 54.3 |
| 2026-06-22 06:00 | DAQ-4 | md0 | 47.2 | 5.08 | 94.7 | 13.79 | 542 | 85.2 | 4.24 | 46.6 |
| 2026-06-22 06:00 | SQL1 | sdb | 2066.0 | 45.43 | 822.8 | 22.98 | 1508 | 42.9 | 0.23 | 8.0 |
| 2026-06-22 06:15 | ARC1 | sdb | 40.3 | 3.78 | 3.6 | 0.43 | 11 | 2.1 | 0.51 | 2.2 |
| 2026-06-22 06:15 | DAQ-1 | md0 | 12.3 | 1.24 | 17.3 | 2.1 | 94 | 13.7 | 1.37 | 12.0 |
| 2026-06-22 06:15 | DAQ-2 | md0 | 95.8 | 10.42 | 171.8 | 24.48 | 435 | 72.3 | 2.68 | 36.3 |
| 2026-06-22 06:15 | DAQ-3 | md0 | 80.5 | 8.74 | 127.1 | 20.82 | 489 | 79.2 | 3.28 | 33.0 |
| 2026-06-22 06:15 | DAQ-4 | md0 | 29.8 | 3.16 | 45.7 | 7.02 | 225 | 38.2 | 2.15 | 24.2 |
| 2026-06-22 06:15 | SQL1 | sdb | 1556.5 | 34.22 | 1036.2 | 32.06 | 1486 | 47.2 | 0.24 | 8.3 |
| 2026-06-22 06:30 | ARC1 | sdb | 77.0 | 7.3 | 3.3 | 0.32 | 5 | 0.5 | 0.5 | 2.1 |
| 2026-06-22 06:30 | DAQ-1 | md0 | 11.2 | 1.13 | 23.2 | 3.36 | 98 | 15.3 | 1.33 | 12.7 |
| 2026-06-22 06:30 | DAQ-2 | md0 | 17.0 | 1.76 | 53.0 | 8.48 | 248 | 33.7 | 1.78 | 20.1 |
| 2026-06-22 06:30 | DAQ-3 | md0 | 65.6 | 7.1 | 140.1 | 21.07 | 547 | 83.4 | 3.88 | 34.5 |
| 2026-06-22 06:30 | DAQ-4 | md0 | 28.5 | 3.02 | 58.0 | 9.29 | 309 | 48.2 | 3.08 | 29.0 |
| 2026-06-22 06:30 | SQL1 | sdb | 1001.0 | 22.0 | 729.9 | 22.45 | 1070 | 34.8 | 0.21 | 7.2 |
| 2026-06-22 06:45 | ARC1 | sdb | 60.6 | 5.72 | 3.5 | 0.38 | 8 | 1.4 | 0.51 | 2.2 |
| 2026-06-22 06:45 | DAQ-1 | md0 | 39.9 | 4.28 | 75.1 | 10.07 | 296 | 45.0 | 2.57 | 25.7 |
| 2026-06-22 06:45 | DAQ-2 | md0 | 70.4 | 7.64 | 100.6 | 16.28 | 346 | 58.7 | 2.79 | 30.6 |
| 2026-06-22 06:45 | DAQ-3 | md0 | 9.0 | 0.88 | 22.3 | 2.78 | 88 | 14.0 | 1.27 | 10.8 |
| 2026-06-22 06:45 | DAQ-4 | md0 | 36.8 | 3.94 | 106.2 | 14.02 | 301 | 46.8 | 2.91 | 28.3 |
| 2026-06-22 06:45 | SQL1 | sdb | 1266.4 | 27.84 | 766.3 | 24.22 | 1163 | 34.4 | 0.22 | 7.2 |
| 2026-06-22 07:00 | ARC1 | sdb | 381.1 | 36.49 | 8.3 | 1.74 | 12 | 2.7 | 0.52 | 2.3 |
| 2026-06-22 07:00 | DAQ-1 | md0 | 38.7 | 4.15 | 48.9 | 7.72 | 161 | 26.5 | 1.48 | 17.6 |
| 2026-06-22 07:00 | DAQ-2 | md0 | 26.2 | 2.77 | 84.3 | 11.71 | 285 | 47.6 | 2.32 | 25.9 |
| 2026-06-22 07:00 | DAQ-3 | md0 | 51.1 | 5.52 | 142.1 | 21.92 | 568 | 80.9 | 2.41 | 33.6 |
| 2026-06-22 07:00 | DAQ-4 | md0 | 26.8 | 2.84 | 46.2 | 6.46 | 207 | 35.5 | 2.11 | 22.9 |
| 2026-06-22 07:00 | SQL1 | sdb | 4684.7 | 103.04 | 2402.7 | 68.62 | 3485 | 106.7 | 0.33 | 13.8 |
| 2026-06-22 07:15 | ARC1 | sdb | 356.3 | 34.11 | 13.9 | 2.9 | 32 | 7.7 | 0.56 | 2.9 |
| 2026-06-22 07:15 | DAQ-1 | md0 | 74.7 | 8.1 | 116.4 | 16.46 | 552 | 95.4 | 8.29 | 47.9 |
| 2026-06-22 07:15 | DAQ-2 | md0 | 54.3 | 5.87 | 97.9 | 15.61 | 599 | 90.1 | 4.33 | 43.7 |
| 2026-06-22 07:15 | DAQ-3 | md0 | 42.7 | 4.59 | 98.5 | 15.95 | 570 | 95.7 | 3.52 | 38.6 |
| 2026-06-22 07:15 | DAQ-4 | md0 | 22.8 | 2.39 | 66.1 | 8.55 | 183 | 31.2 | 1.85 | 20.9 |
| 2026-06-22 07:15 | SQL1 | sdb | 4042.8 | 88.92 | 2419.7 | 74.74 | 4468 | 149.0 | 0.4 | 17.7 |
| 2026-06-22 07:30 | ARC1 | sdb | 498.3 | 47.74 | 8.9 | 1.64 | 29 | 7.6 | 0.55 | 2.9 |
| 2026-06-22 07:30 | DAQ-1 | md0 | 25.9 | 2.74 | 78.5 | 11.81 | 486 | 68.4 | 3.89 | 36.0 |
| 2026-06-22 07:30 | DAQ-2 | md0 | 57.1 | 6.17 | 97.3 | 12.54 | 217 | 33.2 | 2.01 | 19.9 |
| 2026-06-22 07:30 | DAQ-3 | md0 | 97.5 | 10.62 | 144.4 | 23.21 | 1092 | 150.9 | 8.4 | 57.5 |
| 2026-06-22 07:30 | DAQ-4 | md0 | 44.9 | 4.83 | 94.7 | 13.78 | 280 | 44.2 | 3.04 | 27.1 |
| 2026-06-22 07:30 | SQL1 | sdb | 3505.5 | 77.1 | 1191.6 | 37.14 | 1682 | 49.4 | 0.24 | 8.6 |
| 2026-06-22 07:45 | ARC1 | sdb | 387.8 | 37.13 | 6.1 | 1.17 | 17 | 3.6 | 0.53 | 2.4 |
| 2026-06-22 07:45 | DAQ-1 | md0 | 38.0 | 4.07 | 74.6 | 12.07 | 527 | 82.7 | 6.04 | 42.3 |
| 2026-06-22 07:45 | DAQ-2 | md0 | 31.5 | 3.35 | 59.8 | 9.26 | 256 | 37.6 | 3.04 | 21.7 |
| 2026-06-22 07:45 | DAQ-3 | md0 | 50.7 | 5.46 | 120.8 | 18.02 | 698 | 111.0 | 4.13 | 43.9 |
| 2026-06-22 07:45 | DAQ-4 | md0 | 57.9 | 6.26 | 120.3 | 19.64 | 685 | 101.3 | 6.06 | 54.3 |
| 2026-06-22 07:45 | SQL1 | sdb | 3856.4 | 84.82 | 2140.2 | 70.66 | 3792 | 117.5 | 0.31 | 14.8 |
| 2026-06-22 08:00 | ARC1 | sdb | 629.2 | 60.31 | 11.7 | 2.48 | 27 | 7.2 | 0.55 | 2.8 |
| 2026-06-22 08:00 | DAQ-1 | md0 | 66.3 | 7.19 | 137.1 | 19.66 | 559 | 87.1 | 8.37 | 44.2 |
| 2026-06-22 08:00 | DAQ-2 | md0 | 50.2 | 5.41 | 104.9 | 14.76 | 320 | 44.9 | 1.95 | 24.8 |
| 2026-06-22 08:00 | DAQ-3 | md0 | 41.4 | 4.45 | 87.5 | 12.42 | 367 | 55.2 | 1.95 | 24.8 |
| 2026-06-22 08:00 | DAQ-4 | md0 | 27.0 | 2.86 | 50.9 | 7.18 | 195 | 28.2 | 1.76 | 19.4 |
| 2026-06-22 08:00 | SQL1 | sdb | 2784.9 | 61.25 | 1574.2 | 48.47 | 2347 | 69.7 | 0.3 | 10.4 |
| 2026-06-22 08:15 | ARC1 | sdb | 567.9 | 54.43 | 13.9 | 2.82 | 20 | 5.0 | 0.53 | 2.6 |
| 2026-06-22 08:15 | DAQ-1 | md0 | 45.6 | 4.9 | 98.9 | 14.42 | 562 | 90.9 | 4.95 | 45.9 |
| 2026-06-22 08:15 | DAQ-2 | md0 | 10.5 | 1.05 | 26.2 | 3.36 | 167 | 22.8 | 1.53 | 15.5 |
| 2026-06-22 08:15 | DAQ-3 | md0 | 29.7 | 3.16 | 102.6 | 14.55 | 333 | 56.4 | 2.45 | 25.3 |
| 2026-06-22 08:15 | DAQ-4 | md0 | 52.3 | 5.64 | 115.0 | 18.6 | 700 | 119.3 | 7.55 | 62.9 |

… (8,005 more rows in the original file)

## lab\_storage\_inventory.xlsx

[Open the file](inputs/lab_storage_inventory.xlsx) · Excel workbook, 9 KB

**Sheet: Systems**

| Lab storage inventory: systems |   |   |   |
|---|---|---|---|
| Item | DAQ-1 to DAQ-4 | SQL1 | ARC1 |
| Purpose | One per test cell. High-speed capture (crank angle, knock, CAN, FTIR) to a ring buffer that is overwritten all shift. Triggered segments are kept until the nightly copy. | LIMS and test results database, SQL Server. Reloads and re-indexes the modal data every night. | Results, reports, reduced data and video under QA retention. Written once, read by engineers and the client portal. |
| Location | Rack beside each cell. DAQ-3 is inside the SC03 cell, which runs at 95 F. | Server room, UPS and generator | Server room, UPS and generator |
| Chassis | 4U industrial, purchased 2022 | Supermicro 1U, purchased 2021 | Supermicro 2U, purchased 2020 |
| Data bays | 2 x 2.5 in hot-swap, trays take 7 or 9.5 mm | 8 x 2.5 in hot-swap, trays take up to 15 mm. Bays 0-1 OS mirror (2023, not being replaced), bays 2-5 data, bays 6-7 empty | 8 x 2.5 in hot-swap, trays take up to 15 mm. OS is on internal M.2 |
| Backplane / port | SATA 6 Gb/s, onboard AHCI | SAS3 / SATA 6 Gb/s | SAS3 / SATA 6 Gb/s |
| Controller | None, Linux md | Broadcom MegaRAID 9361-8i (SAS/SATA), CacheVault, write-back | Broadcom MegaRAID 9361-8i (SAS/SATA), CacheVault, write-back |
| Layout today | RAID 1, 2 drives | RAID 10, 4 drives | RAID 6, 8 drives |
| Layout for new drives | RAID 1, 2 drives. Same model in all four so any drive fits any cell | RAID 10, 4 drives in bays 2-5. Bays 6-7 are promised to the LIMS vendor for a log mirror | RAID 6. Drive count open, 8 bays max |
| Rack power | Cell E-stop drops the rack. Facility safety rule, cannot change. No UPS | UPS | UPS |
| Sector format | 512e | 512e | 512e |
| Replace because | Worn out (see STO-137, STO-139) | Out of warranty, filling up | Full (STO-134) |

**Sheet: Installed drives**

| Lab storage inventory: data drives |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Host | Dev | Bay | Model | Serial | Installed | Removed | Rated TBW | Note |
| DAQ-1 | sda | 0 | Corvanta C60 1TB | C60Y24021187 | 2024-02-12 |   | 600 |   |
| DAQ-1 | sdb | 1 | Corvanta C60 1TB | C60Y24021190 | 2024-02-12 |   | 600 |   |
| DAQ-2 | sda | 0 | Corvanta C60 1TB | C60Y24021204 | 2024-02-12 |   | 600 |   |
| DAQ-2 | sdb | 1 | Corvanta C60 1TB | C60Y24021211 | 2024-02-12 | 2026-05-14 | 600 | Failed, STO-137 |
| DAQ-2 | sdb | 1 | Corvanta C70 1TB | C70Y26030418 | 2026-05-14 |   | 600 | Stopgap, STO-137 |
| DAQ-3 | sda | 0 | Corvanta C60 1TB | C60Y24021233 | 2024-02-12 |   | 600 |   |
| DAQ-3 | sdb | 1 | Corvanta C60 1TB | C60Y24021236 | 2024-02-12 |   | 600 |   |
| DAQ-4 | sda | 0 | Corvanta C60 1TB | C60Y24021251 | 2024-02-12 |   | 600 |   |
| DAQ-4 | sdb | 1 | Corvanta C60 1TB | C60Y24021258 | 2024-02-12 |   | 600 |   |
| SQL1 | pd0 | 2 | Halden S520 WI 800GB | S52W21060447 | 2021-06-14 |   | 14600 |   |
| SQL1 | pd1 | 3 | Halden S520 WI 800GB | S52W21060450 | 2021-06-14 |   | 14600 |   |
| SQL1 | pd2 | 4 | Halden S520 WI 800GB | S52W21060453 | 2021-06-14 |   | 14600 |   |
| SQL1 | pd3 | 5 | Halden S520 WI 800GB | S52W21060456 | 2021-06-14 |   | 14600 |   |
| ARC1 | pd0 | 0 | Kestrion KD210 RI 1.92TB | KD2R20091620 | 2020-10-05 |   | 3504 |   |
| ARC1 | pd1 | 1 | Kestrion KD210 RI 1.92TB | KD2R20091627 | 2020-10-05 |   | 3504 |   |
| ARC1 | pd2 | 2 | Kestrion KD210 RI 1.92TB | KD2R20091634 | 2020-10-05 |   | 3504 |   |
| ARC1 | pd3 | 3 | Kestrion KD210 RI 1.92TB | KD2R20091641 | 2020-10-05 |   | 3504 |   |
| ARC1 | pd4 | 4 | Kestrion KD210 RI 1.92TB | KD2R20091648 | 2020-10-05 |   | 3504 |   |
| ARC1 | pd5 | 5 | Kestrion KD210 RI 1.92TB | KD2R20091655 | 2020-10-05 |   | 3504 |   |
| ARC1 | pd6 | 6 | Kestrion KD210 RI 1.92TB | KD2R20091662 | 2020-10-05 |   | 3504 |   |
| ARC1 | pd7 | 7 | Kestrion KD210 RI 1.92TB | KD2R20091669 | 2020-10-05 |   | 3504 |   |

**Sheet: Capacity**

| Capacity, TB (decimal), as of 2026-07-06 |   |   |   |   |
|---|---|---|---|---|
| System | Usable today, TB | Used today, TB | Forecast growth, TB per year | Basis |
| DAQ (largest cell, DAQ-3) | 1 | 0.42 | 0.04 | Peak before nightly copy. Growth is longer tests. |
| SQL1 | 1.6 | 1.06 | 0.16 | Data, log and tempdb. From LIMS vendor sizing review, Feb 2026. |
| ARC1 | 11.52 | 9.4 | 1.6 | After compression. QA retention means nothing is deleted for 8 years. |

## quote\_MTS-26-0719.pdf

[Open the file](inputs/quote_MTS-26-0719.pdf) · PDF, 3 KB

```
Page 1
Magnolia Technical Supply
3390 Magnolia Avenue, Suite 12, Riverside, CA 92506
QUOTE
MTS-26-0719
Date: July 10, 2026
Valid through: July 31, 2026
Quoted to
Box Springs Emissions Laboratory, Inc.
Attn: Andre Vandenberg
Riverside, CA
Sales contact
Henry Reynolds
hreynolds@magnoliatechsupply.com
Terms Net 30
Line
Part number
Description
Unit price,
USD
Availability
1
C70-1T0S
Corvanta C70 1 TB SATA client SSD
94.00
In stock
2
C70-2T0S
Corvanta C70 2 TB SATA client SSD
172.00
In stock
3
KD310-960R
Kestrion KD310 RI 960 GB SATA
205.00
In stock
4
KD310-1T92R
Kestrion KD310 RI 1.92 TB SATA
329.00
In stock
5
KD310-3T84R
Kestrion KD310 RI 3.84 TB SATA
585.00
5 business days
6
KD330-960M
Kestrion KD330 MU 960 GB SATA
369.00
5 business days
7
KD330-1T92M
Kestrion KD330 MU 1.92 TB SATA
515.00
7 business days
8
S730-1600MU
Halden S730 1.6 TB SAS mixed use
905.00
6 to 7 weeks
9
N740-1600MU
Halden N740 1.6 TB NVMe U.2 mixed use
640.00
3 weeks
10
Q210-768
Palisade Q210 7.68 TB SATA QLC
790.00
10 business days
Unit prices are for any quantity unless noted. Quantities to be confirmed by customer.
Sales tax 8.75% on merchandise. Delivery $45.00 flat for the whole order, not taxed.
Factory-sealed drives only. Unopened drives may be returned within 30 days, 10% restocking.
Standardization offer. Andre, you have 20 data drives in six machines. If you put the KD310 RI 1.92 TB in all of them I can
do $299.00 each for 20 or more. One part number, one spare to stock. Let me know. Henry
```

## smart\_weekly\_2026Q2.csv

[Open the file](inputs/smart_weekly_2026Q2.csv) · CSV table, 27 KB

| snapshot | host | dev | bay | serial | model | power\_on\_hours | host\_writes\_raw | raw\_unit | pct\_life\_used | temp\_c | week\_max\_temp\_c | realloc\_sectors | unexpected\_power\_loss |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-06 06:00 | ARC1 | pd0 | 0 | KD2R20091620 | Kestrion KD210 RI 1.92TB | 48180 | 2626955 | 32MiB | 2 | 30 | 34 | 0 | 3 |
| 2026-04-06 06:00 | ARC1 | pd1 | 1 | KD2R20091627 | Kestrion KD210 RI 1.92TB | 48180 | 2632528 | 32MiB | 2 | 34 | 38 | 0 | 3 |
| 2026-04-06 06:00 | ARC1 | pd2 | 2 | KD2R20091634 | Kestrion KD210 RI 1.92TB | 48180 | 2608239 | 32MiB | 2 | 30 | 33 | 0 | 3 |
| 2026-04-06 06:00 | ARC1 | pd3 | 3 | KD2R20091641 | Kestrion KD210 RI 1.92TB | 48180 | 2601861 | 32MiB | 2 | 32 | 35 | 0 | 3 |
| 2026-04-06 06:00 | ARC1 | pd4 | 4 | KD2R20091648 | Kestrion KD210 RI 1.92TB | 48180 | 2610623 | 32MiB | 2 | 33 | 35 | 0 | 3 |
| 2026-04-06 06:00 | ARC1 | pd5 | 5 | KD2R20091655 | Kestrion KD210 RI 1.92TB | 48180 | 2633661 | 32MiB | 2 | 30 | 32 | 0 | 3 |
| 2026-04-06 06:00 | ARC1 | pd6 | 6 | KD2R20091662 | Kestrion KD210 RI 1.92TB | 48180 | 2625346 | 32MiB | 2 | 30 | 33 | 0 | 3 |
| 2026-04-06 06:00 | ARC1 | pd7 | 7 | KD2R20091669 | Kestrion KD210 RI 1.92TB | 48180 | 2625435 | 32MiB | 2 | 33 | 35 | 0 | 3 |
| 2026-04-06 06:00 | DAQ-1 | sda | 0 | C60Y24021187 | Corvanta C60 1TB | 18539 | 839843750000 | 512B LBA | 71 | 46 | 48 | 2 | 41 |
| 2026-04-06 06:00 | DAQ-1 | sdb | 1 | C60Y24021190 | Corvanta C60 1TB | 18539 | 840449218750 | 512B LBA | 71 | 47 | 51 | 3 | 41 |
| 2026-04-06 06:00 | DAQ-2 | sda | 0 | C60Y24021204 | Corvanta C60 1TB | 18530 | 888671875000 | 512B LBA | 75 | 44 | 46 | 3 | 48 |
| 2026-04-06 06:00 | DAQ-2 | sdb | 1 | C60Y24021211 | Corvanta C60 1TB | 18530 | 889277343750 | 512B LBA | 75 | 50 | 53 | 63 | 48 |
| 2026-04-06 06:00 | DAQ-3 | sda | 0 | C60Y24021233 | Corvanta C60 1TB | 18521 | 1072265625000 | 512B LBA | 91 | 57 | 61 | 14 | 55 |
| 2026-04-06 06:00 | DAQ-3 | sdb | 1 | C60Y24021236 | Corvanta C60 1TB | 18521 | 1072871093750 | 512B LBA | 91 | 54 | 56 | 15 | 55 |
| 2026-04-06 06:00 | DAQ-4 | sda | 0 | C60Y24021251 | Corvanta C60 1TB | 18512 | 726562500000 | 512B LBA | 62 | 45 | 49 | 0 | 62 |
| 2026-04-06 06:00 | DAQ-4 | sdb | 1 | C60Y24021258 | Corvanta C60 1TB | 18512 | 727167968750 | 512B LBA | 62 | 45 | 47 | 1 | 62 |
| 2026-04-06 06:00 | SQL1 | pd0 | 2 | S52W21060447 | Halden S520 WI 800GB | 42048 | 3862000 | GB (10^9) | 26 | 38 | 40 | 0 | 6 |
| 2026-04-06 06:00 | SQL1 | pd1 | 3 | S52W21060450 | Halden S520 WI 800GB | 42048 | 3876000 | GB (10^9) | 26 | 41 | 44 | 0 | 6 |
| 2026-04-06 06:00 | SQL1 | pd2 | 4 | S52W21060453 | Halden S520 WI 800GB | 42048 | 3862000 | GB (10^9) | 26 | 41 | 43 | 0 | 6 |
| 2026-04-06 06:00 | SQL1 | pd3 | 5 | S52W21060456 | Halden S520 WI 800GB | 42048 | 3867000 | GB (10^9) | 26 | 41 | 44 | 0 | 6 |
| 2026-04-13 06:00 | ARC1 | pd0 | 0 | KD2R20091620 | Kestrion KD210 RI 1.92TB | 48348 | 2636728 | 32MiB | 2 | 32 | 36 | 0 | 3 |
| 2026-04-13 06:00 | ARC1 | pd1 | 1 | KD2R20091627 | Kestrion KD210 RI 1.92TB | 48348 | 2642299 | 32MiB | 2 | 35 | 38 | 0 | 3 |
| 2026-04-13 06:00 | ARC1 | pd2 | 2 | KD2R20091634 | Kestrion KD210 RI 1.92TB | 48348 | 2618013 | 32MiB | 2 | 34 | 36 | 0 | 3 |
| 2026-04-13 06:00 | ARC1 | pd3 | 3 | KD2R20091641 | Kestrion KD210 RI 1.92TB | 48348 | 2611625 | 32MiB | 2 | 33 | 37 | 0 | 3 |
| 2026-04-13 06:00 | ARC1 | pd4 | 4 | KD2R20091648 | Kestrion KD210 RI 1.92TB | 48348 | 2620394 | 32MiB | 2 | 32 | 35 | 0 | 3 |
| 2026-04-13 06:00 | ARC1 | pd5 | 5 | KD2R20091655 | Kestrion KD210 RI 1.92TB | 48348 | 2643439 | 32MiB | 2 | 35 | 38 | 0 | 3 |
| 2026-04-13 06:00 | ARC1 | pd6 | 6 | KD2R20091662 | Kestrion KD210 RI 1.92TB | 48348 | 2635115 | 32MiB | 2 | 30 | 32 | 0 | 3 |
| 2026-04-13 06:00 | ARC1 | pd7 | 7 | KD2R20091669 | Kestrion KD210 RI 1.92TB | 48348 | 2635208 | 32MiB | 2 | 32 | 35 | 0 | 3 |
| 2026-04-13 06:00 | DAQ-1 | sda | 0 | C60Y24021187 | Corvanta C60 1TB | 18706 | 847641284808 | 512B LBA | 72 | 47 | 50 | 2 | 42 |
| 2026-04-13 06:00 | DAQ-1 | sdb | 1 | C60Y24021190 | Corvanta C60 1TB | 18706 | 848251673970 | 512B LBA | 72 | 49 | 51 | 3 | 42 |
| 2026-04-13 06:00 | DAQ-2 | sda | 0 | C60Y24021204 | Corvanta C60 1TB | 18697 | 897140224742 | 512B LBA | 76 | 48 | 50 | 3 | 49 |
| 2026-04-13 06:00 | DAQ-2 | sdb | 1 | C60Y24021211 | Corvanta C60 1TB | 18697 | 897737516522 | 512B LBA | 76 | 49 | 53 | 63 | 49 |
| 2026-04-13 06:00 | DAQ-3 | sda | 0 | C60Y24021233 | Corvanta C60 1TB | 18688 | 1082515533163 | 512B LBA | 92 | 58 | 62 | 14 | 55 |
| 2026-04-13 06:00 | DAQ-3 | sdb | 1 | C60Y24021236 | Corvanta C60 1TB | 18688 | 1083129398516 | 512B LBA | 92 | 59 | 63 | 15 | 55 |
| 2026-04-13 06:00 | DAQ-4 | sda | 0 | C60Y24021251 | Corvanta C60 1TB | 18679 | 734177580464 | 512B LBA | 62 | 45 | 48 | 0 | 64 |
| 2026-04-13 06:00 | DAQ-4 | sdb | 1 | C60Y24021258 | Corvanta C60 1TB | 18679 | 734784786708 | 512B LBA | 62 | 44 | 46 | 1 | 64 |
| 2026-04-13 06:00 | SQL1 | pd0 | 2 | S52W21060447 | Halden S520 WI 800GB | 42216 | 3884094 | GB (10^9) | 26 | 38 | 41 | 0 | 6 |
| 2026-04-13 06:00 | SQL1 | pd1 | 3 | S52W21060450 | Halden S520 WI 800GB | 42216 | 3898060 | GB (10^9) | 26 | 40 | 42 | 0 | 6 |
| 2026-04-13 06:00 | SQL1 | pd2 | 4 | S52W21060453 | Halden S520 WI 800GB | 42216 | 3884076 | GB (10^9) | 26 | 38 | 40 | 0 | 6 |
| 2026-04-13 06:00 | SQL1 | pd3 | 5 | S52W21060456 | Halden S520 WI 800GB | 42216 | 3889073 | GB (10^9) | 26 | 36 | 38 | 0 | 6 |
| 2026-04-20 06:00 | ARC1 | pd0 | 0 | KD2R20091620 | Kestrion KD210 RI 1.92TB | 48516 | 2646816 | 32MiB | 2 | 33 | 35 | 0 | 3 |
| 2026-04-20 06:00 | ARC1 | pd1 | 1 | KD2R20091627 | Kestrion KD210 RI 1.92TB | 48516 | 2652394 | 32MiB | 2 | 35 | 37 | 0 | 3 |
| 2026-04-20 06:00 | ARC1 | pd2 | 2 | KD2R20091634 | Kestrion KD210 RI 1.92TB | 48516 | 2628103 | 32MiB | 2 | 32 | 34 | 0 | 3 |
| 2026-04-20 06:00 | ARC1 | pd3 | 3 | KD2R20091641 | Kestrion KD210 RI 1.92TB | 48516 | 2621722 | 32MiB | 2 | 30 | 34 | 0 | 3 |
| 2026-04-20 06:00 | ARC1 | pd4 | 4 | KD2R20091648 | Kestrion KD210 RI 1.92TB | 48516 | 2630488 | 32MiB | 2 | 30 | 32 | 0 | 3 |
| 2026-04-20 06:00 | ARC1 | pd5 | 5 | KD2R20091655 | Kestrion KD210 RI 1.92TB | 48516 | 2653532 | 32MiB | 2 | 33 | 35 | 0 | 3 |
| 2026-04-20 06:00 | ARC1 | pd6 | 6 | KD2R20091662 | Kestrion KD210 RI 1.92TB | 48516 | 2645208 | 32MiB | 2 | 30 | 34 | 0 | 3 |
| 2026-04-20 06:00 | ARC1 | pd7 | 7 | KD2R20091669 | Kestrion KD210 RI 1.92TB | 48516 | 2645293 | 32MiB | 2 | 31 | 33 | 0 | 3 |
| 2026-04-20 06:00 | DAQ-1 | sda | 0 | C60Y24021187 | Corvanta C60 1TB | 18873 | 855791123962 | 512B LBA | 73 | 44 | 47 | 2 | 42 |
| 2026-04-20 06:00 | DAQ-1 | sdb | 1 | C60Y24021190 | Corvanta C60 1TB | 18873 | 856392635205 | 512B LBA | 73 | 46 | 48 | 3 | 42 |
| 2026-04-20 06:00 | DAQ-2 | sda | 0 | C60Y24021204 | Corvanta C60 1TB | 18864 | 904934297651 | 512B LBA | 77 | 49 | 52 | 3 | 49 |
| 2026-04-20 06:00 | DAQ-2 | sdb | 1 | C60Y24021211 | Corvanta C60 1TB | 18864 | 905538332440 | 512B LBA | 77 | 49 | 53 | 63 | 49 |
| 2026-04-20 06:00 | DAQ-3 | sda | 0 | C60Y24021233 | Corvanta C60 1TB | 18855 | 1091419986109 | 512B LBA | 93 | 58 | 61 | 14 | 56 |
| 2026-04-20 06:00 | DAQ-3 | sdb | 1 | C60Y24021236 | Corvanta C60 1TB | 18855 | 1092041830754 | 512B LBA | 93 | 59 | 63 | 15 | 56 |
| 2026-04-20 06:00 | DAQ-4 | sda | 0 | C60Y24021251 | Corvanta C60 1TB | 18846 | 741521322222 | 512B LBA | 63 | 47 | 50 | 0 | 64 |
| 2026-04-20 06:00 | DAQ-4 | sdb | 1 | C60Y24021258 | Corvanta C60 1TB | 18846 | 742122558610 | 512B LBA | 63 | 48 | 52 | 1 | 64 |
| 2026-04-20 06:00 | SQL1 | pd0 | 2 | S52W21060447 | Halden S520 WI 800GB | 42384 | 3905016 | GB (10^9) | 26 | 38 | 40 | 0 | 6 |
| 2026-04-20 06:00 | SQL1 | pd1 | 3 | S52W21060450 | Halden S520 WI 800GB | 42384 | 3918969 | GB (10^9) | 26 | 37 | 40 | 0 | 6 |
| 2026-04-20 06:00 | SQL1 | pd2 | 4 | S52W21060453 | Halden S520 WI 800GB | 42384 | 3904978 | GB (10^9) | 26 | 39 | 42 | 0 | 6 |

… (221 more rows in the original file)

## ssd\_datasheets.pdf

[Open the file](inputs/ssd_datasheets.pdf) · PDF, 14 KB

```
--- page 1 of 6 ---
Page 1
CORVANTA
PRODUCT DATASHEET
C70 SATA SSD
2.5-inch client solid state drive
Upgrade a desktop or notebook. TLC NAND with CacheBoost for quick everyday performance.
Capacity
500 GB
1 TB
2 TB
Part number
C70-500S
C70-1T0S
C70-2T0S
Burst sequential read / write, MB/s (1)
560 / 530
560 / 530
560 / 530
Sustained sequential write, MB/s (2)
140
260
410
Random write 4K, IOPS, burst (1)
88,000
88,000
88,000
Random write 4K, IOPS, sustained (2)
5,000
9,000
14,000
Endurance, TBW (3)
300
600
1,200
Interface
SATA 6 Gb/s
Form factor
2.5 in, 7 mm
Sector size
512e
Power-loss protection
Data at rest only. No hold-up capacitors.
Operating temperature
0 to 70 C
MTBF
1.5 million hours
Encryption
AES-256, TCG Opal 2.0
Warranty
5 years or rated TBW, whichever comes first
1. Within the CacheBoost region, 12 GB to 78 GB depending on capacity and free space.
2. After CacheBoost is exhausted.
3. JEDEC JESD219 client workload. Designed for client PCs at 8 hours per day.
Corvanta C70 datasheet, rev 1.4, November 2025

--- page 2 of 6 ---
Page 2
KESTRION
PRODUCT DATASHEET
KD310 RI
Read-intensive data center SATA SSD, 1 drive write per day
For boot, content delivery, file services and other mainly-read server workloads.
Capacity
480 GB
960 GB
1.92 TB
3.84 TB
Part number
KD310-480R
KD310-960R
KD310-1T92R
KD310-3T84R
Sequential read, MB/s (1)
550
550
550
550
Sequential write, MB/s, sustained (1)
410
510
520
520
Random read 4K, IOPS, sustained (1)
95,000
95,000
95,000
95,000
Random write 4K, IOPS, sustained (1)
18,000
28,000
30,000
30,000
Endurance, DWPD for 5 years (2)
1.0
1.0
1.0
1.0
Endurance, TBW (2)
876
1,752
3,504
7,008
Interface
SATA 6 Gb/s
Form factor
2.5 in, 7 mm
Sector size
512e
NAND
3D TLC
Power-loss protection
Yes. Capacitor-backed, data in flight and at rest
Operating temperature
0 to 70 C (drive-reported)
UBER
1 sector per 10^17 bits read
MTBF
2.0 million hours
Warranty
5 years or rated TBW, whichever comes first
Active write power
3.6 W
1. Sustained figures are steady state after preconditioning, queue depth 32, full drive span.
2. TBW is host writes, JEDEC JESD219 enterprise workload.
Kestrion KD310/KD330 family, document KD3-DS-017, rev C, February 2026

--- page 3 of 6 ---
Page 3
KESTRION
PRODUCT DATASHEET
KD330 MU
Mixed-use data center SATA SSD, 3 drive writes per day
For databases, logging, virtualization and other server workloads with a heavy write share.
Capacity
480 GB
960 GB
1.92 TB
Part number
KD330-480M
KD330-960M
KD330-1T92M
Sequential read, MB/s (1)
550
550
550
Sequential write, MB/s, sustained (1)
430
520
520
Random read 4K, IOPS, sustained (1)
95,000
95,000
95,000
Random write 4K, IOPS, sustained (1)
44,000
60,000
62,000
Endurance, DWPD for 5 years (2)
3.0
3.0
3.0
Endurance, TBW (2)
2,628
5,256
10,512
Interface
SATA 6 Gb/s
Form factor
2.5 in, 7 mm
Sector size
512e
NAND
3D TLC
Power-loss protection
Yes. Capacitor-backed, data in flight and at rest
Operating temperature
0 to 70 C (drive-reported)
UBER
1 sector per 10^17 bits read
MTBF
2.0 million hours
Warranty
5 years or rated TBW, whichever comes first
Active write power
3.8 W
1. Sustained figures are steady state after preconditioning, queue depth 32, full drive span.
2. TBW is host writes, JEDEC JESD219 enterprise workload.
Kestrion KD310/KD330 family, document KD3-DS-017, rev C, February 2026

--- page 4 of 6 ---
Page 4
HALDEN STORAGE
PRODUCT DATASHEET
S730 SAS Mixed Use
Dual-port 12 Gb/s SAS SSD for enterprise arrays
High-availability storage for servers and dual-controller arrays.
Capacity
800 GB
1.6 TB
3.2 TB
Part number
S730-0800MU
S730-1600MU
S730-3200MU
Sequential read, MB/s (1)
1,080 (2,100 wide port)
1,080 (2,100 wide port)
1,080 (2,100 wide port)
Sequential write, MB/s, sustained (1)
960
1,050
1,060
Random read 4K, IOPS, sustained (1)
210,000
230,000
240,000
Random write 4K, IOPS, sustained (1)
105,000
130,000
140,000
Endurance, DWPD for 5 years (2)
3.0
3.0
3.0
Endurance, TBW (2)
4,380
8,760
17,520
Interface
SAS 12 Gb/s, dual port. Requires a SAS host. Not compatible with SATA ports
Form factor
2.5 in, 15 mm
Sector size
512e
NAND
3D TLC
Power-loss protection
Yes. Capacitor-backed, data in flight and at rest
Operating temperature
0 to 70 C (drive-reported)
UBER
1 sector per 10^17 bits read
MTBF
2.0 million hours
Warranty
5 years or rated TBW, whichever comes first
Active write power
9.5 W
1. Sustained figures are steady state after preconditioning, queue depth 32, full drive span.
2. TBW is host writes, JEDEC JESD219 enterprise workload.
Halden Storage S730 product brief, HS-S730-2, August 2025

--- page 5 of 6 ---
Page 5
HALDEN STORAGE
PRODUCT DATASHEET
N740 NVMe Mixed Use
PCIe Gen4 x4 U.2 SSD
Low-latency flash for NVMe-ready servers.
Capacity
1.6 TB
3.2 TB
Part number
N740-1600MU
N740-3200MU
Sequential read, MB/s (1)
6,800
6,800
Sequential write, MB/s, sustained (1)
2,700
4,200
Random read 4K, IOPS, sustained (1)
900,000
1,000,000
Random write 4K, IOPS, sustained (1)
210,000
320,000
Endurance, DWPD for 5 years (2)
3.0
3.0
Endurance, TBW (2)
8,760
17,520
Interface
PCIe 4.0 x4, NVMe 1.4, U.2 (SFF-8639). Requires an NVMe backplane or
cage
Form factor
2.5 in, 15 mm
Sector size
512e
NAND
3D TLC
Power-loss protection
Yes. Capacitor-backed, data in flight and at rest
Operating temperature
0 to 70 C (drive-reported)
UBER
1 sector per 10^17 bits read
MTBF
2.0 million hours
Warranty
5 years or rated TBW, whichever comes first
Active write power
18 W
1. Sustained figures are steady state after preconditioning, queue depth 32, full drive span.
2. TBW is host writes, JEDEC JESD219 enterprise workload.
Halden Storage N740 product brief, HS-N740-1, October 2025

--- page 6 of 6 ---
Page 6
PALISADE
PRODUCT DATASHEET
Q210 Capacity SATA SSD
Read-optimized QLC for archive, media and file repositories
Replaces hard drives where data is written once and read often. Not intended for databases or continuous logging.
Capacity
1.92 TB
3.84 TB
7.68 TB
Part number
Q210-192
Q210-384
Q210-768
Sequential read, MB/s (1)
540
540
540
Sequential write, MB/s, sustained (1)
130
190
240
Random read 4K, IOPS, sustained (1)
70,000
83,000
90,000
Random write 4K, IOPS, sustained (1)
1,600
2,900
4,500
TBW, 128K sequential write (2)
1,752
3,504
7,008
TBW, 64K random write (2)
701
1,402
2,803
TBW, 4K random write (2)
175
350
701
Interface
SATA 6 Gb/s
Form factor
2.5 in, 7 mm
Sector size
512e
NAND
3D QLC
Power-loss protection
Yes. Capacitor-backed, data in flight and at rest
Operating temperature
0 to 70 C (drive-reported)
UBER
1 sector per 10^17 bits read
MTBF
2.0 million hours
Warranty
5 years or rated TBW, whichever comes first
Active write power
4.4 W
1. Sustained figures are steady state after preconditioning, queue depth 32, full drive span.
2. Host writes. Endurance depends on transfer size and pattern. Use the row closest to the application.
Palisade Q210 datasheet, PQ-210-DS, rev 3, March 2026
```

## storage\_tickets.csv

[Open the file](inputs/storage_tickets.csv) · CSV table, 2 KB

| ticket | opened | system | opened\_by | status | notes |
|---|---|---|---|---|---|
| STO-118 | 2025-08-19 | DAQ-1 | A. Franklin | Closed | md0 degraded after cell E-stop. sdb dropped out of mirror, re-added, resync 2h 40m. No data lost. |
| STO-121 | 2025-09-30 | ARC1 | L. Bergstrom | Closed | Usage alert 75%. Purged duplicate 2019 PEMS video, back to 71%. |
| STO-124 | 2025-11-06 | DAQ-3 | A. Franklin | Closed | E-stop during FTP bag 2. Last 40 s of high-speed capture unreadable after reboot, fs journal replay. Test voided and rerun (B. Ruiz). |
| STO-126 | 2025-12-02 | SQL1 | L. Bergstrom | Closed | CacheVault supercap warning on 9361-8i. Replaced module, write-back re-enabled. |
| STO-129 | 2026-01-21 | DAQ-3 | A. Franklin | Closed | Capture app warning "write buffer &gt; 80%" in back to back US06 runs. Await on md0 high. No dropped samples. |
| STO-131 | 2026-02-10 | DAQ-4 | A. Franklin | Closed | Bay 1 linking at 3.0 Gb/s. Replaced SATA cable, now 6.0. |
| STO-133 | 2026-03-03 | DAQ-2 | A. Franklin | Closed | E-stop drill, all four cells. DAQ-2 mirror mismatch, 2 capture files truncated. Files were drill data, discarded. |
| STO-134 | 2026-03-24 | ARC1 | L. Bergstrom | Open | Usage alert 80%. Nothing left to purge, QA retention holds. Needs bigger drives. |
| STO-136 | 2026-05-04 | DAQ-4 | B. Ruiz | Closed | FYI cell 4 down this week, dyno roll bearing. DAQ left running, not capturing. |
| STO-137 | 2026-05-14 | DAQ-2 | A. Franklin | Closed | sdb failed, reallocated sectors climbing then I/O errors. Swapped for a C70 1TB bought locally to get the cell back. Mirror rebuilt. SMART log restarts with new serial. |
| STO-139 | 2026-06-12 | DAQ-3 | A. Franklin | Open | Both drives past 98% life used, will pass 100% in the next couple of weeks. Still running. Want these out at the August shutdown. |
| STO-140 | 2026-06-15 | SQL1 | L. Bergstrom | Open | Data drives out of 5 yr warranty as of 6/14. No errors. Replace with the rest. |
| STO-141 | 2026-07-08 | DAQ-1 | A. Franklin | Closed | Asked about putting leftover NVMe in DAQ trays. No. Trays are SATA only, 9.5 mm max. |
