# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## corrected\_copy/HBANK\_plan14\_corrected.db

[Open the file](output/corrected_copy/HBANK_plan14_corrected.db) · SQLite database, 2.5 MB

**Table: employer** (42 rows)

| employer\_no | name |
|---|---|
| 0107 | Bowery Interior Systems Corp |
| 0118 | Castellane Mechanical Inc |
| 0126 | Gravesend Ceiling &amp; Partition |
| 0139 | Tri-Boro Acoustics LLC |
| 0152 | Maspeth Sheet Metal Works |
| 0171 | Corlears Hook Contracting |
| 0188 | Delancey Drywall &amp; Carpentry |
| 0203 | Ninth Avenue Ventilation Corp |
| 0219 | Pelham Bay Interiors |
| 0236 | Bellweather Mechanical LLC |
| 0254 | Hunts Point Duct &amp; Damper |
| 0277 | Cortlandt Raised Floor Co |
| 0291 | Wallabout Contracting Corp |
| 0312 | Flatlands Insulation Inc |
| 0337 | Kingsbridge Partition Co |

… (27 more rows in the original file)

**Table: member** (1,034 rows)

| member\_id | name | local\_no | plan\_cd |
|---|---|---|---|
| 0004465 | VARGAS, P | 14B | 14 |
| 0004935 | PAGAN, E | 14A | 14 |
| 0006178 | GORDON, R | 14B | 14 |
| 0006331 | WATSON, A | 14A | 14 |
| 0006831 | BONILLA, W | 14A | 14 |
| 0006846 | GALLAGHER, P | 14C | 14 |
| 0007615 | CORREA, K M | 14B | 14 |
| 0007699 | SULLIVAN, R W | 14C | 14 |
| 0008414 | PEREIRA, S K | 14C | 14 |
| 0008447 | CORREA, H | 14C | 14 |
| 0008544 | MCKENNA, L N | 14C | 14 |
| 0009031 | SINGH, S B | 14C | 14 |
| 0009287 | HERRERA, W C | 14C | 14 |
| 0009577 | DIALLO, D E | 14A | 14 |
| 0010791 | WEISS, D N | 14B | 14 |

… (1,019 more rows in the original file)

**Table: opening\_balance** (1,034 rows)

| member\_id | as\_of | hours | covered |
|---|---|---|---|
| 0004465 | 2025-12-31 | 208 | 1 |
| 0004935 | 2025-12-31 | 758.25 | 1 |
| 0006178 | 2025-12-31 | 151.5 | 1 |
| 0006331 | 2025-12-31 | 190 | 1 |
| 0006831 | 2025-12-31 | 521 | 1 |
| 0006846 | 2025-12-31 | 256.25 | 1 |
| 0007615 | 2025-12-31 | 161.25 | 1 |
| 0007699 | 2025-12-31 | 0 | 0 |
| 0008414 | 2025-12-31 | 513 | 1 |
| 0008447 | 2025-12-31 | 519.25 | 1 |
| 0008544 | 2025-12-31 | 0 | 0 |
| 0009031 | 2025-12-31 | 133.75 | 1 |
| 0009287 | 2025-12-31 | 557 | 1 |
| 0009577 | 2025-12-31 | 482.5 | 1 |
| 0010791 | 2025-12-31 | 294.75 | 1 |

… (1,019 more rows in the original file)

**Table: report\_batch** (420 rows)

| batch\_id | plan\_cd | employer\_no | source | received\_at | loaded\_at | line\_count | total\_hours |
|---|---|---|---|---|---|---|---|
| 2601-0211 | 14 | 0358 | WEB | 2026-01-05T13:06:43Z | 2026-01-05T13:18:26Z | 25 | 3173.25 |
| 2601-0215 | 14 | 0107 | WEB | 2026-01-05T13:46:21Z | 2026-01-05T14:15:48Z | 24 | 3068 |
| 2601-0221 | 14 | 0612 | SFTP | 2026-01-05T16:51:51Z | 2026-01-05T17:43:10Z | 60 | 4166.5 |
| 2601-0225 | 14 | 0254 | WEB | 2026-01-05T18:21:26Z | 2026-01-05T18:55:43Z | 30 | 3944.85 |
| 2601-0231 | 14 | 0427 | PAPER | 2026-01-05T19:35:01Z | 2026-01-06T17:35:01Z | 16 | 2201 |
| 2601-0239 | 14 | 0904 | WEB | 2026-01-05T20:18:17Z | 2026-01-05T21:04:00Z | 52 | 3575.66 |
| 2601-0243 | 14 | 0718 | SFTP | 2026-01-05T20:52:12Z | 2026-01-05T21:43:16Z | 54 | 3675.5 |
| 2601-0250 | 14 | 0171 | WEB | 2026-01-06T14:54:50Z | 2026-01-06T15:47:43Z | 18 | 2452.8 |
| 2601-0254 | 14 | 0655 | SFTP | 2026-01-06T14:55:18Z | 2026-01-06T15:42:45Z | 23 | 2977.3 |
| 2601-0256 | 14 | 0759 | PAPER | 2026-01-06T16:36:38Z | 2026-01-07T16:36:38Z | 18 | 2094.75 |
| 2601-0257 | 14 | 0126 | SFTP | 2026-01-06T17:40:35Z | 2026-01-06T17:59:27Z | 49 | 3194.25 |
| 2601-0262 | 14 | 0496 | WEB | 2026-01-06T19:49:24Z | 2026-01-06T20:24:31Z | 20 | 2685.75 |
| 2601-0267 | 14 | 0139 | WEB | 2026-01-07T14:27:21Z | 2026-01-07T14:33:31Z | 21 | 2843.5 |
| 2601-0273 | 14 | 0704 | WEB | 2026-01-07T18:26:51Z | 2026-01-07T18:56:33Z | 21 | 3052.25 |
| 2601-0276 | 14 | 0236 | SFTP | 2026-01-07T18:51:13Z | 2026-01-07T19:24:00Z | 58 | 4039.75 |

… (405 more rows in the original file)

**Table: report\_line** (14,173 rows)

| batch\_id | line\_no | member\_id | work\_month | job\_no | hours |
|---|---|---|---|---|---|
| 2601-0211 | 1 | 0018071 | 2025-12 | 3434 | 144 |
| 2601-0211 | 2 | 1229248 | 2025-12 | 3592 | 160 |
| 2601-0211 | 3 | 1296969 | 2025-12 | 3592 | 73.75 |
| 2601-0211 | 4 | 1204900 | 2025-12 | 3592 | 160 |
| 2601-0211 | 5 | 0034355 | 2025-12 | 3592 | 98.25 |
| 2601-0211 | 6 | 0974270 | 2025-12 | 6188 | 28.25 |
| 2601-0211 | 7 | 0047091 | 2025-12 | 3592 | 160 |
| 2601-0211 | 8 | 1263261 | 2025-12 | 6188 | 152 |
| 2601-0211 | 9 | 0092751 | 2025-12 | 3592 | 99.5 |
| 2601-0211 | 10 | 0825748 | 2025-12 | 3592 | 159 |
| 2601-0211 | 11 | 0690080 | 2025-12 | 6188 | 160 |
| 2601-0211 | 12 | 0117281 | 2025-12 | 3592 | 102.25 |
| 2601-0211 | 13 | 0481190 | 2025-12 | 3592 | 152 |
| 2601-0211 | 14 | 0008414 | 2025-12 | 3592 | 116 |
| 2601-0211 | 15 | 0768324 | 2025-12 | 3592 | 160 |

… (14,158 more rows in the original file)

**Table: hours\_posted** (13,730 rows)

| post\_id | run\_month | attempt | member\_id | employer\_no | work\_month | hours | batch\_id | line\_no |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01 | 1 | 1355939 | 0107 | 2025-12 | 160 | 2601-0215 | 1 |
| 2 | 2026-01 | 1 | 0154272 | 0107 | 2025-12 | 74.5 | 2601-0215 | 2 |
| 3 | 2026-01 | 1 | 0836845 | 0107 | 2025-12 | 160 | 2601-0215 | 3 |
| 4 | 2026-01 | 1 | 0036392 | 0107 | 2025-12 | 135.5 | 2601-0215 | 4 |
| 5 | 2026-01 | 1 | 1388399 | 0107 | 2025-12 | 141.25 | 2601-0215 | 5 |
| 6 | 2026-01 | 1 | 0543852 | 0107 | 2025-12 | 160 | 2601-0215 | 6 |
| 7 | 2026-01 | 1 | 1373558 | 0107 | 2025-12 | 152 | 2601-0215 | 7 |
| 8 | 2026-01 | 1 | 1381864 | 0107 | 2025-12 | 139.75 | 2601-0215 | 8 |
| 9 | 2026-01 | 1 | 0690550 | 0107 | 2025-12 | 152 | 2601-0215 | 9 |
| 10 | 2026-01 | 1 | 0513122 | 0107 | 2025-12 | 136 | 2601-0215 | 10 |
| 11 | 2026-01 | 1 | 0095266 | 0107 | 2025-12 | 43 | 2601-0215 | 11 |
| 12 | 2026-01 | 1 | 1205509 | 0107 | 2025-12 | 160 | 2601-0215 | 12 |
| 13 | 2026-01 | 1 | 0834704 | 0107 | 2025-12 | 137.75 | 2601-0215 | 13 |
| 14 | 2026-01 | 1 | 0076115 | 0107 | 2025-12 | 168 | 2601-0215 | 14 |
| 15 | 2026-01 | 1 | 0488836 | 0107 | 2025-12 | 30 | 2601-0215 | 15 |

… (13,715 more rows in the original file)

**Table: recip\_hours** (370 rows)

| recip\_id | run\_month | attempt | traveler\_id | employer\_no | work\_month | hours | batch\_id | line\_no |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01 | 1 | 0509226T | 0152 | 2025-12 | 90 | 2601-0326 | 3 |
| 2 | 2026-01 | 1 | 0036587T | 0152 | 2025-12 | 124.25 | 2601-0326 | 10 |
| 3 | 2026-01 | 1 | 0763459T | 0152 | 2025-12 | 114.5 | 2601-0326 | 21 |
| 4 | 2026-01 | 1 | 0629939T | 0152 | 2025-12 | 93 | 2601-0326 | 38 |
| 5 | 2026-01 | 1 | 0671467T | 0188 | 2025-12 | 127.5 | 2601-0352 | 21 |
| 6 | 2026-01 | 1 | 0704514T | 0188 | 2025-12 | 121.25 | 2601-0352 | 30 |
| 7 | 2026-01 | 1 | 0836845T | 0188 | 2025-12 | 157 | 2601-0352 | 38 |
| 8 | 2026-01 | 1 | 0023214T | 0188 | 2025-12 | 151.25 | 2601-0352 | 43 |
| 9 | 2026-01 | 1 | 0730276T | 0188 | 2025-12 | 164.5 | 2601-0352 | 48 |
| 10 | 2026-01 | 1 | 0887663T | 0188 | 2025-12 | 155.25 | 2601-0352 | 60 |
| 11 | 2026-01 | 1 | 0058648T | 0254 | 2025-12 | 134.25 | 2601-0225 | 1 |
| 12 | 2026-01 | 1 | 0006846T | 0254 | 2025-12 | 148.75 | 2601-0225 | 2 |
| 13 | 2026-01 | 1 | 0620010T | 0254 | 2025-12 | 95.25 | 2601-0225 | 3 |
| 14 | 2026-01 | 1 | 0967247T | 0254 | 2025-12 | 112.75 | 2601-0225 | 13 |
| 15 | 2026-01 | 1 | 0063264T | 0254 | 2025-12 | 161.5 | 2601-0225 | 18 |

… (355 more rows in the original file)

**Table: suspense** (20 rows)

| susp\_id | run\_month | attempt | raw\_id | employer\_no | work\_month | hours | batch\_id | line\_no | reason |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01 | 1 | 0886435 | 0427 | 2025-12 | 73.5 | 2601-0231 | 5 | ID NOT ON FILE |
| 2 | 2026-01 | 1 | 0418333 | 0812 | 2025-12 | 133.75 | 2601-0360 | 7 | ID NOT ON FILE |
| 3 | 2026-02 | 1 | 0820348 | 0733 | 2026-01 | 76.25 | 2602-0417 | 17 | ID NOT ON FILE |
| 4 | 2026-03 | 1 | 0408353 | 0562 | 2026-02 | 123.25 | 2603-0372 | 21 | ID NOT ON FILE |
| 5 | 2026-03 | 1 | 0675717 | 0704 | 2026-02 | 133.75 | 2603-0362 | 19 | ID NOT ON FILE |
| 6 | 2026-04 | 1 | 0602012 | 0219 | 2026-03 | 84.5 | 2604-0234 | 4 | ID NOT ON FILE |
| 7 | 2026-04 | 1 | 0716157 | 0337 | 2026-03 | 72.25 | 2604-0349 | 7 | ID NOT ON FILE |
| 8 | 2026-04 | 1 | 0673674 | 0812 | 2026-03 | 121 | 2604-0332 | 3 | ID NOT ON FILE |
| 9 | 2026-05 | 1 | 0152727 | 0139 | 2026-04 | 118.5 | 2605-0378 | 3 | ID NOT ON FILE |
| 58 | 2026-05 | 1 | 0521460 | 0277 | 2026-04 | 63.75 | 2605-0409 | 13 | ID NOT ON FILE |
| 101 | 2026-05 | 1 | 0218478 | 0612 | 2026-04 | 128.5 | 2605-0284 | 3 | ID NOT ON FILE |
| 146 | 2026-06 | 1 | 1190381 | 0107 | 2026-05 | 92.75 | 2606-0345 | 25 | ID NOT ON FILE |
| 147 | 2026-06 | 1 | 0812887 | 0203 | 2026-05 | 116.75 | 2606-0398 | 23 | ID NOT ON FILE |
| 232 | 2026-06 | 1 | 0219793 | 0704 | 2026-05 | 115 | 2606-0341 | 23 | ID NOT ON FILE |
| 361 | 2026-07 | 2 | 0057391 | 0655 | 2026-06 | 150 | 2607-0366 | 1 | ID NOT ON FILE |

… (5 more rows in the original file)

**Table: bank\_adj** (95 rows)

| adj\_id | member\_id | run\_month | hours | reason\_cd | note | entered\_by | entered\_on |
|---|---|---|---|---|---|---|---|
| 2201 | 0097529 | 2026-02 | 140 | MIL | USERRA - orders on file | SL | 2026-02-10 |
| 2204 | 0023462 | 2026-03 | 70 | DIS | Workers comp, wkly credit | SL | 2026-03-04 |
| 2207 | 0044845 | 2026-03 | 86.9 | STB | Emp 0538 wk mo 01/26, 86.90 hrs per pay stubs | SL | 2026-02-24 |
| 2210 | 0097529 | 2026-03 | 140 | MIL | USERRA - orders on file | SL | 2026-03-06 |
| 2213 | 0028619 | 2026-04 | 37 | AUD | Payroll audit 26-172 finding, emp 0358 | EC | 2026-04-03 |
| 2216 | 0029741 | 2026-04 | 140 | DIS | NYS DBL claim, 35 hrs/wk | SL | 2026-04-10 |
| 2219 | 0206230 | 2026-04 | 140 | DIS | NYS DBL claim, 35 hrs/wk | SL | 2026-04-10 |
| 2222 | 0504243 | 2026-04 | 105 | DIS | DBL claim ext to 04/28 | SL | 2026-04-03 |
| 2225 | 0578722 | 2026-04 | 140 | MIL | USERRA - orders on file | SL | 2026-04-07 |
| 2228 | 0020895 | 2026-05 | 140 | MIL | USERRA - orders on file | SL | 2026-05-11 |
| 2231 | 0029741 | 2026-05 | 105 | DIS | DBL claim ext to 05/28 | SL | 2026-05-07 |
| 2234 | 0055286 | 2026-05 | 70 | DIS | Workers comp, wkly credit | SL | 2026-05-13 |
| 2237 | 0206230 | 2026-05 | 140 | DIS | DBL claim ext to 05/28 | SL | 2026-05-08 |
| 2240 | 0425203 | 2026-05 | 162.25 | STB | Emp 0219 wk mo 03/26, 162.25 hrs per pay stubs | SK | 2026-04-27 |
| 2243 | 0504243 | 2026-05 | 105 | DIS | NYS DBL claim, 35 hrs/wk | SL | 2026-05-12 |

… (80 more rows in the original file)

**Table: bank\_ledger** (10,340 rows)

| run\_month | member\_id | opening | credited | adjusted | available | charged | covered | closing |
|---|---|---|---|---|---|---|---|---|
| 2026-01 | 0004465 | 208 | 0 | 0 | 208 | 130 | 1 | 78 |
| 2026-02 | 0004465 | 78 | 224.5 | 0 | 302.5 | 130 | 1 | 172.5 |
| 2026-03 | 0004465 | 172.5 | 126 | 0 | 298.5 | 130 | 1 | 168.5 |
| 2026-04 | 0004465 | 168.5 | 0 | 0 | 168.5 | 130 | 1 | 38.5 |
| 2026-05 | 0004465 | 38.5 | 94.5 | 0 | 133 | 130 | 1 | 3 |
| 2026-06 | 0004465 | 3 | 165.25 | 0 | 168.25 | 140 | 1 | 28.25 |
| 2026-07 | 0004465 | 28.25 | 97 | 0 | 125.25 | 0 | 0 | 125.25 |
| 2026-08 | 0004465 | 125.25 | 123.75 | 0 | 249 | 140 | 1 | 109 |
| 2026-09 | 0004465 | 109 | 86.5 | 0 | 195.5 | 140 | 1 | 55.5 |
| 2026-10 | 0004465 | 55.5 | 93.5 | 0 | 149 | 140 | 1 | 9 |
| 2026-01 | 0004935 | 758.25 | 0 | 0 | 758.25 | 130 | 1 | 628.25 |
| 2026-02 | 0004935 | 628.25 | 79 | 0 | 707.25 | 130 | 1 | 577.25 |
| 2026-03 | 0004935 | 577.25 | 90.5 | 0 | 667.75 | 130 | 1 | 537.75 |
| 2026-04 | 0004935 | 537.75 | 76 | 0 | 613.75 | 130 | 1 | 483.75 |
| 2026-05 | 0004935 | 483.75 | 171 | 0 | 654.75 | 130 | 1 | 524.75 |

… (10,325 more rows in the original file)

**Table: checkpoint** (10 rows)

| run\_month | plan\_cd | step | last\_count | written\_at |
|---|---|---|---|---|
| 2026-01 | 14 | HBK200 | 1250 | 2026-01-16 00:46:50 |
| 2026-02 | 14 | HBK200 | 1250 | 2026-02-16 00:46:36 |
| 2026-03 | 14 | HBK200 | 1250 | 2026-03-16 00:46:56 |
| 2026-04 | 14 | HBK200 | 1250 | 2026-04-16 00:46:17 |
| 2026-05 | 14 | HBK200 | 1250 | 2026-05-16 00:46:33 |
| 2026-06 | 14 | HBK200 | 1250 | 2026-06-16 00:46:32 |
| 2026-07 | 14 | HBK200 | 1250 | 2026-07-16 01:31:41 |
| 2026-08 | 14 | HBK200 | 1250 | 2026-08-16 00:46:48 |
| 2026-09 | 14 | HBK200 | 1250 | 2026-09-16 04:14:17 |
| 2026-10 | 14 | HBK200 | 1250 | 2026-10-16 06:22:14 |

**Table: run\_log** (62 rows)

| log\_id | run\_month | plan\_cd | step | attempt | started\_at | ended\_at | rc | message |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-01 | 14 | HBK200 | 1 | 2026-01-16 00:46:48 | 2026-01-16 00:46:51 | 0 | POSTED 1322 RECIP 36 SUSPENSE 2 |
| 2 | 2026-01 | 14 | HBK300 | 1 | 2026-01-16 00:46:53 | 2026-01-16 00:46:57 | 0 | MEMBERS 1034 COVERED 938 TERM 74 |
| 3 | 2026-01 | 14 | HBK400 | 1 | 2026-01-16 00:46:59 | 2026-01-16 00:46:59 | 0 | IN BALANCE |
| 4 | 2026-02 | 14 | HBK200 | 1 | 2026-02-16 00:46:34 | 2026-02-16 00:46:37 | 0 | POSTED 1342 RECIP 41 SUSPENSE 1 |
| 5 | 2026-02 | 14 | HBK300 | 1 | 2026-02-16 00:46:39 | 2026-02-16 00:46:43 | 0 | MEMBERS 1034 COVERED 927 TERM 53 |
| 6 | 2026-02 | 14 | HBK400 | 1 | 2026-02-16 00:46:45 | 2026-02-16 00:46:45 | 0 | IN BALANCE |
| 7 | 2026-03 | 14 | HBK200 | 1 | 2026-03-16 00:46:54 | 2026-03-16 00:46:57 | 0 | POSTED 1369 RECIP 32 SUSPENSE 2 |
| 8 | 2026-03 | 14 | HBK300 | 1 | 2026-03-16 00:46:59 | 2026-03-16 00:47:03 | 0 | MEMBERS 1034 COVERED 914 TERM 62 |
| 9 | 2026-03 | 14 | HBK400 | 1 | 2026-03-16 00:47:05 | 2026-03-16 00:47:05 | 0 | IN BALANCE |
| 10 | 2026-04 | 14 | HBK200 | 1 | 2026-04-16 00:46:15 | 2026-04-16 00:46:18 | 0 | POSTED 1355 RECIP 43 SUSPENSE 3 |
| 11 | 2026-04 | 14 | HBK300 | 1 | 2026-04-16 00:46:20 | 2026-04-16 00:46:24 | 0 | MEMBERS 1034 COVERED 914 TERM 60 |
| 12 | 2026-04 | 14 | HBK400 | 1 | 2026-04-16 00:46:26 | 2026-04-16 00:46:26 | 0 | IN BALANCE |
| 13 | 2026-05 | 14 | HBK200 | 1 | 2026-05-16 00:46:31 | 2026-05-16 00:46:34 | 0 | POSTED 1259 RECIP 36 SUSPENSE 137 |
| 14 | 2026-05 | 14 | HBK300 | 1 | 2026-05-16 00:46:36 | 2026-05-16 00:46:40 | 0 | MEMBERS 1034 COVERED 898 TERM 64 |
| 15 | 2026-05 | 14 | HBK400 | 1 | 2026-05-16 00:46:42 | 2026-05-16 00:46:42 | 0 | IN BALANCE |

… (47 more rows in the original file)

## corrected\_copy/HBANK\_plan14\_corrected\_repair\_log.csv

[Open the file](output/corrected_copy/HBANK_plan14_corrected_repair_log.csv) · CSV table, 240 KB

| action | member\_or\_traveler\_id | id\_as\_received | employer\_no | work\_month | hours | batch\_id | line\_no | file\_before | run\_before | file\_after | run\_after | reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LINE | 0048612 | 0048612 | 0203 | 2025-12 | 64.00 | 2601-0380 | 1 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1371521 | 1371521 | 0203 | 2025-12 | 107.25 | 2601-0380 | 2 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0619072 | 0619072 | 0203 | 2025-12 | 152.00 | 2601-0380 | 3 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1361223 | 1361223 | 0203 | 2025-12 | 32.50 | 2601-0380 | 4 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1275330 | 1275330 | 0203 | 2025-12 | 144.00 | 2601-0380 | 5 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0202659 | 0202659 | 0203 | 2025-12 | 163.00 | 2601-0380 | 6 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0670240 | 0670240 | 0203 | 2025-12 | 160.00 | 2601-0380 | 7 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0634251 | 0634251 | 0203 | 2025-12 | 98.50 | 2601-0380 | 8 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1162368 | 1162368 | 0203 | 2025-12 | 121.25 | 2601-0380 | 9 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0059295 | 0059295 | 0203 | 2025-12 | 84.25 | 2601-0380 | 10 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0643665 | 0643665 | 0203 | 2025-12 | 146.75 | 2601-0380 | 11 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0034939 | 0034939 | 0203 | 2025-12 | 160.00 | 2601-0380 | 12 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0070870 | 0070870 | 0203 | 2025-12 | 144.00 | 2601-0380 | 13 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0173069 | 0173069 | 0203 | 2025-12 | 144.00 | 2601-0380 | 14 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0041500 | 0041500 | 0203 | 2025-12 | 90.50 | 2601-0380 | 15 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0410406 | 0410406 | 0203 | 2025-12 | 160.00 | 2601-0380 | 16 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0519367 | 0519367 | 0203 | 2025-12 | 107.25 | 2601-0380 | 17 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0064561 | 0064561 | 0203 | 2025-12 | 136.00 | 2601-0380 | 18 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0410698 | 0410698 | 0203 | 2025-12 | 168.00 | 2601-0380 | 19 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0783058 | 0783058 | 0203 | 2025-12 | 144.00 | 2601-0380 | 20 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0093375 | 0093375 | 0203 | 2025-12 | 136.00 | 2601-0380 | 21 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0286236 | 0286236 | 0203 | 2025-12 | 168.00 | 2601-0380 | 22 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0031086 | 0031086 | 0203 | 2025-12 | 150.25 | 2601-0380 | 23 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0033144 | 0033144 | 0562 | 2025-12 | 167.25 | 2601-0384 | 1 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0020758 | 0020758 | 0562 | 2025-12 | 152.00 | 2601-0384 | 2 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0573265T | 0573265T | 0562 | 2025-12 | 95.00 | 2601-0384 | 3 | TRAVELER FILE | 2026-02 | TRAVELER FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1305086 | 1305086 | 0562 | 2025-12 | 152.00 | 2601-0384 | 4 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0053900 | 0053900 | 0562 | 2025-12 | 136.00 | 2601-0384 | 5 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0020914 | 0020914 | 0562 | 2025-12 | 101.75 | 2601-0384 | 6 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0747749 | 0747749 | 0562 | 2025-12 | 160.00 | 2601-0384 | 7 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0074701 | 0074701 | 0562 | 2025-12 | 112.25 | 2601-0384 | 8 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0098113 | 0098113 | 0562 | 2025-12 | 103.00 | 2601-0384 | 9 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0492986 | 0492986 | 0562 | 2025-12 | 152.00 | 2601-0384 | 10 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0488085 | 0488085 | 0562 | 2025-12 | 152.00 | 2601-0384 | 11 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0960846 | 0960846 | 0562 | 2025-12 | 25.00 | 2601-0384 | 12 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0790961 | 0790961 | 0562 | 2025-12 | 160.00 | 2601-0384 | 13 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1312097 | 1312097 | 0562 | 2025-12 | 160.00 | 2601-0384 | 14 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0905559 | 0905559 | 0562 | 2025-12 | 160.00 | 2601-0384 | 15 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1152713 | 1152713 | 0562 | 2025-12 | 155.75 | 2601-0384 | 16 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0013378 | 0013378 | 0562 | 2025-12 | 144.00 | 2601-0384 | 17 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0230615 | 0230615 | 0562 | 2025-12 | 98.00 | 2601-0384 | 18 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0308588T | 0308588T | 0562 | 2025-12 | 94.75 | 2601-0384 | 19 | TRAVELER FILE | 2026-02 | TRAVELER FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1258360 | 1258360 | 0562 | 2025-12 | 125.50 | 2601-0384 | 20 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0616599 | 0616599 | 0562 | 2025-12 | 152.00 | 2601-0384 | 21 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1239419 | 1239419 | 0562 | 2025-12 | 168.75 | 2601-0384 | 22 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0048851 | 0048851 | 0562 | 2025-12 | 160.00 | 2601-0384 | 23 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0150065T | 0150065T | 0562 | 2025-12 | 157.75 | 2601-0384 | 24 | TRAVELER FILE | 2026-02 | TRAVELER FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0071005 | 0071005 | 0562 | 2025-12 | 144.00 | 2601-0384 | 25 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 1114003 | 1114003 | 0562 | 2025-12 | 159.25 | 2601-0384 | 26 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0372161 | 0372161 | 0562 | 2025-12 | 160.00 | 2601-0384 | 27 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0649768 | 0649768 | 0562 | 2025-12 | 160.00 | 2601-0384 | 28 | HOURS FILE | 2026-02 | HOURS FILE | 2026-01 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0742166 | 0742166 | 0291 | 2026-01 | 152.00 | 2602-0445 | 1 | HOURS FILE | 2026-03 | HOURS FILE | 2026-02 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0596670 | 0596670 | 0291 | 2026-01 | 160.00 | 2602-0445 | 2 | HOURS FILE | 2026-03 | HOURS FILE | 2026-02 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0552208 | 0552208 | 0291 | 2026-01 | 144.00 | 2602-0445 | 3 | HOURS FILE | 2026-03 | HOURS FILE | 2026-02 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0370927 | 0370927 | 0291 | 2026-01 | 168.00 | 2602-0445 | 4 | HOURS FILE | 2026-03 | HOURS FILE | 2026-02 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0043575 | 0043575 | 0291 | 2026-01 | 152.00 | 2602-0445 | 5 | HOURS FILE | 2026-03 | HOURS FILE | 2026-02 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0055341 | 0055341 | 0291 | 2026-01 | 136.00 | 2602-0445 | 6 | HOURS FILE | 2026-03 | HOURS FILE | 2026-02 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0592327 | 0592327 | 0291 | 2026-01 | 152.00 | 2602-0445 | 7 | HOURS FILE | 2026-03 | HOURS FILE | 2026-02 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |
| LINE | 0277667 | 0277667 | 0291 | 2026-01 | 108.25 | 2602-0445 | 8 | HOURS FILE | 2026-03 | HOURS FILE | 2026-02 | RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE |

… (1,645 more rows in the original file)

## corrected\_copy/HBANK\_plan14\_corrected\_repair\_print.txt

[Open the file](output/corrected_copy/HBANK_plan14_corrected_repair_print.txt) · text, 72 KB

```
05:04:53 HBK300  PLAN 14 RUN 2026-01 COVERAGE MONTH 2026-02
05:04:53 HBK300  MEMBERS ROLLED    1,034
05:04:53 HBK300  COVERED             944
05:04:53 HBK300  NOT COVERED          90
05:04:53 HBK300  TERMINATIONS         70   SEE HBK310
05:04:53 HBK300  ENDED RC=0000

HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1
RUN 2026-01         PLAN 14  TERMINATIONS EFFECTIVE 2026-02-01         12/12/2026

 MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE
 -------  ------------------------  --------  --------  --------  ---------  -------
 0013335  SERRANO, W                    0.00      0.00      0.00       0.00   130.00
 0014013  ESPINAL, F T                  0.00     92.75      0.00      92.75   130.00
 0018162  ZHENG, K K                   28.00     91.00      0.00     119.00   130.00
 0026617  GRIFFIN, Y                    0.00    123.25      0.00     123.25   130.00
 0029569  IANNUZZI, L N                97.50      0.00      0.00      97.50   130.00
 0048612  ADAMS, W T                    0.00     64.00      0.00      64.00   130.00
 0051663  WARD, L W                    72.00      0.00      0.00      72.00   130.00
 0057905  CARDONA, K                    0.00      0.00      0.00       0.00   130.00
 0059490  POLANCO, Y                   71.75     45.75      0.00     117.50   130.00
 0065713  RYAN, Y P                    32.00     92.50      0.00     124.50   130.00
 0067142  CARDONA, E                    8.50    105.90      0.00     114.40   130.00
 0074701  CONNOLLY, B                   8.00    112.25      0.00     120.25   130.00
 0081383  DELACRUZ, T N                 0.00      0.00      0.00       0.00   130.00
 0082544  GALLAGHER, T                  0.00      0.00      0.00       0.00   130.00
 0086375  TORRES, C                     9.10    113.30      0.00     122.40   130.00
 0092355  ZHENG, V                     87.50      0.00      0.00      87.50   130.00
 0098316  SMITH, E B                   10.75      0.00      0.00      10.75   130.00
 0123820  THOMAS, L W                  94.25      0.00      0.00      94.25   130.00
 0161564  SANTANA, W J                  0.00      0.00      0.00       0.00   130.00
 0229425  WILLIAMS, L                  46.50      0.00      0.00      46.50   130.00
 0237112  URENA, V N                    1.00    123.25      0.00     124.25   130.00
 0262127  CUMMINGS, Y B               129.00      0.00      0.00     129.00   130.00
 0277667  HEALY, R B                   49.00      0.00      0.00      49.00   130.00
 0278192  GRIFFIN, G                    0.00      0.00      0.00       0.00   130.00
 0308588  KUMAR, C                     28.50     82.25      0.00     110.75   130.00
 0325829  RAMOS, R B                    0.00    110.75      0.00     110.75   130.00
 0398596  BERNSTEIN, H P               14.25      0.00      0.00      14.25   130.00
 0440686  BENITEZ, O                   98.75      0.00      0.00      98.75   130.00
 0458118  ANDERSEN, C K                 0.00     57.25      0.00      57.25   130.00
 0466517  RAMIREZ, A N                 23.50     76.50      0.00     100.00   130.00
 0488836  OLIVEIRA, O                  36.00     30.00      0.00      66.00   130.00
 0526614  MCGRATH, J                    9.00    108.75      0.00     117.75   130.00
 0528580  WALKER, T                    18.75      0.00      0.00      18.75   130.00
 0581100  PENA, K J                    79.50      0.00      0.00      79.50   130.00
 0621020  MARTE, D A                   12.50      0.00      0.00      12.50   130.00
 0662676  RIVERA, E                    93.25      0.00      0.00      93.25   130.00
 0671467  VEGA, T                      42.25      0.00      0.00      42.25   130.00
 0676561  GALLO, N J                   74.25      0.00      0.00      74.25   130.00
 0711840  QUINONES, R                 126.25      0.00      0.00     126.25   130.00
 0718749  BAPTISTE, O H                 0.00      0.00      0.00       0.00   130.00
 0721748  JACKSON, T W                 33.00      0.00      0.00      33.00   130.00
 0735695  ABREU, V                     26.50    101.70      0.00     128.20   130.00
 0797376  RIORDAN, G A                  0.75     61.50      0.00      62.25   130.00
 0806078  MORALES, B F                 92.50      0.00      0.00      92.50   130.00
 0864020  ACOSTA, A J                  31.25      0.00      0.00      31.25   130.00

HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   2
RUN 2026-01         PLAN 14  TERMINATIONS EFFECTIVE 2026-02-01         12/12/2026

 MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE
 -------  ------------------------  --------  --------  --------  ---------  -------
 0892731  ESTRADA, T                    7.00    108.75      0.00     115.75   130.00
 0897997  REYES, A                     15.25      0.00      0.00      15.25   130.00
 0903861  LEE, W J                     40.50      0.00      0.00      40.50   130.00
 0925274  BRENNAN, N T                 69.25      0.00      0.00      69.25   130.00
 0940891  GOMES, P T                    0.00      0.00      0.00       0.00   130.00
 0945528  THOMAS, G                     0.00    118.00      0.00     118.00   130.00
 0948167  MEJIA, R M                   25.00     95.00      0.00     120.00   130.00
 0989777  MARTE, R                    123.25      0.00      0.00     123.25   130.00
 0999676  AHMED, F                      0.00      0.00      0.00       0.00   130.00
 1071341  ROBINSON, T N                 2.50     99.90      0.00     102.40   130.00
 1072017  WILLIAMS, D                   3.25    111.70      0.00     114.95   130.00
 1095085  VELEZ, I                     24.25      0.00      0.00      24.25   130.00
 1100995  ZAPATA, K                     9.50      0.00      0.00       9.50   130.00
 1119079  LEE, R                      107.00      0.00      0.00     107.00   130.00
 1123259  ALVARADO, S                   8.50    103.00      0.00     111.50   130.00
 1231349  YANKOWSKI, T D               41.50      0.00      0.00      41.50   130.00
 1232470  KAPLAN, T                    71.25      0.00      0.00      71.25   130.00
 1280568  ACOSTA, G P                   8.75    116.25      0.00     125.00   130.00
 1287788  BENITEZ, Y                   56.75     46.80      0.00     103.55   130.00
 1349914  WEISS, C                     82.75      0.00      0.00      82.75   130.00
 1350333  CUMMINGS, N                 113.75      0.00      0.00     113.75   130.00
 1353006  PATEL, R N                    1.25      0.00      0.00       1.25   130.00
 1353140  TRAN, S D                   116.50      0.00      0.00     116.50   130.00
 1359453  PEREIRA, H                   73.00      0.00      0.00      73.00   130.00
 1371521  ALVARADO, R                   3.00    107.25      0.00     110.25   130.00

 TOTAL TERMINATIONS 70


HBK400              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1
RUN 2026-01         PLAN 14  HOUR BANK CONTROL REPORT               12/12/2026

   RECEIVED      LINES     1,411     HOURS     132,493.36
   HOURS FILE    LINES     1,370     HOURS     127,430.86
   TRAVELER      LINES        39     HOURS       4,855.25
   SUSPENSE      LINES         2     HOURS         207.25
   DIFFERENCE    LINES         0     HOURS           0.00

   OPENING BANK      334,241.90
   HOURS             127,430.86
   ADJUSTMENTS             0.00
   CHARGED           122,720.00
   CLOSING BANK      338,683.36
   LEDGER ROWS         1,034
   COVERED               944

   LINES RECEIVED FOR THIS RUN AND NOT PLACED               0
   LINES RECEIVED FOR AN EARLIER RUN AND NOT PLACED         0
   LINES PLACED MORE THAN ONCE                              0
   LINES OF THIS RUN PLACED UNDER ANOTHER RUN               0
   LINES OF ANOTHER RUN PLACED UNDER THIS RUN               0
   TRAVELER LINES ON THE HOURS FILE                         0
   BATCHES NOT AGREEING WITH THEIR OWN TOTALS               0
   MEMBERS WITH NO LEDGER ROW                               0
   OPENING BANK NOT THE CLOSING BANK OF LAST RUN            0
   LEDGER HOURS NOT AGREEING WITH HOURS FILE                0
   COVERAGE, CHARGE OR CLOSING NOT PER THE RULES            0

   FOR ELIGIBILITY - IN SUSPENSE, MEMBER IS ON FILE         0

   IN BALANCE

05:04:53 HBK400  ENDED RC=0000
05:04:53 HBK300  PLAN 14 RUN 2026-02 COVERAGE MONTH 2026-03
05:04:53 HBK300  MEMBERS ROLLED    1,034
05:04:53 HBK300  COVERED             932
05:04:53 HBK300  NOT COVERED         102
05:04:53 HBK300  TERMINATIONS         51   SEE HBK310
05:04:53 HBK300  ENDED RC=0000

HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1
RUN 2026-02         PLAN 14  TERMINATIONS EFFECTIVE 2026-03-01         12/12/2026

 MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE
 -------  ------------------------  --------  --------  --------  ---------  -------
 0006331  WATSON, A                    60.00      0.00      0.00      60.00   130.00
 0012930  HOSSAIN, D                   35.00     83.25      0.00     118.25   130.00
 0029820  HOSSAIN, R                   17.50     65.50      0.00      83.00   130.00
 0031103  IANNUZZI, D B               105.55      0.00      0.00     105.55   130.00
 0032781  CRESPO, L                    20.00     87.50      0.00     107.50   130.00
 0037619  MARTE, N                     38.00     32.25      0.00      70.25   130.00
 0039961  ABREU, I M                   68.75     45.50      0.00     114.25   130.00
 0043642  PALERMO, Y H                 99.75      0.00      0.00      99.75   130.00
 0045579  AHMED, A                     43.75      0.00      0.00      43.75   130.00
 0046057  CASTRO, Y                    33.25     94.75      0.00     128.00   130.00
 0052058  BELLO, A K                   17.75     91.00      0.00     108.75   130.00
 0057352  WEISS, J A                    4.50      0.00      0.00       4.50   130.00
 0078395  CARROLL, O A                 29.00     82.25      0.00     111.25   130.00
 0078445  PERSAUD, E W                 33.50     41.50      0.00      75.00   130.00
 0086788  MEDINA, C                     8.00     98.75      0.00     106.75   130.00
 0089644  SANTOS, O                    21.30     59.50      0.00      80.80   130.00
 0094792  SALAZAR, Y                   43.00     69.00      0.00     112.00   130.00
 0094962  TEJADA, D M                  55.50     59.75      0.00     115.25   130.00
 0095487  GAYLE, W                     77.25      0.00      0.00      77.25   130.00
 0096543  LUGO, I                     123.75      0.00      0.00     123.75   130.00
 0098937  KELLY, I                     22.25      0.00      0.00      22.25   130.00
 0105809  FLOOD, S F                   69.10      0.00      0.00      69.10   130.00
 0160026  OBRIEN, K                    93.75      0.00      0.00      93.75   130.00
 0179789  NUNEZ, C                     11.25      0.00      0.00      11.25   130.00
 0272292  PIERRE, O R                  11.50     86.00      0.00      97.50   130.00
 0336112  EVANS, C E                   38.65      0.00      0.00      38.65   130.00
 0361781  DALY, M                      59.75     66.75      0.00     126.50   130.00
 0437039  WILLIAMS, A                 103.50      0.00      0.00     103.50   130.00
 0442281  ZHANG, E                     47.00      0.00      0.00      47.00   130.00
 0453373  PATEL, M                     18.30     26.10      0.00      44.40   130.00
 0504243  RIORDAN, Y L                 46.95      0.00      0.00      46.95   130.00
 0511493  MEJIA, L                     94.75     33.75      0.00     128.50   130.00
 0519367  MEDINA, H                    16.25     98.50      0.00     114.75   130.00
 0565953  HAQUE, F                     36.25      0.00      0.00      36.25   130.00
 0605368  OBRIEN, G P                   6.75      0.00      0.00       6.75   130.00
 0620010  CONNOLLY, F T                15.95    104.20      0.00     120.15   130.00
 0713814  MCKENNA, H E                 86.55      0.00      0.00      86.55   130.00
 0763459  LEON, D                      58.25      0.00      0.00      58.25   130.00
 0930885  BAILEY, B E                  49.25      0.00      0.00      49.25   130.00
 0960846  KAPLAN, Y C                 127.25      0.00      0.00     127.25   130.00
 0989786  PAGAN, J F                   29.25     52.50      0.00      81.75   130.00
 0995243  ZHENG, V B                   73.75      0.00      0.00      73.75   130.00
 0995520  WILLIAMS, R H                66.00      0.00      0.00      66.00   130.00
 1076181  NOWAK, G C                   18.25      0.00      0.00      18.25   130.00
 1163169  FLOOD, B                     76.20      0.00      0.00      76.20   130.00

HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   2
RUN 2026-02         PLAN 14  TERMINATIONS EFFECTIVE 2026-03-01         12/12/2026

 MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE
 -------  ------------------------  --------  --------  --------  ---------  -------
 1240158  WALKER, Y B                  22.75    103.75      0.00     126.50   130.00
 1283623  REYES, N                     30.25      0.00      0.00      30.25   130.00
 1286771  GORDON, A T                 113.80      0.00      0.00     113.80   130.00
 1361223  BONILLA, G                   19.50      0.00      0.00      19.50   130.00
 1364753  SPENCER, W F                 97.75      0.00      0.00      97.75   130.00
 1389217  AMATO, C                     40.75      0.00      0.00      40.75   130.00

 TOTAL TERMINATIONS 51


HBK400              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1
RUN 2026-02         PLAN 14  HOUR BANK CONTROL REPORT               12/12/2026

   RECEIVED      LINES     1,407     HOURS     134,191.73
   HOURS FILE    LINES     1,368     HOURS     129,064.23
   TRAVELER      LINES        38     HOURS       5,051.25
   SUSPENSE      LINES         1     HOURS          76.25
   DIFFERENCE    LINES         0     HOURS           0.00

   OPENING BANK      338,683.36
   HOURS             129,064.23
   ADJUSTMENTS           140.00
   CHARGED           121,160.00
   CLOSING BANK      346,091.74
   LEDGER ROWS         1,034
   COVERED               932

   LINES RECEIVED FOR THIS RUN AND NOT PLACED               0
   LINES RECEIVED FOR AN EARLIER RUN AND NOT PLACED         0
   LINES PLACED MORE THAN ONCE                              0
   LINES OF THIS RUN PLACED UNDER ANOTHER RUN               0
   LINES OF ANOTHER RUN PLACED UNDER THIS RUN               0
   TRAVELER LINES ON THE HOURS FILE                         0
   BATCHES NOT AGREEING WITH THEIR OWN TOTALS               0
   MEMBERS WITH NO LEDGER ROW                               0
   OPENING BANK NOT THE CLOSING BANK OF LAST RUN            0
   LEDGER HOURS NOT AGREEING WITH HOURS FILE                0
   COVERAGE, CHARGE OR CLOSING NOT PER THE RULES            0

   FOR ELIGIBILITY - IN SUSPENSE, MEMBER IS ON FILE         0

   IN BALANCE

05:04:53 HBK400  ENDED RC=0000
05:04:53 HBK300  PLAN 14 RUN 2026-03 COVERAGE MONTH 2026-04
05:04:53 HBK300  MEMBERS ROLLED    1,034
05:04:53 HBK300  COVERED             920
05:04:53 HBK300  NOT COVERED         114
05:04:53 HBK300  TERMINATIONS         56   SEE HBK310
05:04:53 HBK300  ENDED RC=0000

HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1
RUN 2026-03         PLAN 14  TERMINATIONS EFFECTIVE 2026-04-01         12/12/2026

 MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE
 -------  ------------------------  --------  --------  --------  ---------  -------
 0006178  GORDON, R                    10.00    118.50      0.00     128.50   130.00
 0011303  DELGADO, F E                  3.75     83.00      0.00      86.75   130.00
 0013737  ORTIZ, I                     59.25      0.00      0.00      59.25   130.00
 0014013  ESPINAL, F T                 12.25      0.00      0.00      12.25   130.00
 0014480  HAQUE, O K                   57.25      0.00      0.00      57.25   130.00
 0021819  BYRNE, K                     50.85      0.00      0.00      50.85   130.00
 0023200  ZAPATA, N G                 113.00      0.00      0.00     113.00   130.00
 0025971  RICCI, K                     86.50      0.00      0.00      86.50   130.00
 0030198  TANG, I                      31.25      0.00      0.00      31.25   130.00
 0039330  FARRELL, M F                 33.75     70.00      0.00     103.75   130.00
 0047237  GALLAGHER, D B               19.00      0.00      0.00      19.00   130.00
 0049572  BERNSTEIN, C P               63.50     41.75      0.00     105.25   130.00
 0059490  POLANCO, Y                   80.25      0.00      0.00      80.25   130.00
 0086018  MORENO, A W                 116.50      0.00      0.00     116.50   130.00
 0097103  JEAN, O                      52.00      0.00      0.00      52.00   130.00
 0166461  CORREA, F                    11.00     43.50      0.00      54.50   130.00
 0203738  OBRIEN, H                    21.50      0.00      0.00      21.50   130.00
 0229425  WILLIAMS, L                  33.25     76.00      0.00     109.25   130.00
 0232597  REYES, D J                   20.25      0.00      0.00      20.25   130.00
 0262127  CUMMINGS, Y B                42.00      0.00      0.00      42.00   130.00
 0268813  FINN, Y G                    89.75      0.00      0.00      89.75   130.00
 0277186  GRIFFIN, D S                 12.25     65.75      0.00      78.00   130.00
 0277667  HEALY, R B                   27.25      0.00      0.00      27.25   130.00
 0362684  SPENCER, F P                122.00      0.00      0.00     122.00   130.00
 0385871  BENITEZ, C                   36.25     90.50      0.00     126.75   130.00
 0388799  SALAZAR, M                   52.25      0.00      0.00      52.25   130.00
 0425855  RUSSO, P                     84.30      0.00      0.00      84.30   130.00
 0468691  AHMED, J                     18.30     82.60      0.00     100.90   130.00
 0494417  FRANCIS, M E                 14.00      0.00      0.00      14.00   130.00
 0553791  SUAREZ, I                    91.25     27.00      0.00     118.25   130.00
 0621020  MARTE, D A                    5.25      0.00      0.00       5.25   130.00
 0644022  VALENTIN, H S                23.70     59.10      0.00      82.80   130.00
 0668555  HALL, C E                     5.25     79.00      0.00      84.25   130.00
 0670719  KUMAR, A                     31.50      0.00      0.00      31.50   130.00
 0695957  WALSH, A                     38.00     37.50      0.00      75.50   130.00
 0695986  MOLINA, T T                  15.20      0.00      0.00      15.20   130.00
 0735695  ABREU, V                     97.90      0.00      0.00      97.90   130.00
 0740111  FLOOD, O                      6.45    118.10      0.00     124.55   130.00
 0780588  MURPHY, J R                  44.25     58.25      0.00     102.50   130.00
 0792565  MEDINA, O R                  93.00      0.00      0.00      93.00   130.00
 0797376  RIORDAN, G A                 63.00      0.00      0.00      63.00   130.00
 0803650  JACKSON, J H                  1.75      0.00      0.00       1.75   130.00
 0806078  MORALES, B F                 13.25      0.00      0.00      13.25   130.00
 0939025  ISLAM, S N                   51.25      0.00      0.00      51.25   130.00
 0943754  MARINO, G                    36.00      0.00      0.00      36.00   130.00

HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   2
RUN 2026-03         PLAN 14  TERMINATIONS EFFECTIVE 2026-04-01         12/12/2026

 MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE
 -------  ------------------------  --------  --------  --------  ---------  -------

… (the rest is in the original file)
```

## Plan14\_memo.docx

[Open the file](output/Plan14_memo.docx) · Word document, 41 KB

**To:** Leticia Silva, Eligibility; Darnell Wong, Production Control  
**From:** Benefits Systems  
**Cc:** Kathleen Black, Angela Hoffman, Hassan Yang, Stephen Kennedy  
**Date:** October 22, 2026

**Friday's Plan 14 results are wrong, even though the report said in balance.** 25 members who are being dropped do have November coverage. 23 members who show as covered do not. The right count is 888 covered, not 886.

**Do not back out 2291.** Put in the corrected programs and run the repair script instead. Do not mail the Plan 14 letters or release the Plan 14 carrier file until that is done. The workbook has the answer for every member and for each of Angela's callers.

#### What has to happen, and when

| **When**                             | **Who**          | **What**                                                                                                                                                                                                                        |
|--------------------------------------|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Before Friday 10/23, noon            | Leticia          | Stop the mail house pickup of the 73 Plan 14 letters. 20 are wrong and must be pulled. 53 are right. 22 more members need one. The Letters tab has the names.                                                                   |
| By Friday 10/23                      | Angela           | Call back the 20 callers from the Callers tab. Start with calls 7, 13, 16 and 18. The portal tells them they are covered for November and they are not. The portal will not match her answers until the live file is corrected. |
| By Monday 10/26                      | Darnell          | Correct the live file with the steps on page 3, then make a new Plan 14 carrier file.                                                                                                                                           |
| Before the files go on Tuesday 10/27 | Darnell, Leticia | Do the same for Plans 11, 17 and 22 (decision 4).                                                                                                                                                                               |

#### What went wrong

There were five separate faults. Only one came from 2291. The others were there before it.

| **Fault**                                                                                                                                                       | **What it did to Plan 14**                                                                                                                                                    |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Evening reports were treated as late.** The program read the clock in universal time, so anything after 7 or 8 p.m. New York time on the 15th missed the run. | Every month since January. 15 reports were counted a month late. Three more, received the evening of October 15, were not counted at all: Inwood, Dutch Kills and Stuyvesant. |
| **A restart lost its place.** It goes back to a line number, but lines past that point were already saved, and new reports move the numbering.                  | 150 lines posted twice in July and 184 in October. Castellane's September report came by mail on time, was keyed between the two tries on Friday, and was skipped.            |
| **2291 mixed up travelers and our members.** It compares IDs as numbers, which ignores the T on a traveler's ID.                                                | 42 lines, 5,236 hours, went into 23 of our members' banks in September and October. They never went to the home funds.                                                        |
| **Hours in suspense were never brought back.** IDs without the leading zeros, or with a blank on the end, before 2291 went in.                                  | 528 lines, 36,396 hours, 89 members, May to August. Only eight of these members had stub credits. Those credits now come out, because the reports count.                      |
| **Exactly 140 was not always enough.** Tiny rounding in the arithmetic left some members a hair under.                                                          | Five members with exactly 140.00 were refused November.                                                                                                                       |

**Why it said in balance:** the control report compared the hours file with the bank that is built from that same file. A line posted twice, or never posted, was the same on both sides. **Why it took all night:** comparing IDs as numbers makes the database read the whole hours file for each member.

#### Backing out 2291, the index and the 22:00 window

- **Back out 2291: no.** It would bring back the speed, but it would send about 140 lines a month, for about 80 members, back to suspense. Had September and October run without it, 28 members who have November coverage would lose it. It would not fix any hours already posted, or the other faults. The corrected programs do what 2291 was meant to do, without the slow step and without touching travelers.

- **New index: not needed.** The hours file already has an index on member ID. The 2291 comparison cannot use it. The corrected programs can.

- **Move the run to 22:00: no.** Reports count until 11:59 p.m. on the 15th. A 22:00 run would shut out reports that are on time.

#### What I changed

- **Posting (HBK200)** puts the ID in our form before looking it up, sets travelers aside first, uses New York time, and never posts a line that is already posted. A restart or a second run is now safe.

- **Bank (HBK300)** works in exact hundredths and uses the charge for the month being figured (130 through June, 140 from July). The termination listing now shows hundredths.

- **Control report (HBK400)** now starts from what the contractors sent, and checks that every line is in one place, once, in the right month. It says out of balance if anything is not.

- **The data.** The repair script moved or removed the wrong lines, took out 27 stub credits because the contractor's own report now counts (guide 5.1), and worked every month again from January. Seven stub credits stand. Opening balances were not touched. I ran it on a copy of the extract.

#### How we know it is right now

- **I can explain every wrong number.** I ran the old programs again from January with both breakdowns. They gave the same result as the live extract for all 1,034 members in all ten runs.

- **Three ways, one answer.** The repaired copy, a full rebuild with the corrected programs, and a separate calculation that does not use the programs agree on every member and month.

- **Friday's failure, repeated.** I stopped the corrected program at the same line, added the Castellane report in the middle, and restarted it. The result was right.

- **The new control report rejects Friday's file** and passes all ten corrected months.

- **Speed.** On a test file the size of yours, posting, bank and control report for Plan 11 took seconds. I expect the whole run to be back to 20 minutes or less.

What I have not done: I had no data for Plans 11, 17 and 22, and nothing has been run on the live system.

#### Leticia: four decisions

1.  **12 of the 23 members lose November because an earlier month is being given back.** They were refused that month by mistake. Guide 6.4 says to restore it and take the charge, and that leaves too little for November. I followed the rule. If you want an exception, the guide does not give one, so it would have to come from the Trustees before the 27th.

2.  **36 members were shown covered for 39 past months without the hours.** Guide 6.3 says the bank is not charged, and it was not. I recommend you leave that coverage alone with the carriers.

3.  **110 members get back 157 past months, February to October.** I recommend sending these to the carriers with the file on the 27th. Denied claims will need to be run again, and anyone who paid for COBRA in those months may be owed a refund.

4.  **Plans 11, 17 and 22 use the same programs, so expect the same faults.** Friday's run dropped 1,962 of their members. Plan 22 also restarted in May, and the run history points to about 150 lines posted twice. I recommend holding their letters and carrier files until each plan is repaired. If one cannot be ready by the 27th, ask the carrier for a few more days rather than send a file we know is wrong.

Two lists also need an owner: the traveler hours to settle with the home funds (Travelers tab), and 20 lines still in suspense because the ID is not on file (Suspense tab).

#### Darnell: steps for the live file

1.  Have Data Entry sign off, then back up HBANK.db.

2.  Put in the five programs and hbk_repair.py, all in one folder.

3.  Try it on a copy: python hbk_repair.py HBANK.db 14 2026-10 --out trial.db. Compare it with the Run totals tab. October should show 888 covered and a closing bank of 380,127.32. If it differs, something was keyed after the extract on Monday at 8:10. Find it in the repair log before you go on.

4.  Run it for real: python hbk_repair.py HBANK.db 14 2026-10 --in-place. All ten months must say IN BALANCE.

5.  Repeat steps 3 and 4 for 11, 17 and 22. Have Eligibility look at the stub credits in each trial log first. Do this before the November run. Without it, reports from the evening of October 15 would not be posted, and the new control report would stop those plans.

6.  Run November at 00:30 on the 16th as usual. Later that morning, when Data Entry has keyed all paper stamped through the 15th, run each plan again. It adds only what is new. Release the carrier file after that second run.

One more check: July's breakdown came at 00:47, during the nightly backup. Please move the backup clear of the run. Section 7.3 of the guide needs new restart wording.

## Plan14\_November\_coverage.xlsx

[Open the file](output/Plan14_November_coverage.xlsx) · Excel workbook, 152 KB

**Sheet: Summary**

| Plan 14 hour bank: who has November coverage |   |   |   |
|---|---|---|---|
| October 2026 run. Compares the file as it stood on 10/19 at 8:10 AM with a corrected copy. |   |   |   |
|   | Now | Should be |   |
| Members | 1034 | 1034 |   |
| Covered for November | 886 | 888 | The totals are close, but not for the same people. |
| Not covered for November | 148 | 146 |   |
| Hours in the bank after the October run | 381922 | 380127 |   |
| Changes | Members |   |   |
| Shown as dropped, has coverage | 25 |   | 16 reports received on time and not posted, 4 IDs sent without zeros or with a blank, 5 with exactly 140.00 |
| Shown as covered, does not have the hours | 23 |   | 12 because an earlier month is given back and charged, 6 posted twice, 5 traveler hours |
| Bank is different | 399 |   | Includes most of the members above |
| Tab |   |   | What it is for |
| Callers |   |   | Angela: one answer to read out for each of the 20 members |
| Members |   |   | All members, now next to what it should be, with the reason |
| Letters |   |   | 20 letters to pull, 53 to send, 22 new ones, 3 calls |
| Earlier months |   |   | Coverage that changes for February to October |
| Stub credits |   |   | 27 taken out, 7 stand |
| Suspense |   |   | 20 lines Eligibility needs to ask contractors about |
| Travelers |   |   | Hours to settle with the home funds |
| Run totals |   |   | Darnell: what the live correction should come to |

**Sheet: Callers**

| Plan 14: answers for the 20 members on the call sheet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| These answers are right once the correction has been put on the live file. Until then the portal will not match. Please call 7, 13, 16 and 18 first: the portal tells them they are covered and they are not. |   |   |   |   |   |   |   |
| Call | Member ID | Member | Covered for November? | Read this to the member | For the rep, not to read out | Bank left after November | What the member said |
| 1 | 0099581 | DELGADO, H | YES | You added it up correctly. You had 78.40 hours in the bank and 61.60 for September. That is exactly 140, and exactly 140 is enough. Our system was off by a tiny fraction. You are covered for November, so you can keep your appointment on the 4th. If you were sent a termination letter, please ignore … |   | 0 | Letter says short for November. He adds it up as 78.4 in the bank plus 61.6 for September, says that is 140 on the nose. Has a surgery consult 11/4. |
| 2 | 0089644 | SANTOS, O | YES | Your office was right. Castellane's September report reached us on October 14, on time. It came on paper and was typed in after our run had started, so the run missed it. It has 63.70 hours for you. With the 98.10 in your bank that makes 161.80. You are covered for November, with 21.80 hours left … |   | 21.8 | All of his September was with Castellane. Office told him the report went in the mail in plenty of time. Portal shows nothing for September. |
| 3 | 0020914 | CARDONA, T | NO | I am sorry, on what we have today you are not covered for November. We have no September hours for you from any contractor. The last hours we have are 134.00 for August, from Canarsie Sheet Metal. Canarsie did send us a September report on time, and you are not on it. You have 49.75 hours in the … | To reach 140 he would need stubs for at least 90.25 hours. Eligibility decides on a stub credit. | 49.75 | Says he worked in September and wants to know why no hours. Could not remember which contractor, will look for stubs. |
| 4 | 0123220 | LYNCH, O R | YES | Your bookkeeper was right. Inwood's September report reached us at 8:37 in the evening on October 15. The deadline is 11:59 that night, so it was on time, but our system treated it as late. It has 160.00 hours for you. You are covered for November, with 154.00 hours left over. If you were sent a … |   | 154 | Inwood Installers, full month. Their bookkeeper forwarded him the portal receipt for the September report. |
| 5 | 0094487 | DALY, K | NO | I am sorry, you are not covered for November. The portal rounds to one decimal, and that is why it looks even. Your exact numbers are 72.32 in the bank plus 67.64 for September, which is 139.96. You need 140.00, so you are short by 0.04 of an hour. The rule is that short by any amount is not … | Calls 1 and 9 look the same on the portal but have exactly 140.00. He does not. | 139.96 | Portal says 140.0 available and 140.0 needed and he is terminated. Wants to know how that makes sense. |
| 6 | 0853317 | MEDINA, V | YES | You are covered for November, and you should have been covered for August and September too. Van Brunt was sending your ID number without the zero in front, and our system set those hours aside. That was 510.00 hours from April through July. They are now in your bank. August and September are being … | August and September restored. | 216.75 | Has been with Van Brunt all year. Was already without coverage for August and September, now November too. |
| 7 | 0039961 | ABREU, I M | NO | You were right, those hours are not yours. They belong to a worker from another fund whose number has the same digits as yours. We have taken them off. That leaves 42.00 hours in your bank, and you need 140, so you are not covered for November. A termination letter with your COBRA packet will come … | October was also shown as covered by our mistake. His bank was not charged for it. There is no disability credit on file. If he asks about October claims, send him to Leticia (decision 2 in the memo). | 42 | Hurt his knee, has not worked since June. Portal has August and September hours on it that are not his and shows him covered. Wants it straightened out. |
| 8 | 1001967 | CAPUTO, N J | YES | You are covered for November. Stuyvesant's September report reached us at 11:48 at night on October 15, just before the deadline, and our system wrongly treated it as late. It has your 128.00 hours. If you were sent a termination letter, please ignore it. I am sorry for the worry. After November … |   | 17.25 | Stuyvesant Finish Carpentry, 128 hours in September. Very upset, wife is due in December. |
| 9 | 1056815 | ARROYO, P C | YES | You have exactly 140: 57.20 in the bank plus 82.80 for September. Exactly 140 is enough. Our system was off by a tiny fraction. You are covered for November. If you were sent a termination letter, please ignore it. November uses all 140 hours, so your bank is now at zero. December will depend on … |   | 0 | Same as the other one, 140.0 and 140.0 on the portal. |
| 10 | 0012220 | BYRNE, G N | YES | You are covered for November, and you should have been covered on September 12. Bellweather was sending your ID number without the zeros in front, and our system set those hours aside. We are restoring September, and October as well. Please tell the hospital that your September coverage is being … | September and October restored. The two stub credits (281.50 hours) came out because Bellweather's own reports now count. | 41.75 | November is fine on the portal. His ER visit on 9/12 was denied as not covered and the hospital is billing him. |
| 11 | 0160026 | OBRIEN, K | NO | I am sorry, there is not enough for November. You have 103.50 hours and need 140, so you are 36.50 short. The portal shows 82.50 today. The right figure is 103.50, and your July hours are in it. The hours stay in your bank for when you go back to work. The termination letter is correct, and your … | April restored. May and October were shown as covered by our mistake, and his bank was not charged for them. Read this part only if he asks. | 103.5 | Worked July and nothing since. Asking if he has enough left for one more month. |
| 12 | 0811685 | BRUNO, I F | YES | You are covered for November. Kingsbridge did report your July job, 45.50 hours. Their file had an extra space after your ID number, and our system set the hours aside. With those hours you have 180.75, and 40.75 left after November. If you were sent a termination letter, please ignore it. |   | 40.75 | Says July at Kingsbridge never showed up. Small job, about a week. |
| 13 | 0997115 | TANG, O J | NO | I am sorry, I have to correct what the portal shows. You are not covered for November, so please do not book the procedure for November on this coverage. You are covered through October 31. Your stubs were right, and your hours from Van Brunt are all there. When we put them in the months they … | Call him first. The portal still says COVERED. June restored. Van Brunt's own reports replace the stub credits, hour for hour. | 94.5 | Sent us stubs all summer for Van Brunt. Not working now. Wants to be sure he is good for November before he books a procedure. |
| 14 | 0925274 | BRENNAN, N T | NO | I am sorry, you are not covered for November. Hunts Point did send the report on Friday, October 16. The deadline for November was October 15. Your 88.60 hours are safe and will count in the next run. With the 61.05 in your bank that makes 149.65, which is enough for December on what we have today. … | Received 10/16 at 3:27 PM. | 61.05 | Hunts Point, worked September. Contractor told him they sent the report Friday. |
| 15 | 1071341 | ROBINSON, T N | YES | You are covered for November. Castellane's September report reached us on October 14, on time. It came on paper and was typed in after our run had started, so the run missed it. It has your 163.20 hours. After November you have 100.15 left. If you were sent a termination letter, please ignore it. |   | 100.15 | Castellane, 163 hours in September. Emailed us a photo of his stub. |
| 16 | 0006178 | GORDON, R | NO | You should have been covered for October, and we are restoring it. Maspeth's report with your August hours came in on time, and our system counted it a month late. Please ask the office to send your October 6 claim again once October is corrected. I also have to correct November. Those same hours … | The portal still says COVERED for November. October restored. | 85.25 | No coverage for October, now shows covered for November. Had August hours at Maspeth. Wants October looked at, has a 10/6 claim. |
| 17 | 0895587 | MORALES, Y | NO | I am sorry, September does not quite put you over. Inwood's report was on time and our system missed it, so you were right that 125.00 hours were missing. With the 11.00 in your bank you now have 136.00. You need 140, so you are 4.00 short and not covered for November. You keep all 136.00 for … |   | 136 | Inwood Installers, says September should have put him over. |
| 18 | 0892731 | ESTRADA, T | NO | Thank you for asking. It is not real. Your September hours from Kissena, 98.50, were counted twice. The right figure is 98.50, and with the 38.75 in your bank you have 137.25. You need 140, so you are 2.75 short and not covered for November. I am sorry. The portal told you otherwise and that was … | The portal still says COVERED. | 137.25 | September hours on the portal are twice what he worked. Says he is not complaining, just wants to know if it is real. |
| 19 | 0098937 | KELLY, I | YES | September did get you back on. Castellane's report came in on time, on paper, and was typed in after our run had started, so the run missed it. It has 87.00 hours for you. With your 114.25 that makes 201.25. You are covered starting November 1, with 61.25 hours left over. | September and October stay not covered. | 61.25 | Castellane. Has been off coverage since the summer and thought September got him back on. |
| 20 | 0663258 | HUGHES, F | YES | You are covered for November. Stuyvesant's September report reached us at 11:48 at night on October 15, just before the deadline, and our system wrongly treated it as late. It has your 154.50 hours. After November you have 58.25 left. If you were sent a termination letter, please ignore it. |   | 58.25 | Stuyvesant Finish, 154.5 hours in September, nothing on the portal. |

**Sheet: Members**

| Plan 14: every member, bank after the October run and November coverage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Now" is the bank ledger as it stood in the extract of 10/19 at 8:10 AM. "Should be" is the corrected copy. Filter the Result column to see who changes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Columns M to P show how the difference in column F is made up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member ID | Name | Local | Bank after October run: now | Bank after October run: should be | Difference | November: now | November: should be | Result | Hours available for November (140.00 needed) | Letter | Why it changed | Bridge: hours put right | Bridge: stub credits taken out | Bridge: charges for earlier months and November | Bridge: change in hours dropped over the maximum |
| 0004465 | VARGAS, P | 14B | 9 | 9 | 0 | Covered | Covered | No change | 149 |   |   | 0 | 0 | 0 | 0 |
| 0004935 | PAGAN, E | 14A | 460.25 | 460.25 | 0 | Covered | Covered | No change | 600.25 |   |   | 0 | 0 | 0 | 0 |
| 0006178 | GORDON, R | 14B | 85.25 | 85.25 | 0 | Covered | Not covered | Remove for November | 85.25 | New letter | 122.25 hours from Maspeth Sheet Metal Works (Aug work) were credited one run late. Moved to the right run. Coverage restored and charged: Oct. | 0 | 0 | 0 | 0 |
| 0006331 | WATSON, A | 14A | 77.75 | 34.25 | -43.5 | Covered | Covered | No change | 174.25 |   | 44.50 hours from Navy Yard Mechanical Corp (Jun work) were credited one run late. Moved to the right run. 43.50 hours from Navy Yard Mechanical Corp (Sep work) were posted twice. Second copy removed. | -43.5 | 0 | 0 | 0 |
| 0006831 | BONILLA, W | 14A | 681.25 | 681.25 | 0 | Covered | Covered | No change | 821.25 |   |   | 0 | 0 | 0 | 0 |
| 0006846 | GALLAGHER, P | 14C | 129 | 121.25 | -7.75 | Covered | Covered | No change | 261.25 |   | 147.75 hours (Aug work) belong to traveler 0006846T of another fund. Removed. Was shown covered in error, not charged: Oct. | -147.75 | 0 | 140 | 0 |
| 0007615 | CORREA, K M | 14B | 160.5 | 18.5 | -142 | Covered | Covered | No change | 158.5 |   | 142.00 hours from Kissena Contracting (Sep work) were posted twice. Second copy removed. | -142 | 0 | 0 | 0 |
| 0007699 | SULLIVAN, R W | 14C | 257.75 | 121.75 | -136 | Covered | Covered | No change | 261.75 |   | 136.00 hours from Bushwick Duct Fabricators (Sep work) were posted twice. Second copy removed. | -136 | 0 | 0 | 0 |
| 0008414 | PEREIRA, S K | 14C | 281.5 | 200.25 | -81.25 | Covered | Covered | No change | 340.25 |   | 81.25 hours from Sugar Hill Builders LLC (Jun work) were posted twice. Second copy removed. | -81.25 | 0 | 0 | 0 |
| 0008447 | CORREA, H | 14C | 828.25 | 676.25 | -152 | Covered | Covered | No change | 816.25 |   | 152.00 hours from Riverdale Access Floors (Sep work) were posted twice. Second copy removed. | -152 | 0 | 0 | 0 |
| 0008544 | MCKENNA, L N | 14C | 508 | 210 | -298 | Covered | Covered | No change | 350 |   | 320.00 hours from Red Hook Steel &amp; Deck (Feb, Jul work) were credited one run late. Moved to the right run. 168.00 hours from Red Hook Steel &amp; Deck (Jun work) were posted twice. Second copy removed. Coverage restored and charged: Apr. | -168 | 0 | -130 | 0 |
| 0009031 | SINGH, S B | 14C | 17.35 | 17.35 | 0 | Covered | Covered | No change | 157.35 |   |   | 0 | 0 | 0 | 0 |
| 0009287 | HERRERA, W C | 14C | 703 | 703 | 0 | Covered | Covered | No change | 843 |   |   | 0 | 0 | 0 | 0 |
| 0009577 | DIALLO, D E | 14A | 668.5 | 668.5 | 0 | Covered | Covered | No change | 808.5 |   |   | 0 | 0 | 0 | 0 |
| 0010791 | WEISS, D N | 14B | 160.5 | 160.5 | 0 | Covered | Covered | No change | 300.5 |   |   | 0 | 0 | 0 | 0 |
| 0010954 | SANTANA, T P | 14B | 472.25 | 472.25 | 0 | Covered | Covered | No change | 612.25 |   |   | 0 | 0 | 0 | 0 |
| 0010981 | HENRY, B W | 14A | 840 | 840 | 0 | Covered | Covered | No change | 992 |   |   | 0 | 0 | 0 | 0 |
| 0011033 | MORALES, P T | 14B | 68.5 | 78.5 | 10 | Not covered | Not covered | No change | 78.5 | Send | 166.00 hours from Gowanus Fit-Out Group (Jan work) were credited one run late. Moved to the right run. Coverage restored and charged: Mar. Was shown covered in error, not charged: Sep. | 0 | 0 | 10 | 0 |
| 0011303 | DELGADO, F E | 14C | 139.5 | 31.25 | -108.25 | Not covered | Covered | Add for November | 171.25 | Pull | 31.75 hours from Van Brunt Mechanical Services (Apr work) were in suspense because of how the ID was sent. Now credited. | 31.75 | 0 | -140 | 0 |
| 0011852 | FARRELL, G R | 14A | 593.55 | 593.55 | 0 | Covered | Covered | No change | 733.55 |   |   | 0 | 0 | 0 | 0 |
| 0011872 | QUINONES, L C | 14A | 35.7 | 179.7 | 144 | Covered | Covered | No change | 319.7 |   | 144.00 Sep hours from Castellane Mechanical Inc came in on time but were never posted. Now credited. | 144 | 0 | 0 | 0 |
| 0012160 | VARGAS, I H | 14C | 82 | 9.25 | -72.75 | Covered | Covered | No change | 149.25 |   | 207.25 hours from Bellweather Mechanical LLC (May, Jun work) were in suspense because of how the ID was sent. Now credited. Coverage restored and charged: Jul, Aug. | 207.25 | 0 | -280 | 0 |
| 0012220 | BYRNE, G N | 14A | 106.5 | 41.75 | -64.75 | Covered | Covered | No change | 181.75 |   | 496.75 hours from Bellweather Mechanical LLC (Apr, May, Jun, Jul work) were in suspense because of how the ID was sent. Now credited. Pay stub credits of 281.50 taken out; the contractor's report for the same hours now counts. Coverage restored and charged: Sep, Oct. | 496.75 | -281.5 | -280 | 0 |
| 0012301 | FINN, V B | 14B | 66.75 | 66.75 | 0 | Covered | Covered | No change | 206.75 |   |   | 0 | 0 | 0 | 0 |
| 0012728 | MORENO, M L | 14B | 346.25 | 346.25 | 0 | Covered | Covered | No change | 486.25 |   |   | 0 | 0 | 0 | 0 |
| 0012930 | HOSSAIN, D | 14B | 328.25 | 177.25 | -151 | Covered | Covered | No change | 317.25 |   | 151.00 hours from Melrose Systems Furniture (Sep work) were posted twice. Second copy removed. | -151 | 0 | 0 | 0 |
| 0013130 | LOPRESTI, M D | 14C | 116 | 116 | 0 | Covered | Covered | No change | 256 |   |   | 0 | 0 | 0 | 0 |
| 0013298 | DOYLE, J | 14A | 547.55 | 547.55 | 0 | Covered | Covered | No change | 687.55 |   |   | 0 | 0 | 0 | 0 |
| 0013335 | SERRANO, W | 14A | 64.4 | 64.4 | 0 | Not covered | Not covered | No change | 64.4 | Send |   | 0 | 0 | 0 | 0 |
| 0013378 | PAGAN, E C | 14C | 532.75 | 532.75 | 0 | Covered | Covered | No change | 672.75 |   |   | 0 | 0 | 0 | 0 |
| 0013704 | MANCUSO, T M | 14B | 354.75 | 354.75 | 0 | Covered | Covered | No change | 494.75 |   |   | 0 | 0 | 0 | 0 |
| 0013737 | ORTIZ, I | 14B | 22.75 | 22.75 | 0 | Covered | Covered | No change | 162.75 |   |   | 0 | 0 | 0 | 0 |
| 0013995 | COSTELLO, T D | 14A | 778.5 | 618.5 | -160 | Covered | Covered | No change | 758.5 |   | 272.00 hours from Red Hook Steel &amp; Deck (Feb, Jul work) were credited one run late. Moved to the right run. 160.00 hours from Red Hook Steel &amp; Deck (Jun work) were posted twice. Second copy removed. | -160 | 0 | 0 | 0 |
| 0014013 | ESPINAL, F T | 14A | 95.25 | 95.25 | 0 | Not covered | Not covered | No change | 95.25 |   | Earlier months changed. 49.50 hours from Gowanus Fit-Out Group (Jan work) were credited one run late. Moved to the right run. Coverage restored and charged: Mar. Was shown covered in error, not charged: Apr. | 0 | 0 | 0 | 0 |
| 0014480 | HAQUE, O K | 14B | 69 | 74.75 | 5.75 | Covered | Covered | No change | 214.75 |   | 145.75 hours from Bellweather Mechanical LLC (Apr, May work) were in suspense because of how the ID was sent. Now credited. Coverage restored and charged: Jul. | 145.75 | 0 | -140 | 0 |
| 0014886 | YANKOWSKI, S E | 14C | 384.75 | 384.75 | 0 | Covered | Covered | No change | 524.75 |   |   | 0 | 0 | 0 | 0 |
| 0017312 | MOLINA, D J | 14B | 483.75 | 483.75 | 0 | Covered | Covered | No change | 623.75 |   |   | 0 | 0 | 0 | 0 |
| 0017672 | TORRES, N | 14C | 619.25 | 619.25 | 0 | Covered | Covered | No change | 759.25 |   |   | 0 | 0 | 0 | 0 |
| 0017869 | MEDINA, P F | 14C | 428.6 | 428.6 | 0 | Covered | Covered | No change | 568.6 |   |   | 0 | 0 | 0 | 0 |
| 0018071 | ADAMS, M | 14C | 638 | 178 | -460 | Covered | Covered | No change | 318 |   | 320.00 hours from Sugar Hill Builders LLC (May, Jun work) were posted twice. Second copy removed. Coverage restored and charged: Jul. | -320 | 0 | -140 | 0 |
| 0018162 | ZHENG, K K | 14B | 200.5 | 153 | -47.5 | Covered | Covered | No change | 293 |   | 523.50 hours from Morrisania HVAC Corp (Apr, May, Jun, Jul work) were in suspense because of how the ID was sent. Now credited. 161.00 hours from Morrisania HVAC Corp (Sep work) were posted twice. Second copy removed. Coverage restored and charged: Jun, Jul, Aug, Sep. Was shown covered in error, … | 362.5 | 0 | -410 | 0 |
| 0018249 | BONILLA, S K | 14B | 268 | 268 | 0 | Covered | Covered | No change | 408 |   |   | 0 | 0 | 0 | 0 |
| 0018388 | JEAN, E | 14B | 398.25 | 398.25 | 0 | Covered | Covered | No change | 538.25 |   |   | 0 | 0 | 0 | 0 |
| 0018757 | KHAN, N N | 14C | 382.5 | 382.5 | 0 | Covered | Covered | No change | 522.5 |   |   | 0 | 0 | 0 | 0 |
| 0019746 | TRAN, J P | 14B | 840 | 840 | 0 | Covered | Covered | No change | 1000 |   |   | 0 | 0 | 0 | 0 |
| 0019985 | LYNCH, N R | 14C | 429 | 429 | 0 | Covered | Covered | No change | 569 |   |   | 0 | 0 | 0 | 0 |
| 0020758 | AMATO, O F | 14C | 808.5 | 808.5 | 0 | Covered | Covered | No change | 948.5 |   |   | 0 | 0 | 0 | 0 |
| 0020839 | RAMOS, S K | 14B | 171.75 | 171.75 | 0 | Covered | Covered | No change | 311.75 |   |   | 0 | 0 | 0 | 0 |
| 0020862 | AGUILAR, Y | 14B | 622.35 | 622.35 | 0 | Covered | Covered | No change | 762.35 |   |   | 0 | 0 | 0 | 0 |
| 0020895 | CAMPBELL, S R | 14A | 722.75 | 722.75 | 0 | Covered | Covered | No change | 862.75 |   |   | 0 | 0 | 0 | 0 |
| 0020914 | CARDONA, T | 14B | 49.75 | 49.75 | 0 | Not covered | Not covered | No change | 49.75 | Send |   | 0 | 0 | 0 | 0 |
| 0021819 | BYRNE, K | 14C | 69.75 | 102.5 | 32.75 | Not covered | Not covered | No change | 102.5 | Send | 32.75 Sep hours from Castellane Mechanical Inc came in on time but were never posted. Now credited. | 32.75 | 0 | 0 | 0 |
| 0022198 | CLARKE, M | 14C | 130 | 137.75 | 7.75 | Not covered | Covered | Add for November | 277.75 |   | 147.75 Sep hours from Stuyvesant Finish Carpentry came in on time but were never posted. Now credited. | 147.75 | 0 | -140 | 0 |
| 0022394 | MONAHAN, H C | 14C | 339.25 | 209.25 | -130 | Covered | Covered | No change | 349.25 |   | 159.25 hours from Tri-Boro Acoustics LLC (Mar work) were credited one run late. Moved to the right run. Coverage restored and charged: May. | 0 | 0 | -130 | 0 |
| 0022913 | NEVINS, A | 14C | 815.25 | 815.25 | 0 | Covered | Covered | No change | 955.25 |   |   | 0 | 0 | 0 | 0 |
| 0023200 | ZAPATA, N G | 14C | 77.75 | 77.75 | 0 | Not covered | Not covered | No change | 77.75 | Send |   | 0 | 0 | 0 | 0 |

… (978 more rows in the original file)

**Sheet: Letters**

| Plan 14: termination letters, effective November 1 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The letters in the queue were made from the wrong listing. The mail house picks up Friday 10/23 at noon. |   |   |   |   |   |   |   |   |
| Pull = member is covered, do not mail. Send = letter is right. New letter = not in the queue and needs one. Call = no letter, but the portal shows November by mistake. |   |   |   |   |   |   |   |   |
| What to do | Member ID | Name | October: carrier file | October: should be | Hours available, as on file now | Hours available, correct | Short of 140.00 by | Note |
| Pull | 0011303 | DELGADO, F E | Covered | Covered | 139.5 | 171.25 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0089644 | SANTOS, O | Covered | Covered | 98.1 | 161.8 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0099581 | DELGADO, H | Covered | Covered | 140 | 140 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0123220 | LYNCH, O R | Covered | Covered | 134 | 294 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0160488 | OKAFOR, K | Covered | Covered | 75.05 | 153.65 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0361781 | DALY, M | Covered | Not covered | 105 | 210.25 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0644022 | VALENTIN, H S | Covered | Covered | 132.25 | 158.95 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0663258 | HUGHES, F | Covered | Covered | 43.75 | 198.25 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0683805 | WALKER, L | Covered | Covered | 108 | 208.75 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0811685 | BRUNO, I F | Covered | Covered | 135.25 | 180.75 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0815999 | RIORDAN, E H | Covered | Covered | 84.25 | 162.75 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 0853317 | MEDINA, V | Covered | Covered | 126.75 | 356.75 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 1001967 | CAPUTO, N J | Covered | Covered | 29.25 | 157.25 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 1056815 | ARROYO, P C | Covered | Covered | 140 | 140 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 1071341 | ROBINSON, T N | Covered | Covered | 76.95 | 240.15 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 1191803 | ROMAN, T C | Covered | Covered | 86.5 | 193.75 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 1262319 | BARONE, O M | Covered | Covered | 140 | 140 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 1271380 | HUSSAIN, H | Covered | Covered | 49.3 | 187.3 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 1344454 | ALI, B | Covered | Covered | 140 | 140 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| Pull | 1351549 | ADAMS, O | Covered | Covered | 140 | 140 | 0 | Covered for November. If the e-mail version went out, send a correction. |
| New letter | 0006178 | GORDON, R | Not covered | Covered | 225.25 | 85.25 | 54.75 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0039961 | ABREU, I M | Covered | Not covered | 325.75 | 42 | 98 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0041110 | DELACRUZ, R S | Covered | Covered | 208 | 54 | 86 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0049416 | SINGH, W T | Covered | Covered | 265.75 | 135.75 | 4.25 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0065713 | RYAN, Y P | Covered | Covered | 248 | 118 | 22 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0080590 | CHOWDHURY, J | Covered | Covered | 175.5 | 92 | 48 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0082544 | GALLAGHER, T | Covered | Covered | 153.5 | 13.5 | 126.5 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0199749 | WILLIAMS, P | Covered | Covered | 199.5 | 128.75 | 11.25 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0278192 | GRIFFIN, G | Not covered | Covered | 98.25 | 28.75 | 111.25 | Not in the queue. October is being restored, so coverage ends October 31. |
| New letter | 0308588 | KUMAR, C | Covered | Covered | 142 | 52.25 | 87.75 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0385871 | BENITEZ, C | Covered | Covered | 144.5 | 125.75 | 14.25 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0552011 | VITALE, O D | Not covered | Covered | 272.75 | 132.75 | 7.25 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0763459 | LEON, D | Covered | Covered | 355 | 104 | 36 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0892731 | ESTRADA, T | Covered | Covered | 235.75 | 137.25 | 2.75 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0917093 | RAMOS, H | Covered | Covered | 193.5 | 59.25 | 80.75 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0940891 | GOMES, P T | Covered | Covered | 293.75 | 93 | 47 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0945528 | THOMAS, G | Not covered | Covered | 197.25 | 57.25 | 82.75 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0974270 | FINN, B W | Not covered | Covered | 76.9 | 30.4 | 109.6 | Not in the queue. October is being restored, so coverage ends October 31. |
| New letter | 0995520 | WILLIAMS, R H | Covered | Covered | 489.75 | 92.75 | 47.25 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 0997115 | TANG, O J | Covered | Covered | 224.5 | 94.5 | 45.5 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 1100995 | ZAPATA, K | Not covered | Covered | 175 | 35 | 105 | Not in the queue. Portal shows November as covered. Tell the member. |
| New letter | 1273097 | JOSEPH, R | Covered | Covered | 215.25 | 136.25 | 3.75 | Not in the queue. Portal shows November as covered. Tell the member. |
| Call, no letter | 0505785 | HO, K A | Not covered | Not covered | 164.25 | 100.75 | 39.25 | Was not covered in October, so nothing ends. |
| Call, no letter | 0792565 | MEDINA, O R | Not covered | Not covered | 174.75 | 95 | 45 | Was not covered in October, so nothing ends. |
| Call, no letter | 0926759 | SERRANO, J T | Not covered | Not covered | 190.25 | 113.75 | 26.25 | Was not covered in October, so nothing ends. |
| Send | 0011033 | MORALES, P T | Covered | Covered | 68.5 | 78.5 | 61.5 | Outcome is right, but reprint it if it shows hours: they have changed. |
| Send | 0013335 | SERRANO, W | Covered | Covered | 64.4 | 64.4 | 75.6 |   |
| Send | 0020914 | CARDONA, T | Covered | Covered | 49.75 | 49.75 | 90.25 |   |
| Send | 0021819 | BYRNE, K | Covered | Covered | 69.75 | 102.5 | 37.5 | Outcome is right, but reprint it if it shows hours: they have changed. |
| Send | 0023200 | ZAPATA, N G | Covered | Covered | 77.75 | 77.75 | 62.25 |   |
| Send | 0032781 | CRESPO, L | Covered | Covered | 91.25 | 91.25 | 48.75 |   |
| Send | 0045579 | AHMED, A | Covered | Covered | 59.25 | 59.25 | 80.75 |   |
| Send | 0048612 | ADAMS, W T | Covered | Covered | 1 | 1 | 139 |   |
| Send | 0081383 | DELACRUZ, T N | Covered | Covered | 64.5 | 64.5 | 75.5 |   |
| Send | 0083270 | LIN, S | Covered | Covered | 64.95 | 64.95 | 75.05 |   |
| Send | 0089408 | BENITEZ, A | Covered | Covered | 114.85 | 114.85 | 25.15 |   |

… (42 more rows in the original file)

**Sheet: Earlier months**

| Plan 14: coverage that changes for February to October 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Restored = the member was refused in error; the month is given back and charged (rules guide 6.4). |   |   |   |   |   |   |   |   |
| Error = the member was shown covered but did not have the hours; the bank is not charged (rules guide 6.3). Whether the coverage itself stands is decision 2 in the memo. |   |   |   |   |   |   |   |   |
| Member ID | Name | Coverage month | Shown as | Should be | Hours available: now | Hours available: should be | Charge | What it means |
| 0006178 | GORDON, R | 2026-10 | Not covered | Covered | 103 | 225.25 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0006846 | GALLAGHER, P | 2026-10 | Covered | Not covered | 284.6 | 136.85 | 140 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0008544 | MCKENNA, L N | 2026-04 | Not covered | Covered | 52 | 220 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0011033 | MORALES, P T | 2026-03 | Not covered | Covered | 89.25 | 255.25 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0011033 | MORALES, P T | 2026-09 | Covered | Not covered | 230.5 | 100.5 | 140 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0012160 | VARGAS, I H | 2026-07 | Not covered | Covered | 119.25 | 214.75 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0012160 | VARGAS, I H | 2026-08 | Not covered | Covered | 119.25 | 186.5 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0012220 | BYRNE, G N | 2026-09 | Not covered | Covered | 31 | 246.25 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0012220 | BYRNE, G N | 2026-10 | Not covered | Covered | 133.75 | 209 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0014013 | ESPINAL, F T | 2026-03 | Not covered | Covered | 92.75 | 142.25 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0014013 | ESPINAL, F T | 2026-04 | Covered | Not covered | 142.25 | 12.25 | 130 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0014480 | HAQUE, O K | 2026-07 | Not covered | Covered | 20 | 165.75 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0018071 | ADAMS, M | 2026-07 | Not covered | Covered | 94 | 254 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0018162 | ZHENG, K K | 2026-06 | Not covered | Covered | 47.75 | 168.75 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0018162 | ZHENG, K K | 2026-07 | Not covered | Covered | 47.75 | 159 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0018162 | ZHENG, K K | 2026-08 | Not covered | Covered | 47.75 | 172.5 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0018162 | ZHENG, K K | 2026-09 | Not covered | Covered | 47.75 | 161.25 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0018162 | ZHENG, K K | 2026-10 | Covered | Not covered | 158.5 | 132 | 140 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0022394 | MONAHAN, H C | 2026-05 | Not covered | Covered | 74 | 233.25 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0026502 | JIMENEZ, J J | 2026-06 | Not covered | Covered | 128.5 | 263.25 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0034355 | FERNANDES, F | 2026-10 | Covered | Not covered | 193.5 | 113.5 | 140 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0034939 | GRIFFIN, V J | 2026-02 | Not covered | Covered | 0 | 160 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0039330 | FARRELL, M F | 2026-06 | Not covered | Covered | 115.75 | 151.25 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0039330 | FARRELL, M F | 2026-08 | Not covered | Covered | 115.75 | 189.25 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0039961 | ABREU, I M | 2026-10 | Covered | Not covered | 342.25 | 42 | 140 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0041110 | DELACRUZ, R S | 2026-06 | Not covered | Covered | 80 | 157 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0047237 | GALLAGHER, D B | 2026-09 | Covered | Not covered | 192.5 | 72.25 | 140 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0047458 | URENA, J M | 2026-06 | Not covered | Covered | 27 | 175.75 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0049416 | SINGH, W T | 2026-03 | Not covered | Covered | 108.25 | 199.25 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0052058 | BELLO, A K | 2026-07 | Not covered | Covered | 5.25 | 237.75 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0052058 | BELLO, A K | 2026-09 | Not covered | Covered | 5.25 | 171.5 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0055341 | BONILLA, I | 2026-03 | Not covered | Covered | 30 | 166 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0057352 | WEISS, J A | 2026-08 | Not covered | Covered | 49.5 | 157.25 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0065713 | RYAN, Y P | 2026-05 | Not covered | Covered | 117.5 | 193.75 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0070459 | FINN, K | 2026-05 | Not covered | Covered | 66 | 202 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0077250 | BRENNAN, I | 2026-10 | Not covered | Covered | 84.25 | 225.5 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0082544 | GALLAGHER, T | 2026-09 | Not covered | Covered | 114 | 167.5 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0086375 | TORRES, C | 2026-09 | Not covered | Covered | 140 | 140 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0086423 | SANTANA, A H | 2026-09 | Not covered | Covered | 40.5 | 564 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0086788 | MEDINA, C | 2026-06 | Not covered | Covered | 41.75 | 198.75 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0086788 | MEDINA, C | 2026-07 | Not covered | Covered | 41.75 | 228 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0086788 | MEDINA, C | 2026-08 | Not covered | Covered | 70.75 | 260 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0090194 | ZAPATA, M T | 2026-09 | Not covered | Covered | 11 | 256.75 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0090194 | ZAPATA, M T | 2026-10 | Not covered | Covered | 90.5 | 196.25 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0098113 | CORREA, K D | 2026-02 | Not covered | Covered | 116.25 | 219.25 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0098113 | CORREA, K D | 2026-06 | Covered | Not covered | 248.25 | 118.25 | 130 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0098316 | SMITH, E B | 2026-04 | Not covered | Covered | 41.25 | 189.75 | 130 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0098316 | SMITH, E B | 2026-09 | Covered | Not covered | 247.5 | 110.5 | 140 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0103974 | SHEEHAN, E D | 2026-08 | Covered | Not covered | 240.5 | 127.5 | 140 | Error. Bank not charged. No change sent to the carrier unless Leticia decides so. |
| 0103974 | SHEEHAN, E D | 2026-09 | Not covered | Covered | 100.5 | 279.25 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |
| 0105013 | TORRES, D | 2026-08 | Not covered | Covered | 130.25 | 492.75 | 140 | Restored. Carrier needs to add the month. Reprocess any denied claims. |

… (the rest is in the original file)

## programs/hbk200\_post.py

[Open the file](output/programs/hbk200_post.py) · Python code, 6 KB

```
"""
HBK200  -  Post employer report lines to the hours file
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Input   report_batch, report_line   (loaded through the day by HBK100)
Output  hours_posted                hours credited to a member
        recip_hours                 traveler hours, paid over to the home fund
        suspense                    ID not on file, worked by Eligibility

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBK200R)
  2022-03-14  RTM      Restart from checkpoint
  2023-06-01  A.Mendez Traveler lines to RECIP_HOURS
  2026-08-24  A.Mendez CR-2291  match on number, not text - IDs arriving without
                       their leading zeros were going to suspense
  2026-10-22           CR no. to be assigned.  Replaces the CR-2291 match: the ID is put
                       in our form first, then looked up as text on the key.
                       Travelers are taken out before the member lookup.
                       A line already placed is never placed again, so a
                       restart or a rerun is safe.  Cutoff is New York time.
"""
import hbk_common as hc

STEP = "HBK200"

SQL_LINES = """
    SELECT r.batch_id, r.line_no, b.employer_no, r.member_id AS raw_id,
           r.work_month, r.job_no, r.hours
      FROM report_batch b
      JOIN report_line  r ON r.batch_id = b.batch_id
     WHERE b.plan_cd = ?
       AND datetime(b.received_at) >= datetime(?)
       AND datetime(b.received_at) <  datetime(?)
     ORDER BY b.employer_no, r.batch_id, r.line_no
"""

SQL_MEMBER = """
    SELECT member_id
      FROM member
     WHERE member_id = ?
"""

# Lines of this plan's batches that are already in one of the three files.
SQL_PLACED = """
    SELECT batch_id, line_no FROM hours_posted
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
    UNION
    SELECT batch_id, line_no FROM recip_hours
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
    UNION
    SELECT batch_id, line_no FROM suspense
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
"""

SQL_POST = """
    INSERT INTO hours_posted
           (run_month, attempt, member_id, employer_no, work_month, hours, batch_id, line_no)
    VALUES (?,?,?,?,?,?,?,?)
"""

SQL_RECIP = """
    INSERT INTO recip_hours
           (run_month, attempt, traveler_id, employer_no, work_month, hours, batch_id, line_no)
    VALUES (?,?,?,?,?,?,?,?)
"""

SQL_SUSPENSE = """
    INSERT INTO suspense
           (run_month, attempt, raw_id, employer_no, work_month, hours, batch_id, line_no, reason)
    VALUES (?,?,?,?,?,?,?,?,'ID NOT ON FILE')
"""


def post_one(con, run_month, attempt, rec, tally):
    raw_id = rec["raw_id"]
    member_id = hc.clean_id(raw_id)
    tail = (rec["employer_no"], rec["work_month"], rec["hours"], rec["batch_id"], rec["line_no"])

    # Guide 4.4: a traveler number has no connection with our member numbers,
    # so it is set aside before anything is looked up.
    if hc.is_traveler(member_id):
        con.execute(SQL_RECIP, (run_month, attempt, member_id) + tail)
        tally["recip"] += 1
    elif con.execute(SQL_MEMBER, (member_id,)).fetchone():
        con.execute(SQL_POST, (run_month, attempt, member_id) + tail)
        tally["posted"] += 1
        tally["hours"] += rec["hours"]
    else:
        con.execute(SQL_SUSPENSE, (run_month, attempt, raw_id) + tail)
        tally["suspense"] += 1


def run(con, run_month, plan_cd, restart=False):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    tally = {"posted": 0, "hours": 0.0, "recip": 0, "suspense": 0}

    prev_month = hc.add_months(run_month, -1)
    lines = con.execute(SQL_LINES, (plan_cd, hc.cutoff_utc(prev_month),
                                    hc.cutoff_utc(run_month))).fetchall()
    placed = {(r["batch_id"], r["line_no"]) for r in con.execute(SQL_PLACED, {"plan": plan_cd})}
    todo = [r for r in lines if (r["batch_id"], r["line_no"]) not in placed]

    hc.msg(STEP, f"PLAN {plan_cd} RUN {run_month} ATTEMPT {attempt}" + ("   RESTART" if restart else ""))
    hc.msg(STEP, f"REPORT LINES SELECTED {len(lines):>8,}   RECEIVED AFTER "
                 f"{hc.cutoff_date(prev_month)} THRU {hc.cutoff_date(run_month)} NEW YORK TIME")
    if len(todo) < len(lines):
        hc.msg(STEP, f"ALREADY PLACED, SKIPPED {len(lines) - len(todo):>6,}")

    # The checkpoint is a progress mark only.  What is left to do is worked out
    # from the files, never from a line position: reports keyed between two
    # attempts move every position after them.
    count = 0
    try:
        for rec in todo:
            count += 1
            post_one(con, run_month, attempt, rec, tally)
            if count % hc.CHECKPOINT_EVERY == 0:
                hc.write_checkpoint(con, run_month, plan_cd, STEP, count)
                con.commit()
                hc.msg(STEP, f"CHECKPOINT AT LINE {count:,}")
        con.commit()
    except Exception as exc:
        con.rollback()
        hc.msg(STEP, f"*** ABEND AT LINE {count:,} - {exc}")
        hc.log_step(con, run_month, plan_cd, STEP, attempt, started, 12, f"LINE {count}: {exc}")
        raise

    hc.msg(STEP, f"LINES POSTED {tally['posted']:>8,}   HOURS {tally['hours']:>12,.2f}")
    hc.msg(STEP, f"TRAVELER     {tally['recip']:>8,}")
    hc.msg(STEP, f"SUSPENSE     {tally['suspense']:>8,}")
    hc.msg(STEP, "ENDED RC=0000")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, 0,
                f"POSTED {tally['posted']} RECIP {tally['recip']} SUSPENSE {tally['suspense']}")
    return 0
```

## programs/hbk300\_bank.py

[Open the file](output/programs/hbk300_bank.py) · Python code, 5 KB

```
"""
HBK300  -  Roll the hour bank and set coverage for the coming month
HBK310  -  Termination listing (members covered last month and not this month)
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Input   hours_posted, bank_adj, prior month bank_ledger (or opening_balance)
Output  bank_ledger, HBK310 listing

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBK300R, HBK310R)
  2022-09-19  RTM      Ledger rows for the month are rebuilt on a rerun
  2026-05-27  A.Mendez CR-2254  charge and maximum from HBK COMMON
  2026-08-24  A.Mendez CR-2291  match on number, not text
  2026-10-22           CR no. to be assigned.  Back to matching on the key as text
                       (HBK200 now stores our own form of the ID), so the
                       index is used again.  Bank is figured in whole
                       hundredths.  Charge by coverage month.  HBK310 shows
                       hundredths.
"""
import hbk_common as hc

STEP = "HBK300"

SQL_MEMBERS = "SELECT member_id, name FROM member WHERE plan_cd = ? ORDER BY member_id"

SQL_HOURS = """
    SELECT hours
      FROM hours_posted
     WHERE member_id = ?
       AND run_month = ?
"""

SQL_ADJ = "SELECT hours FROM bank_adj WHERE member_id = ? AND run_month = ?"

SQL_PRIOR = "SELECT closing, covered FROM bank_ledger WHERE member_id = ? AND run_month = ?"

SQL_OPENING = "SELECT hours, covered FROM opening_balance WHERE member_id = ?"

SQL_LEDGER = """
    INSERT INTO bank_ledger
           (run_month, member_id, opening, credited, adjusted, available, charged, covered, closing)
    VALUES (?,?,?,?,?,?,?,?,?)
"""


def prior_bank(con, member_id, run_month):
    row = con.execute(SQL_PRIOR, (member_id, hc.add_months(run_month, -1))).fetchone()
    if row:
        return row["closing"], row["covered"]
    row = con.execute(SQL_OPENING, (member_id,)).fetchone()
    return (row["hours"], row["covered"]) if row else (0.0, 0)


def total(rows):
    """Sum in whole hundredths."""
    return sum(hc.hundredths(r["hours"]) for r in rows)


def roll(opening, credited, adjusted, charge, maximum):
    """One member, one month, all in whole hundredths.
    Returns available, charged, covered, closing."""
    available = opening + credited + adjusted
    if available >= charge:
        charged, covered = charge, 1
    else:
        charged, covered = 0, 0
    closing = min(available - charged, maximum)
    return available, charged, covered, closing


def run(con, run_month, plan_cd):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    cover = hc.coverage_month(run_month)
    charge_hours, max_hours = hc.charge_for(cover)
    charge, maximum = hc.hundredths(charge_hours), hc.hundredths(max_hours)
    hc.msg(STEP, f"PLAN {plan_cd} RUN {run_month} COVERAGE MONTH {cover}")

    con.execute("DELETE FROM bank_ledger WHERE run_month = ? AND member_id IN "
                "(SELECT member_id FROM member WHERE plan_cd = ?)", (run_month, plan_cd))

    members = con.execute(SQL_MEMBERS, (plan_cd,)).fetchall()
    terms, n_cov = [], 0
    for m in members:
        mid = m["member_id"]
        opening, was_covered = prior_bank(con, mid, run_month)
        opening = hc.hundredths(opening)
        credited = total(con.execute(SQL_HOURS, (mid, run_month)))
        adjusted = total(con.execute(SQL_ADJ, (mid, run_month)))
        available, charged, covered, closing = roll(opening, credited, adjusted, charge, maximum)
        con.execute(SQL_LEDGER, (run_month, mid, opening / 100, credited / 100, adjusted / 100,
                                 available / 100, charged / 100, covered, closing / 100))
        n_cov += covered
        if was_covered and not covered:
            terms.append((mid, m["name"], opening / 100, credited / 100, adjusted / 100, available / 100))
    con.commit()

    hc.msg(STEP, f"MEMBERS ROLLED {len(members):>8,}")
    hc.msg(STEP, f"COVERED        {n_cov:>8,}")
    hc.msg(STEP, f"NOT COVERED    {len(members) - n_cov:>8,}")
    hc.msg(STEP, f"TERMINATIONS   {len(terms):>8,}   SEE HBK310")
    hc.msg(STEP, "ENDED RC=0000")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, 0,
                f"MEMBERS {len(members)} COVERED {n_cov} TERM {len(terms)}")
    list_terms(run_month, plan_cd, cover, charge_hours, terms)
    return 0


def list_terms(run_month, plan_cd, cover, charge_hours, terms):
    page = 0
    for i, (mid, name, opening, credited, adjusted, available) in enumerate(terms):
        if i % 45 == 0:
            page += 1
            hc.say("\f")
            hc.say(f"HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE {page:>3}")
            hc.say(f"RUN {run_month}         PLAN {plan_cd}  TERMINATIONS EFFECTIVE {cover}-01         {hc.now():%m/%d/%Y}")
            hc.say()
            hc.say(" MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE")
            hc.say(" -------  ------------------------  --------  --------  --------  ---------  -------")
        hc.say(f" {mid}  {name:<24.24}  {opening:8.2f}  {credited:8.2f}  {adjusted:8.2f}"
               f"  {available:9.2f}  {charge_hours:7.2f}")
    hc.say()
    hc.say(f" TOTAL TERMINATIONS {len(terms):,}")
    hc.say()
```

## programs/hbk400\_control.py

[Open the file](output/programs/hbk400_control.py) · Python code, 10 KB

```
"""
HBK400  -  Hour bank control report
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Last step of the run.  Production Control releases the coverage file on
IN BALANCE.

The run is in balance only when every check on the report is clean.  The checks
start from what the contractors sent (report_batch, report_line), not from what
HBK200 posted, and cover every run since the certified opening balances.

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBK400R)
  2023-06-01  A.Mendez Traveler and suspense counts added at the foot
  2026-10-22           CR no. to be assigned.  The old report compared the hours
                       file with the ledger HBK300 builds from it, so an error in
                       HBK200 balanced.  Now proved back to the report lines.
"""
import hbk_common as hc

STEP = "HBK400"

# Every place a line of this plan's batches has been put.  Built once, then
# indexed, so the hours file is read one time only.
SQL_PLACED = """
    CREATE TEMP TABLE placed AS
    SELECT 'H' AS file, run_month, batch_id, line_no, hours FROM hours_posted
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
    UNION ALL
    SELECT 'R', run_month, batch_id, line_no, hours FROM recip_hours
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
    UNION ALL
    SELECT 'S', run_month, batch_id, line_no, hours FROM suspense
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
"""

# Report lines received from :since up to this run's cutoff; this_run = 1 when
# received in this run's own window.
SQL_DUE = """
    CREATE TEMP TABLE due AS
    SELECT r.batch_id, r.line_no, r.member_id AS raw_id, r.hours,
           datetime(b.received_at) >= datetime(:prev) AS this_run
      FROM report_batch b JOIN report_line r ON r.batch_id = b.batch_id
     WHERE b.plan_cd = :plan
       AND datetime(b.received_at) >= datetime(:since)
       AND datetime(b.received_at) <  datetime(:cut)
"""


def one(con, sql, args=()):
    return con.execute(sql, args).fetchone()


def build(con, run_month, plan_cd):
    """Work tables for the checks.  Opening balances are certified through the
    December cutoff, so reports are proved from there forward."""
    as_of = one(con, "SELECT MAX(as_of) AS d FROM opening_balance")["d"]
    for t in ("placed", "due"):
        con.execute(f"DROP TABLE IF EXISTS temp.{t}")
    con.execute(SQL_PLACED, {"plan": plan_cd})
    con.execute("CREATE INDEX temp.ix_placed ON placed (batch_id, line_no)")
    con.execute(SQL_DUE, {"plan": plan_cd, "since": hc.cutoff_utc(as_of[:7]),
                          "prev": hc.cutoff_utc(hc.add_months(run_month, -1)),
                          "cut": hc.cutoff_utc(run_month)})
    con.execute("CREATE INDEX temp.ix_due ON due (batch_id, line_no)")


def line_checks(con, run_month, plan_cd):
    n = lambda sql, args=(): one(con, sql, args)[0]
    missing = """SELECT COUNT(*) FROM due d WHERE this_run = ? AND NOT EXISTS
                 (SELECT 1 FROM placed p WHERE p.batch_id = d.batch_id AND p.line_no = d.line_no)"""
    return [
        ("LINES RECEIVED FOR THIS RUN AND NOT PLACED", n(missing, (1,))),
        ("LINES RECEIVED FOR AN EARLIER RUN AND NOT PLACED", n(missing, (0,))),
        ("LINES PLACED MORE THAN ONCE", n(
            """SELECT COUNT(*) FROM (SELECT 1 FROM due d JOIN placed p USING (batch_id, line_no)
                                      GROUP BY d.batch_id, d.line_no HAVING COUNT(*) > 1)""")),
        ("LINES OF THIS RUN PLACED UNDER ANOTHER RUN", n(
            """SELECT COUNT(*) FROM due d JOIN placed p USING (batch_id, line_no)
                WHERE d.this_run = 1 AND p.run_month <> ?""", (run_month,))),
        ("LINES OF ANOTHER RUN PLACED UNDER THIS RUN", n(
            """SELECT COUNT(*) FROM placed p WHERE p.run_month = ? AND NOT EXISTS
                 (SELECT 1 FROM due d WHERE d.this_run = 1
                     AND d.batch_id = p.batch_id AND d.line_no = p.line_no)""", (run_month,))),
        ("TRAVELER LINES ON THE HOURS FILE", n(
            """SELECT COUNT(*) FROM due d JOIN placed p USING (batch_id, line_no)
                WHERE p.file = 'H' AND UPPER(TRIM(d.raw_id)) LIKE '%T'""")),
        ("BATCHES NOT AGREEING WITH THEIR OWN TOTALS", n(
            """SELECT COUNT(*) FROM report_batch b
                WHERE b.plan_cd = :plan
                  AND datetime(b.received_at) >= datetime(:prev) AND datetime(b.received_at) < datetime(:cut)
                  AND (b.line_count  <> (SELECT COUNT(*) FROM report_line r WHERE r.batch_id = b.batch_id)
                   OR ABS(b.total_hours - (SELECT COALESCE(SUM(r.hours),0) FROM report_line r
                                            WHERE r.batch_id = b.batch_id)) > 0.005)""",
            {"plan": plan_cd, "prev": hc.cutoff_utc(hc.add_months(run_month, -1)),
             "cut": hc.cutoff_utc(run_month)})),
    ]


def bank_checks(con, run_month, plan_cd):
    """Every member's ledger row, worked again from its parts in hundredths."""
    charge = hc.hundredths(hc.charge_for(hc.coverage_month(run_month))[0])
    maximum = hc.hundredths(hc.charge_for(hc.coverage_month(run_month))[1])
    rows = con.execute(
        """SELECT m.member_id, l.member_id AS led, l.opening, l.credited, l.adjusted, l.available,
                  l.charged, l.covered, l.closing,
                  COALESCE(p.closing, o.hours, 0) AS prior,
                  (SELECT COALESCE(SUM(h.hours),0) FROM hours_posted h
                    WHERE h.member_id = m.member_id AND h.run_month = :run) AS posted
             FROM member m
             LEFT JOIN bank_ledger l ON l.member_id = m.member_id AND l.run_month = :run
             LEFT JOIN bank_ledger p ON p.member_id = m.member_id AND p.run_month = :prev
             LEFT JOIN opening_balance o ON o.member_id = m.member_id
            WHERE m.plan_cd = :plan""",
        {"run": run_month, "prev": hc.add_months(run_month, -1), "plan": plan_cd}).fetchall()
    c = hc.hundredths
    no_row = opening = hours = cover = 0
    for r in rows:
        if r["led"] is None:
            no_row += 1
            continue
        opening += c(r["opening"]) != c(r["prior"])
        hours += c(r["credited"]) != c(r["posted"])
        avail = c(r["opening"]) + c(r["credited"]) + c(r["adjusted"])
        covered = int(avail >= charge)
        cover += (r["covered"] != covered or c(r["charged"]) != charge * covered
                  or c(r["closing"]) != min(avail - charge * covered, maximum))
    return [
        ("MEMBERS WITH NO LEDGER ROW", no_row),
        ("OPENING BANK NOT THE CLOSING BANK OF LAST RUN", opening),
        ("LEDGER HOURS NOT AGREEING WITH HOURS FILE", hours),
        ("COVERAGE, CHARGE OR CLOSING NOT PER THE RULES", cover),
    ]


def suspense_on_file(con, plan_cd):
    """Information only: lines still in suspense whose ID is on the member file."""
    members = {r[0] for r in con.execute("SELECT member_id FROM member")}
    return sum(hc.clean_id(r[0]) in members for r in con.execute(
        """SELECT d.raw_id FROM due d JOIN placed p USING (batch_id, line_no) WHERE p.file = 'S'"""))


def run(con, run_month, plan_cd):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    build(con, run_month, plan_cd)

    due = one(con, "SELECT COUNT(*) AS n, COALESCE(SUM(hours),0) AS hrs FROM due WHERE this_run = 1")
    put = {f: one(con, "SELECT COUNT(*) AS n, COALESCE(SUM(hours),0) AS hrs FROM placed "
                       "WHERE file = ? AND run_month = ?", (f, run_month)) for f in "HRS"}
    ledger = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(l.credited),0) AS hrs,
                                COALESCE(SUM(l.adjusted),0) AS adj,
                                COALESCE(SUM(l.charged),0) AS chg,
                                COALESCE(SUM(l.opening),0) AS opn,
                                COALESCE(SUM(l.closing),0) AS cls,
                                COALESCE(SUM(l.covered),0) AS cov
                           FROM bank_ledger l JOIN member m ON m.member_id = l.member_id
                          WHERE l.run_month = ? AND m.plan_cd = ?""", (run_month, plan_cd))
    n_diff = due["n"] - sum(p["n"] for p in put.values())
    h_diff = due["hrs"] - sum(p["hrs"] for p in put.values())
    if abs(h_diff) < 0.005:
        h_diff = 0.0

    checks = line_checks(con, run_month, plan_cd) + bank_checks(con, run_month, plan_cd)
    bad = [c for c in checks if c[1]]
    ok = not bad and n_diff == 0 and h_diff == 0.0

    hc.say("\f")
    hc.say("HBK400              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1")
    hc.say(f"RUN {run_month}         PLAN {plan_cd}  HOUR BANK CONTROL REPORT               {hc.now():%m/%d/%Y}")
    hc.say()
    hc.say(f"   RECEIVED      LINES {due['n']:>9,}     HOURS {due['hrs']:>14,.2f}")
    for f, name in (("H", "HOURS FILE   "), ("R", "TRAVELER     "), ("S", "SUSPENSE     ")):
        hc.say(f"   {name} LINES {put[f]['n']:>9,}     HOURS {put[f]['hrs']:>14,.2f}")
    hc.say(f"   DIFFERENCE    LINES {n_diff:>9,}     HOURS {h_diff:>14,.2f}")
    hc.say()
    hc.say(f"   OPENING BANK  {ledger['opn']:>14,.2f}")
    hc.say(f"   HOURS         {ledger['hrs']:>14,.2f}")
    hc.say(f"   ADJUSTMENTS   {ledger['adj']:>14,.2f}")
    hc.say(f"   CHARGED       {ledger['chg']:>14,.2f}")
    hc.say(f"   CLOSING BANK  {ledger['cls']:>14,.2f}")
    hc.say(f"   LEDGER ROWS   {ledger['n']:>11,}")
    hc.say(f"   COVERED       {ledger['cov']:>11,}")
    hc.say()
    for text, count in checks:
        hc.say(f"   {text:<50} {count:>7,}" + ("   <<<" if count else ""))
    hc.say()
    hc.say(f"   FOR ELIGIBILITY - IN SUSPENSE, MEMBER IS ON FILE   {suspense_on_file(con, plan_cd):>7,}")
    hc.say()
    hc.say("   " + ("IN BALANCE" if ok else "*** OUT OF BALANCE - DO NOT RELEASE THE COVERAGE FILE ***"))
    hc.say()
    rc = 0 if ok else 8
    hc.msg(STEP, f"ENDED RC={rc:04d}")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, rc,
                "IN BALANCE" if ok else "OUT OF BALANCE " + "; ".join(f"{t} {n}" for t, n in bad))
    return rc
```

## programs/hbk\_common.py

[Open the file](output/programs/hbk_common.py) · Python code, 5 KB

```
"""
HBK COMMON  -  shared routines for the Hour Bank batch (HBK200 / HBK300 / HBK400)
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBKCPY, HBKCLP)
  2022-03-14  RTM      Checkpoint table replaces HBKCTL data area
  2024-02-20  A.Mendez Run calendar moved here from each program
  2026-05-27  A.Mendez CR-2254  new hourly charge and bank maximum
  2026-10-22           CR no. to be assigned.  Plan 14 hour bank corrections:
                       charge and maximum by coverage month, hours in whole
                       hundredths, cutoff at New York midnight, one ID routine
"""
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# ---- plan parameters -------------------------------------------------------
# Rules guide, Appendix A.  First coverage month, monthly charge, bank maximum.
# When the Trustees change the charge ADD a row, do not edit the old ones:
# a rerun of an earlier month has to use the charge of that month.
CHARGE_TABLE = [
    ("2022-01", 130.0, 780.0),
    ("2026-07", 140.0, 840.0),          # CR-2254
]
CUTOFF_DAY = 15

# ---- batch parameters ------------------------------------------------------
CHECKPOINT_EVERY = 250         # commit and checkpoint together
NEW_YORK = ZoneInfo("America/New_York")


def now():
    """Wall clock, New York, for listings and the run log."""
    return datetime.now(timezone.utc).astimezone(NEW_YORK)


def stamp():
    return now().strftime("%Y-%m-%d %H:%M:%S")


def say(text=""):
    sys.stdout.write(text + "\n")


def msg(step, text):
    say(f"{now():%H:%M:%S} {step}  {text}")


def open_db(path):
    con = sqlite3.connect(path, timeout=20)
    con.row_factory = sqlite3.Row
    return con


# ---- run calendar ----------------------------------------------------------
# A run is known by the month it is run in, 'YYYY-MM'.
#   run 2026-10  reports through 10/15/2026  work month 2026-09  coverage 2026-11

def add_months(yyyymm, n):
    y, m = int(yyyymm[:4]), int(yyyymm[5:7])
    k = y * 12 + (m - 1) + n
    return f"{k // 12:04d}-{k % 12 + 1:02d}"


def work_month(run_month):
    return add_months(run_month, -1)


def coverage_month(run_month):
    return add_months(run_month, 1)


def cutoff_date(run_month):
    return f"{run_month}-{CUTOFF_DAY:02d}"


def cutoff_utc(run_month):
    """First moment too late for the run, in UTC to match RECEIVED_AT.

    Guide 3.2: in the run if received by 11:59 p.m. New York time on the 15th,
    so the line is drawn at midnight New York, which is 04:00 or 05:00 UTC.
    """
    y, m = int(run_month[:4]), int(run_month[5:7])
    edge = datetime(y, m, CUTOFF_DAY, tzinfo=NEW_YORK) + timedelta(days=1)
    return edge.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def charge_for(cover_month):
    """Monthly charge and bank maximum in force for a coverage month."""
    found = None
    for first, charge, maximum in CHARGE_TABLE:
        if cover_month >= first:
            found = (charge, maximum)
    if found is None:
        raise ValueError(f"no charge on the table for coverage month {cover_month}")
    return found


# ---- hours -----------------------------------------------------------------
# Guide 2.4: hours are kept to the hundredth.  The file holds them as floating
# point, where 78.4 + 61.6 can come out a hair under 140.  Add and compare in
# whole hundredths.

def hundredths(hours):
    return int(round(hours * 100))


# ---- member IDs ------------------------------------------------------------

def clean_id(raw):
    """The ID as our files hold it: no blanks around it, leading zeros put back.

    Only an all-digit ID is padded.  A traveler number (digits and a T) is
    never turned into one of ours.
    """
    text = raw.strip().upper()
    return text.zfill(7) if text.isdigit() else text


def is_traveler(member_id):
    return member_id.endswith("T")


# ---- checkpoint / restart --------------------------------------------------

def read_checkpoint(con, run_month, plan_cd, step):
    row = con.execute(
        "SELECT last_count FROM checkpoint WHERE run_month=? AND plan_cd=? AND step=?",
        (run_month, plan_cd, step)).fetchone()
    return row["last_count"] if row else 0


def write_checkpoint(con, run_month, plan_cd, step, count):
    con.execute(
        "INSERT OR REPLACE INTO checkpoint (run_month, plan_cd, step, last_count, written_at) "
        "VALUES (?,?,?,?,?)", (run_month, plan_cd, step, count, stamp()))


# ---- run log ---------------------------------------------------------------

def log_step(con, run_month, plan_cd, step, attempt, started, rc, text):
    con.execute(
        "INSERT INTO run_log (run_month, plan_cd, step, attempt, started_at, ended_at, rc, message) "
        "VALUES (?,?,?,?,?,?,?,?)",
        (run_month, plan_cd, step, attempt, started, stamp(), rc, text))
    con.commit()


def next_attempt(con, run_month, plan_cd, step):
    row = con.execute(
        "SELECT COALESCE(MAX(attempt),0) + 1 FROM run_log WHERE run_month=? AND plan_cd=? AND step=?",
        (run_month, plan_cd, step)).fetchone()
    return row[0]
```

## programs/hbk\_repair.py

[Open the file](output/programs/hbk_repair.py) · Python code, 12 KB

```
"""
HBK REPAIR  -  put a plan's 2026 hour bank right, from the report lines up
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

    Trial, on a copy (the source is opened read only):
      python hbk_repair.py HBANK.db 14 2026-10 --out HBANK_fixed.db

    For real, after the trial has been looked at and HBANK.db backed up:
      python hbk_repair.py HBANK.db 14 2026-10 --in-place

Run it with the 2026-10-22 versions of hbk_common, hbk200_post, hbk300_bank and
hbk400_control in the same folder.  It can be run again; the second time it
finds nothing to change.  If it is stopped part way, run it again.

What it does
  1  Every report line received since the certified opening balances goes in one
     place, once, under the run its receipt date puts it in (guide 3.2, 4.4-4.6).
     Lines already right are not touched.
  2  Pay stub credits whose hours are now credited from an employer report are
     taken out in full, in the run they were entered in (guide 5.1).  The credit
     is not deleted; an equal and opposite entry is added to BANK_ADJ.
     A credit whose note cannot be read is left standing and listed.
  3  HBK300 and HBK400 are run again for every month through the run named.

It does not touch MEMBER, OPENING_BALANCE, REPORT_BATCH or REPORT_LINE.

Files written next to the database:
  <name>_repair_log.csv    one row for each line moved and each credit reversed
  <name>_repair_print.txt  HBK300, HBK310 and HBK400 output for every month

Return code  0 all months in balance   4 in balance, something to look at by hand
             8 a month is out of balance   12 stopped

Change history
  2026-10-22           CR no. to be assigned.  New
"""
import argparse
import contextlib
import csv
import os
import re
import sqlite3
import sys

import hbk_common as hc
import hbk200_post
import hbk300_bank
import hbk400_control

FILES = {"H": ("hours_posted", "post_id"), "R": ("recip_hours", "recip_id"), "S": ("suspense", "susp_id")}
NAMES = {"H": "HOURS FILE", "R": "TRAVELER FILE", "S": "SUSPENSE", "-": "NOT PLACED"}
LOG_HEAD = ["action", "member_or_traveler_id", "id_as_received", "employer_no", "work_month", "hours",
            "batch_id", "line_no", "file_before", "run_before", "file_after", "run_after", "reason"]


def run_of(received_at, first, last):
    """The run a report belongs to: the first whose cutoff it beats."""
    r = first
    while r <= last:
        if received_at < hc.cutoff_utc(r):
            return r
        r = hc.add_months(r, 1)
    return None                                     # a later run will take it


def fix_lines(con, plan, first, last, log):
    """Step 1.  Returns lines that have to be looked at by hand."""
    review = []
    members = {r[0] for r in con.execute("SELECT member_id FROM member")}
    now = {}
    for f, (table, key) in FILES.items():
        for r in con.execute(f"""SELECT {key} AS k, run_month, batch_id, line_no FROM {table}
                                  WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = ?)
                                  ORDER BY {key}""", (plan,)):
            now.setdefault((r["batch_id"], r["line_no"]), []).append((f, r["run_month"], r["k"]))
    lines = con.execute("""SELECT r.*, b.employer_no,
                                  strftime('%Y-%m-%dT%H:%M:%SZ', b.received_at) AS got
                             FROM report_batch b JOIN report_line r ON r.batch_id = b.batch_id
                            WHERE b.plan_cd = ? ORDER BY b.received_at, r.batch_id, r.line_no""",
                        (plan,)).fetchall()
    certified = hc.cutoff_utc(hc.add_months(first, -1))
    attempts = {}
    for r in lines:
        where = now.get((r["batch_id"], r["line_no"]), [])
        if r["got"] < certified:
            # Already in the certified balance.  Nothing here should be in a 2026 run.
            if any(run >= first for _, run, _ in where):
                review.append(f"BATCH {r['batch_id']} LINE {r['line_no']}: received before the certified "
                              f"cutoff but posted in a 2026 run.  Not changed.")
            continue
        run = run_of(r["got"], first, last)
        if run is None:
            if where:
                review.append(f"BATCH {r['batch_id']} LINE {r['line_no']}: belongs to a run after {last} "
                              f"but is already posted.  Not changed.")
            continue
        mid = hc.clean_id(r["member_id"])
        want = "R" if hc.is_traveler(mid) else "H" if mid in members else "S"

        keep = next((w for w in where if w[:2] == (want, run)), None)
        if keep and len(where) == 1:
            continue
        for f, old_run, k in where:
            if (f, old_run, k) != keep:
                con.execute(f"DELETE FROM {FILES[f][0]} WHERE {FILES[f][1]} = ?", (k,))
        if not keep:
            if run not in attempts:
                attempts[run] = hc.next_attempt(con, run, plan, "HBK200")
            tail = (r["employer_no"], r["work_month"], r["hours"], r["batch_id"], r["line_no"])
            sql = {"H": hbk200_post.SQL_POST, "R": hbk200_post.SQL_RECIP, "S": hbk200_post.SQL_SUSPENSE}[want]
            con.execute(sql, (run, attempts[run], r["member_id"] if want == "S" else mid) + tail)

        why = []
        if not where:
            why.append("RECEIVED IN TIME, NEVER PLACED")
        if len(where) > 1:
            why.append("POSTED TWICE BY A RESTART")
        if where and all(w[0] == "S" for w in where) and want == "H":
            why.append("MEMBER ID WITHOUT LEADING ZEROS OR WITH A TRAILING BLANK")
        if any(w[0] == "H" for w in where) and want == "R":
            why.append("TRAVELER HOURS PUT IN A MEMBER'S BANK")
        if where and all(w[1] != run for w in where):
            why.append("RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE")
        log.append(["LINE", mid, r["member_id"], r["employer_no"], r["work_month"], f"{r['hours']:.2f}",
                    r["batch_id"], r["line_no"],
                    " + ".join(NAMES[w[0]] for w in where) or NAMES["-"], " + ".join(w[1] for w in where),
                    NAMES[want], run, "; ".join(why) or "OTHER"])
    for run, att in attempts.items():
        t = hc.stamp()
        hc.log_step(con, run, plan, "HBK200", att, t, 0, "HBK REPAIR - LINES PUT RIGHT, SEE REPAIR LOG")
    return review


def read_stub(con, note):
    """Employer, work month and job (or None) from the note on a stub credit."""
    job = re.search(r"\bjob\s+(\w+)", note or "", re.I)
    rest = note.replace(job.group(0), " ") if job else (note or "")
    emps = {e for e in re.findall(r"(?<![\d./])(\d{4})(?![\d./])", rest)
            if con.execute("SELECT 1 FROM employer WHERE employer_no = ?", (e,)).fetchone()}
    months = set(re.findall(r"(?<![\d/])(0[1-9]|1[0-2])/(\d\d)(?![\d/])", rest))
    if len(emps) != 1 or len(months) != 1:
        return None
    (mm, yy), = months
    return emps.pop(), f"20{yy}-{mm}", job.group(1) if job else None


def fix_stubs(con, plan, last, log):
    """Step 2.  Returns credits that have to be looked at by hand."""
    review = []
    done = {int(m.group(1)) for r in con.execute("SELECT note FROM bank_adj WHERE note LIKE 'REVERSES ADJ %'")
            for m in [re.match(r"REVERSES ADJ (\d+)", r["note"])] if m}
    for a in con.execute("""SELECT a.* FROM bank_adj a JOIN member m ON m.member_id = a.member_id
                             WHERE m.plan_cd = ? AND a.reason_cd = 'STB' AND a.run_month <= ?
                               AND COALESCE(a.note,'') NOT LIKE 'REVERSES ADJ %'
                             ORDER BY a.adj_id""", (plan, last)).fetchall():
        if a["adj_id"] in done:
            continue
        key = read_stub(con, a["note"])
        if key is None:
            review.append(f"STUB CREDIT {a['adj_id']} MEMBER {a['member_id']}: cannot read employer and work "
                          f"month from the note.  Left standing.  \"{a['note']}\"")
            continue
        emp, month, job = key
        hit = con.execute("""SELECT h.batch_id, SUM(h.hours) AS hrs
                               FROM hours_posted h JOIN report_line r USING (batch_id, line_no)
                              WHERE h.member_id = ? AND h.employer_no = ? AND h.work_month = ?
                                AND h.run_month <= ? AND (? IS NULL OR r.job_no = ?)
                              GROUP BY h.batch_id""",
                          (a["member_id"], emp, month, last, job, job)).fetchall()
        if not hit:
            continue                                # no report for those hours: the stub stands
        batches = ", ".join(h["batch_id"] for h in hit)
        hrs = sum(h["hrs"] for h in hit)
        con.execute("""INSERT INTO bank_adj (member_id, run_month, hours, reason_cd, note, entered_by, entered_on)
                       VALUES (?,?,?,'STB',?,'REPAIR',?)""",
                    (a["member_id"], a["run_month"], -a["hours"],
                     f"REVERSES ADJ {a['adj_id']} - {hrs:.2f} hrs reported by {emp} for {month}, batch {batches}",
                     hc.stamp()[:10]))
        log.append(["STUB CREDIT REVERSED", a["member_id"], a["member_id"], emp, month, f"{-a['hours']:.2f}",
                    batches, "", f"BANK_ADJ {a['adj_id']}", a["run_month"], "BANK_ADJ REVERSAL", a["run_month"],
                    f"REPORT GOVERNS, {hrs:.2f} HOURS REPORTED"])
    con.commit()
    return review


def main(argv=None):
    ap = argparse.ArgumentParser(description="Put a plan's 2026 hour bank right")
    ap.add_argument("db")
    ap.add_argument("plan_cd")
    ap.add_argument("last_run", help="last run to put right, YYYY-MM")
    how = ap.add_mutually_exclusive_group(required=True)
    how.add_argument("--out", help="make a corrected copy here and leave DB alone")
    how.add_argument("--in-place", action="store_true", help="correct DB itself; back it up first")
    a = ap.parse_args(argv)

    target = a.db
    if not os.path.exists(a.db):
        sys.exit(f"{a.db} not found")
    if a.out:
        if os.path.exists(a.out):
            sys.exit(f"{a.out} is already there; name a new file")
        src = sqlite3.connect(f"file:{os.path.abspath(a.db)}?mode=ro", uri=True)
        dst = sqlite3.connect(a.out)
        src.backup(dst)
        src.close()
        dst.close()
        target = a.out

    con = hc.open_db(target)
    opening = con.execute("SELECT COUNT(*), SUM(hours), SUM(covered) FROM opening_balance").fetchone()
    as_of = con.execute("SELECT MAX(as_of) FROM opening_balance").fetchone()[0]
    first = hc.add_months(as_of[:7], 1)

    log, base = [], os.path.splitext(target)[0]
    try:
        review = fix_lines(con, a.plan_cd, first, a.last_run, log)
        review += fix_stubs(con, a.plan_cd, a.last_run, log)
    except Exception:
        con.rollback()
        raise
    with open(base + "_repair_log.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(LOG_HEAD)
        w.writerows(log)

    worst, results = 0, []
    with open(base + "_repair_print.txt", "w") as fh, contextlib.redirect_stdout(fh):
        run = first
        while run <= a.last_run:
            hbk300_bank.run(con, run, a.plan_cd)
            rc = hbk400_control.run(con, run, a.plan_cd)
            worst = max(worst, rc)
            results.append((run, con.execute(
                """SELECT SUM(l.covered), SUM(l.closing) FROM bank_ledger l JOIN member m USING (member_id)
                    WHERE l.run_month = ? AND m.plan_cd = ?""", (run, a.plan_cd)).fetchone(), rc))
            run = hc.add_months(run, 1)
    same = opening == con.execute("SELECT COUNT(*), SUM(hours), SUM(covered) FROM opening_balance").fetchone()

    hc.say(f"HBK REPAIR  PLAN {a.plan_cd}  RUNS {first} THRU {a.last_run}  ON {target}")
    tally = {}
    for row in log:
        k = row[-1] if row[0] == "LINE" else "PAY STUB CREDIT REVERSED, REPORT GOVERNS"
        n, h = tally.get(k, (0, 0.0))
        tally[k] = (n + 1, h + float(row[5]))
    for k, (n, h) in tally.items():
        hc.say(f"   {n:>6,}  {h:>12,.2f} HOURS   {k}")
    if not log:
        hc.say("   NOTHING TO CHANGE")
    for run, (cov, cls), rc in results:
        hc.say(f"   RUN {run}   COVERED {cov:>6,}   CLOSING BANK {cls:>14,.2f}   "
               + ("IN BALANCE" if rc == 0 else "*** OUT OF BALANCE ***"))
    hc.say("   OPENING BALANCES " + ("NOT CHANGED" if same else "*** CHANGED ***"))
    if review:
        hc.say("   TO BE LOOKED AT BY HAND:")
        for t in review:
            hc.say("     " + t)
    con.close()
    return max(worst, 4 if review else 0, 0 if same else 12)


if __name__ == "__main__":
    sys.exit(main())
```

## programs/hbk\_run.py

[Open the file](output/programs/hbk_run.py) · Python code, 2 KB

```
"""
HBK RUN  -  driver for the monthly Hour Bank batch
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

    python hbk_run.py HBANK.db 2026-10 14
    python hbk_run.py HBANK.db 2026-10 14 --restart HBK200

Production Control submits this once for each plan, 11 then 14, 17 and 22.
--restart picks the run up at the named step.  HBK200 places only the lines not
yet placed, so it can be restarted, or run again for the same month, at any time.

Change history
  2021-11-08  RTM      Converted from AS/400 CL (HBKRUNC)
  2022-03-14  RTM      --restart
  2026-10-22           CR no. to be assigned.  Comments only
"""
import argparse
import sys

import hbk_common as hc
import hbk200_post
import hbk300_bank
import hbk400_control

STEPS = ["HBK200", "HBK300", "HBK400"]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Monthly Hour Bank run")
    ap.add_argument("db")
    ap.add_argument("run_month", help="YYYY-MM")
    ap.add_argument("plan_cd")
    ap.add_argument("--restart", choices=STEPS)
    a = ap.parse_args(argv)

    con = hc.open_db(a.db)
    first = STEPS.index(a.restart) if a.restart else 0
    rc = 0
    try:
        for step in STEPS[first:]:
            if step == "HBK200":
                rc = hbk200_post.run(con, a.run_month, a.plan_cd, restart=(a.restart == "HBK200"))
            elif step == "HBK300":
                rc = hbk300_bank.run(con, a.run_month, a.plan_cd)
            else:
                rc = hbk400_control.run(con, a.run_month, a.plan_cd)
            if rc > 4:
                break
    except Exception as exc:
        hc.say(f"HBKRUN  JOB ENDED ABNORMALLY - {exc}")
        rc = 12
    finally:
        con.close()
    return rc


if __name__ == "__main__":
    sys.exit(main())
```
