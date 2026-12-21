# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Drive\_Recommendation\_2026-08.docx

[Open the file](output/Drive_Recommendation_2026-08.docx) · Word document, 40 KB

**For:** Diana **Requested by:** Andre Vandenberg **Date:** July 16, 2026  
**Quote:** Magnolia Technical Supply MTS-26-0719, good through July 31, 2026

#### Recommendation

**Approve an order for 20 drives from Magnolia, \$11,220.15 with tax and delivery.** That is \$1,279.85 under the \$12,500 you set aside. The order should go out Friday, July 17, so the drives are here for the August 8-9 shutdown.

**Turn down the one-drive-for-everything offer.** It looks about \$3,700 cheaper, but that drive is wrong for two of the three jobs and we would end up buying twice.

| **Where it goes**         | **Drive**              | **Part number** | **In use** | **Spare** | **Buy** | **Each** | **Amount**      |
|---------------------------|------------------------|-----------------|------------|-----------|---------|----------|-----------------|
| Test cell DAQs (all four) | Kestrion KD310 1.92 TB | KD310-1T92R     | 8          | 1         | 9       | \$329.00 | \$2,961.00      |
| SQL1 (database)           | Kestrion KD330 1.92 TB | KD330-1T92M     | 4          | 1         | 5       | \$515.00 | \$2,575.00      |
| ARC1 (archive)            | Palisade Q210 7.68 TB  | Q210-768        | 5          | 1         | 6       | \$790.00 | \$4,740.00      |
| Subtotal                  |                        |                 | 17         | 3         | 20      |          | \$10,276.00     |
| Sales tax, 8.75%          |                        |                 |            |           |         |          | \$899.15        |
| Delivery                  |                        |                 |            |           |         |          | \$45.00         |
| **Total**                 |                        |                 |            |           |         |          | **\$11,220.15** |

Each drive meets every requirement in our drive standard (IT-STD-06), and each is the cheapest quoted drive that does. No exceptions are needed.

#### Why not one drive for everything?

Magnolia will sell us the KD310 1.92 TB for \$299 instead of \$329 if we put it in all six machines. It is the right drive for the test cells, and we are buying it for them. It is the wrong drive for the other two:

- **SQL1 would wear it out in about three years, not five.** The database rewrites a large amount of data every night. The warranty ends when the drive is worn out, so we would be replacing these on our own money.

- **ARC1 would be no bigger than it is today.** It would start about 82% full and run out of space before the end of 2027. QA retention means nothing can be deleted.

The offer also counts on one spare. Our standard calls for three with 20 drives in use, which makes the order \$7,523.74. Adding the right drives for SQL1 and ARC1 later, at today's prices, brings it to about \$15,500, against \$11,220 now. No drive on the quote is right for all three jobs.

#### Can we carry fewer part numbers?

Yes, two instead of three, by using the SQL1 drive (KD330 1.92 TB) in the test cells as well. **It costs \$1,820.48 more, for a total of \$13,040.63. That is \$540.63 over the budget.**

In return we stock one less part, and either KD330 spare would fit SQL1 or any test cell. The total number of spares stays at three. We do not think that is worth \$1,820. Cutting to one shared KD330 spare brings the total to \$12,480.56, just inside the budget, but it breaks our spares rule and would need a written exception.

#### Why these three drives

**Test cells.** The safety E-stop cuts power to the recording computers with no warning. Their drives logged 33 sudden power losses across the four cells last quarter. Last November an E-stop in cell 3 lost 40 seconds of data and voided a test. The new drives hold enough charge to finish saving when the power goes. They also have to stand up to all-day recording in cell 3, the busiest. A smaller KD310 (960 GB) would save about \$1,214 but falls short on wear in cell 3, so we do not recommend an exception for it.

**SQL1.** Only two quoted drives both fit and last five years here. The other, the Halden S730, costs \$1,950 more before tax and takes six to seven weeks, so it would miss the shutdown.

**ARC1.** Five of the large Q210 drives do the work of eight KD310 3.84 TB drives for \$570.94 less. The Q210 is slow to write and is not made for databases, but ARC1 files are written once and then read. It would be about 76% full after five years, with three bays free for growth.

#### Every quoted drive, job by job

| **Drive**              | **Test cell DAQs**                                | **SQL1**                                                     | **ARC1**                    |
|------------------------|---------------------------------------------------|--------------------------------------------------------------|-----------------------------|
| Corvanta C70 1 TB      | No. No power-loss protection, wears out, too slow | No. No power-loss protection, wears out, too small, too slow | No. Too small               |
| Corvanta C70 2 TB      | No. No power-loss protection, wears out           | No. No power-loss protection, wears out                      | No. Too small               |
| Kestrion KD310 960 GB  | No. Wears out (12% over its rating)               | No. Wears out, too small                                     | No. Too small               |
| Kestrion KD310 1.92 TB | **BUY**                                           | No. Wears out                                                | No. Too small               |
| Kestrion KD310 3.84 TB | OK, costs more                                    | No. Wears out (15% over its rating)                          | OK, costs more              |
| Kestrion KD330 960 GB  | OK, costs more                                    | No. Wears out, too small                                     | No. Too small               |
| Kestrion KD330 1.92 TB | OK, costs more                                    | **BUY**                                                      | No. Too small               |
| Halden S730 1.6 TB     | No. Does not fit                                  | OK, but costs more and arrives after the shutdown            | No. Too small               |
| Halden N740 1.6 TB     | No. Does not fit                                  | No. Does not fit                                             | No. Does not fit, too small |
| Palisade Q210 7.68 TB  | No. Too slow                                      | No. Wears out, too slow                                      | **BUY**                     |

"Wears out" means it would use up its rated life within five years once the growth and safety margin in our standard are added. "Too small" for ARC1 means even with all eight bays filled.

#### Before the order and the shutdown

- **Confirm the RAID cards accept the new drives.** SQL1 and ARC1 use a Broadcom 9361-8i. The connection is right, but the datasheets do not say the KD330 and Q210 have been tested with that card. Magnolia should confirm in writing before the order is placed. Returns carry a 10% restocking fee.

- **Watch the Q210 delivery.** It has the longest wait of the three, 10 business days, or July 31. That leaves one week before the shutdown. The quote does not say whether shipping time is included.

- **Have tested backups of SQL1 and ARC1.** All eight ARC1 bays are full, so its 9.4 TB has to be copied off and back. Over a standard 1 Gb/s network that is about a day each way, so the copy off should be done before August 8.

- **DAQ-3 is already past its rated life.** Its replacement drives are in stock. We should ask for those first, in case it fails before August.

#### Approval

Approved as recommended: 20 drives on quote MTS-26-0719, total \$11,220.15 including tax and delivery.

| Name      |     | Title |     |
|-----------|-----|-------|-----|
| Signature |     | Date  |     |

## Drive\_Selection\_Workbook\_2026-08.xlsx

[Open the file](output/Drive_Selection_Workbook_2026-08.xlsx) · Excel workbook, 503 KB

**Sheet: Summary**

| Data drive replacement, August 2026: summary |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Box Springs Emissions Laboratory. Quote MTS-26-0719, standard IT-STD-06 rev 3. All cells are live formulas. |   |   |   |   |   |   |   |
| What to buy |   |   |   |   |   |   |   |
| Job | Drive | Part number | Installed | Spares | Order | Unit price | Amount |
| DAQ | Kestrion KD310 RI 1.92 TB | KD310-1T92R | 8 | 1 | 9 | 329 | 2961 |
| SQL1 | Kestrion KD330 MU 1.92 TB | KD330-1T92M | 4 | 1 | 5 | 515 | 2575 |
| ARC1 | Palisade Q210 7.68 TB QLC | Q210-768 | 5 | 1 | 6 | 790 | 4740 |
|   |   |   | 17 | 3 | 20 | Merchandise | 10276 |
|   |   |   |   |   |   | Sales tax | 899.15 |
|   |   |   |   |   |   | Delivery | 45 |
|   |   |   |   |   |   | Total | 11220.1 |
|   |   |   |   |   |   | Budget | 12500 |
|   |   |   |   |   |   | Left over | 1279.85 |
| Which drives are OK for which job |   |   |   |   |   |   |   |
| Line | Drive | Part number | DAQ | SQL1 | ARC1 | Ready, worst case |   |
| 1 | Corvanta C70 1 TB | C70-1T0S | NOT OK | NOT OK | NOT OK | 2026-07-17 |   |
| 2 | Corvanta C70 2 TB | C70-2T0S | NOT OK | NOT OK | NOT OK | 2026-07-17 |   |
| 3 | Kestrion KD310 RI 960 GB | KD310-960R | NOT OK | NOT OK | NOT OK | 2026-07-17 |   |
| 4 | Kestrion KD310 RI 1.92 TB | KD310-1T92R | OK | NOT OK | NOT OK | 2026-07-17 |   |
| 5 | Kestrion KD310 RI 3.84 TB | KD310-3T84R | OK | NOT OK | OK | 2026-07-24 |   |
| 6 | Kestrion KD330 MU 960 GB | KD330-960M | OK | NOT OK | NOT OK | 2026-07-24 |   |
| 7 | Kestrion KD330 MU 1.92 TB | KD330-1T92M | OK | OK | NOT OK | 2026-07-28 |   |
| 8 | Halden S730 1.6 TB SAS | S730-1600MU | NOT OK | OK | NOT OK | 2026-09-04 |   |
| 9 | Halden N740 1.6 TB NVMe | N740-1600MU | NOT OK | NOT OK | NOT OK | 2026-08-07 |   |
| 10 | Palisade Q210 7.68 TB QLC | Q210-768 | NOT OK | NOT OK | OK | 2026-07-31 |   |
| Reasons for each NOT OK are in column AA of Checks. |   |   |   |   |   |   |   |
| Options |   |   |   |   |   |   |   |
|   | Option |   | Part numbers | Drives | Total | Against budget | Standard and budget met? |
|   | A. Recommended: best drive per job |   | 3 | 20 | 11220.1 | 1279.85 | YES |
|   | B. One-drive offer: KD310 1.92 TB everywhere |   | 1 | 23 | 7523.74 | 4976.26 | NO |
|   | C. Two part numbers: KD330 1.92 TB in DAQ and SQL1 |   | 2 | 20 | 13040.6 | -540.63 | NO |
|   | D. As C, but one shared spare instead of two |   | 2 | 19 | 12480.6 | 19.44 | NO |
|   | E. Two part numbers: KD310 3.84 TB in DAQ and ARC1 |   | 2 | 23 | 14296.7 | -1796.69 | NO |
|   | F. ARC1 on KD310 3.84 TB instead of Q210 |   | 3 | 23 | 11791.1 | 708.91 | YES |
| Self-checks |   |   |   |   |   |   |   |
|   | Order total matches Options column A |   | OK |   |   |   |   |
|   | Summary total matches Order |   | OK |   |   |   |   |
|   | All three chosen drives pass the standard |   | OK |   |   |   |   |
|   | All three are the lowest-cost OK drive |   | OK |   |   |   |   |
|   | All arrive before the shutdown |   | OK |   |   |   |   |
|   | Within budget |   | OK |   |   |   |   |
|   | Every drive serial in the SMART log is on Workload |   | OK |   |   |   |   |
|   | SMART and iostat agree within 20% |   | OK |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = typed in from a source document. Everything else in the workbook is a formula. Change it here and it flows through. |   |   |   |   |
| 1. Drive standard (IT-STD-06 rev 3) |   |   |   |   |
| Rule | Value |   |   | Where it comes from |
| Service life, years | 5 |   |   | Req. 1 |
| Growth in writes per year | 0.1 |   |   | Req. 2. Year 1 = measured rate, then +10% a year |
| Endurance margin | 1.25 |   |   | Req. 2 |
| Max share of usable capacity at end of life | 0.8 |   |   | Req. 4 |
| Max share of sustained write performance | 0.7 |   |   | Req. 5 |
| Temperature headroom, C | 5 |   |   | Req. 7 |
| One spare per this many installed drives | 8 |   |   | Req. 8, rounded up per model |
| Days per year | 365 |   |   | Convention |
| Five-year write multiplier, days | 2785.45 |   |   | Formula. Daily writes x this = write endurance a drive must have |
| 2. The three jobs |   |   |   |   |
| Item | DAQ | SQL1 | ARC1 | Where it comes from |
| Machines | 4 | 1 | 1 | Inventory, Systems |
| RAID layout for new drives | RAID1 | RAID10 | RAID6 | Inventory, Systems. Formulas know RAID1, RAID10, RAID6 |
| Drives per machine today | 2 | 4 | 8 | Inventory, Systems |
| Drives per machine, new (blank = work out the fewest that hold the data) | 2 | 4 |   | Inventory. ARC1 count is open |
| Bays available, max | 2 | 4 | 8 | Inventory. SQL1 bays 6-7 are promised to the LIMS vendor |
| Tallest drive the tray takes, mm | 9.5 | 15 | 15 | Inventory, Systems; STO-141 |
| Takes SATA? | Y | Y | Y | Inventory, backplane and controller rows |
| Takes SAS? | N | Y | Y | DAQ is onboard AHCI. SQL1 and ARC1 have the 9361-8i |
| Takes NVMe? | N | N | N | No NVMe backplane in any machine, and none budgeted (Req. 6) |
| Power-loss protection | Required | Required | Preferred | Standard Req. 3 |
| Used today, TB (2026-07-06) | 0.42 | 1.06 | 9.4 | Inventory, Capacity. DAQ = largest cell, DAQ-3 |
| Growth, TB per year | 0.04 | 0.16 | 1.6 | Inventory, Capacity |
| Endurance row to use when a datasheet gives several | 128K seq | 64K random | 128K seq | Closest to measured write size (Workload section 3). Only the Q210 has several rows. No verdict depends on this choice; see Checks, below the table |
| 3. Quote terms and budget |   |   |   |   |
| Item | Value |   |   | Where it comes from |
| Sales tax on merchandise | 0.0875 |   |   | Quote MTS-26-0719 |
| Delivery, flat, untaxed | 45 |   |   | Quote |
| Budget, all in | 12500 |   |   | Andre, July 14 email |
| Order date | 2026-07-17 |   |   | Andre: order goes out Friday |
| Shutdown starts | 2026-08-08 |   |   | Andre: August 8-9 |
| One-drive offer, price each | 299 |   |   | Quote, standardization offer. KD310-1T92R |
| One-drive offer, minimum quantity | 20 |   |   | Quote |
| 4. SMART write counter units |   |   |   |   |
| Unit as logged | Bytes per count |   |   | Used by |
| 512B LBA | 512 |   |   | DAQ drives |
| 32MiB | 33554432 |   |   | ARC1 drives |
| GB (10^9) | 1000000000 |   |   | SQL1 drives |

**Sheet: Drives**

| Drives on the quote |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prices and lead times from quote MTS-26-0719. Everything else from the datasheets. Performance is the SUSTAINED figure, not the burst or sequential headline. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Part number | Short name | Unit price | Lead time, number | Lead time unit | Ready, worst case | Capacity, TB | Interface | Height, mm | Sustained write, MB/s | Sustained 4K write IOPS | TBW, 128K seq | TBW, 64K random | TBW, 4K random | Power-loss protection, data in flight |
| 1 | C70-1T0S | Corvanta C70 1 TB | 94 | 0 | stock | 2026-07-17 | 1 | SATA | 7 | 260 | 9000 | 600 | 600 | 600 | N |
| 2 | C70-2T0S | Corvanta C70 2 TB | 172 | 0 | stock | 2026-07-17 | 2 | SATA | 7 | 410 | 14000 | 1200 | 1200 | 1200 | N |
| 3 | KD310-960R | Kestrion KD310 RI 960 GB | 205 | 0 | stock | 2026-07-17 | 0.96 | SATA | 7 | 510 | 28000 | 1752 | 1752 | 1752 | Y |
| 4 | KD310-1T92R | Kestrion KD310 RI 1.92 TB | 329 | 0 | stock | 2026-07-17 | 1.92 | SATA | 7 | 520 | 30000 | 3504 | 3504 | 3504 | Y |
| 5 | KD310-3T84R | Kestrion KD310 RI 3.84 TB | 585 | 5 | business days | 2026-07-24 | 3.84 | SATA | 7 | 520 | 30000 | 7008 | 7008 | 7008 | Y |
| 6 | KD330-960M | Kestrion KD330 MU 960 GB | 369 | 5 | business days | 2026-07-24 | 0.96 | SATA | 7 | 520 | 60000 | 5256 | 5256 | 5256 | Y |
| 7 | KD330-1T92M | Kestrion KD330 MU 1.92 TB | 515 | 7 | business days | 2026-07-28 | 1.92 | SATA | 7 | 520 | 62000 | 10512 | 10512 | 10512 | Y |
| 8 | S730-1600MU | Halden S730 1.6 TB SAS | 905 | 7 | weeks | 2026-09-04 | 1.6 | SAS | 15 | 1050 | 130000 | 8760 | 8760 | 8760 | Y |
| 9 | N740-1600MU | Halden N740 1.6 TB NVMe | 640 | 3 | weeks | 2026-08-07 | 1.6 | NVMe | 15 | 2700 | 210000 | 8760 | 8760 | 8760 | Y |
| 10 | Q210-768 | Palisade Q210 7.68 TB QLC | 790 | 10 | business days | 2026-07-31 | 7.68 | SATA | 7 | 240 | 4500 | 7008 | 2803 | 701 | Y |
| Only the Q210 datasheet rates endurance by write size. For the others the single rating is carried across the three columns. "In stock" is shown as the order date; transit time is not on the quote. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All ten drives are 512e, matching all machines. DWPD ratings agree with TBW for every Kestrion and Halden part (TBW = DWPD x TB x 1,825 days). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Workload**

| Measured workload |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked out by formula from the raw logs on Data\_SMART and Data\_iostat. TB and MB are decimal. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Host writes per drive over the quarter (SMART) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quarter starts |   |   | 2026-04-06 06:00 | Quarter ends | 2026-07-06 06:00 | Days | 91 |   |   |   |   |   |   |   |   |
| Host | Job | Dev | Serial | Unit | First log | Last log | Days | Counter, first | Counter, last | TB written | TB per day | Full quarter? | Hottest, C | Life used, % at end | E-stop / power losses in period |
| DAQ-1 | DAQ | sda | C60Y24021187 | 512B LBA | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 839843750000 | 936858493388 | 49.6715 | 0.5458 | Y | 53 | 79 | 13 |
| DAQ-1 | DAQ | sdb | C60Y24021190 | 512B LBA | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 840449218750 | 937456319986 | 49.6676 | 0.5458 | Y | 52 | 79 | 13 |
| DAQ-2 | DAQ | sda | C60Y24021204 | 512B LBA | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 888671875000 | 993708863619 | 53.7789 | 0.591 | Y | 54 | 84 | 8 |
| DAQ-2 | DAQ | sdb | C60Y24021211 | 512B LBA | 2026-04-06 06:00 | 2026-05-11 06:00 | 35 | 889277343750 | 930396624278 | 21.0531 | 0.6015 | N | 53 | 79 | 4 |
| DAQ-2 | DAQ | sdb | C70Y26030418 | 512B LBA | 2026-05-18 06:00 | 2026-07-06 06:00 | 49 | 5640625000 | 60431661829 | 28.053 | 0.5725 | N | 54 | 5 | 3 |
| DAQ-3 | DAQ | sda | C60Y24021233 | 512B LBA | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 1072265625000 | 1197748112968 | 64.247 | 0.706 | Y | 64 | 102 | 6 |
| DAQ-3 | DAQ | sdb | C60Y24021236 | 512B LBA | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 1072871093750 | 1198382527373 | 64.2619 | 0.7062 | Y | 63 | 102 | 6 |
| DAQ-4 | DAQ | sda | C60Y24021251 | 512B LBA | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 726562500000 | 812010232685 | 43.7492 | 0.4808 | Y | 51 | 69 | 6 |
| DAQ-4 | DAQ | sdb | C60Y24021258 | 512B LBA | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 727167968750 | 812612322771 | 43.7475 | 0.4807 | Y | 52 | 69 | 6 |
| SQL1 | SQL1 | pd0 | S52W21060447 | GB (10^9) | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 3862000 | 4126347 | 264.347 | 2.9049 | Y | 44 | 28 | 0 |
| SQL1 | SQL1 | pd1 | S52W21060450 | GB (10^9) | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 3876000 | 4140244 | 264.244 | 2.9038 | Y | 45 | 28 | 0 |
| SQL1 | SQL1 | pd2 | S52W21060453 | GB (10^9) | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 3862000 | 4126291 | 264.291 | 2.9043 | Y | 45 | 28 | 0 |
| SQL1 | SQL1 | pd3 | S52W21060456 | GB (10^9) | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 3867000 | 4131358 | 264.358 | 2.905 | Y | 45 | 28 | 0 |
| ARC1 | ARC1 | pd0 | KD2R20091620 | 32MiB | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 2626955 | 2751904 | 4.1926 | 0.0461 | Y | 37 | 2 | 0 |
| ARC1 | ARC1 | pd1 | KD2R20091627 | 32MiB | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 2632528 | 2757441 | 4.1914 | 0.0461 | Y | 39 | 2 | 0 |
| ARC1 | ARC1 | pd2 | KD2R20091634 | 32MiB | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 2608239 | 2733167 | 4.1919 | 0.0461 | Y | 38 | 2 | 0 |
| ARC1 | ARC1 | pd3 | KD2R20091641 | 32MiB | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 2601861 | 2726822 | 4.193 | 0.0461 | Y | 38 | 2 | 0 |
| ARC1 | ARC1 | pd4 | KD2R20091648 | 32MiB | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 2610623 | 2735552 | 4.1919 | 0.0461 | Y | 38 | 2 | 0 |
| ARC1 | ARC1 | pd5 | KD2R20091655 | 32MiB | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 2633661 | 2758618 | 4.1929 | 0.0461 | Y | 38 | 2 | 0 |
| ARC1 | ARC1 | pd6 | KD2R20091662 | 32MiB | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 2625346 | 2750303 | 4.1929 | 0.0461 | Y | 37 | 2 | 0 |
| ARC1 | ARC1 | pd7 | KD2R20091669 | 32MiB | 2026-04-06 06:00 | 2026-07-06 06:00 | 91 | 2625435 | 2750314 | 4.1902 | 0.046 | Y | 38 | 2 | 0 |
| DAQ-2 sdb failed May 14 (STO-137), so neither of its two serials covers the quarter; sda in the same mirror does and is used. DAQ-4 was idle the week of May 4 (STO-136), which lowers its average. It is not the sizing cell. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Peaks and averages from iostat (array as the OS sees it) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Host | Job | Device | Highest 10 s write, MB/s | Highest 10 s write IOPS | Average write, MB/s | TB per day | Average write size, KB | When the MB/s peak fell |   |   |   |   |   |   |   |
| DAQ-1 | DAQ | md0 | 164 | 1180 | 6.1337 | 0.53 | 140.881 | 2026-06-24 14:15 |   |   |   |   |   |   |   |
| DAQ-2 | DAQ | md0 | 172 | 1240 | 6.5371 | 0.5648 | 141.091 | 2026-07-01 16:15 |   |   |   |   |   |   |   |
| DAQ-3 | DAQ | md0 | 211 | 1520 | 7.8848 | 0.6812 | 142.923 | 2026-07-01 06:30 |   |   |   |   |   |   |   |
| DAQ-4 | DAQ | md0 | 151 | 1090 | 5.4116 | 0.4676 | 140.831 | 2026-07-02 10:00 |   |   |   |   |   |   |   |
| SQL1 | SQL1 | sdb | 412 | 14850 | 67.7117 | 5.8503 | 30.1435 | 2026-06-26 00:15 |   |   |   |   |   |   |   |
| ARC1 | ARC1 | sdb | 258 | 1090 | 2.7478 | 0.2374 | 213.559 | 2026-06-24 02:30 |   |   |   |   |   |   |   |
| 3. Sizing figures by job (feeds Checks) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Figure |   |   | DAQ | SQL1 | ARC1 | How |   |   |   |   |   |   |   |   |   |
| Writes per drive today, TB/day |   |   | 0.7062 | 2.905 | 0.0461 | Highest drive in the job with a full quarter. For DAQ that is the busiest cell |   |   |   |   |   |   |   |   |   |
| Busiest host |   |   | DAQ-3 | SQL1 | ARC1 | Standard: size the DAQ hosts on the busiest cell |   |   |   |   |   |   |   |   |   |
| Data drives in the array today |   |   | 1 | 2 | 6 | Array writes / this = writes per drive. Mirror 1, RAID 10 half the drives, RAID 6 drives minus 2 |   |   |   |   |   |   |   |   |   |
| Array peak write, MB/s |   |   | 211 | 412 | 258 | Highest host in the job |   |   |   |   |   |   |   |   |   |
| Array peak write IOPS |   |   | 1520 | 14850 | 1090 | Highest host in the job |   |   |   |   |   |   |   |   |   |
| Hottest drive logged, C |   |   | 64 | 45 | 39 | DAQ-3 sits inside the SC03 cell |   |   |   |   |   |   |   |   |   |
| Average write size, KB |   |   | 142.923 | 30.1435 | 213.559 | Busiest host. Guides the endurance row on Inputs |   |   |   |   |   |   |   |   |   |
| Used at end of service life, TB |   |   | 0.62 | 1.86 | 17.4 | Used today + growth x years |   |   |   |   |   |   |   |   |   |
| 4. Cross-check: do the two logs agree? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Host |   |   | SMART, per drive, last 2 weeks, TB/day | iostat, per drive, same weeks, TB/day | SMART / iostat | Reading |   |   |   |   |   |   |   |   |   |
| DAQ-3 |   |   | 0.6827 | 0.6812 | 1.0022 | Agree |   |   |   |   |   |   |   |   |   |
| SQL1 |   |   | 2.9309 | 2.9251 | 1.002 | Agree. Confirms iostat is the array and each RAID 10 drive sees half |   |   |   |   |   |   |   |   |   |
| ARC1 |   |   | 0.0446 | 0.0396 | 1.1276 | SMART runs higher: RAID 6 parity on part-stripe writes. The SMART figure is the one used, so this is covered |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Every quoted drive against every job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per drive per job, same formula all the way down. OK in column Z means it passes every requirement of IT-STD-06. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Quantity |   |   |   | Req. 6 | Req. 1 | Req. 2: endurance |   |   |   |   | Req. 3 |
| Job | Line | Part number | Drive | Drives per machine | Installed, all machines | Spares | Cost with spares, before tax | Fit | Warranty runs full 5 years | Writes per drive, TB/day | Forecast 5-yr writes, no margin, TB | Needed with margin, TB | Rated TBW | Endurance | Power-loss protection |
| DAQ | 1 | C70-1T0S | Corvanta C70 1 TB | 2 | 8 | 1 | 846 | OK | FAIL | 0.7062 | 1573.61 | 1967.01 | 600 | FAIL | FAIL |
| DAQ | 2 | C70-2T0S | Corvanta C70 2 TB | 2 | 8 | 1 | 1548 | OK | FAIL | 0.7062 | 1573.61 | 1967.01 | 1200 | FAIL | FAIL |
| DAQ | 3 | KD310-960R | Kestrion KD310 RI 960 GB | 2 | 8 | 1 | 1845 | OK | OK | 0.7062 | 1573.61 | 1967.01 | 1752 | FAIL | OK |
| DAQ | 4 | KD310-1T92R | Kestrion KD310 RI 1.92 TB | 2 | 8 | 1 | 2961 | OK | OK | 0.7062 | 1573.61 | 1967.01 | 3504 | OK | OK |
| DAQ | 5 | KD310-3T84R | Kestrion KD310 RI 3.84 TB | 2 | 8 | 1 | 5265 | OK | OK | 0.7062 | 1573.61 | 1967.01 | 7008 | OK | OK |
| DAQ | 6 | KD330-960M | Kestrion KD330 MU 960 GB | 2 | 8 | 1 | 3321 | OK | OK | 0.7062 | 1573.61 | 1967.01 | 5256 | OK | OK |
| DAQ | 7 | KD330-1T92M | Kestrion KD330 MU 1.92 TB | 2 | 8 | 1 | 4635 | OK | OK | 0.7062 | 1573.61 | 1967.01 | 10512 | OK | OK |
| DAQ | 8 | S730-1600MU | Halden S730 1.6 TB SAS | 2 | 8 | 1 | 8145 | FAIL | OK | 0.7062 | 1573.61 | 1967.01 | 8760 | OK | OK |
| DAQ | 9 | N740-1600MU | Halden N740 1.6 TB NVMe | 2 | 8 | 1 | 5760 | FAIL | OK | 0.7062 | 1573.61 | 1967.01 | 8760 | OK | OK |
| DAQ | 10 | Q210-768 | Palisade Q210 7.68 TB QLC | 2 | 8 | 1 | 7110 | OK | OK | 0.7062 | 1573.61 | 1967.01 | 7008 | OK | OK |
| SQL1 | 1 | C70-1T0S | Corvanta C70 1 TB | 4 | 4 | 1 | 470 | OK | FAIL | 2.905 | 6473.46 | 8091.83 | 600 | FAIL | FAIL |
| SQL1 | 2 | C70-2T0S | Corvanta C70 2 TB | 4 | 4 | 1 | 860 | OK | FAIL | 2.905 | 6473.46 | 8091.83 | 1200 | FAIL | FAIL |
| SQL1 | 3 | KD310-960R | Kestrion KD310 RI 960 GB | 4 | 4 | 1 | 1025 | OK | FAIL | 2.905 | 6473.46 | 8091.83 | 1752 | FAIL | OK |
| SQL1 | 4 | KD310-1T92R | Kestrion KD310 RI 1.92 TB | 4 | 4 | 1 | 1645 | OK | FAIL | 2.905 | 6473.46 | 8091.83 | 3504 | FAIL | OK |
| SQL1 | 5 | KD310-3T84R | Kestrion KD310 RI 3.84 TB | 4 | 4 | 1 | 2925 | OK | OK | 2.905 | 6473.46 | 8091.83 | 7008 | FAIL | OK |
| SQL1 | 6 | KD330-960M | Kestrion KD330 MU 960 GB | 4 | 4 | 1 | 1845 | OK | FAIL | 2.905 | 6473.46 | 8091.83 | 5256 | FAIL | OK |
| SQL1 | 7 | KD330-1T92M | Kestrion KD330 MU 1.92 TB | 4 | 4 | 1 | 2575 | OK | OK | 2.905 | 6473.46 | 8091.83 | 10512 | OK | OK |
| SQL1 | 8 | S730-1600MU | Halden S730 1.6 TB SAS | 4 | 4 | 1 | 4525 | OK | OK | 2.905 | 6473.46 | 8091.83 | 8760 | OK | OK |
| SQL1 | 9 | N740-1600MU | Halden N740 1.6 TB NVMe | 4 | 4 | 1 | 3200 | FAIL | OK | 2.905 | 6473.46 | 8091.83 | 8760 | OK | OK |
| SQL1 | 10 | Q210-768 | Palisade Q210 7.68 TB QLC | 4 | 4 | 1 | 3950 | OK | FAIL | 2.905 | 6473.46 | 8091.83 | 2803 | FAIL | OK |
| ARC1 | 1 | C70-1T0S | Corvanta C70 1 TB | 8 | 8 | 1 | 846 | OK | OK | 0.0461 | 102.676 | 128.345 | 600 | OK | PREF. ONLY |
| ARC1 | 2 | C70-2T0S | Corvanta C70 2 TB | 8 | 8 | 1 | 1548 | OK | OK | 0.0461 | 102.676 | 128.345 | 1200 | OK | PREF. ONLY |
| ARC1 | 3 | KD310-960R | Kestrion KD310 RI 960 GB | 8 | 8 | 1 | 1845 | OK | OK | 0.0461 | 102.676 | 128.345 | 1752 | OK | OK |
| ARC1 | 4 | KD310-1T92R | Kestrion KD310 RI 1.92 TB | 8 | 8 | 1 | 2961 | OK | OK | 0.0461 | 102.676 | 128.345 | 3504 | OK | OK |
| ARC1 | 5 | KD310-3T84R | Kestrion KD310 RI 3.84 TB | 8 | 8 | 1 | 5265 | OK | OK | 0.0461 | 102.676 | 128.345 | 7008 | OK | OK |
| ARC1 | 6 | KD330-960M | Kestrion KD330 MU 960 GB | 8 | 8 | 1 | 3321 | OK | OK | 0.0461 | 102.676 | 128.345 | 5256 | OK | OK |
| ARC1 | 7 | KD330-1T92M | Kestrion KD330 MU 1.92 TB | 8 | 8 | 1 | 4635 | OK | OK | 0.0461 | 102.676 | 128.345 | 10512 | OK | OK |
| ARC1 | 8 | S730-1600MU | Halden S730 1.6 TB SAS | 8 | 8 | 1 | 8145 | OK | OK | 0.0461 | 102.676 | 128.345 | 8760 | OK | OK |
| ARC1 | 9 | N740-1600MU | Halden N740 1.6 TB NVMe | 8 | 8 | 1 | 5760 | FAIL | OK | 0.0461 | 102.676 | 128.345 | 8760 | OK | OK |
| ARC1 | 10 | Q210-768 | Palisade Q210 7.68 TB QLC | 5 | 5 | 1 | 4740 | OK | OK | 0.0922 | 205.352 | 256.69 | 7008 | OK | OK |
| Does the endurance row chosen for the Q210 matter? (Same test, all three datasheet rows) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job |   |   |   |   |   |   |   |   |   |   |   | Needed, TB | 128K seq | 64K random | 4K random |
| DAQ |   |   |   |   |   |   |   |   |   |   |   | 1967.01 | OK | OK | FAIL |
| SQL1 |   |   |   |   |   |   |   |   |   |   |   | 8091.83 | FAIL | FAIL | FAIL |
| ARC1 |   |   |   |   |   |   |   |   |   |   |   | 256.69 | OK | OK | OK |
| ARC1 worst case: every write is small, so RAID 6 writes three times as much, and every write touches every drive |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Figure |   |   |   |   |   |   |   |   |   |   |   | Per drive | Limit | Result |   |
| Q210 peak MB/s = array peak x 3 / drives |   |   |   |   |   |   |   |   |   |   |   | 154.8 | 168 | OK |   |
| Q210 peak IOPS = array peak |   |   |   |   |   |   |   |   |   |   |   | 1090 | 3150 | OK |   |

… (more columns in the original file)

**Sheet: Order**

| The order |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pick a drive per job (cream cells). Quantities, spares, tax and delivery follow. Two jobs on the same part share a pool of spares. |   |   |   |   |   |   |   |
| Job | Drive to buy | Description | Installed | Passes the standard? | Lowest-cost OK drive | Match? | Here by shutdown? |
| DAQ | KD310-1T92R | Kestrion KD310 RI 1.92 TB | 8 | OK | KD310-1T92R | YES | YES |
| SQL1 | KD330-1T92M | Kestrion KD330 MU 1.92 TB | 4 | OK | KD330-1T92M | YES | YES |
| ARC1 | Q210-768 | Palisade Q210 7.68 TB QLC | 5 | OK | Q210-768 | YES | YES |
| Quote line | Part number | Description | Installed | Spares | Order qty | Unit price | Amount |
| 1 | C70-1T0S | Corvanta C70 1 TB | 0 | 0 | 0 | 94 | 0 |
| 2 | C70-2T0S | Corvanta C70 2 TB | 0 | 0 | 0 | 172 | 0 |
| 3 | KD310-960R | Kestrion KD310 RI 960 GB | 0 | 0 | 0 | 205 | 0 |
| 4 | KD310-1T92R | Kestrion KD310 RI 1.92 TB | 8 | 1 | 9 | 329 | 2961 |
| 5 | KD310-3T84R | Kestrion KD310 RI 3.84 TB | 0 | 0 | 0 | 585 | 0 |
| 6 | KD330-960M | Kestrion KD330 MU 960 GB | 0 | 0 | 0 | 369 | 0 |
| 7 | KD330-1T92M | Kestrion KD330 MU 1.92 TB | 4 | 1 | 5 | 515 | 2575 |
| 8 | S730-1600MU | Halden S730 1.6 TB SAS | 0 | 0 | 0 | 905 | 0 |
| 9 | N740-1600MU | Halden N740 1.6 TB NVMe | 0 | 0 | 0 | 640 | 0 |
| 10 | Q210-768 | Palisade Q210 7.68 TB QLC | 5 | 1 | 6 | 790 | 4740 |
|   |   |   | 17 | 3 | 20 | Merchandise | 10276 |
|   |   |   |   |   |   | Sales tax | 899.15 |
|   |   |   |   |   |   | Delivery | 45 |
|   |   |   |   |   |   | Total | 11220.1 |
|   |   |   |   |   |   | Budget | 12500 |
|   |   |   |   |   |   | Left in budget | 1279.85 |

**Sheet: Options**

| Options compared |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The recommendation, the one-drive offer, and ways to carry fewer part numbers. Cream cells can be changed to try another mix. |   |   |   |   |   |   |
|   | A. Recommended: best drive per job | B. One-drive offer: KD310 1.92 TB everywhere | C. Two part numbers: KD330 1.92 TB in DAQ and SQL1 | D. As C, but one shared spare instead of two | E. Two part numbers: KD310 3.84 TB in DAQ and ARC1 | F. ARC1 on KD310 3.84 TB instead of Q210 |
| DAQ drive | KD310-1T92R | KD310-1T92R | KD330-1T92M | KD330-1T92M | KD310-3T84R | KD310-1T92R |
| SQL1 drive | KD330-1T92M | KD310-1T92R | KD330-1T92M | KD330-1T92M | KD330-1T92M | KD330-1T92M |
| ARC1 drive | Q210-768 | KD310-1T92R | Q210-768 | Q210-768 | KD310-3T84R | KD310-3T84R |
| Special price, all drives (blank = quote) |   | 299 |   |   |   |   |
| Spares of the shared part, override (blank = standard) |   |   |   | 1 |   |   |
| DAQ installed | 8 | 8 | 8 | 8 | 8 | 8 |
| SQL1 installed | 4 | 4 | 4 | 4 | 4 | 4 |
| ARC1 installed | 5 | 8 | 5 | 5 | 8 | 8 |
| DAQ passes? | OK | OK | OK | OK | OK | OK |
| SQL1 passes? | OK | NOT OK | OK | OK | OK | OK |
| ARC1 passes? | OK | NOT OK | OK | OK | OK | OK |
| Different part numbers | 3 | 1 | 2 | 2 | 2 | 3 |
| Spares, first job's part | 1 | 3 | 2 | 1 | 2 | 1 |
| Spares, second | 1 | 0 | 0 | 0 | 1 | 1 |
| Spares, third | 1 | 0 | 1 | 1 | 0 | 1 |
| Drives to buy | 20 | 23 | 20 | 19 | 23 | 23 |
| Merchandise | 10276 | 6877 | 11950 | 11435 | 13105 | 10801 |
| Sales tax | 899.15 | 601.74 | 1045.63 | 1000.56 | 1146.69 | 945.09 |
| Delivery | 45 | 45 | 45 | 45 | 45 | 45 |
| Total | 11220.1 | 7523.74 | 13040.6 | 12480.6 | 14296.7 | 11791.1 |
| Against budget (minus = over) | 1279.85 | 4976.26 | -540.63 | 19.44 | -1796.69 | 708.91 |
| Against recommended | 0 | -3696.41 | 1820.48 | 1260.41 | 3076.54 | 570.94 |
| Spares as the standard requires? | YES | YES | YES | NO | YES | YES |
| Meets the standard and the budget? | YES | NO | NO | NO | NO | YES |
| What happens if we take the one-drive offer |   |   |   |   |   |   |
| SQL1: years until the drives reach rated wear (expected writes, no margin) | 2.9958 |   |   |   |   |   |
| ARC1: share of usable space already full on day one | 0.816 |   |   |   |   |   |
| ARC1: years until completely full | 1.325 |   |   |   |   |   |
| Any quoted part that passes all three jobs? | NO |   |   |   |   |   |
| Cost to then buy the right SQL1 and ARC1 drives, at today's prices, tax and delivery in | 8000.06 |   |   |   |   |   |
| One-drive offer plus that second purchase | 15523.8 |   |   |   |   |   |
| Recommended order | 11220.1 |   |   |   |   |   |
| Option C would fit the budget if the KD330 1.92 TB came down to | 479 |   |   |   |   |   |
| The offer's "one spare to stock" is not enough: the standard needs one per eight installed, so three for 20 drives. Row 17 uses three. |   |   |   |   |   |   |
| Near misses worth knowing |   |   |   |   |   |   |
| Drive and job | Needs, TB | Rated, TB | Short by | Saving if accepted, with tax |   |   |
| KD310 960 GB in the DAQs | 1967.01 | 1752 | 0.1227 | 1213.65 |   |   |
| KD310 3.84 TB in SQL1 | 8091.83 | 7008 | 0.1547 | -380.625 |   |   |
| Both would need a written exception signed by the General Manager. Neither is recommended. A negative saving means it costs more. |   |   |   |   |   |   |

**Sheet: Notes**

| Notes: method, assumptions, and how to reuse this |   |
|---|---|
| How to check it |   |
| 1 | Workload turns the raw SMART counters and iostat rows into per-drive figures. Section 4 there shows the two logs agree. |
| 2 | Checks applies IT-STD-06 to all 30 drive and job pairs. Every column has the same formula top to bottom. Filter on column A. |
| 3 | Order prices the chosen drives. Options prices the alternatives. Summary only repeats results. |
| Method choices |   |
| Writes | From SMART over the full quarter (April 6 to July 6, 91 calendar days), not from iostat. Each model counts in a different unit; Inputs section 4 has the conversion. |
| RAID 6 rework | ARC1 goes from 8 drives to 5 with the Q210. Today's per-drive writes x 6 data drives / 3 data drives gives the new per-drive load, as Req. 2 asks. |
| Peaks | Highest 10-second figure over the two weeks. The DAQ mirror writes the full amount to each drive. SQL1 splits across two mirrored pairs. ARC1 splits across the data drives. |
| Warranty | All ten are 5 years or rated TBW, whichever comes first. A drive passes Req. 1 only if expected writes stay under the rating for five years. |
| Capacity | Used today plus five years of growth from the July 6 figures. The extra month to the August install adds under 1 point. |
| ARC1 count | The fewest drives that stay under 80% at year five, up to 8 bays. Where 8 is not enough the row shows 8 and fails. |
| Spares | Counted per model across all machines. Two jobs on one part share a pool. |
| Lead times | Quoted business days counted from the order date with no holidays in the window. Transit time is not on the quote. Lead time is shown but is not a pass or fail rule in the standard. |
| Not covered by the documents |   |
| RAID card | The datasheets do not say whether the KD330 or Q210 is on Broadcom's tested list for the 9361-8i. Ask Magnolia to confirm before the order goes out. |
| Data moves | The time to copy SQL1 and ARC1 off and back, and the network speed, are not in the files. Plan this before the shutdown. |
| Using it next time |   |
| 1 | Paste the new SMART and iostat exports over Data\_SMART and Data\_iostat, same columns, clearing the old rows first. Formulas read down to row 5,000 and 40,000. |
| 2 | On Workload section 1, update host, dev and serial for drives that changed. The iostat log should cover the last 14 days of the SMART quarter for the cross-check to line up. |
| 3 | Update Inputs, then Drives with the new quote (up to ten lines), then pick drives on Order and Options. |
| 4 | Text in section 4 of Workload, the notes under Checks and the lower half of Options refers to this quote's parts and rows. Review those by hand. |
| 5 | Needs Excel 2019 or later (MAXIFS, MINIFS). |

**Sheet: Data\_SMART**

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

**Sheet: Data\_iostat**

| interval\_start | host | device | r\_s | rMB\_s | w\_s | wMB\_s | w\_s\_max10s | wMB\_s\_max10s | w\_await\_ms | util\_pct |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-22 06:00 | ARC1 | sdb | 70.8 | 6.71 | 3.3 | 0.3 | 6 | 0.6 | 0.5 | 2.1 |
| 2026-06-22 06:00 | DAQ-1 | md0 | 35.9 | 3.84 | 94 | 13.7 | 480 | 79.2 | 5.79 | 40.8 |
| 2026-06-22 06:00 | DAQ-2 | md0 | 10.1 | 1 | 21.9 | 2.95 | 80 | 12.6 | 1.25 | 11.3 |
| 2026-06-22 06:00 | DAQ-3 | md0 | 84.5 | 9.19 | 227.6 | 31.68 | 967 | 141.6 | 6.61 | 54.3 |
| 2026-06-22 06:00 | DAQ-4 | md0 | 47.2 | 5.08 | 94.7 | 13.79 | 542 | 85.2 | 4.24 | 46.6 |
| 2026-06-22 06:00 | SQL1 | sdb | 2066 | 45.43 | 822.8 | 22.98 | 1508 | 42.9 | 0.23 | 8 |
| 2026-06-22 06:15 | ARC1 | sdb | 40.3 | 3.78 | 3.6 | 0.43 | 11 | 2.1 | 0.51 | 2.2 |
| 2026-06-22 06:15 | DAQ-1 | md0 | 12.3 | 1.24 | 17.3 | 2.1 | 94 | 13.7 | 1.37 | 12 |
| 2026-06-22 06:15 | DAQ-2 | md0 | 95.8 | 10.42 | 171.8 | 24.48 | 435 | 72.3 | 2.68 | 36.3 |
| 2026-06-22 06:15 | DAQ-3 | md0 | 80.5 | 8.74 | 127.1 | 20.82 | 489 | 79.2 | 3.28 | 33 |
| 2026-06-22 06:15 | DAQ-4 | md0 | 29.8 | 3.16 | 45.7 | 7.02 | 225 | 38.2 | 2.15 | 24.2 |
| 2026-06-22 06:15 | SQL1 | sdb | 1556.5 | 34.22 | 1036.2 | 32.06 | 1486 | 47.2 | 0.24 | 8.3 |
| 2026-06-22 06:30 | ARC1 | sdb | 77 | 7.3 | 3.3 | 0.32 | 5 | 0.5 | 0.5 | 2.1 |
| 2026-06-22 06:30 | DAQ-1 | md0 | 11.2 | 1.13 | 23.2 | 3.36 | 98 | 15.3 | 1.33 | 12.7 |
| 2026-06-22 06:30 | DAQ-2 | md0 | 17 | 1.76 | 53 | 8.48 | 248 | 33.7 | 1.78 | 20.1 |
| 2026-06-22 06:30 | DAQ-3 | md0 | 65.6 | 7.1 | 140.1 | 21.07 | 547 | 83.4 | 3.88 | 34.5 |
| 2026-06-22 06:30 | DAQ-4 | md0 | 28.5 | 3.02 | 58 | 9.29 | 309 | 48.2 | 3.08 | 29 |
| 2026-06-22 06:30 | SQL1 | sdb | 1001 | 22 | 729.9 | 22.45 | 1070 | 34.8 | 0.21 | 7.2 |
| 2026-06-22 06:45 | ARC1 | sdb | 60.6 | 5.72 | 3.5 | 0.38 | 8 | 1.4 | 0.51 | 2.2 |
| 2026-06-22 06:45 | DAQ-1 | md0 | 39.9 | 4.28 | 75.1 | 10.07 | 296 | 45 | 2.57 | 25.7 |
| 2026-06-22 06:45 | DAQ-2 | md0 | 70.4 | 7.64 | 100.6 | 16.28 | 346 | 58.7 | 2.79 | 30.6 |
| 2026-06-22 06:45 | DAQ-3 | md0 | 9 | 0.88 | 22.3 | 2.78 | 88 | 14 | 1.27 | 10.8 |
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
| 2026-06-22 07:15 | SQL1 | sdb | 4042.8 | 88.92 | 2419.7 | 74.74 | 4468 | 149 | 0.4 | 17.7 |
| 2026-06-22 07:30 | ARC1 | sdb | 498.3 | 47.74 | 8.9 | 1.64 | 29 | 7.6 | 0.55 | 2.9 |
| 2026-06-22 07:30 | DAQ-1 | md0 | 25.9 | 2.74 | 78.5 | 11.81 | 486 | 68.4 | 3.89 | 36 |
| 2026-06-22 07:30 | DAQ-2 | md0 | 57.1 | 6.17 | 97.3 | 12.54 | 217 | 33.2 | 2.01 | 19.9 |
| 2026-06-22 07:30 | DAQ-3 | md0 | 97.5 | 10.62 | 144.4 | 23.21 | 1092 | 150.9 | 8.4 | 57.5 |
| 2026-06-22 07:30 | DAQ-4 | md0 | 44.9 | 4.83 | 94.7 | 13.78 | 280 | 44.2 | 3.04 | 27.1 |
| 2026-06-22 07:30 | SQL1 | sdb | 3505.5 | 77.1 | 1191.6 | 37.14 | 1682 | 49.4 | 0.24 | 8.6 |
| 2026-06-22 07:45 | ARC1 | sdb | 387.8 | 37.13 | 6.1 | 1.17 | 17 | 3.6 | 0.53 | 2.4 |
| 2026-06-22 07:45 | DAQ-1 | md0 | 38 | 4.07 | 74.6 | 12.07 | 527 | 82.7 | 6.04 | 42.3 |
| 2026-06-22 07:45 | DAQ-2 | md0 | 31.5 | 3.35 | 59.8 | 9.26 | 256 | 37.6 | 3.04 | 21.7 |
| 2026-06-22 07:45 | DAQ-3 | md0 | 50.7 | 5.46 | 120.8 | 18.02 | 698 | 111 | 4.13 | 43.9 |
| 2026-06-22 07:45 | DAQ-4 | md0 | 57.9 | 6.26 | 120.3 | 19.64 | 685 | 101.3 | 6.06 | 54.3 |
| 2026-06-22 07:45 | SQL1 | sdb | 3856.4 | 84.82 | 2140.2 | 70.66 | 3792 | 117.5 | 0.31 | 14.8 |
| 2026-06-22 08:00 | ARC1 | sdb | 629.2 | 60.31 | 11.7 | 2.48 | 27 | 7.2 | 0.55 | 2.8 |
| 2026-06-22 08:00 | DAQ-1 | md0 | 66.3 | 7.19 | 137.1 | 19.66 | 559 | 87.1 | 8.37 | 44.2 |
| 2026-06-22 08:00 | DAQ-2 | md0 | 50.2 | 5.41 | 104.9 | 14.76 | 320 | 44.9 | 1.95 | 24.8 |
| 2026-06-22 08:00 | DAQ-3 | md0 | 41.4 | 4.45 | 87.5 | 12.42 | 367 | 55.2 | 1.95 | 24.8 |
| 2026-06-22 08:00 | DAQ-4 | md0 | 27 | 2.86 | 50.9 | 7.18 | 195 | 28.2 | 1.76 | 19.4 |
| 2026-06-22 08:00 | SQL1 | sdb | 2784.9 | 61.25 | 1574.2 | 48.47 | 2347 | 69.7 | 0.3 | 10.4 |
| 2026-06-22 08:15 | ARC1 | sdb | 567.9 | 54.43 | 13.9 | 2.82 | 20 | 5 | 0.53 | 2.6 |
| 2026-06-22 08:15 | DAQ-1 | md0 | 45.6 | 4.9 | 98.9 | 14.42 | 562 | 90.9 | 4.95 | 45.9 |
| 2026-06-22 08:15 | DAQ-2 | md0 | 10.5 | 1.05 | 26.2 | 3.36 | 167 | 22.8 | 1.53 | 15.5 |
| 2026-06-22 08:15 | DAQ-3 | md0 | 29.7 | 3.16 | 102.6 | 14.55 | 333 | 56.4 | 2.45 | 25.3 |
| 2026-06-22 08:15 | DAQ-4 | md0 | 52.3 | 5.64 | 115 | 18.6 | 700 | 119.3 | 7.55 | 62.9 |

… (8,005 more rows in the original file)
