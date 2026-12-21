# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2291\_change\_record.pdf

[Open the file](inputs/CR-2291_change_record.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Knickerbocker Allied Crafts Benefit Funds
Change Record CR-2291
Title
HBK200 / HBK300: IDs arriving without leading zeros go to suspense
Requested by
Leticia Silva, Eligibility, 07/22/2026
Assigned to
Anna Mendez, Benefits Systems
Priority
2 - member impact
Approved
Kathleen Black 08/20/2026, Darnell Wong 08/21/2026
Moved to production
08/24/2026, first used in run 2026-09
Programs
hbk200_post.py, hbk300_bank.py
1. Problem
Since the April work month three Plan 14 contractors, 0236 Bellweather, 0459 Van Brunt and 0718 Morrisania, have
been sending us files from a new payroll package that exports the member ID as a number. 0048213 arrives as
48213. HBK200 does not find it and the line goes to suspense. Roughly 130 lines a month. Members see no hours
and call. In August 0337 Kingsbridge started sending a blank on the end of the ID, with the same result.
2. Change
Compare the IDs as numbers in both programs so that leading zeros and trailing blanks no longer matter. No change
to files, tables or listings.
3. Testing
08/18/2026, test copy. Three batches, one each from 0236, 0459 and 0718, 117 lines. All 117 posted, none to
suspense. HBK400 in balance. Run time under 3 seconds. Test database holds 400 members and one month of
hours.
4. Catch-up
None. The change goes forward from the September run. Lines already in suspense for the May, June, July and
August runs stay there. Eligibility has been giving members credit from pay stubs as they call in (S. Kennedy, S. Li).
5. Back-out
Put back the 05/27/2026 version of both programs. No data steps.
6. Program differences
--- hbk200_post.py  05/27/2026
+++ hbk200_post.py  08/24/2026
@@ -11,6 +11,8 @@
   2021-11-08  RTM      Converted from AS/400 RPG (HBK200R)
   2022-03-14  RTM      Restart from checkpoint
   2023-06-01  A.Mendez Traveler lines to RECIP_HOURS
+  2026-08-24  A.Mendez CR-2291  match on number, not text - IDs arriving without
+                       their leading zeros were going to suspense
 """
 import hbk_common as hc
 
@@ -30,7 +32,7 @@
 SQL_MEMBER = """
     SELECT member_id
       FROM member
-     WHERE member_id = ?

--- page 2 of 2 ---
+     WHERE CAST(member_id AS INTEGER) = CAST(? AS INTEGER)
 """
 
 SQL_POST = """
--- hbk300_bank.py  05/27/2026
+++ hbk300_bank.py  08/24/2026
@@ -10,6 +10,7 @@
   2021-11-08  RTM      Converted from AS/400 RPG (HBK300R, HBK310R)
   2022-09-19  RTM      Ledger rows for the month are rebuilt on a rerun
   2026-05-27  A.Mendez CR-2254  charge and maximum from HBK COMMON
+  2026-08-24  A.Mendez CR-2291  match on number, not text
 """
 import hbk_common as hc
 
@@ -20,7 +21,7 @@
 SQL_HOURS = """
     SELECT hours
       FROM hours_posted
-     WHERE member_id = ?
+     WHERE CAST(member_id AS INTEGER) = CAST(? AS INTEGER)
        AND run_month = ?
 """
7. Sign-off
A. Mendez 08/24/2026    D. Wong 08/24/2026
```

## HBANK\_plan14\_extract.db

[Open the file](inputs/HBANK_plan14_extract.db) · SQLite database, 2.4 MB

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

**Table: hours\_posted** (13,441 rows)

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

… (13,426 more rows in the original file)

**Table: recip\_hours** (337 rows)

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

… (322 more rows in the original file)

**Table: suspense** (548 rows)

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
| 10 | 2026-05 | 1 | 595783 | 0236 | 2026-04 | 68 | 2605-0307 | 1 | ID NOT ON FILE |
| 11 | 2026-05 | 1 | 595783 | 0236 | 2026-04 | 68 | 2605-0307 | 2 | ID NOT ON FILE |
| 12 | 2026-05 | 1 | 12220 | 0236 | 2026-04 | 93 | 2605-0307 | 3 | ID NOT ON FILE |
| 13 | 2026-05 | 1 | 12220 | 0236 | 2026-04 | 77 | 2605-0307 | 4 | ID NOT ON FILE |
| 14 | 2026-05 | 1 | 289282 | 0236 | 2026-04 | 80 | 2605-0307 | 9 | ID NOT ON FILE |
| 15 | 2026-05 | 1 | 289282 | 0236 | 2026-04 | 80 | 2605-0307 | 10 | ID NOT ON FILE |

… (533 more rows in the original file)

**Table: bank\_adj** (68 rows)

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

… (53 more rows in the original file)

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
| 2026-08 | 0004465 | 125.25 | 93 | 0 | 218.25 | 140 | 1 | 78.25 |
| 2026-09 | 0004465 | 78.25 | 117.25 | 0 | 195.5 | 140 | 1 | 55.5 |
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

**Table: run\_log** (32 rows)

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

… (17 more rows in the original file)

## HBK\_SYSOUT\_2026-10-16.txt

[Open the file](inputs/HBK_SYSOUT_2026-10-16.txt) · text, 12 KB

```
**************************************************************************************
* JOB HBKRUN    NIGHTLY SCHEDULER  HKBATCH2        KNICKERBOCKER ALLIED CRAFTS       *
* RUN 2026-10   SUBMITTED 10/16/2026 00:30:00     HELD - STORAGE VOLUME MOVE (DW)    *
* RELEASED 01:44:06   PLANS 11 14 17 22   LISTINGS COMBINED FOR PRINT                *
**************************************************************************************

$ python hbk_run.py HBANK.db 2026-10 11
01:44:10 HBK200  PLAN 11 RUN 2026-10 ATTEMPT 1
01:44:10 HBK200  REPORT LINES SELECTED   37,582   RECEIVED AFTER 2026-09-15 THRU 2026-10-15
01:44:16 HBK200  CHECKPOINT AT LINE 250
         HBK200  ... 148 CHECKPOINT MESSAGES NOT PRINTED
01:58:28 HBK200  CHECKPOINT AT LINE 37,500
01:58:30 HBK200  LINES POSTED   37,113   HOURS 3,391,015.06
01:58:30 HBK200  TRAVELER          443
01:58:30 HBK200  SUSPENSE           26
01:58:30 HBK200  ENDED RC=0000
01:58:32 HBK300  PLAN 11 RUN 2026-10 COVERAGE MONTH 2026-11
05:44:20 HBK300  MEMBERS ROLLED   29,676
05:44:20 HBK300  COVERED          25,551
05:44:20 HBK300  NOT COVERED       4,125
05:44:20 HBK300  TERMINATIONS      1,543   SEE HBK310
05:44:20 HBK300  ENDED RC=0000
         HBK310 AND HBK400 LISTINGS FOR PLAN 11 ROUTED TO QUEUE ELIG11
05:44:32 HBK400  ENDED RC=0000
HBKRUN  PLAN 11 COMPLETE

$ python hbk_run.py HBANK.db 2026-10 14
05:44:37 HBK200  PLAN 14 RUN 2026-10 ATTEMPT 1
05:44:37 HBK200  REPORT LINES SELECTED    1,326   RECEIVED AFTER 2026-09-15 THRU 2026-10-15
05:44:43 HBK200  CHECKPOINT AT LINE 250
05:44:49 HBK200  CHECKPOINT AT LINE 500
05:44:55 HBK200  CHECKPOINT AT LINE 750
05:45:01 HBK200  CHECKPOINT AT LINE 1,000
05:45:25 HBK200  *** ABEND AT LINE 1,188 - database is locked
HBKRUN  JOB ENDED ABNORMALLY - database is locked
HBKRUN  RC=0012   PLANS 17 22 HELD

--- OPERATOR LOG ---------------------------------------------------------------------
05:30  Data Entry sessions open (scheduled)
05:45  HBKRUN plan 14 down, database is locked. Paged D. Wong
06:05  DW: Data Entry asked to sign off while we restart. Out by 06:15
06:21  Restart plan 14 from HBK200 per Operations Guide section 7
--------------------------------------------------------------------------------------

$ python hbk_run.py HBANK.db 2026-10 14 --restart HBK200
06:22:08 HBK200  PLAN 14 RUN 2026-10 ATTEMPT 2
06:22:08 HBK200  REPORT LINES SELECTED    1,360   RECEIVED AFTER 2026-09-15 THRU 2026-10-15
06:22:08 HBK200  RESTART - POSITIONING PAST LINE 1,000
06:22:14 HBK200  CHECKPOINT AT LINE 1,250
06:22:17 HBK200  LINES POSTED      352   HOURS    31,259.33
06:22:17 HBK200  TRAVELER            7
06:22:17 HBK200  SUSPENSE            1
06:22:17 HBK200  ENDED RC=0000
06:22:20 HBK300  PLAN 14 RUN 2026-10 COVERAGE MONTH 2026-11
06:30:14 HBK300  MEMBERS ROLLED    1,034
06:30:14 HBK300  COVERED             886
06:30:14 HBK300  NOT COVERED         148
06:30:14 HBK300  TERMINATIONS         73   SEE HBK310
06:30:15 HBK300  ENDED RC=0000

HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1
RUN 2026-10         PLAN 14  TERMINATIONS EFFECTIVE 2026-11-01         10/16/2026

 MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE
 -------  ------------------------  --------  --------  --------  ---------  -------
 0011033  MORALES, P T                  68.5       0.0       0.0       68.5    140.0
 0011303  DELGADO, F E                  58.0      81.5       0.0      139.5    140.0
 0013335  SERRANO, W                    64.4       0.0       0.0       64.4    140.0
 0020914  CARDONA, T                    49.8       0.0       0.0       49.8    140.0
 0021819  BYRNE, K                      69.8       0.0       0.0       69.8    140.0
 0023200  ZAPATA, N G                   77.8       0.0       0.0       77.8    140.0
 0032781  CRESPO, L                     33.0      58.2       0.0       91.2    140.0
 0045579  AHMED, A                      59.2       0.0       0.0       59.2    140.0
 0048612  ADAMS, W T                     1.0       0.0       0.0        1.0    140.0
 0081383  DELACRUZ, T N                 64.5       0.0       0.0       64.5    140.0
 0083270  LIN, S                        64.9       0.0       0.0       64.9    140.0
 0089408  BENITEZ, A                   114.8       0.0       0.0      114.8    140.0
 0089644  SANTOS, O                     98.1       0.0       0.0       98.1    140.0
 0094487  DALY, K                       72.3      67.6       0.0      140.0    140.0
 0094962  TEJADA, D M                   30.2       0.0       0.0       30.2    140.0
 0095487  GAYLE, W                       9.8      92.0       0.0      101.8    140.0
 0099581  DELGADO, H                    78.4      61.6       0.0      140.0    140.0
 0105809  FLOOD, S F                    25.6       0.0       0.0       25.6    140.0
 0123220  LYNCH, O R                   134.0       0.0       0.0      134.0    140.0
 0160026  OBRIEN, K                     82.5       0.0       0.0       82.5    140.0
 0160488  OKAFOR, K                     75.1       0.0       0.0       75.1    140.0
 0163674  HUSSAIN, G                    29.5      96.3       0.0      125.8    140.0
 0203738  OBRIEN, H                     22.2       0.0       0.0       22.2    140.0
 0251273  OKAFOR, L                     22.2       0.0       0.0       22.2    140.0
 0258236  KIM, N W                      52.5       0.0       0.0       52.5    140.0
 0361781  DALY, M                        4.2     100.8       0.0      105.0    140.0
 0388799  SALAZAR, M                    37.0      24.2       0.0       61.2    140.0
 0458118  ANDERSEN, C K                 50.2       0.0       0.0       50.2    140.0
 0468691  AHMED, J                      90.3       0.0       0.0       90.3    140.0
 0519428  LEWIS, N                      63.6       0.0       0.0       63.6    140.0
 0528580  WALKER, T                     16.2      35.0       0.0       51.2    140.0
 0555640  SUAREZ, O                     66.4       0.0       0.0       66.4    140.0
 0581100  PENA, K J                     60.3       0.0       0.0       60.3    140.0
 0605368  OBRIEN, G P                  119.5       0.0       0.0      119.5    140.0
 0619845  VEGA, A                       22.4       0.0       0.0       22.4    140.0
 0644022  VALENTIN, H S                115.5      16.8       0.0      132.2    140.0
 0663258  HUGHES, F                     43.8       0.0       0.0       43.8    140.0
 0683805  WALKER, L                    108.0       0.0       0.0      108.0    140.0
 0711840  QUINONES, R                   96.8       0.0       0.0       96.8    140.0
 0721748  JACKSON, T W                  88.3       0.0       0.0       88.3    140.0
 0735695  ABREU, V                      53.1       0.0       0.0       53.1    140.0
 0748011  BROWNE, P D                   49.5      90.5       0.0      140.0    140.0
 0780588  MURPHY, J R                   31.5      86.2       0.0      117.8    140.0
 0803650  JACKSON, J H                  68.0       0.0       0.0       68.0    140.0
 0811685  BRUNO, I F                   135.2       0.0       0.0      135.2    140.0

HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   2
RUN 2026-10         PLAN 14  TERMINATIONS EFFECTIVE 2026-11-01         10/16/2026

 MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE
 -------  ------------------------  --------  --------  --------  ---------  -------
 0815999  RIORDAN, E H                  84.2       0.0       0.0       84.2    140.0
 0853317  MEDINA, V                     26.0     100.8       0.0      126.8    140.0
 0895587  MORALES, Y                    11.0       0.0       0.0       11.0    140.0
 0925274  BRENNAN, N T                  61.1       0.0       0.0       61.1    140.0
 0940312  POLANCO, M J                 104.0       0.0       0.0      104.0    140.0
 0942181  OKAFOR, D D                   12.1      72.2       0.0       84.3    140.0
 0973679  WALKER, D T                   49.5      78.0       0.0      127.5    140.0
 1001967  CAPUTO, N J                   29.2       0.0       0.0       29.2    140.0
 1025112  ALI, D                        25.2     109.5       0.0      134.8    140.0
 1056815  ARROYO, P C                   57.2      82.8       0.0      140.0    140.0
 1071341  ROBINSON, T N                 77.0       0.0       0.0       77.0    140.0
 1129284  LEWIS, L                      19.6       0.0       0.0       19.6    140.0
 1152713  MCKENNA, F D                  73.5       0.0       0.0       73.5    140.0
 1153567  PATEL, N K                    15.2       0.0       0.0       15.2    140.0
 1163169  FLOOD, B                      86.9       0.0       0.0       86.9    140.0
 1191803  ROMAN, T C                    86.5       0.0       0.0       86.5    140.0
 1245387  WRIGHT, G                     47.2      90.2       0.0      137.5    140.0
 1262319  BARONE, O M                   72.0      68.0       0.0      140.0    140.0
 1271380  HUSSAIN, H                    49.3       0.0       0.0       49.3    140.0
 1286771  GORDON, A T                   69.2       0.0       0.0       69.2    140.0
 1287788  BENITEZ, Y                    55.1       0.0       0.0       55.1    140.0
 1344454  ALI, B                        41.1      98.9       0.0      140.0    140.0
 1351549  ADAMS, O                      45.6      94.4       0.0      140.0    140.0
 1353140  TRAN, S D                    127.0       0.0       0.0      127.0    140.0
 1361223  BONILLA, G                   128.5       0.0       0.0      128.5    140.0
 1365606  GRECO, C                      23.5     109.7       0.0      133.2    140.0
 1382768  VEGA, G R                     73.2       0.0       0.0       73.2    140.0
 1389217  AMATO, C                       7.0       0.0       0.0        7.0    140.0

 TOTAL TERMINATIONS 73


HBK400              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1
RUN 2026-10         PLAN 14  HOUR BANK CONTROL REPORT               10/16/2026

   HOURS FILE    LINES     1,491     HOURS     135,518.98
   BANK LEDGER   ROWS      1,034     HOURS     135,518.98
   DIFFERENCE                                     0.00     IN BALANCE

   OPENING BANK      374,069.74
   ADJUSTMENTS             0.00
   CHARGED           124,040.00
   CLOSING BANK      381,922.22

   TRAVELER      LINES        17     HOURS       2,097.75
   SUSPENSE      LINES         2     HOURS         210.25

06:30:18 HBK400  ENDED RC=0000
HBKRUN  PLAN 14 COMPLETE

$ python hbk_run.py HBANK.db 2026-10 17
06:30:22 HBK200  PLAN 17 RUN 2026-10 ATTEMPT 1
06:30:22 HBK200  REPORT LINES SELECTED    6,721   RECEIVED AFTER 2026-09-15 THRU 2026-10-15
06:30:28 HBK200  CHECKPOINT AT LINE 250
         HBK200  ... 24 CHECKPOINT MESSAGES NOT PRINTED
06:32:50 HBK200  CHECKPOINT AT LINE 6,500
06:32:52 HBK200  LINES POSTED    6,638   HOURS   606,514.31
06:32:52 HBK200  TRAVELER           79
06:32:52 HBK200  SUSPENSE            4
06:32:52 HBK200  ENDED RC=0000
06:32:54 HBK300  PLAN 17 RUN 2026-10 COVERAGE MONTH 2026-11
07:12:14 HBK300  MEMBERS ROLLED    5,157
07:12:14 HBK300  COVERED           4,440
07:12:14 HBK300  NOT COVERED         717
07:12:14 HBK300  TERMINATIONS        268   SEE HBK310
07:12:14 HBK300  ENDED RC=0000
         HBK310 AND HBK400 LISTINGS FOR PLAN 17 ROUTED TO QUEUE ELIG17
07:12:17 HBK400  ENDED RC=0000
HBKRUN  PLAN 17 COMPLETE

$ python hbk_run.py HBANK.db 2026-10 22
07:12:20 HBK200  PLAN 22 RUN 2026-10 ATTEMPT 1
07:12:20 HBK200  REPORT LINES SELECTED    3,746   RECEIVED AFTER 2026-09-15 THRU 2026-10-15
07:12:26 HBK200  CHECKPOINT AT LINE 250
         HBK200  ... 12 CHECKPOINT MESSAGES NOT PRINTED
07:13:42 HBK200  CHECKPOINT AT LINE 3,500
07:13:44 HBK200  LINES POSTED    3,700   HOURS   338,069.25
07:13:44 HBK200  TRAVELER           44
07:13:44 HBK200  SUSPENSE            2
07:13:44 HBK200  ENDED RC=0000
07:13:46 HBK300  PLAN 22 RUN 2026-10 COVERAGE MONTH 2026-11
07:35:59 HBK300  MEMBERS ROLLED    2,912
07:35:59 HBK300  COVERED           2,507
07:35:59 HBK300  NOT COVERED         405
07:35:59 HBK300  TERMINATIONS        151   SEE HBK310
07:35:59 HBK300  ENDED RC=0000
         HBK310 AND HBK400 LISTINGS FOR PLAN 22 ROUTED TO QUEUE ELIG22
07:36:02 HBK400  ENDED RC=0000
HBKRUN  PLAN 22 COMPLETE

**************************************************************************************
* JOB HBKRUN ENDED   HIGHEST RC 0012 (PLAN 14 ATTEMPT 1)   FINAL RC 0000             *
**************************************************************************************
```

## HBK\_run\_history\_2026.xlsx

[Open the file](inputs/HBK_run_history_2026.xlsx) · Excel workbook, 16 KB

**Sheet: Monthly**

| Hour Bank batch - elapsed by run, all plans |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Production Control. Window 00:30 to 05:30. Job time excludes time spent waiting for a restart. |   |   |   |   |   |   |   |   |   |
| Run | First step start | Last step end | Job time (min) | HBK200 (min) | HBK300 (min) | Hours-file rows at end of run | Abends | Changes in since last run | Remarks |
| 2026-01 | 2026-01-16 00:30 | 2026-01-16 00:51 | 20.7 | 1 | 19.4 | 1061462 | 0 |   |   |
| 2026-02 | 2026-02-16 00:30 | 2026-02-16 00:50 | 20.3 | 1 | 19 | 1110687 | 0 |   |   |
| 2026-03 | 2026-03-16 00:30 | 2026-03-16 00:51 | 20.7 | 1 | 19.4 | 1160013 | 0 | CR-2217 listing page heading |   |
| 2026-04 | 2026-04-16 00:30 | 2026-04-16 00:50 | 20.5 | 1 | 19.2 | 1208948 | 0 |   |   |
| 2026-05 | 2026-05-16 00:30 | 2026-05-16 02:12 | 20.6 | 1.4 | 19 | 1258003 | 1 |   | Plan 22 restarted 02:11 |
| 2026-06 | 2026-06-16 00:30 | 2026-06-16 00:50 | 20.5 | 1 | 19.3 | 1307122 | 0 | CR-2254 charge and maximum |   |
| 2026-07 | 2026-07-16 00:30 | 2026-07-16 01:36 | 21.5 | 1.4 | 19.9 | 1356328 | 1 |   | Plan 14 restarted 01:31 |
| 2026-08 | 2026-08-16 00:30 | 2026-08-16 00:51 | 21.4 | 1 | 20.1 | 1405858 | 0 |   |   |
| 2026-09 | 2026-09-16 00:30 | 2026-09-16 05:23 | 293.3 | 18.2 | 274.8 | 1454912 | 0 | CR-2291 member match (in 8/24) | Finished 05:24, inside window |
| 2026-10 | 2026-10-16 01:44 | 2026-10-16 07:36 | 314.7 | 19.2 | 295.3 | 1504452 | 1 |   | Ran past 05:30. Plan 14 restarted 06:22 |

(1 chart on this sheet)

**Sheet: Steps**

| Run | Plan | Step | Attempt | Started | Ended | Elapsed | Lines or members | Rows read | RC | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01 | 11 | HBK200 | 1 | 2026-01-16 00:30 | 2026-01-16 00:30 | 0:00:43 | 37286 | 37286 | 0 |   |
| 2026-01 | 11 | HBK300 | 1 | 2026-01-16 00:30 | 2026-01-16 00:46 | 0:15:45 | 28754 | 37286 | 0 |   |
| 2026-01 | 11 | HBK400 | 1 | 2026-01-16 00:46 | 2026-01-16 00:46 | 0:00:11 | 28754 |   | 0 |   |
| 2026-01 | 14 | HBK200 | 1 | 2026-01-16 00:46 | 2026-01-16 00:46 | 0:00:03 | 1360 | 1360 | 0 |   |
| 2026-01 | 14 | HBK300 | 1 | 2026-01-16 00:46 | 2026-01-16 00:46 | 0:00:04 | 1034 | 1322 | 0 |   |
| 2026-01 | 14 | HBK400 | 1 | 2026-01-16 00:46 | 2026-01-16 00:46 | 0:00:00 | 1034 |   | 0 |   |
| 2026-01 | 17 | HBK200 | 1 | 2026-01-16 00:47 | 2026-01-16 00:47 | 0:00:09 | 6697 | 6697 | 0 |   |
| 2026-01 | 17 | HBK300 | 1 | 2026-01-16 00:47 | 2026-01-16 00:49 | 0:02:03 | 5004 | 6697 | 0 |   |
| 2026-01 | 17 | HBK400 | 1 | 2026-01-16 00:49 | 2026-01-16 00:49 | 0:00:02 | 5004 |   | 0 |   |
| 2026-01 | 22 | HBK200 | 1 | 2026-01-16 00:49 | 2026-01-16 00:49 | 0:00:06 | 3757 | 3757 | 0 |   |
| 2026-01 | 22 | HBK300 | 1 | 2026-01-16 00:49 | 2026-01-16 00:51 | 0:01:32 | 2895 | 3757 | 0 |   |
| 2026-01 | 22 | HBK400 | 1 | 2026-01-16 00:51 | 2026-01-16 00:51 | 0:00:02 | 2895 |   | 0 |   |
| 2026-02 | 11 | HBK200 | 1 | 2026-02-16 00:30 | 2026-02-16 00:30 | 0:00:43 | 37278 | 37278 | 0 |   |
| 2026-02 | 11 | HBK300 | 1 | 2026-02-16 00:30 | 2026-02-16 00:46 | 0:15:31 | 28850 | 37278 | 0 |   |
| 2026-02 | 11 | HBK400 | 1 | 2026-02-16 00:46 | 2026-02-16 00:46 | 0:00:11 | 28850 |   | 0 |   |
| 2026-02 | 14 | HBK200 | 1 | 2026-02-16 00:46 | 2026-02-16 00:46 | 0:00:03 | 1384 | 1384 | 0 |   |
| 2026-02 | 14 | HBK300 | 1 | 2026-02-16 00:46 | 2026-02-16 00:46 | 0:00:04 | 1034 | 1342 | 0 |   |
| 2026-02 | 14 | HBK400 | 1 | 2026-02-16 00:46 | 2026-02-16 00:46 | 0:00:00 | 1034 |   | 0 |   |
| 2026-02 | 17 | HBK200 | 1 | 2026-02-16 00:46 | 2026-02-16 00:46 | 0:00:09 | 6697 | 6697 | 0 |   |
| 2026-02 | 17 | HBK300 | 1 | 2026-02-16 00:47 | 2026-02-16 00:49 | 0:02:00 | 5022 | 6697 | 0 |   |
| 2026-02 | 17 | HBK400 | 1 | 2026-02-16 00:49 | 2026-02-16 00:49 | 0:00:02 | 5022 |   | 0 |   |
| 2026-02 | 22 | HBK200 | 1 | 2026-02-16 00:49 | 2026-02-16 00:49 | 0:00:06 | 3908 | 3908 | 0 |   |
| 2026-02 | 22 | HBK300 | 1 | 2026-02-16 00:49 | 2026-02-16 00:50 | 0:01:26 | 2892 | 3908 | 0 |   |
| 2026-02 | 22 | HBK400 | 1 | 2026-02-16 00:50 | 2026-02-16 00:50 | 0:00:02 | 2892 |   | 0 |   |
| 2026-03 | 11 | HBK200 | 1 | 2026-03-16 00:30 | 2026-03-16 00:30 | 0:00:43 | 37458 | 37458 | 0 |   |
| 2026-03 | 11 | HBK300 | 1 | 2026-03-16 00:30 | 2026-03-16 00:46 | 0:15:51 | 28936 | 37458 | 0 |   |
| 2026-03 | 11 | HBK400 | 1 | 2026-03-16 00:46 | 2026-03-16 00:46 | 0:00:11 | 28936 |   | 0 |   |
| 2026-03 | 14 | HBK200 | 1 | 2026-03-16 00:46 | 2026-03-16 00:46 | 0:00:03 | 1403 | 1403 | 0 |   |
| 2026-03 | 14 | HBK300 | 1 | 2026-03-16 00:46 | 2026-03-16 00:47 | 0:00:04 | 1034 | 1369 | 0 |   |
| 2026-03 | 14 | HBK400 | 1 | 2026-03-16 00:47 | 2026-03-16 00:47 | 0:00:00 | 1034 |   | 0 |   |
| 2026-03 | 17 | HBK200 | 1 | 2026-03-16 00:47 | 2026-03-16 00:47 | 0:00:09 | 6797 | 6797 | 0 |   |
| 2026-03 | 17 | HBK300 | 1 | 2026-03-16 00:47 | 2026-03-16 00:49 | 0:02:08 | 5037 | 6797 | 0 |   |
| 2026-03 | 17 | HBK400 | 1 | 2026-03-16 00:49 | 2026-03-16 00:49 | 0:00:02 | 5037 |   | 0 |   |
| 2026-03 | 22 | HBK200 | 1 | 2026-03-16 00:49 | 2026-03-16 00:49 | 0:00:06 | 3702 | 3702 | 0 |   |
| 2026-03 | 22 | HBK300 | 1 | 2026-03-16 00:49 | 2026-03-16 00:51 | 0:01:21 | 2862 | 3702 | 0 |   |
| 2026-03 | 22 | HBK400 | 1 | 2026-03-16 00:51 | 2026-03-16 00:51 | 0:00:02 | 2862 |   | 0 |   |
| 2026-04 | 11 | HBK200 | 1 | 2026-04-16 00:30 | 2026-04-16 00:30 | 0:00:42 | 37105 | 37105 | 0 |   |
| 2026-04 | 11 | HBK300 | 1 | 2026-04-16 00:30 | 2026-04-16 00:45 | 0:15:13 | 29079 | 37105 | 0 |   |
| 2026-04 | 11 | HBK400 | 1 | 2026-04-16 00:45 | 2026-04-16 00:46 | 0:00:11 | 29079 |   | 0 |   |
| 2026-04 | 14 | HBK200 | 1 | 2026-04-16 00:46 | 2026-04-16 00:46 | 0:00:03 | 1401 | 1401 | 0 |   |
| 2026-04 | 14 | HBK300 | 1 | 2026-04-16 00:46 | 2026-04-16 00:46 | 0:00:04 | 1034 | 1355 | 0 |   |
| 2026-04 | 14 | HBK400 | 1 | 2026-04-16 00:46 | 2026-04-16 00:46 | 0:00:00 | 1034 |   | 0 |   |
| 2026-04 | 17 | HBK200 | 1 | 2026-04-16 00:46 | 2026-04-16 00:46 | 0:00:09 | 6671 | 6671 | 0 |   |
| 2026-04 | 17 | HBK300 | 1 | 2026-04-16 00:46 | 2026-04-16 00:49 | 0:02:35 | 5060 | 6671 | 0 |   |
| 2026-04 | 17 | HBK400 | 1 | 2026-04-16 00:49 | 2026-04-16 00:49 | 0:00:02 | 5060 |   | 0 |   |
| 2026-04 | 22 | HBK200 | 1 | 2026-04-16 00:49 | 2026-04-16 00:49 | 0:00:06 | 3804 | 3804 | 0 |   |
| 2026-04 | 22 | HBK300 | 1 | 2026-04-16 00:49 | 2026-04-16 00:50 | 0:01:21 | 2918 | 3804 | 0 |   |
| 2026-04 | 22 | HBK400 | 1 | 2026-04-16 00:50 | 2026-04-16 00:50 | 0:00:02 | 2918 |   | 0 |   |
| 2026-05 | 11 | HBK200 | 1 | 2026-05-16 00:30 | 2026-05-16 00:30 | 0:00:42 | 37179 | 37179 | 0 |   |
| 2026-05 | 11 | HBK300 | 1 | 2026-05-16 00:30 | 2026-05-16 00:46 | 0:15:29 | 29179 | 37179 | 0 |   |
| 2026-05 | 11 | HBK400 | 1 | 2026-05-16 00:46 | 2026-05-16 00:46 | 0:00:11 | 29179 |   | 0 |   |
| 2026-05 | 14 | HBK200 | 1 | 2026-05-16 00:46 | 2026-05-16 00:46 | 0:00:03 | 1432 | 1432 | 0 |   |
| 2026-05 | 14 | HBK300 | 1 | 2026-05-16 00:46 | 2026-05-16 00:46 | 0:00:04 | 1034 | 1259 | 0 |   |
| 2026-05 | 14 | HBK400 | 1 | 2026-05-16 00:46 | 2026-05-16 00:46 | 0:00:00 | 1034 |   | 0 |   |
| 2026-05 | 17 | HBK200 | 1 | 2026-05-16 00:46 | 2026-05-16 00:46 | 0:00:09 | 6782 | 6782 | 0 |   |
| 2026-05 | 17 | HBK300 | 1 | 2026-05-16 00:46 | 2026-05-16 00:49 | 0:02:11 | 5056 | 6782 | 0 |   |
| 2026-05 | 17 | HBK400 | 1 | 2026-05-16 00:49 | 2026-05-16 00:49 | 0:00:02 | 5056 |   | 0 |   |
| 2026-05 | 22 | HBK200 | 1 | 2026-05-16 00:49 | 2026-05-16 00:49 | 0:00:24 | 2912 | 2912 | 12 | Abend - disk I/O error (temp volume full) |
| 2026-05 | 22 | HBK200 | 2 | 2026-05-16 02:11 | 2026-05-16 02:11 | 0:00:03 | 1085 | 1085 | 0 | Restart from checkpoint |

… (64 more rows in the original file)

## Hour\_Bank\_Rules\_and\_Operations\_Guide.docx

[Open the file](inputs/Hour_Bank_Rules_and_Operations_Guide.docx) · Word document, 40 KB

Knickerbocker Allied Crafts Benefit Funds  
Eligibility Department and Benefits Systems  
Rev. 9, June 30, 2026. Replaces Rev. 8 of January 2025.

#### 1. What the hour bank does

Members of Plans 11, 14, 17 and 22 work for many contractors and their hours rise and fall with the jobs. The hour bank evens this out. Contractors report hours each month, the hours go into the member's bank, and the bank is charged a fixed number of hours for each month of coverage.

One run a month does the work for all four plans. The programs and tables are the same for each plan.

#### 2. Rules of the bank

2.1 In each run a member's available hours are the closing bank from the run before, plus hours credited in this run, plus adjustments entered for this run.

2.2 If available hours are equal to or more than the monthly charge, the member is covered for the coverage month and the charge is taken. If not, the member is not covered, nothing is charged and the hours stay in the bank.

2.3 After the charge, anything over the bank maximum is dropped. The maximum is six times the charge.

2.4 Hours are kept to the hundredth. A member with exactly the charge is covered. A member short by any amount is not.

2.5 The charge and the maximum are set by the Trustees for coverage months and change from time to time. See Appendix A.

#### 3. The month

3.1 The run is made in the early hours of the 16th. It is known by the month it is made in. Run 2026-10 takes in September work and sets coverage for November.

3.2 A report is in the run if the Fund received it by 11:59 p.m. New York time on the 15th. For paper reports that is the mail room stamp. What counts is when the report was received, whichever day it was keyed or loaded.

3.3 A report received after that is in the next run. Its hours are credited there whatever month they were worked. We do not go back and reopen a month for a late report.

#### 4. Employer reports

4.1 Reports come by web portal, SFTP or paper. Each becomes one batch. Within a batch each line has its own number. Batch and line number together identify a line for good.

4.2 A member may be on more than one line of a report. Contractors who pay twice a month send two lines, often with the same hours, and members move between jobs.

4.3 Contractors correct earlier reports by sending a line with negative hours.

4.4 Member IDs are seven digits with leading zeros. An ID of seven digits followed by T is a traveler from a sister fund. Traveler numbers come from their own series and have no connection with our member numbers. Traveler hours are never banked here. They go to the reciprocity file and the money is sent to the home fund.

4.5 A line whose ID is not on the member file goes to suspense for Eligibility to work. We do not guess at who was meant.

4.6 Every line in a run ends up in one place, once: hours file, reciprocity file or suspense.

#### 5. Adjustments

Eligibility enters adjustments for a run in BANK_ADJ. The reason code says what kind.

| Code | Use               | Notes                                                                  |
|------|-------------------|------------------------------------------------------------------------|
| DIS  | Disability credit | Up to 35 hours a week while on NYS disability or workers' compensation |
| MIL  | Military service  | Orders on file                                                         |
| AUD  | Payroll audit     | Hours found by the auditors that the contractor did not report         |
| STB  | Pay stub credit   | See 5.1                                                                |

5.1 A pay stub credit stands in for a report we have not had. It is provisional. Where the same hours are credited from an employer report, the report governs and the stub credit is taken out in full, from the run it was entered in, even if the stub figure is different. Where no report line for those hours has come in, the stub credit stands.

#### 6. Opening balances and corrections

6.1 The December 31, 2025 balances were certified by the Fund's auditors. They take in everything received through the December 15, 2025 cutoff. They are not to be changed.

6.2 From there forward the bank is whatever these rules produce from the reports and adjustments on file. Where the ledger shows something else, the ledger is corrected, starting with the first run that is wrong.

6.3 If a member was covered for a month through a Fund error, the bank is not charged for that month.

6.4 If a member was refused coverage for a month through a Fund error, the month is restored and the charge for that month is taken.

#### 7. Running the batch

7.1 The batch window is 00:30 to 05:30. Data Entry opens at 05:30. Plans run in the order 11, 14, 17, 22.

| Step   | Program           | What it does                                                                |
|--------|-------------------|-----------------------------------------------------------------------------|
| HBK200 | hbk200_post.py    | Posts the report lines for the run to HOURS_POSTED, RECIP_HOURS or SUSPENSE |
| HBK300 | hbk300_bank.py    | Rolls each member's bank, writes BANK_LEDGER, prints HBK310 terminations    |
| HBK400 | hbk400_control.py | Control report. The coverage file is released on IN BALANCE                 |

7.2 HBK100 loads reports to REPORT_BATCH and REPORT_LINE through the day and is not part of this job. The portal and the SFTP gateway stamp RECEIVED_AT in UTC. The mail room stamp is converted to match when a paper report is keyed.

7.3 If HBK200 goes down, clear the cause and restart it with --restart HBK200. It continues from its last checkpoint. HBK300 and HBK400 can be rerun at any time. HBK300 replaces the ledger rows for the run.

#### 8. After the run

The coverage file for the coming month goes to the carriers in the last week of the month. Termination letters go to members on HBK310. The portal shows hours to one decimal.

#### 9. Tables

| Table               | One row for each                                                          |
|---------------------|---------------------------------------------------------------------------|
| MEMBER              | Member. MEMBER_ID is the seven digit ID, held as text                     |
| EMPLOYER            | Contractor                                                                |
| OPENING_BALANCE     | Member, certified bank at 12/31/2025 and whether covered for January 2026 |
| REPORT_BATCH        | Employer report, with its line count and total hours                      |
| REPORT_LINE         | Line of an employer report, as it was received                            |
| HOURS_POSTED        | Line credited to a member, by run                                         |
| RECIP_HOURS         | Traveler line                                                             |
| SUSPENSE            | Line not matched to a member                                              |
| BANK_ADJ            | Adjustment                                                                |
| BANK_LEDGER         | Member and run                                                            |
| CHECKPOINT, RUN_LOG | Batch housekeeping                                                        |

#### Appendix A. Charge and maximum

| Coverage months           | Monthly charge | Bank maximum |
|---------------------------|----------------|--------------|
| January 2022 to June 2026 | 130 hours      | 780 hours    |
| July 2026 and after       | 140 hours      | 840 hours    |

#### Appendix B. 2026 runs

| Run     | Main work month | Reports received through | Coverage month |
|---------|-----------------|--------------------------|----------------|
| 2026-01 | December 2025   | January 15, 2026         | February       |
| 2026-02 | January         | February 15, 2026        | March          |
| 2026-03 | February        | March 15, 2026           | April          |
| 2026-04 | March           | April 15, 2026           | May            |
| 2026-05 | April           | May 15, 2026             | June           |
| 2026-06 | May             | June 15, 2026            | July           |
| 2026-07 | June            | July 15, 2026            | August         |
| 2026-08 | July            | August 15, 2026          | September      |
| 2026-09 | August          | September 15, 2026       | October        |
| 2026-10 | September       | October 15, 2026         | November       |
| 2026-11 | October         | November 15, 2026        | December       |
| 2026-12 | November        | December 15, 2026        | January 2027   |

## Member\_Services\_calls\_Plan14.xlsx

[Open the file](inputs/Member_Services_calls_Plan14.xlsx) · Excel workbook, 7 KB

**Sheet: Plan 14 calls**

| Member Services - Plan 14 coverage calls, November coverage |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Kept by A. Hoffman. Call back promised to everyone by Friday 10/23. |   |   |   |   |   |   |
| Call | Date / time | Rep | Member ID | Member | Portal shows for Nov | What the member said |
| 1 | 10/16 09:12 | SL | 0099581 | DELGADO, H | TERM | Letter says short for November. He adds it up as 78.4 in the bank plus 61.6 for September, says that is 140 on the nose. Has a surgery consult 11/4. |
| 2 | 10/16 09:40 | AH | 0089644 | SANTOS, O | TERM | All of his September was with Castellane. Office told him the report went in the mail in plenty of time. Portal shows nothing for September. |
| 3 | 10/16 10:05 | SL | 0020914 | CARDONA, T | TERM | Says he worked in September and wants to know why no hours. Could not remember which contractor, will look for stubs. |
| 4 | 10/16 10:31 | SL | 0123220 | LYNCH, O R | TERM | Inwood Installers, full month. Their bookkeeper forwarded him the portal receipt for the September report. |
| 5 | 10/16 11:18 | AH | 0094487 | DALY, K | TERM | Portal says 140.0 available and 140.0 needed and he is terminated. Wants to know how that makes sense. |
| 6 | 10/16 13:02 | SL | 0853317 | MEDINA, V | TERM | Has been with Van Brunt all year. Was already without coverage for August and September, now November too. |
| 7 | 10/16 14:26 | SL | 0039961 | ABREU, I M | COVERED | Hurt his knee, has not worked since June. Portal has August and September hours on it that are not his and shows him covered. Wants it straightened out. |
| 8 | 10/16 15:10 | AH | 1001967 | CAPUTO, N J | TERM | Stuyvesant Finish Carpentry, 128 hours in September. Very upset, wife is due in December. |
| 9 | 10/19 08:34 | SL | 1056815 | ARROYO, P C | TERM | Same as the other one, 140.0 and 140.0 on the portal. |
| 10 | 10/19 08:41 | AH | 0012220 | BYRNE, G N | COVERED | November is fine on the portal. His ER visit on 9/12 was denied as not covered and the hospital is billing him. |
| 11 | 10/19 08:55 | SL | 0160026 | OBRIEN, K | TERM | Worked July and nothing since. Asking if he has enough left for one more month. |
| 12 | 10/19 09:03 | SL | 0811685 | BRUNO, I F | TERM | Says July at Kingsbridge never showed up. Small job, about a week. |
| 13 | 10/19 09:20 | AH | 0997115 | TANG, O J | COVERED | Sent us stubs all summer for Van Brunt. Not working now. Wants to be sure he is good for November before he books a procedure. |
| 14 | 10/19 09:37 | SL | 0925274 | BRENNAN, N T | TERM | Hunts Point, worked September. Contractor told him they sent the report Friday. |
| 15 | 10/19 09:52 | SL | 1071341 | ROBINSON, T N | TERM | Castellane, 163 hours in September. Emailed us a photo of his stub. |
| 16 | 10/19 10:15 | AH | 0006178 | GORDON, R | COVERED | No coverage for October, now shows covered for November. Had August hours at Maspeth. Wants October looked at, has a 10/6 claim. |
| 17 | 10/19 10:22 | SL | 0895587 | MORALES, Y | TERM | Inwood Installers, says September should have put him over. |
| 18 | 10/19 10:48 | AH | 0892731 | ESTRADA, T | COVERED | September hours on the portal are twice what he worked. Says he is not complaining, just wants to know if it is real. |
| 19 | 10/19 11:05 | SL | 0098937 | KELLY, I | NOT COV | Castellane. Has been off coverage since the summer and thought September got him back on. |
| 20 | 10/19 11:30 | SL | 0663258 | HUGHES, F | TERM | Stuyvesant Finish, 154.5 hours in September, nothing on the portal. |

## RE\_Hour\_bank\_run\_Friday.eml

[Open the file](inputs/RE_Hour_bank_run_Friday.eml) · email, 3 KB

```
From: Darnell Wong <dwong@knickalliedfunds.org>
To: Leticia Silva <lsilva@knickalliedfunds.org>, Kathleen Black <kblack@knickalliedfunds.org>
Cc: Hassan Yang <hyang@knickalliedfunds.org>, Angela Hoffman <ahoffman@knickalliedfunds.org>, Stephen Kennedy <skennedy@knickalliedfunds.org>
Date: Mon, 19 Oct 2026 11:58:06 -0400
Subject: RE: RE: Hour bank run Friday

Leticia,

Extract is on the share, Plan 14 only, cut this morning at 8:10. It has the
January to October runs and everything HBK100 has loaded since.

My vote is still to back out 2291. The September run was the first one with
it and we went from 20 minutes to nearly five hours. The back-out is two
files and I can do it at lunch. Hassan would rather try the index first. If
neither one flies I can ask for the window to be moved to 22:00, but Data
Entry will not love that.

Darnell


From: Hassan Yang
Sent: Monday, October 19, 2026 10:26 AM

I ran the plans for the two slow statements on the live copy.

HBK200 member lookup
   SCAN member
HBK300 hours for one member
   SCAN hours_posted

It is reading the whole hours file for every member, so about 1.5 million
rows times 38 thousand members. I would like to add an index on
hours_posted.member_id this week and see where that gets us.

Hassan


From: Stephen Kennedy
Sent: Monday, October 19, 2026 9:48 AM

Just so nobody spends time on it, the Bellweather, Van Brunt and Morrisania
people who called over the summer are taken care of. Shirley and I keyed
their credits from stubs and checked every one.

Stephen


From: Angela Hoffman
Sent: Monday, October 19, 2026 9:21 AM

We are at thirteen calls on Plan 14 and it is not even 9:30. I have a sheet
going. The termination letters are sitting in the queue for the mail house,
they pick up Friday the 23rd at noon, COBRA packets in the same envelope. A few
members already have the email version. What do I tell people?

Angela


From: Leticia Silva
Sent: Friday, October 16, 2026 4:37 PM

Darnell, the control report says in balance so I have been telling people
the hours are right. Are they? The November file goes to the carriers
Tuesday the 27th.

Leticia


From: Darnell Wong
Sent: Friday, October 16, 2026 8:02 AM

Morning all. Hour bank finished at 07:36. We started late because of the
volume move, then plan 14 went down at 05:45 when Data Entry came on. Had
them sign off, restarted it from the checkpoint and the rest ran clean. All
four plans in balance. Printout attached.

Darnell
```

## hbk200\_post.py

[Open the file](inputs/hbk200_post.py) · Python code, 4 KB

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
"""
import hbk_common as hc

STEP = "HBK200"

SQL_LINES = """
    SELECT r.batch_id, r.line_no, b.employer_no, r.member_id AS raw_id,
           r.work_month, r.job_no, r.hours
      FROM report_batch b
      JOIN report_line  r ON r.batch_id = b.batch_id
     WHERE b.plan_cd = ?
       AND date(b.received_at) >  ?
       AND date(b.received_at) <= ?
     ORDER BY b.employer_no, r.batch_id, r.line_no
"""

SQL_MEMBER = """
    SELECT member_id
      FROM member
     WHERE CAST(member_id AS INTEGER) = CAST(? AS INTEGER)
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
    tail = (rec["employer_no"], rec["work_month"], rec["hours"], rec["batch_id"], rec["line_no"])

    hit = con.execute(SQL_MEMBER, (raw_id,)).fetchone()
    if hit:
        con.execute(SQL_POST, (run_month, attempt, hit["member_id"]) + tail)
        tally["posted"] += 1
        tally["hours"] += rec["hours"]
    elif raw_id.strip().endswith("T"):
        con.execute(SQL_RECIP, (run_month, attempt, raw_id.strip()) + tail)
        tally["recip"] += 1
    else:
        con.execute(SQL_SUSPENSE, (run_month, attempt, raw_id) + tail)
        tally["suspense"] += 1


def run(con, run_month, plan_cd, restart=False):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    tally = {"posted": 0, "hours": 0.0, "recip": 0, "suspense": 0}

    prev_cut = hc.cutoff_date(hc.add_months(run_month, -1))
    this_cut = hc.cutoff_date(run_month)
    lines = con.execute(SQL_LINES, (plan_cd, prev_cut, this_cut)).fetchall()
    hc.msg(STEP, f"PLAN {plan_cd} RUN {run_month} ATTEMPT {attempt}")
    hc.msg(STEP, f"REPORT LINES SELECTED {len(lines):>8,}   RECEIVED AFTER {prev_cut} THRU {this_cut}")

    start_at = hc.read_checkpoint(con, run_month, plan_cd, STEP) if restart else 0
    if restart:
        hc.msg(STEP, f"RESTART - POSITIONING PAST LINE {start_at:,}")

    count = 0
    try:
        for rec in lines:
            count += 1
            if count <= start_at:
                continue
            post_one(con, run_month, attempt, rec, tally)
            if count % hc.COMMIT_EVERY == 0:
                con.commit()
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

## hbk300\_bank.py

[Open the file](inputs/hbk300_bank.py) · Python code, 5 KB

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
"""
import hbk_common as hc

STEP = "HBK300"

SQL_MEMBERS = "SELECT member_id, name FROM member WHERE plan_cd = ? ORDER BY member_id"

SQL_HOURS = """
    SELECT hours
      FROM hours_posted
     WHERE CAST(member_id AS INTEGER) = CAST(? AS INTEGER)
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
    t = 0.0
    for r in rows:
        t += r["hours"]
    return t


def roll(opening, credited, adjusted):
    """One member, one month.  Returns available, charged, covered, closing."""
    available = opening + credited + adjusted
    if available >= hc.CHARGE_HOURS:
        charged, covered = hc.CHARGE_HOURS, 1
    else:
        charged, covered = 0.0, 0
    closing = available - charged
    if closing > hc.BANK_CAP:
        closing = hc.BANK_CAP
    return available, charged, covered, closing


def run(con, run_month, plan_cd):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    cover = hc.coverage_month(run_month)
    hc.msg(STEP, f"PLAN {plan_cd} RUN {run_month} COVERAGE MONTH {cover}")

    con.execute("DELETE FROM bank_ledger WHERE run_month = ? AND member_id IN "
                "(SELECT member_id FROM member WHERE plan_cd = ?)", (run_month, plan_cd))

    members = con.execute(SQL_MEMBERS, (plan_cd,)).fetchall()
    terms, n_cov = [], 0
    for m in members:
        mid = m["member_id"]
        opening, was_covered = prior_bank(con, mid, run_month)
        credited = total(con.execute(SQL_HOURS, (mid, run_month)))
        adjusted = total(con.execute(SQL_ADJ, (mid, run_month)))
        available, charged, covered, closing = roll(opening, credited, adjusted)
        con.execute(SQL_LEDGER, (run_month, mid, opening, credited, adjusted,
                                 available, charged, covered, closing))
        n_cov += covered
        if was_covered and not covered:
            terms.append((mid, m["name"], opening, credited, adjusted, available))
    con.commit()

    hc.msg(STEP, f"MEMBERS ROLLED {len(members):>8,}")
    hc.msg(STEP, f"COVERED        {n_cov:>8,}")
    hc.msg(STEP, f"NOT COVERED    {len(members) - n_cov:>8,}")
    hc.msg(STEP, f"TERMINATIONS   {len(terms):>8,}   SEE HBK310")
    hc.msg(STEP, "ENDED RC=0000")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, 0,
                f"MEMBERS {len(members)} COVERED {n_cov} TERM {len(terms)}")
    list_terms(run_month, plan_cd, cover, terms)
    return 0


def list_terms(run_month, plan_cd, cover, terms):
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
        hc.say(f" {mid}  {name:<24.24}  {opening:8.1f}  {credited:8.1f}  {adjusted:8.1f}"
               f"  {available:9.1f}  {hc.CHARGE_HOURS:7.1f}")
    hc.say()
    hc.say(f" TOTAL TERMINATIONS {len(terms):,}")
    hc.say()
```

## hbk400\_control.py

[Open the file](inputs/hbk400_control.py) · Python code, 3 KB

```
"""
HBK400  -  Hour bank control report
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Last step of the run.  Production Control releases the coverage file on
IN BALANCE.

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBK400R)
  2023-06-01  A.Mendez Traveler and suspense counts added at the foot
"""
import hbk_common as hc

STEP = "HBK400"


def one(con, sql, args):
    return con.execute(sql, args).fetchone()


def run(con, run_month, plan_cd):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)

    posted = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(h.hours),0) AS hrs
                           FROM hours_posted h JOIN member m ON m.member_id = h.member_id
                          WHERE h.run_month = ? AND m.plan_cd = ?""", (run_month, plan_cd))
    ledger = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(l.credited),0) AS hrs,
                                COALESCE(SUM(l.adjusted),0) AS adj,
                                COALESCE(SUM(l.charged),0) AS chg,
                                COALESCE(SUM(l.opening),0) AS opn,
                                COALESCE(SUM(l.closing),0) AS cls
                           FROM bank_ledger l JOIN member m ON m.member_id = l.member_id
                          WHERE l.run_month = ? AND m.plan_cd = ?""", (run_month, plan_cd))
    recip = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(x.hours),0) AS hrs
                          FROM recip_hours x JOIN report_batch b ON b.batch_id = x.batch_id
                         WHERE x.run_month = ? AND b.plan_cd = ?""", (run_month, plan_cd))
    susp = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(x.hours),0) AS hrs
                         FROM suspense x JOIN report_batch b ON b.batch_id = x.batch_id
                        WHERE x.run_month = ? AND b.plan_cd = ?""", (run_month, plan_cd))

    diff = posted["hrs"] - ledger["hrs"]
    ok = abs(diff) < 0.5

    hc.say("\f")
    hc.say("HBK400              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1")
    hc.say(f"RUN {run_month}         PLAN {plan_cd}  HOUR BANK CONTROL REPORT               {hc.now():%m/%d/%Y}")
    hc.say()
    hc.say(f"   HOURS FILE    LINES {posted['n']:>9,}     HOURS {posted['hrs']:>14,.2f}")
    hc.say(f"   BANK LEDGER   ROWS  {ledger['n']:>9,}     HOURS {ledger['hrs']:>14,.2f}")
    hc.say(f"   DIFFERENCE                           {diff:>14,.2f}     "
           + ("IN BALANCE" if ok else "*** OUT OF BALANCE ***"))
    hc.say()
    hc.say(f"   OPENING BANK  {ledger['opn']:>14,.2f}")
    hc.say(f"   ADJUSTMENTS   {ledger['adj']:>14,.2f}")
    hc.say(f"   CHARGED       {ledger['chg']:>14,.2f}")
    hc.say(f"   CLOSING BANK  {ledger['cls']:>14,.2f}")
    hc.say()
    hc.say(f"   TRAVELER      LINES {recip['n']:>9,}     HOURS {recip['hrs']:>14,.2f}")
    hc.say(f"   SUSPENSE      LINES {susp['n']:>9,}     HOURS {susp['hrs']:>14,.2f}")
    hc.say()
    rc = 0 if ok else 8
    hc.msg(STEP, f"ENDED RC={rc:04d}")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, rc,
                "IN BALANCE" if ok else f"OUT OF BALANCE {diff:.2f}")
    return rc
```

## hbk\_common.py

[Open the file](inputs/hbk_common.py) · Python code, 3 KB

```
"""
HBK COMMON  -  shared routines for the Hour Bank batch (HBK200 / HBK300 / HBK400)
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBKCPY, HBKCLP)
  2022-03-14  RTM      Checkpoint table replaces HBKCTL data area
  2024-02-20  A.Mendez Run calendar moved here from each program
  2026-05-27  A.Mendez CR-2254  new hourly charge and bank maximum
"""
import sqlite3
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

# ---- plan parameters -------------------------------------------------------
CHARGE_HOURS = 140.0          # CR-2254  was 130.0
BANK_CAP = 840.0              # CR-2254  was 780.0
CUTOFF_DAY = 15

# ---- batch parameters ------------------------------------------------------
COMMIT_EVERY = 50
CHECKPOINT_EVERY = 250


def now():
    """Wall clock, New York, for listings and the run log."""
    return datetime.now(timezone.utc).astimezone(ZoneInfo("America/New_York"))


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

## hbk\_run.py

[Open the file](inputs/hbk_run.py) · Python code, 2 KB

```
"""
HBK RUN  -  driver for the monthly Hour Bank batch
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

    python hbk_run.py HBANK.db 2026-10 14
    python hbk_run.py HBANK.db 2026-10 14 --restart HBK200

Production Control submits this once for each plan, 11 then 14, 17 and 22.
--restart picks the run up at the named step; HBK200 goes on from its last
checkpoint.

Change history
  2021-11-08  RTM      Converted from AS/400 CL (HBKRUNC)
  2022-03-14  RTM      --restart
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
