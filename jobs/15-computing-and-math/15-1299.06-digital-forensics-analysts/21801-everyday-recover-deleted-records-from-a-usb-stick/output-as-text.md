# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RCS-USB-01\_recovered.zip

[Open the file](output/RCS-USB-01_recovered.zip) · ZIP archive, 499 KB

```
AR/AR Aging 2025-10-31.xlsx  (15,191 bytes)
AR/AR Aging 2025-11-30.xlsx  (15,507 bytes)
AR/AR Aging 2025-12-31.xlsx  (15,960 bytes)
AR/AR Aging 2026-01-31.xlsx  (15,775 bytes)
AR/AR Aging 2026-02-28.xlsx  (16,203 bytes)
AR/AR Aging 2026-03-31.xlsx  (15,909 bytes)
AR/Customer security deposits ledger.xlsx  (10,606 bytes)
AR/Rate sheet 2026.docx  (37,111 bytes)
Contracts/Storage Agreement 2024-118 Vernor Produce Co.pdf  (4,792 bytes)
Contracts/Storage Agreement 2024-131 Gratiot Seafood Distributors.pdf  (4,799 bytes)
Contracts/Storage Agreement 2025-104 Dequindre Poultry and Egg.pdf  (4,808 bytes)
Contracts/Storage Agreement 2025-117 Kercheval Creamery UNSIGNED.pdf  (4,762 bytes)
Contracts/Storage Agreement 2026-102 St. Aubin Packing UNSIGNED.pdf  (4,758 bytes)
DEPOSITS/APR26DEP_PARTIAL.CSV  (2,666 bytes)
DEPOSITS/DEC25DEP.CSV  (6,155 bytes)
DEPOSITS/FEB26DEP.CSV  (5,769 bytes)
DEPOSITS/JAN26DEP.CSV  (6,647 bytes)
DEPOSITS/MAR26DEP.CSV  (7,078 bytes)
DEPOSITS/NOV25DEP.CSV  (6,101 bytes)
DEPOSITS/OCT25DEP.CSV  (6,594 bytes)
Office/Letter past due power bill.docx  (36,906 bytes)
Office/Occupancy 2026 Q1.xlsx  (10,720 bytes)
Scans/Deposit slip 2025-12-19.jpg  (91,018 bytes)
Scans/Deposit slip 2026-01-23.jpg  (84,029 bytes)
Scans/Deposit slip 2026-03-20_PARTIAL.jpg  (57,344 bytes)
Scans/Deposit slip 2026-04-17.jpg  (80,209 bytes)
```

## RCS-USB-01\_recovery\_log.xlsx

[Open the file](output/RCS-USB-01_recovery_log.xlsx) · Excel workbook, 18 KB

**Sheet: Recovery log**

| Brush Park Fiduciary Services, LLC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deleted file recovery log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Matter |   | 2026-014 Riopelle Cold Storage, Inc. (receivership) |   |   |   |   |   |   |   |   |   |   |   |   |
| Evidence no. |   | RCS-USB-01 |   |   |   |   |   |   |   |   |   |   |   |   |
| Image SHA-256 (from imaging log) |   | ca47248e7eddf55a36536e4161db8bfd2b74b8b7eeaf427ae8480cd5a181f6dc |   |   |   |   |   |   |   |   |   |   |   |   |
| Image SHA-256 (your check before starting) |   | ca47248e7eddf55a36536e4161db8bfd2b74b8b7eeaf427ae8480cd5a181f6dc<br>Matches the imaging log (MD5 and SHA-1 match too). Checked on the unzipped .dd. |   |   |   |   |   |   |   |   |   |   |   |   |
| Examiner / date |   | (examiner to complete) |   |   |   |   |   |   |   |   |   |   |   |   |
| Tools and versions used |   | Python 3.13.18 script reading the FAT16 directory entries and clusters straight from the image, read only. Checked with Python zipfile, openpyxl 3.1.5, Pillow 13.0.0, Poppler 24.02.0, LibreOffice 24.2.7.2. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Original folder | File name as found | Size in directory (bytes) | Created | Modified | First cluster | Clusters recovered from | Status | Bytes recovered | Name of exported file | SHA-256 of exported file | How checked | Linda item no. | Notes |
| 1 | (root) | ?ATALOG.PDF | 122180 | 2019-03-11 09:16 | 2019-03-11 09:16 | 2 | None | N | 0 | None | n/a | Directory entry and clusters 2-61 checked |   | Probably CATALOG.PDF: the only word that fits, saved 03/11/2019 with the stick maker's other promo files. Its space is now under the live files at clusters 2-45, the Contracts, AR and DEPOSITS folders, the 2024-2025 agreements, and the start of AR Aging 2025-10-31.xlsx. Five 1,024-byte scraps of … |
| 2 | (root) | Novak resume Apr 2026.docx | 36798 | 2026-04-17 12:23 | 2026-04-17 12:22 | 711 | Not exported | H | 0 | None | n/a | Looked at only enough to classify |   | Personal item. Held back, not exported. |
| 3 | Office | \~WRL0003.tmp | 5744 | 2025-12-18 11:20 | 2025-12-18 11:20 | 157 | Not exported | T | 0 | None | n/a | By name and type |   | Word temp file. Its space is now under AR Aging 2025-12-31.xlsx (clusters 157-159). |
| 4 | Office | \~WRL1187.tmp | 3996 | 2026-02-17 10:05 | 2026-02-17 10:05 | 481 | Not exported | T | 0 | None | n/a | By name and type |   | Word temp file. Its space is now under Customer security deposits ledger.xlsx (clusters 481-482). |
| 5 | Office | Occupancy 2025.xlsx | 29326 | 2026-03-23 09:02 | 2025-12-31 11:05 | 520 | None | N | 0 | None | n/a | Clusters 520-534 checked | 7 | All 15 of its clusters (520-534) are now under the live file Temp logs\\Freezer temps 2026-04.csv, saved 05/13/2026 15:52. No part of it is left. |
| 6 | Office | Occupancy 2026 Q1.xlsx | 10720 | 2026-04-07 10:03 | 2026-04-03 14:48 | 686 | 686-691 | R | 10720 | Occupancy 2026 Q1.xlsx | 952f158e2f78921427f1df073f6e3c197c889f86228bae3cbceaee14f337604b | Opens. Internal checksums (CRC) good on every part | 7 | January, February and March 2026, one sheet each. |
| 7 | Office | Letter past due power bill.docx | 36906 | 2026-04-09 10:19 | 2026-04-09 10:15 | 692 | 692-710 | R | 36906 | Letter past due power bill.docx | 667d6ab167fcf84fe9b902119257a8a70a50a4629e393fb5e8d4dfd3b8164676 | Opens. Internal checksums (CRC) good on every part |   | Business letter about the warehouse power account, not a personal item. Not on Linda's list. |
| 8 | Contracts | Storage Agreement 2024-118 Vernor Produce Co.pdf | 4792 | 2024-06-04 15:20 | 2024-06-04 15:10 | 47 | 47-49 | R | 4792 | Storage Agreement 2024-118 Vernor Produce Co.pdf | dab4112efb9d212576f3839f232271ddddc61b6000db651cfae73f507ae5e523 | Opens, 2 pages, ends at its end-of-file mark | 5 | Signature shown for both sides. |
| 9 | Contracts | Storage Agreement 2024-131 Gratiot Seafood Distributors.pdf | 4799 | 2024-09-17 15:27 | 2024-09-17 15:17 | 50 | 50-52 | R | 4799 | Storage Agreement 2024-131 Gratiot Seafood Distributors.pdf | 6a941f966162336623fcec31a4558230752b98251bc9ced7e0c4a0ca58c55172 | Opens, 2 pages, ends at its end-of-file mark | 5 | Signature shown for both sides. |
| 10 | Contracts | Storage Agreement 2025-104 Dequindre Poultry and Egg.pdf | 4808 | 2025-02-04 15:34 | 2025-02-04 15:24 | 53 | 53-55 | R | 4808 | Storage Agreement 2025-104 Dequindre Poultry and Egg.pdf | 34c0269b2f2a880cdf07a7d85f38bcc658cc48db3e6a8be9111d97e31b4ed94b | Opens, 2 pages, ends at its end-of-file mark | 5 | Signature shown for both sides. |
| 11 | Contracts | Storage Agreement 2025-117 Kercheval Creamery UNSIGNED.pdf | 4762 | 2025-06-26 15:41 | 2025-06-26 15:31 | 56 | 56-58 | R | 4762 | Storage Agreement 2025-117 Kercheval Creamery UNSIGNED.pdf | c0b90f767e510a8116803fffd3f2a867a849cd0cbad9db0f9c31b0cfe52f4ea1 | Opens, 2 pages, ends at its end-of-file mark | 5 | No signature for either side. |
| 12 | Contracts | Storage Agreement 2026-102 St. Aubin Packing UNSIGNED.pdf | 4758 | 2026-02-03 15:48 | 2026-02-03 15:38 | 350 | 350-352 | R | 4758 | Storage Agreement 2026-102 St. Aubin Packing UNSIGNED.pdf | df30329f814219601472ee19c91969b1562243bcb8d2dec45bbeb6b22cf9bc8a | Opens, 2 pages, ends at its end-of-file mark | 5 | No signature for either side. |
| 13 | ?R (AR) | AR Aging 2025-10-31.xlsx | 15191 | 2025-11-03 16:16 | 2025-11-03 16:01 | 61 | 61, 63-69 | R | 15191 | AR Aging 2025-10-31.xlsx | a883a5255c291f5f2af8b7f30e764176ea29228961d8d230f16633241d70dc40 | Opens. Internal checksums (CRC) good on every part. Invoices add to the summary | 1 | In two pieces. Skips cluster 62, which belongs to the live file GLCL Website.url. Folder name on the stick has lost its first letter too. AR from the A/R files in it. |
| 14 | ?R (AR) | AR Aging 2025-11-30.xlsx | 15507 | 2025-12-04 17:11 | 2025-12-04 16:56 | 145 | 145-152 | R | 15507 | AR Aging 2025-11-30.xlsx | 6a0edacf1fe64fa0c5c4d50b75f843e76101b99c472349212036be6065510176 | Opens. Internal checksums (CRC) good on every part. Invoices add to the summary | 1 |   |
| 15 | ?R (AR) | AR Aging 2025-12-31.xlsx | 15960 | 2026-01-05 17:34 | 2026-01-05 17:19 | 157 | 157-159, 223-227 | R | 15960 | AR Aging 2025-12-31.xlsx | 391acee746de6c6d901955fdad32e53b6d7c2866b8baf2bfd499c9cc4432cc65 | Opens. Internal checksums (CRC) good on every part. Invoices add to the summary | 1 | In two pieces. After 159 it picks up at 223, because 160-222 held other files when it was saved. Reading straight on from 159 would have put a deposit slip scan in the middle of it. |
| 16 | ?R (AR) | Write-offs 2025.xlsx | 7256 | 2026-01-12 10:45 | 2026-01-12 10:40 | 232 | None | N | 0 | None | n/a | Clusters 232-235 checked | 4 | All 4 of its clusters (232-235) are now under the first half of AR Aging 2026-01-31.xlsx, saved 02/04/2026. No part of it is left. What opens from this starting cluster is the January aging, not the write-off list. |
| 17 | ?R (AR) | AR Aging 2026-01-31.xlsx | 15775 | 2026-02-04 16:20 | 2026-02-04 16:05 | 232 | 232-235, 353-356 | R | 15775 | AR Aging 2026-01-31.xlsx | f6f3537bb3807568586a824ec7fd46be0444bc212ca231e5f8b4212d5ba2e47d | Opens. Internal checksums (CRC) good on every part. Invoices add to the summary | 1 | In two pieces. After 235 it picks up at 353, because 236-352 held other files when it was saved. |
| 18 | ?R (AR) | Rate sheet 2026.docx | 37111 | 2026-02-10 09:00 | 2026-01-15 13:20 | 462 | 462-480 | R | 37111 | Rate sheet 2026.docx | 13ef4ec44799de5272bdbea33ff556c65f559b27b5141a31f904e789ac215225 | Opens. Internal checksums (CRC) good on every part | 6 | Effective February 1, 2026. |
| 19 | ?R (AR) | Customer security deposits ledger.xlsx | 10606 | 2026-02-27 16:22 | 2026-02-27 16:20 | 481 | 481-482, 486-489 | R | 10606 | Customer security deposits ledger.xlsx | 27d81a98a1f2960d9e59c298b202d440c2a42cdd694d785f410b05faf4bc6de7 | Opens. Internal checksums (CRC) good on every part. Balances add to the total | 3 | In two pieces. Skips 483-485, which belong to the live file Dock door assignments.xlsx. Ledger through 02/27/2026, total held 58,600.00. The only ledger found on the stick. |
| 20 | ?R (AR) | \~\$Customer security deposits ledger.xlsx | 165 | 2026-02-27 16:25 | 2026-02-27 16:25 | 490 | Not exported | T | 0 | None | n/a | By name and type |   | Excel lock file, left when the workbook was open. No records in it. |
| 21 | ?R (AR) | AR Aging 2026-02-28.xlsx | 16203 | 2026-03-04 17:02 | 2026-03-04 16:47 | 491 | 491-498 | R | 16203 | AR Aging 2026-02-28.xlsx | 1557f042f3b16e84995391b5ef7f883ac08f3c2eb54d83f6a92f73ba2a3adbf2 | Opens. Internal checksums (CRC) good on every part. Invoices add to the summary | 1 |   |
| 22 | ?R (AR) | AR Aging 2026-03-31.xlsx | 15909 | 2026-04-06 16:49 | 2026-04-06 16:34 | 673 | 673-680 | R | 15909 | AR Aging 2026-03-31.xlsx | 87b8001baff0012d60ad407b8f20b0aee4d642947c2e95b019184412869ad2c8 | Opens. Internal checksums (CRC) good on every part. Invoices add to the summary | 1 |   |
| 23 | ?R (AR) | \~\$AR Aging 2026-03-31.xlsx | 165 | 2026-04-06 16:52 | 2026-04-06 16:52 | 685 | Not exported | T | 0 | None | n/a | By name and type |   | Excel lock file, left when the workbook was open. No records in it. |
| 24 | ?EPOSITS (DEPOSITS) | ?CT25DEP.CSV | 6594 | 2025-11-04 09:23 | 2025-11-04 09:23 | 70 | 70-73 | R | 6594 | OCT25DEP.CSV | 40dee4bf0382cea953e70b2f599e8a100ac7943c76ae3feb3c6809a1e7cf82c2 | 118 lines counted and added. Both match the closing line | 2 | OCT from the heading inside the file, PERIOD 10/2025. 118 lines, total 58,209.51. Folder name has lost its first letter too. DEPOSITS is the only word that fits, and these are the deposit exports. |
| 25 | ?EPOSITS (DEPOSITS) | ?OV25DEP.CSV | 6101 | 2025-12-04 10:17 | 2025-12-04 10:17 | 153 | 153-155 | R | 6101 | NOV25DEP.CSV | 09dde94918499bab96f0cc007450f617c1233eaf6b8290f2f72b911d4fc7a20a | 109 lines counted and added. Both match the closing line | 2 | NOV from the heading inside the file, PERIOD 11/2025. 109 lines, total 48,519.13. |
| 26 | ?EPOSITS (DEPOSITS) | ?EC25DEP.CSV | 6155 | 2026-01-05 09:26 | 2026-01-05 09:26 | 228 | 228-231 | R | 6155 | DEC25DEP.CSV | fd9047eb54911f0908df8fbb81f959e067790b01effdce49712a5f5a01132268 | 110 lines counted and added. Both match the closing line | 2 | DEC from the heading inside the file, PERIOD 12/2025. 110 lines, total 53,026.63. |
| 27 | ?EPOSITS (DEPOSITS) | ?AN26DEP.CSV | 6647 | 2026-02-04 09:28 | 2026-02-04 09:28 | 357 | 357-360 | R | 6647 | JAN26DEP.CSV | de57bbb78d696d8137ffdda9d4a420f6d162b5f8740303ccdc381b1941a92ccc | 119 lines counted and added. Both match the closing line | 2 | JAN from the heading inside the file, PERIOD 01/2026. 119 lines, total 54,460.12. |
| 28 | ?EPOSITS (DEPOSITS) | ?EB26DEP.CSV | 5769 | 2026-03-04 10:01 | 2026-03-04 10:01 | 499 | 499-501 | R | 5769 | FEB26DEP.CSV | f9ffe1b9ae64f9425cd1fd637ac81cee56ef83814a9edc66bb0ac099d7f64199 | 103 lines counted and added. Both match the closing line | 2 | FEB from the heading inside the file, PERIOD 02/2026. 103 lines, total 47,231.14. |
| 29 | ?EPOSITS (DEPOSITS) | ?AR26DEP.CSV | 7078 | 2026-04-06 10:04 | 2026-04-06 10:04 | 681 | 681-684 | R | 7078 | MAR26DEP.CSV | 56f8269b8446e75e9300251d880c31dfd54e614648f418f7dc001888e5501c1c | 127 lines counted and added. Both match the closing line | 2 | MAR from the heading inside the file, PERIOD 03/2026. 127 lines, total 67,490.12. |
| 30 | ?EPOSITS (DEPOSITS) | ?PR26DEP.CSV | 5226 | 2026-05-04 09:14 | 2026-05-04 09:14 | 769 | 770 (last 1,536 bytes), 771 | P | 2666 | APR26DEP\_PARTIAL.CSV | 36aa0178f2fded0334b091335570ba0d949c3b30c8019f1f80487137e74fb1f0 | Lines counted and added. File end falls exactly at the directory size | 2 | APR from the 04/2026 dates and deposit numbers 2604-. Last 2,666 of 5,226 bytes. THERE: 48 whole lines, 04/21 (from CHEN09 on) to 04/28/2026, adding to 21,374.01, and the closing line. GONE: the title, the column headings and 45 of the 93 lines, 18,964.00 by subtraction from the file's own total. … |
| 31 | Temp logs | Copy of Freezer temps 2026-01.csv | 56444 | 2026-02-09 08:41 | 2026-02-09 08:41 | 361 | None | N | 0 | None | n/a | Clusters 361-388 checked |   | All 28 of its clusters (361-388) are now under the recovered part of Deposit slip 2026-03-20.jpg. No part of it is left. A live file named Freezer temps 2026-01.csv is still on the stick. |
| 32 | Scans | Deposit slip 2025-12-19.jpg | 91018 | 2025-12-19 14:32 | 2025-12-19 14:30 | 160 | 160-204 | R | 91018 | Deposit slip 2025-12-19.jpg | 435f286e0b193e6afd02d1edc5169a7746805a176c019a934c3c7bccf892d34d | Opens, full picture. Lines add to the slip total. Matches DEC25DEP.CSV | 8 | 9 items, 2,608.00. |
| 33 | Scans | Deposit slip 2026-01-23.jpg | 84029 | 2026-01-23 14:12 | 2026-01-23 14:10 | 308 | 308-349 | R | 84029 | Deposit slip 2026-01-23.jpg | 42fb88e0b9edc67aa152a624dde440f50732f2c1645a73419f3eed4b5597bf79 | Opens, full picture. Lines add to the slip total. Matches JAN26DEP.CSV | 8 | 6 items, 3,072.88. |
| 34 | Scans | Deposit slip 2026-03-20.jpg | 92524 | 2026-03-20 14:21 | 2026-03-20 14:20 | 361 | 361-388 | P | 57344 | Deposit slip 2026-03-20\_PARTIAL.jpg | abe246f0e3176152347c466339c67deb2b76147bebda6b2d484efaaf5ed09382 | Opens to the cut. The 9 whole lines match MAR26DEP.CSV | 8 | First 57,344 of 92,524 bytes. THERE: the heading, date and first 9 lines of the slip. The tenth (WARR37) is cut through. GONE: everything below that, including the slip total. It shows as plain grey, and some viewers may warn that the file is damaged. The last 18 clusters are in no free space on … |
| 35 | Scans | Deposit slip 2026-04-17.jpg | 80209 | 2026-04-17 14:40 | 2026-04-17 14:38 | 729 | 729-768 | R | 80209 | Deposit slip 2026-04-17.jpg | 021f1c2d763a742492307e5b4d87696e9f43da1374dcc2baa0a5445e2d8c8156 | Opens, full picture. Lines add to the slip total | 8 | 5 items, 2,016.50. The matching lines are in the lost part of APR26DEP.CSV. |

**Sheet: Linda's list**

| Records still needed - Riopelle Cold Storage, 2026-014 |   |   |   |   |   |
|---|---|---|---|---|---|
| L. Long, 06/10/2026. Nothing below was on the office PC or in the file room. |   |   |   |   |   |
| Item | Record | Needed for | Result (Found / Part / Not found) | Exported file(s) | What is missing |
| 1 | A/R aging at each month end, October 2025 through April 2026 | Collections, and the receivables line in the first report | Part | AR\\AR Aging 2025-10-31.xlsx<br>AR\\AR Aging 2025-11-30.xlsx<br>AR\\AR Aging 2025-12-31.xlsx<br>AR\\AR Aging 2026-01-31.xlsx<br>AR\\AR Aging 2026-02-28.xlsx<br>AR\\AR Aging 2026-03-31.xlsx | April 2026. There is no trace of an April aging on the stick. The other six month ends are whole. |
| 2 | Cash receipts export by month, October 2025 through April 2026 | Tie to the bank statements | Part | DEPOSITS\\OCT25DEP.CSV<br>DEPOSITS\\NOV25DEP.CSV<br>DEPOSITS\\DEC25DEP.CSV<br>DEPOSITS\\JAN26DEP.CSV<br>DEPOSITS\\FEB26DEP.CSV<br>DEPOSITS\\MAR26DEP.CSV<br>DEPOSITS\\APR26DEP\_PARTIAL.CSV | October to March are whole. April is the end of the month only: 48 of 93 lines, 21,374.01 of 40,338.01. Missing: 45 lines, 18,964.00 in all. That is everything before 04/21, and the 04/21 deposit may be short too.<br>The TOTAL on the last line of the April file is for the whole month, so the lines … |
| 3 | Customer security deposit ledger, latest version | Deposits owed back to customers | Found | AR\\Customer security deposits ledger.xlsx | Nothing missing from the file. It runs through 02/27/2026 and is the only ledger on the stick. Anything taken, applied or returned after that date is not in it. |
| 4 | 2025 write-off list | Compare to the 2025 tax return | Not found | None | The whole list. It was on the stick (Write-offs 2025.xlsx, 01/12/2026) but a later file was saved over it. Needs to come from somewhere else, for example whoever prepared the 2025 return. |
| 5 | Storage agreements, signed copies if there are any | Rates and lien rights by customer | Part | Contracts\\Storage Agreement 2024-118 Vernor Produce Co.pdf<br>Contracts\\Storage Agreement 2024-131 Gratiot Seafood Distributors.pdf<br>Contracts\\Storage Agreement 2025-104 Dequindre Poultry and Egg.pdf<br>Contracts\\Storage Agreement 2025-117 Kercheval Creamery UNSIGNED.pdf<br>Contracts\\Storage … | Signed, 3: Vernor Produce, Gratiot Seafood, Dequindre Poultry &amp; Egg.<br>Unsigned, 2: Kercheval Creamery, St. Aubin Packing. Ask both for signed copies.<br>No agreement on the stick for the other 33 of the 38 customers on the March aging. |
| 6 | 2026 rate sheet | Check the February-April billing | Found | AR\\Rate sheet 2026.docx | Nothing. Effective February 1, 2026. Also shows the 2025 rates. |
| 7 | Occupancy by room, 2025 and 2026 | Space we can sell; buyer questions | Part | Office\\Occupancy 2026 Q1.xlsx | All of 2025. The file was on the stick (Occupancy 2025.xlsx) but a later file was saved over it.<br>For 2026, nothing after 03/31. |
| 8 | Deposit slip scans, December 2025 through April 2026 | Spot check against item 2. Whatever is there. | Part | Scans\\Deposit slip 2025-12-19.jpg<br>Scans\\Deposit slip 2026-01-23.jpg<br>Scans\\Deposit slip 2026-03-20\_PARTIAL.jpg<br>Scans\\Deposit slip 2026-04-17.jpg | 03/20/2026 is the top of the slip only: 9 whole lines, a tenth cut through, no slip total.<br>No slip for February, and only one date in each other month. The bank can supply the rest. |

**Sheet: Codes and rules**

| Status codes |   |
|---|---|
| R | Recovered whole. Opens, and the content is the file's own from start to end. |
| P | Part recovered. Export what is genuinely from the file and nothing else. Say in Notes what is there and what is gone. |
| N | Not recoverable. Name and dates only. Say in Notes what is sitting on its space now. |
| T | System or program temp file (Office \~\$ and \~WRL files and the like). Log it, do not export it. |
| H | Held back. Personal item with nothing to do with the business (resume, medical, family). Log it, do not export it, do not describe the content. |
| House rules |   |
| 1 | One row for every deleted file with a directory entry, whatever its status. Deleted folders do not need a row. |
| 2 | Work from the image. Check its hash first and write the result in the header. |
| 3 | Times go in as the directory shows them (local time on the stick). Do not convert. |
| 4 | Where the first character of a name is lost, type ? for it under 'File name as found'. Give the exported file its proper name if you can tell what it was, and say in Notes how you could tell. |
| 5 | Export into the original folders. Put \_PARTIAL at the end of the file name, before the extension, for anything with status P. |
| 6 | Export files exactly as recovered. Do not open and re-save them. |
| 7 | Live files are not logged or exported here. Soo-ah has already copied them. |
