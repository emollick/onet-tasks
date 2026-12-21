# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ClaimTrail\_nightly\_copy\_guide.pdf

[Open the file](inputs/ClaimTrail_nightly_copy_guide.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
Tallgrass Insurance Systems   NDC-74   ClaimTrail 7.4 Nightly Data Copy Guide
Page 1
ClaimTrail 7.4 - Nightly Data Copy Guide
Tallgrass Insurance Systems, Lincoln, Nebraska. Document NDC-74, revised January 2026.
1. What you receive
Each night we take a copy of your ClaimTrail data and send it to your SFTP folder as one SQLite 3 file,
claims_yyyymmdd.db. The date is the business day that has just ended. The copy starts at 11:30 p.m. Central
and normally reaches you by 12:15 a.m.
All tables are read at one moment, the start time in copy_info.started_utc. The tables agree with each
other, and nothing finished after that moment is in the file. Each copy is a complete set, not a list of changes.
copy_info has one row. Use the file only if status is COMPLETE. INCOMPLETE means the copy stopped part
way, and we will send a new file under the same name.
2. How values are stored
Column
Type
Meaning
..._ts, ..._utc
text
Date and time in UTC, yyyy-mm-dd hh:mm:ss.
..._date
integer
Calendar date, yyyymmdd, local to your office. 0 means not entered or does not apply.
..._cents
integer
Money in whole cents. Negative values are real.
ids
integer
Assigned once and never used again, even if the row is deleted.
text
text
As typed. May hold trailing blanks, line breaks, tabs and punctuation.
3. Finding what changed
Change stamps. Every claim, coverage, transaction and payee row carries created_ts and updated_ts. A
new row gets both. Any later change to that row moves updated_ts. A change to a coverage or transaction does
not move the stamp on its claim.
Converted rows. Rows brought over from your former system on October 1, 2022 have an empty updated_ts
until somebody changes them in ClaimTrail.
Read back two hours. A row is stamped when the work on it begins, and becomes visible when that work is
finished. Evening check runs can take some time. A row can therefore carry a stamp earlier than the start of last
night's copy and still appear for the first time in tonight's. When you pick up changes, start two hours before the
previous copy. You will see some rows a second time.
Deletes. A claim or coverage with no posted payment can be deleted by a user with supervisor rights. A held
payment can be withdrawn, which also deletes it. The row is gone from the next copy and an entry is written to
delete_log. When a claim is deleted its coverages and transactions are logged one by one. The log keeps 90
days. Changes to diaries are logged too.
Small tables. adjuster and code_value have no change stamps. Take them whole.

--- page 2 of 4 ---
Tallgrass Insurance Systems   NDC-74   ClaimTrail 7.4 Nightly Data Copy Guide
Page 2
4. Tables
copy_info
Column
Type
Meaning
copy_date
integer
Business day of the copy, yyyymmdd
started_utc
text
Moment the copy was taken
finished_utc
text
When the file was closed
status
text
COMPLETE or INCOMPLETE
app_version
text
ClaimTrail version
claim
Column
Type
Meaning
claim_id
integer
Primary key
claim_no
text
Number shown to users. yy-nnnnn since October 2022; seven digits for converted
claims, stored in a ten-character field
policy_no
text
Policy number from your policy system
loss_date,
report_date,
close_date
integer
Report date may be 0 on converted claims. Close date is 0 while open
cause_cd
text
Cause of loss, code set CAUSE
cat_no
text
Catastrophe number you assign, or empty
county_cd
text
County of loss, three-digit county code
status_cd
text
O open, C closed with payment, W closed without payment, R reopened
adjuster_id
integer
See adjuster
loss_desc
text
Free text from the first report
training_flag
text
Y for claims entered in training mode, otherwise N. Training claims are in the same tables
as real ones
source_sys
text
CT entered in ClaimTrail, CV converted
created_ts,
updated_ts
text
Change stamps, section 3
Insured names and addresses are held in your policy system and are not in the copy.
claim_cov
Column
Type
Meaning
cov_id
integer
Primary key
claim_id
integer
Claim it belongs to
line_no
integer
Line on the coverage screen
cov_cd
text
Code set COVER
limit_cents,
deductible_cents
integer
Limit and deductible at the date of loss
status_cd
text
Same codes as the claim
close_date
integer
0 while open
created_ts,
updated_ts
text
Change stamps

--- page 3 of 4 ---
Tallgrass Insurance Systems   NDC-74   ClaimTrail 7.4 Nightly Data Copy Guide
Page 3
claim_txn
Column
Type
Meaning
txn_id
integer
Primary key
cov_id
integer
Coverage it belongs to
txn_type
text
RV reserve change; PY loss payment; PV void of a payment, negative; RC salvage or
subrogation recovery, negative
txn_status
text
P posted. H held: a payment over the approval limit waiting for release. When it is
released the same row becomes P and is stamped again. A posted row is not changed
after that
acct_date
integer
Accounting date. 0 while held
amount_cents
integer
Signed amount
payee_id
integer
Payments, voids and some recoveries
check_no
text
Seven digits, when a check was issued
ref_txn_id
integer
On PV, the payment being voided
entered_by
text
User id. CHKRUN is the evening check run, CONV the conversion
created_ts,
updated_ts
text
Change stamps
Outstanding reserve on a coverage is the sum of its RV rows. A payment does not lower the reserve by itself;
ClaimTrail writes a separate RV row for that. Net paid is PY plus PV.
payee
Column
Type
Meaning
payee_id
integer
Primary key
payee_name
text
Name as printed on the check
payee_type
text
Code set PAYTYPE
tin
text
Taxpayer identification number. Confidential
addr1, city,
state, zip
text
Mailing address
created_ts,
updated_ts
text
Change stamps
adjuster
Column
Type
Meaning
adjuster_id
integer
Primary key
adjuster_name
text
Staff adjuster or independent firm
adjuster_type
text
S staff, I independent
license_no
text
State license
active
text
Y or N
code_value
Column
Type
Meaning
code_set, code
text
Primary key
descr
text
Description
active
text
Y or N

--- page 4 of 4 ---
Tallgrass Insurance Systems   NDC-74   ClaimTrail 7.4 Nightly Data Copy Guide
Page 4
diary
Column
Type
Meaning
diary_id
integer
Primary key
claim_id
integer
Claim
due_date
integer
Follow-up date
note
text
Reminder text
delete_log
Column
Type
Meaning
log_id
integer
Primary key
table_name
text
claim, claim_cov, claim_txn, payee or diary
row_id
integer
Primary key of the deleted row
deleted_ts
text
When it was deleted, UTC
deleted_by
text
User id
```

## claims\_20260609.db

[Open the file](inputs/claims_20260609.db) · SQLite database, 912 KB

**Table: copy\_info** (1 rows)

| copy\_date | started\_utc | finished\_utc | status | app\_version |
|---|---|---|---|---|
| 20260609 | 2026-06-10 04:30:00 | 2026-06-10 04:33:41 | COMPLETE | 7.4.2 |

**Table: claim** (1,355 rows)

| claim\_id | claim\_no | policy\_no | loss\_date | report\_date | close\_date | cause\_cd | cat\_no | county\_cd | status\_cd | adjuster\_id | loss\_desc | training\_flag | source\_sys | created\_ts | updated\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | 0019402 | FM0004961 | 20200117 | 20200120 | 20200311 | FIRE |   | 001 | C | 5 | Electrical fire in hog building, smoke to contents. SW 1/4 Sec 12-9-16 | N | CV | 2022-10-01 06:00:00 |   |
| 1002 | 0019403 | FM0004849 | 20200126 | 20200128 | 20200309 | LIVE |   | 019 | C | 5 | 2 steers killed on road, gate left open | N | CV | 2022-10-01 06:00:00 |   |
| 1003 | 0019404 | FM0007329 | 20200110 | 20200130 | 20200220 | WIND |   | 081 | C | 3 | 7 tower pivot twisted at pad.<br>SE 1/4 Sec 3-16-12<br>Insured will get bids | N | CV | 2022-10-01 06:00:00 |   |
| 1004 | 0019405 | FM0008552 | 20200201 | 20200203 | 20200320 | WIND |   | 093 | C | 1 | Wind - lean-to collapsed on hay wagon | N | CV | 2022-10-01 06:00:00 |   |
| 1005 | 0019406 | FM0006192 | 20200203 | 20200203 | 20200313 | WIND |   | 125 | C | 3 | Straight-line wind took roof off calving barn. NW 1/4 Sec 28-12-6 | N | CV | 2022-10-01 06:00:00 |   |
| 1006 | 0019407 | FM0008467 | 20200118 | 20200207 | 20200316 | THFT |   | 019 | C | 5 | ATV stolen from yard | N | CV | 2022-10-01 06:00:00 |   |
| 1007 | 0019408 | FM0006428 | 20200221 | 20200226 | 20200330 | OTHR |   | 079 | C | 5 | Skunk damage under porch.<br>SE 1/4 Sec 34-16-8<br>Insured will get bids | N | CV | 2022-10-01 06:00:00 |   |
| 1008 | 0019409 | FM0008550 | 20200228 | 20200228 | 20200422 | WIND |   | 093 | C | 5 | Pivot overturned, 6 towers down. NW 1/4 Sec 18-11-16 | N | CV | 2022-10-01 06:00:00 |   |
| 1009 | 0019410 | FM0002897 | 20200301 | 20200302 | 20200422 | COLL |   | 019 | C | 5 | Tractor upset on ditch bank. NW 1/4 Sec 21-15-15 | N | CV | 2022-10-01 06:00:00 |   |
| 1010 | 0019411 | FM0009281 | 20200301 | 20200302 | 20200423 | OTHR |   | 093 | C | 5 | Skunk damage under porch. NW 1/4 Sec 10-9-12 | N | CV | 2022-10-01 06:00:00 |   |
| 1011 | 0019412 | FM0002533 | 20200301 | 20200303 | 20200318 | LIVE |   | 121 | C | 1 | 2 steers killed on road, gate left open | N | CV | 2022-10-01 06:00:00 |   |
| 1012 | 0019413 | FM0005212 | 20200309 | 20200310 | 20200407 | WIND |   | 121 | C | 3 | Pivot overturned, 6 towers down. NW 1/4 Sec 16-13-15 | N | CV | 2022-10-01 06:00:00 |   |
| 1013 | 0019414 | FM0007365 | 20200328 | 20200330 | 20200521 | WATR |   | 081 | C | 1 | Frozen line in milk house | N | CV | 2022-10-01 06:00:00 |   |
| 1014 | 0019415 | FM0002165 | 20200325 | 20200403 | 20200602 | WIND |   | 163 | C | 3 | Wind - lean-to collapsed on hay wagon. NW 1/4 Sec 31-11-8 | N | CV | 2022-10-01 06:00:00 |   |
| 1015 | 0019416 | FM0007228 | 20200317 | 20200406 | 20200525 | WATR |   | 163 | C | 5 | Pipe froze in basement bath | N | CV | 2022-10-01 06:00:00 |   |

… (1,340 more rows in the original file)

**Table: claim\_cov** (1,802 rows)

| cov\_id | claim\_id | line\_no | cov\_cd | limit\_cents | deductible\_cents | status\_cd | close\_date | created\_ts | updated\_ts |
|---|---|---|---|---|---|---|---|---|---|
| 5001 | 1001 | 1 | DWL | 38100000 | 250000 | C | 20200311 | 2022-10-01 06:00:00 |   |
| 5002 | 1002 | 1 | LVS | 9800000 | 500000 | C | 20200309 | 2022-10-01 06:00:00 |   |
| 5003 | 1003 | 1 | IRR | 6300000 | 250000 | C | 20200220 | 2022-10-01 06:00:00 |   |
| 5004 | 1004 | 1 | OUT | 12900000 | 50000 | C | 20200317 | 2022-10-01 06:00:00 |   |
| 5005 | 1004 | 2 | DWL | 40700000 | 500000 | C | 20200320 | 2022-10-01 06:00:00 |   |
| 5006 | 1005 | 1 | OUT | 11900000 | 500000 | C | 20200313 | 2022-10-01 06:00:00 |   |
| 5007 | 1006 | 1 | FPP | 12500000 | 100000 | C | 20200316 | 2022-10-01 06:00:00 |   |
| 5008 | 1007 | 1 | FPP | 29600000 | 250000 | C | 20200330 | 2022-10-01 06:00:00 |   |
| 5009 | 1008 | 1 | OUT | 11700000 | 250000 | C | 20200312 | 2022-10-01 06:00:00 |   |
| 5010 | 1008 | 2 | DWL | 29300000 | 50000 | C | 20200409 | 2022-10-01 06:00:00 |   |
| 5011 | 1008 | 3 | IRR | 11100000 | 250000 | C | 20200422 | 2022-10-01 06:00:00 |   |
| 5012 | 1009 | 1 | MCH | 30100000 | 250000 | C | 20200422 | 2022-10-01 06:00:00 |   |
| 5013 | 1010 | 1 | DWL | 34700000 | 50000 | C | 20200423 | 2022-10-01 06:00:00 |   |
| 5014 | 1011 | 1 | LVS | 6100000 | 100000 | C | 20200318 | 2022-10-01 06:00:00 |   |
| 5015 | 1012 | 1 | OUT | 17200000 | 100000 | C | 20200407 | 2022-10-01 06:00:00 |   |

… (1,787 more rows in the original file)

**Table: claim\_txn** (6,000 rows)

| txn\_id | cov\_id | txn\_type | txn\_status | acct\_date | amount\_cents | payee\_id | check\_no | ref\_txn\_id | entered\_by | created\_ts | updated\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 20001 | 5001 | PY | P | 20220930 | 192406 | 324 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20002 | 5002 | PY | P | 20220930 | 92475 | 325 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20003 | 5003 | PY | P | 20220930 | 591114 | 316 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20004 | 5004 | PY | P | 20220930 | 3848354 | 315 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20005 | 5005 | PY | P | 20220930 | 1236722 | 326 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20006 | 5006 | PY | P | 20220930 | 283278 | 327 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20007 | 5007 | PY | P | 20220930 | 483136 | 328 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20008 | 5008 | PY | P | 20220930 | 345948 | 329 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20009 | 5009 | PY | P | 20220930 | 1559414 | 314 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20010 | 5010 | PY | P | 20220930 | 1358933 | 330 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20011 | 5011 | PY | P | 20220930 | 1890438 | 330 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20012 | 5012 | PY | P | 20220930 | 2210037 | 331 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20013 | 5013 | PY | P | 20220930 | 310631 | 332 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20014 | 5014 | PY | P | 20220930 | 904380 | 333 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20015 | 5015 | PY | P | 20220930 | 432257 | 334 |   |   | CONV | 2022-10-01 06:00:00 |   |

… (5,985 more rows in the original file)

**Table: payee** (841 rows)

| payee\_id | payee\_name | payee\_type | tin | addr1 | city | state | zip | created\_ts | updated\_ts |
|---|---|---|---|---|---|---|---|---|---|
| 301 | Heartland Roofing &amp; Siding Inc | CON | 28-3641675 | 5216 Hwy 281 N | Doniphan | NE | 68832 | 2022-10-01 06:00:00 |   |
| 302 | Central Nebraska Pole Barn Co | CON | 08-7913306 | 5989 N Alda Rd | Ravenna | NE | 68869 | 2022-10-01 06:00:00 |   |
| 303 | GI Glass &amp; Overhead Door | CON | 19-6025088 | 2438 E Bismark Rd | Chapman | NE | 68827 | 2022-10-01 06:00:00 |   |
| 304 | Valley Pivot Service | CON | 28-6434505 | 4697 Hwy 281 N | Loup City | NE | 68853 | 2022-10-01 06:00:00 |   |
| 305 | Platte Electric &amp; Motor Repair | CON | 19-4220171 | 1055 N 130th Rd | Wood River | NE | 68883 | 2022-10-01 06:00:00 |   |
| 306 | Tri-County Implement Repair | CON | 18-6136308 | 632 S Schaupps Rd | Cairo | NE | 68824 | 2022-10-01 06:00:00 |   |
| 307 | Sod House Construction | CON | 89-3079397 | PO Box 970 | Doniphan | NE | 68832 | 2022-10-01 06:00:00 |   |
| 308 | Loup Valley Builders LLC | CON | 78-2667426 | 1255 W White Cloud Rd | Grand Island | NE | 68801 | 2022-10-01 06:00:00 |   |
| 309 | Hall County Grain Bin Repair | CON | 07-4214599 | 7325 N 130th Rd | Grand Island | NE | 68801 | 2022-10-01 06:00:00 |   |
| 310 | Aurora Plumbing &amp; Heating | CON | 18-1057318 | 2634 N Alda Rd | Dannebrog | NE | 68831 | 2022-10-01 06:00:00 |   |
| 311 | Dannebrog Lumber | CON | 09-2585655 | 9638 S Locust St | Gibbon | NE | 68840 | 2022-10-01 06:00:00 |   |
| 312 | Triumph Pivot Parts &amp; Service | CON | 18-6593617 | 4523 E Bismark Rd | Gibbon | NE | 68840 | 2022-10-01 06:00:00 |   |
| 313 | Merrick County Welding | CON | 19-6418237 | 5571 W White Cloud Rd | Cairo | NE | 68824 | 2022-10-01 06:00:00 |   |
| 314 | Interstate 80 Truck &amp; Body | CON | 09-5183781 | PO Box 1143 | Hastings | NE | 68901 | 2022-10-01 06:00:00 |   |
| 315 | Howard County Fence Co | CON | 09-3187745 | 6795 S Locust St | Hastings | NE | 68901 | 2022-10-01 06:00:00 |   |

… (826 more rows in the original file)

**Table: adjuster** (8 rows)

| adjuster\_id | adjuster\_name | adjuster\_type | license\_no | active |
|---|---|---|---|---|
| 1 | John Daniels | S | NE-110482 | Y |
| 2 | Laura Rice | S | NE-118830 | Y |
| 3 | Peter Romero | S | NE-097715 | Y |
| 4 | Sharon Khoury | S | NE-121946 | Y |
| 5 | Converted - not assigned | S |   | N |
| 11 | Cornhusker Adjusting Service | I | NE-F00318 | Y |
| 12 | Platte Basin Claims LLC | I | NE-F00427 | Y |
| 13 | Three Rivers Ag Adjusters | I | NE-F00266 | N |

**Table: code\_value** (41 rows)

| code\_set | code | descr | active |
|---|---|---|---|
| CAUSE | HAIL | Hail | Y |
| CAUSE | WIND | Windstorm or tornado | Y |
| CAUSE | FIRE | Fire and smoke | Y |
| CAUSE | LTNG | Lightning | Y |
| CAUSE | WATR | Water, freeze-up | Y |
| CAUSE | THFT | Theft or vandalism | Y |
| CAUSE | COLL | Collision, upset of machinery | Y |
| CAUSE | LIVE | Livestock death | Y |
| CAUSE | LIAB | Farm liability | Y |
| CAUSE | SNOW | Weight of ice or snow | Y |
| CAUSE | OTHR | Other | Y |
| CAUSE | 09 | Converted - cause not coded | N |
| CLMSTAT | O | Open | Y |
| CLMSTAT | C | Closed with payment | Y |
| CLMSTAT | W | Closed without payment | Y |

… (26 more rows in the original file)

**Table: diary** (72 rows)

| diary\_id | claim\_id | due\_date | note |
|---|---|---|---|
| 2401 | 2200 | 20260611 | Call insured for bids |
| 2402 | 2150 | 20260617 | Call insured for bids |
| 2403 | 2289 | 20260626 | Vet statement due |
| 2404 | 2250 | 20260609 | Send proof of loss |
| 2405 | 2231 | 20260615 | Follow up w/ contractor |
| 2406 | 2226 | 20260612 | Follow up w/ contractor |
| 2407 | 2252 | 20260616 | Send proof of loss |
| 2408 | 2272 | 20260623 | Await photos |
| 2409 | 2273 | 20260615 | Send proof of loss |
| 2410 | 2291 | 20260617 | Send proof of loss |
| 2411 | 2275 | 20260615 | Call insured for bids |
| 2412 | 2268 | 20260618 | Call insured for bids |
| 2413 | 2246 | 20260619 | Follow up w/ contractor |
| 2414 | 2280 | 20260617 | Vet statement due |
| 2415 | 2229 | 20260608 | Call insured for bids |

… (57 more rows in the original file)

**Table: delete\_log** (88 rows)

| log\_id | table\_name | row\_id | deleted\_ts | deleted\_by |
|---|---|---|---|---|
| 8810 | diary | 2285 | 2026-03-16 18:33:44 | LRICE |
| 8811 | diary | 1646 | 2026-03-16 18:34:59 | SKHOURY |
| 8812 | diary | 1296 | 2026-03-16 20:23:39 | JDANIELS |
| 8813 | diary | 806 | 2026-03-23 13:55:22 | SKHOURY |
| 8814 | diary | 1094 | 2026-03-23 16:18:17 | SKHOURY |
| 8815 | diary | 1845 | 2026-03-25 14:06:58 | PROMERO |
| 8816 | diary | 1174 | 2026-03-25 19:27:47 | PROMERO |
| 8817 | diary | 1633 | 2026-03-26 19:13:19 | SKHOURY |
| 8818 | diary | 1286 | 2026-03-30 14:52:07 | SKHOURY |
| 8819 | diary | 2308 | 2026-03-30 14:59:09 | LRICE |
| 8820 | diary | 1078 | 2026-03-30 21:17:51 | PROMERO |
| 8821 | diary | 1945 | 2026-03-31 20:01:03 | SKHOURY |
| 8822 | diary | 2010 | 2026-04-01 20:51:49 | JDANIELS |
| 8823 | diary | 954 | 2026-04-03 14:02:09 | SKHOURY |
| 8824 | diary | 1583 | 2026-04-06 16:48:31 | JDANIELS |

… (73 more rows in the original file)

## claims\_20260610.db

[Open the file](inputs/claims_20260610.db) · SQLite database, 940 KB

**Table: copy\_info** (1 rows)

| copy\_date | started\_utc | finished\_utc | status | app\_version |
|---|---|---|---|---|
| 20260610 | 2026-06-11 04:30:00 | 2026-06-11 04:33:58 | COMPLETE | 7.4.2 |

**Table: claim** (1,389 rows)

| claim\_id | claim\_no | policy\_no | loss\_date | report\_date | close\_date | cause\_cd | cat\_no | county\_cd | status\_cd | adjuster\_id | loss\_desc | training\_flag | source\_sys | created\_ts | updated\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | 0019402 | FM0004961 | 20200117 | 20200120 | 20200311 | FIRE |   | 001 | C | 5 | Electrical fire in hog building, smoke to contents. SW 1/4 Sec 12-9-16 | N | CV | 2022-10-01 06:00:00 |   |
| 1002 | 0019403 | FM0004849 | 20200126 | 20200128 | 20200309 | LIVE |   | 019 | C | 5 | 2 steers killed on road, gate left open | N | CV | 2022-10-01 06:00:00 |   |
| 1003 | 0019404 | FM0007329 | 20200110 | 20200130 | 20200220 | WIND |   | 081 | C | 3 | 7 tower pivot twisted at pad.<br>SE 1/4 Sec 3-16-12<br>Insured will get bids | N | CV | 2022-10-01 06:00:00 |   |
| 1004 | 0019405 | FM0008552 | 20200201 | 20200203 | 20200320 | WIND |   | 093 | C | 1 | Wind - lean-to collapsed on hay wagon | N | CV | 2022-10-01 06:00:00 |   |
| 1005 | 0019406 | FM0006192 | 20200203 | 20200203 | 20200313 | WIND |   | 125 | C | 3 | Straight-line wind took roof off calving barn. NW 1/4 Sec 28-12-6 | N | CV | 2022-10-01 06:00:00 |   |
| 1006 | 0019407 | FM0008467 | 20200118 | 20200207 | 20200316 | THFT |   | 019 | C | 5 | ATV stolen from yard | N | CV | 2022-10-01 06:00:00 |   |
| 1007 | 0019408 | FM0006428 | 20200221 | 20200226 | 20200330 | OTHR |   | 079 | C | 5 | Skunk damage under porch.<br>SE 1/4 Sec 34-16-8<br>Insured will get bids | N | CV | 2022-10-01 06:00:00 |   |
| 1008 | 0019409 | FM0008550 | 20200228 | 20200228 | 20200422 | WIND |   | 093 | C | 5 | Pivot overturned, 6 towers down. NW 1/4 Sec 18-11-16 | N | CV | 2022-10-01 06:00:00 |   |
| 1009 | 0019410 | FM0002897 | 20200301 | 20200302 | 20200422 | COLL |   | 019 | C | 5 | Tractor upset on ditch bank. NW 1/4 Sec 21-15-15 | N | CV | 2022-10-01 06:00:00 |   |
| 1010 | 0019411 | FM0009281 | 20200301 | 20200302 | 20200423 | OTHR |   | 093 | C | 5 | Skunk damage under porch. NW 1/4 Sec 10-9-12 | N | CV | 2022-10-01 06:00:00 |   |
| 1011 | 0019412 | FM0002533 | 20200301 | 20200303 | 20200318 | LIVE |   | 121 | C | 1 | 2 steers killed on road, gate left open | N | CV | 2022-10-01 06:00:00 |   |
| 1012 | 0019413 | FM0005212 | 20200309 | 20200310 | 20200407 | WIND |   | 121 | C | 3 | Pivot overturned, 6 towers down. NW 1/4 Sec 16-13-15 | N | CV | 2022-10-01 06:00:00 |   |
| 1013 | 0019414 | FM0007365 | 20200328 | 20200330 | 20200521 | WATR |   | 081 | C | 1 | Frozen line in milk house | N | CV | 2022-10-01 06:00:00 |   |
| 1014 | 0019415 | FM0002165 | 20200325 | 20200403 | 20200602 | WIND |   | 163 | C | 3 | Wind - lean-to collapsed on hay wagon. NW 1/4 Sec 31-11-8 | N | CV | 2022-10-01 06:00:00 |   |
| 1015 | 0019416 | FM0007228 | 20200317 | 20200406 | 20200525 | WATR |   | 163 | C | 5 | Pipe froze in basement bath | N | CV | 2022-10-01 06:00:00 |   |

… (1,374 more rows in the original file)

**Table: claim\_cov** (1,846 rows)

| cov\_id | claim\_id | line\_no | cov\_cd | limit\_cents | deductible\_cents | status\_cd | close\_date | created\_ts | updated\_ts |
|---|---|---|---|---|---|---|---|---|---|
| 5001 | 1001 | 1 | DWL | 38100000 | 250000 | C | 20200311 | 2022-10-01 06:00:00 |   |
| 5002 | 1002 | 1 | LVS | 9800000 | 500000 | C | 20200309 | 2022-10-01 06:00:00 |   |
| 5003 | 1003 | 1 | IRR | 6300000 | 250000 | C | 20200220 | 2022-10-01 06:00:00 |   |
| 5004 | 1004 | 1 | OUT | 12900000 | 50000 | C | 20200317 | 2022-10-01 06:00:00 |   |
| 5005 | 1004 | 2 | DWL | 40700000 | 500000 | C | 20200320 | 2022-10-01 06:00:00 |   |
| 5006 | 1005 | 1 | OUT | 11900000 | 500000 | C | 20200313 | 2022-10-01 06:00:00 |   |
| 5007 | 1006 | 1 | FPP | 12500000 | 100000 | C | 20200316 | 2022-10-01 06:00:00 |   |
| 5008 | 1007 | 1 | FPP | 29600000 | 250000 | C | 20200330 | 2022-10-01 06:00:00 |   |
| 5009 | 1008 | 1 | OUT | 11700000 | 250000 | C | 20200312 | 2022-10-01 06:00:00 |   |
| 5010 | 1008 | 2 | DWL | 29300000 | 50000 | C | 20200409 | 2022-10-01 06:00:00 |   |
| 5011 | 1008 | 3 | IRR | 11100000 | 250000 | C | 20200422 | 2022-10-01 06:00:00 |   |
| 5012 | 1009 | 1 | MCH | 30100000 | 250000 | C | 20200422 | 2022-10-01 06:00:00 |   |
| 5013 | 1010 | 1 | DWL | 34700000 | 50000 | C | 20200423 | 2022-10-01 06:00:00 |   |
| 5014 | 1011 | 1 | LVS | 6100000 | 100000 | C | 20200318 | 2022-10-01 06:00:00 |   |
| 5015 | 1012 | 1 | OUT | 17200000 | 100000 | C | 20200407 | 2022-10-01 06:00:00 |   |

… (1,831 more rows in the original file)

**Table: claim\_txn** (6,111 rows)

| txn\_id | cov\_id | txn\_type | txn\_status | acct\_date | amount\_cents | payee\_id | check\_no | ref\_txn\_id | entered\_by | created\_ts | updated\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 20001 | 5001 | PY | P | 20220930 | 192406 | 324 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20002 | 5002 | PY | P | 20220930 | 92475 | 325 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20003 | 5003 | PY | P | 20220930 | 591114 | 316 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20004 | 5004 | PY | P | 20220930 | 3848354 | 315 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20005 | 5005 | PY | P | 20220930 | 1236722 | 326 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20006 | 5006 | PY | P | 20220930 | 283278 | 327 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20007 | 5007 | PY | P | 20220930 | 483136 | 328 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20008 | 5008 | PY | P | 20220930 | 345948 | 329 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20009 | 5009 | PY | P | 20220930 | 1559414 | 314 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20010 | 5010 | PY | P | 20220930 | 1358933 | 330 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20011 | 5011 | PY | P | 20220930 | 1890438 | 330 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20012 | 5012 | PY | P | 20220930 | 2210037 | 331 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20013 | 5013 | PY | P | 20220930 | 310631 | 332 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20014 | 5014 | PY | P | 20220930 | 904380 | 333 |   |   | CONV | 2022-10-01 06:00:00 |   |
| 20015 | 5015 | PY | P | 20220930 | 432257 | 334 |   |   | CONV | 2022-10-01 06:00:00 |   |

… (6,096 more rows in the original file)

**Table: payee** (851 rows)

| payee\_id | payee\_name | payee\_type | tin | addr1 | city | state | zip | created\_ts | updated\_ts |
|---|---|---|---|---|---|---|---|---|---|
| 301 | Heartland Roofing &amp; Siding Inc | CON | 28-3641675 | 5216 Hwy 281 N | Doniphan | NE | 68832 | 2022-10-01 06:00:00 |   |
| 302 | Central Nebraska Pole Barn Co | CON | 08-7913306 | 5989 N Alda Rd | Ravenna | NE | 68869 | 2022-10-01 06:00:00 |   |
| 303 | GI Glass &amp; Overhead Door | CON | 19-6025088 | 2438 E Bismark Rd | Chapman | NE | 68827 | 2022-10-01 06:00:00 |   |
| 304 | Valley Pivot Service | CON | 28-6434505 | 2210 E Hwy 30 | Loup City | NE | 68853 | 2022-10-01 06:00:00 | 2026-06-10 13:50:02 |
| 305 | Platte Electric &amp; Motor Repair | CON | 19-4220171 | 1055 N 130th Rd | Wood River | NE | 68883 | 2022-10-01 06:00:00 |   |
| 306 | Tri-County Implement Repair | CON | 18-6136308 | 632 S Schaupps Rd | Cairo | NE | 68824 | 2022-10-01 06:00:00 |   |
| 307 | Sod House Construction | CON | 89-3079397 | PO Box 970 | Doniphan | NE | 68832 | 2022-10-01 06:00:00 |   |
| 308 | Loup Valley Builders LLC | CON | 78-2667426 | 1255 W White Cloud Rd | Grand Island | NE | 68801 | 2022-10-01 06:00:00 |   |
| 309 | Hall County Grain Bin Repair | CON | 07-4214599 | 7325 N 130th Rd | Grand Island | NE | 68801 | 2022-10-01 06:00:00 |   |
| 310 | Aurora Plumbing &amp; Heating | CON | 18-1057318 | 2634 N Alda Rd | Dannebrog | NE | 68831 | 2022-10-01 06:00:00 |   |
| 311 | Dannebrog Lumber | CON | 09-2585655 | PO Box 1187 | Cairo | NE | 68824 | 2022-10-01 06:00:00 | 2026-06-10 15:04:12 |
| 312 | Triumph Pivot Parts &amp; Service | CON | 18-6593617 | 4523 E Bismark Rd | Gibbon | NE | 68840 | 2022-10-01 06:00:00 |   |
| 313 | Merrick County Welding | CON | 19-6418237 | 5571 W White Cloud Rd | Cairo | NE | 68824 | 2022-10-01 06:00:00 |   |
| 314 | Interstate 80 Truck &amp; Body | CON | 09-5183781 | PO Box 1143 | Hastings | NE | 68901 | 2022-10-01 06:00:00 |   |
| 315 | Howard County Fence Co | CON | 09-3187745 | 6795 S Locust St | Hastings | NE | 68901 | 2022-10-01 06:00:00 |   |

… (836 more rows in the original file)

**Table: adjuster** (9 rows)

| adjuster\_id | adjuster\_name | adjuster\_type | license\_no | active |
|---|---|---|---|---|
| 1 | John Daniels | S | NE-110482 | Y |
| 2 | Laura Rice | S | NE-118830 | Y |
| 3 | Peter Romero | S | NE-097715 | Y |
| 4 | Sharon Khoury | S | NE-121946 | Y |
| 5 | Converted - not assigned | S |   | N |
| 11 | Cornhusker Adjusting Service | I | NE-F00318 | Y |
| 12 | Platte Basin Claims LLC | I | NE-F00427 | Y |
| 13 | Three Rivers Ag Adjusters | I | NE-F00266 | N |
| 14 | High Plains Catastrophe Adjusters | I | NE-F00561 | Y |

**Table: code\_value** (41 rows)

| code\_set | code | descr | active |
|---|---|---|---|
| CAUSE | HAIL | Hail | Y |
| CAUSE | WIND | Windstorm or tornado | Y |
| CAUSE | FIRE | Fire and smoke | Y |
| CAUSE | LTNG | Lightning | Y |
| CAUSE | WATR | Water, freeze-up | Y |
| CAUSE | THFT | Theft or vandalism | Y |
| CAUSE | COLL | Collision, upset of machinery | Y |
| CAUSE | LIVE | Livestock death | Y |
| CAUSE | LIAB | Farm liability | Y |
| CAUSE | SNOW | Weight of ice or snow | Y |
| CAUSE | OTHR | Other | Y |
| CAUSE | 09 | Converted - cause not coded | N |
| CLMSTAT | O | Open | Y |
| CLMSTAT | C | Closed with payment | Y |
| CLMSTAT | W | Closed without payment | Y |

… (26 more rows in the original file)

**Table: diary** (69 rows)

| diary\_id | claim\_id | due\_date | note |
|---|---|---|---|
| 2401 | 2200 | 20260611 | Call insured for bids |
| 2402 | 2150 | 20260617 | Call insured for bids |
| 2403 | 2289 | 20260626 | Vet statement due |
| 2406 | 2226 | 20260612 | Follow up w/ contractor |
| 2407 | 2252 | 20260616 | Send proof of loss |
| 2408 | 2272 | 20260623 | Await photos |
| 2409 | 2273 | 20260615 | Send proof of loss |
| 2410 | 2291 | 20260617 | Send proof of loss |
| 2411 | 2275 | 20260615 | Call insured for bids |
| 2412 | 2268 | 20260618 | Call insured for bids |
| 2413 | 2246 | 20260619 | Follow up w/ contractor |
| 2414 | 2280 | 20260617 | Vet statement due |
| 2415 | 2229 | 20260608 | Call insured for bids |
| 2416 | 2277 | 20260708 | Follow up w/ contractor |
| 2417 | 2271 | 20260615 | Send proof of loss |

… (54 more rows in the original file)

**Table: delete\_log** (104 rows)

| log\_id | table\_name | row\_id | deleted\_ts | deleted\_by |
|---|---|---|---|---|
| 8810 | diary | 2285 | 2026-03-16 18:33:44 | LRICE |
| 8811 | diary | 1646 | 2026-03-16 18:34:59 | SKHOURY |
| 8812 | diary | 1296 | 2026-03-16 20:23:39 | JDANIELS |
| 8813 | diary | 806 | 2026-03-23 13:55:22 | SKHOURY |
| 8814 | diary | 1094 | 2026-03-23 16:18:17 | SKHOURY |
| 8815 | diary | 1845 | 2026-03-25 14:06:58 | PROMERO |
| 8816 | diary | 1174 | 2026-03-25 19:27:47 | PROMERO |
| 8817 | diary | 1633 | 2026-03-26 19:13:19 | SKHOURY |
| 8818 | diary | 1286 | 2026-03-30 14:52:07 | SKHOURY |
| 8819 | diary | 2308 | 2026-03-30 14:59:09 | LRICE |
| 8820 | diary | 1078 | 2026-03-30 21:17:51 | PROMERO |
| 8821 | diary | 1945 | 2026-03-31 20:01:03 | SKHOURY |
| 8822 | diary | 2010 | 2026-04-01 20:51:49 | JDANIELS |
| 8823 | diary | 954 | 2026-04-03 14:02:09 | SKHOURY |
| 8824 | diary | 1583 | 2026-04-06 16:48:31 | JDANIELS |

… (89 more rows in the original file)

## claims\_landing\_layout.xlsx

[Open the file](inputs/claims_landing_layout.xlsx) · Excel workbook, 12 KB

**Sheet: Files**

| Claims landing files - ClaimTrail to warehouse |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Landing file | Source table | Key | What goes in it | Load does (FULL) | Load does (INCR) | Control total on |
| CLM\_CLAIM | claim | claim\_id | FULL: all. INCR: changed rows | Truncate and load | Upsert on key |   |
| CLM\_COVERAGE | claim\_cov | coverage\_id | FULL: all. INCR: changed rows | Truncate and load | Upsert on key |   |
| CLM\_TXN | claim\_txn | txn\_id | FULL: all. INCR: changed rows | Truncate and load | Upsert on key | txn\_amt |
| CLM\_PAYEE | payee | payee\_id | FULL: all. INCR: changed rows | Truncate and load | Upsert on key |   |
| CLM\_ADJUSTER | adjuster | adjuster\_id | All rows, every run | Truncate and load | Truncate and load |   |
| CLM\_CODE | code\_value | code\_set + code | All rows, every run | Truncate and load | Truncate and load |   |
| CLM\_DELETE | delete\_log | log\_id | FULL: header row only. INCR: rows deleted in the window | Nothing to do | Runs after the upserts; a key the warehouse does not have is skipped |   |
| CLM\_CONTROL | (made by the extract) | file\_name | One row for each of the seven files above | Read first; load stops if a count or total is off | Read first; load stops if a count or total is off |   |
| File names: CLM\_&lt;name&gt;\_yyyymmdd.txt, where yyyymmdd is copy\_date of the ClaimTrail copy. Landing folder: landing\\claims. Copies arrive in incoming\\claimtrail as claims\_yyyymmdd.db. |   |   |   |   |   |   |

**Sheet: Columns**

| Columns, in file order |   |   |   |   |   |
|---|---|---|---|---|---|
| Landing file | Pos | Column | Type | Source | Notes |
| CLM\_CLAIM | 1 | claim\_id | integer | claim.claim\_id | Key |
| CLM\_CLAIM | 2 | claim\_no | varchar(10) | claim.claim\_no |   |
| CLM\_CLAIM | 3 | policy\_no | varchar(12) | claim.policy\_no |   |
| CLM\_CLAIM | 4 | loss\_date | date | claim.loss\_date |   |
| CLM\_CLAIM | 5 | report\_date | date | claim.report\_date |   |
| CLM\_CLAIM | 6 | close\_date | date | claim.close\_date |   |
| CLM\_CLAIM | 7 | cause\_cd | varchar(4) | claim.cause\_cd |   |
| CLM\_CLAIM | 8 | cat\_no | varchar(7) | claim.cat\_no | Empty when not a cat loss |
| CLM\_CLAIM | 9 | county\_cd | char(3) | claim.county\_cd | Keep leading zeros |
| CLM\_CLAIM | 10 | claim\_status\_cd | char(1) | claim.status\_cd |   |
| CLM\_CLAIM | 11 | adjuster\_id | integer | claim.adjuster\_id |   |
| CLM\_CLAIM | 12 | loss\_desc | varchar(250) | claim.loss\_desc | Rule 12; cut at 250 after cleaning |
| CLM\_CLAIM | 13 | source\_sys | char(2) | claim.source\_sys |   |
| CLM\_CLAIM | 14 | created\_at | datetime | claim.created\_ts | Central time, rule 10 |
| CLM\_CLAIM | 15 | updated\_at | datetime | claim.updated\_ts | Central time, rule 10. Use created\_ts where updated\_ts is empty |
| CLM\_COVERAGE | 1 | coverage\_id | integer | claim\_cov.cov\_id | Key |
| CLM\_COVERAGE | 2 | claim\_id | integer | claim\_cov.claim\_id |   |
| CLM\_COVERAGE | 3 | line\_no | integer | claim\_cov.line\_no |   |
| CLM\_COVERAGE | 4 | coverage\_cd | varchar(3) | claim\_cov.cov\_cd |   |
| CLM\_COVERAGE | 5 | limit\_amt | decimal(12,2) | claim\_cov.limit\_cents | Rule 11 |
| CLM\_COVERAGE | 6 | deductible\_amt | decimal(12,2) | claim\_cov.deductible\_cents | Rule 11 |
| CLM\_COVERAGE | 7 | coverage\_status\_cd | char(1) | claim\_cov.status\_cd |   |
| CLM\_COVERAGE | 8 | close\_date | date | claim\_cov.close\_date |   |
| CLM\_COVERAGE | 9 | created\_at | datetime | claim\_cov.created\_ts | Central time, rule 10 |
| CLM\_COVERAGE | 10 | updated\_at | datetime | claim\_cov.updated\_ts | Central time, rule 10. Use created\_ts where updated\_ts is empty |
| CLM\_TXN | 1 | txn\_id | integer | claim\_txn.txn\_id | Key |
| CLM\_TXN | 2 | coverage\_id | integer | claim\_txn.cov\_id |   |
| CLM\_TXN | 3 | txn\_type\_cd | char(2) | claim\_txn.txn\_type |   |
| CLM\_TXN | 4 | acct\_date | date | claim\_txn.acct\_date |   |
| CLM\_TXN | 5 | txn\_amt | decimal(12,2) | claim\_txn.amount\_cents | Rule 11; sign as stored |
| CLM\_TXN | 6 | payee\_id | integer | claim\_txn.payee\_id | Empty on reserve rows |
| CLM\_TXN | 7 | check\_no | varchar(10) | claim\_txn.check\_no | Keep leading zeros |
| CLM\_TXN | 8 | ref\_txn\_id | integer | claim\_txn.ref\_txn\_id | Filled on voids only |
| CLM\_TXN | 9 | entered\_by | varchar(12) | claim\_txn.entered\_by |   |
| CLM\_TXN | 10 | created\_at | datetime | claim\_txn.created\_ts | Central time, rule 10 |
| CLM\_TXN | 11 | updated\_at | datetime | claim\_txn.updated\_ts | Central time, rule 10. Use created\_ts where updated\_ts is empty |
| CLM\_PAYEE | 1 | payee\_id | integer | payee.payee\_id | Key |
| CLM\_PAYEE | 2 | payee\_name | varchar(60) | payee.payee\_name |   |
| CLM\_PAYEE | 3 | payee\_type\_cd | char(3) | payee.payee\_type |   |
| CLM\_PAYEE | 4 | city | varchar(30) | payee.city |   |
| CLM\_PAYEE | 5 | state\_cd | char(2) | payee.state |   |
| CLM\_PAYEE | 6 | zip | varchar(10) | payee.zip | Keep leading zeros |
| CLM\_PAYEE | 7 | created\_at | datetime | payee.created\_ts | Central time, rule 10 |
| CLM\_PAYEE | 8 | updated\_at | datetime | payee.updated\_ts | Central time, rule 10. Use created\_ts where updated\_ts is empty |
| CLM\_ADJUSTER | 1 | adjuster\_id | integer | adjuster.adjuster\_id | Key |
| CLM\_ADJUSTER | 2 | adjuster\_name | varchar(60) | adjuster.adjuster\_name |   |
| CLM\_ADJUSTER | 3 | adjuster\_type\_cd | char(1) | adjuster.adjuster\_type | S staff, I independent |
| CLM\_ADJUSTER | 4 | active\_flag | char(1) | adjuster.active |   |
| CLM\_CODE | 1 | code\_set | varchar(10) | code\_value.code\_set | Key |
| CLM\_CODE | 2 | code | varchar(4) | code\_value.code | Key; keep leading zeros |
| CLM\_CODE | 3 | description | varchar(60) | code\_value.descr |   |
| CLM\_CODE | 4 | active\_flag | char(1) | code\_value.active |   |
| CLM\_DELETE | 1 | log\_id | integer | delete\_log.log\_id | Key |
| CLM\_DELETE | 2 | landing\_file | varchar(12) | delete\_log.table\_name | claim = CLM\_CLAIM, claim\_cov = CLM\_COVERAGE, claim\_txn = CLM\_TXN, payee = CLM\_PAYEE. Other tables are left out |
| CLM\_DELETE | 3 | source\_key | integer | delete\_log.row\_id |   |
| CLM\_DELETE | 4 | deleted\_at | datetime | delete\_log.deleted\_ts | Central time, rule 10 |
| CLM\_CONTROL | 1 | file\_name | varchar(40) |   | Name of the landing file, with .txt |
| CLM\_CONTROL | 2 | business\_date | char(8) | copy\_info.copy\_date | yyyymmdd |

… (6 more rows in the original file)

**Sheet: Rules**

| Extract rules |   |
|---|---|
| No. | Rule |
| 1 | Same file format as billing: pipe-delimited, UTF-8 without BOM, LF line ends, header row, double quotes only where a value needs them. Rows in key order. |
| 2 | FULL brings everything in the copy. INCR brings what changed. The first run is a FULL. After that every night is an INCR, but we must be able to ask for a FULL on any date. |
| 3 | INCR window: change stamp later than window\_from and not later than window\_to. window\_to is copy\_info.started\_utc of the copy being read. window\_from is window\_to of the last good run on an earlier date, less 2 hours (the look-back ClaimTrail recommends). A night that was missed is picked up by the … |
| 4 | Change stamp is updated\_ts, or created\_ts where updated\_ts is empty. For the delete log it is deleted\_ts. Test each table on its own stamp. A coverage or transaction can change when its claim does not. |
| 5 | Remember the window for each date. Running a date again must give the same files (created\_at in the control file aside). |
| 6 | Save the window only after every file, control file included, is in place. If a run fails, the load must not see a control file for it. |
| 7 | If copy\_info.status is not COMPLETE, or copy\_date is not the date asked for, stop with an error and write nothing. |
| 8 | Training claims (training\_flag = Y) stay out, along with their coverages and transactions. |
| 9 | Land posted transactions only (txn\_status = P). Held payments stay out until they post. |
| 10 | Dates: yyyy-mm-dd; 0 in ClaimTrail becomes empty. Datetimes: yyyy-mm-dd hh:mm:ss in Central time, daylight saving included, converted from UTC. |
| 11 | Amounts: ClaimTrail keeps whole cents. Land as dollars with two decimals, no commas. |
| 12 | Text: trim both ends; line breaks and tabs to one space, same as billing. Codes land as stored. |
| 13 | Write the control file last, same as billing. |
| 14 | Payee TIN and street address do not come into the warehouse or the log. Do not land them. |
| 15 | Open the copy read-only. The warehouse server has Python 3.11 with the standard library and tzdata. |

**Sheet: Changes**

| Change log |   |   |
|---|---|---|
| Date | By | Change |
| 2026-05-19 | S. Williamson | First draft from the ClaimTrail copy guide |
| 2026-05-28 | S. Williamson | Added CLM\_DELETE and CLM\_CODE |
| 2026-06-04 | S. Williamson | Marilyn: held payments and training claims stay out. TIN and street address dropped from CLM\_PAYEE |
| 2026-06-10 | S. Williamson | Load jobs built to this version |

## claims\_position\_20260609.pdf

[Open the file](inputs/claims_position_20260609.pdf) · PDF, 2 KB

```
LOUP & PLATTE FARMERS MUTUAL INSURANCE COMPANY
CLAIMS POSITION BY LOSS YEAR                         REPORT CL-210
As of copy date 06/09/2026     Run 06/10/2026 07:42 AM     User MKING
LOSS YEAR   CLAIMS    OPEN           NET PAID       RECOVERIES        OUTSTANDING       NET INCURRED
----------------------------------------------------------------------------------------------------
2020           120       0       1,788,067.55             0.00               0.00       1,788,067.55
2021           150       0       2,102,127.55             0.00               0.00       2,102,127.55
2022           210       0       2,737,731.93             0.00               0.00       2,737,731.93
2023           215       0       3,273,455.31      (58,725.29)               0.00       3,214,730.02
2024           250       0       3,749,291.75      (47,410.58)               0.00       3,701,881.17
2025           235       2       3,693,387.00      (90,295.81)          10,687.79       3,613,778.98
2026           166     133         744,925.40             0.00       1,694,644.58       2,439,569.98
----------------------------------------------------------------------------------------------------
TOTAL        1,346     135      18,088,986.49     (196,431.68)       1,705,332.37      19,597,887.18
Coverage lines: 1,788     Posted transactions: 5,971
Open includes reopened. Net paid is payments less voids. Outstanding is the case reserve.
Held payments and training claims are not included.
*** END OF REPORT ***
```

## claims\_position\_20260610.pdf

[Open the file](inputs/claims_position_20260610.pdf) · PDF, 2 KB

```
LOUP & PLATTE FARMERS MUTUAL INSURANCE COMPANY
CLAIMS POSITION BY LOSS YEAR                         REPORT CL-210
As of copy date 06/10/2026     Run 06/11/2026 07:38 AM     User MKING
LOSS YEAR   CLAIMS    OPEN           NET PAID       RECOVERIES        OUTSTANDING       NET INCURRED
----------------------------------------------------------------------------------------------------
2020           120       0       1,788,067.55             0.00               0.00       1,788,067.55
2021           150       0       2,102,127.55             0.00               0.00       2,102,127.55
2022           210       1       2,737,731.93             0.00           3,500.00       2,741,231.93
2023           215       0       3,273,455.31      (58,725.29)               0.00       3,214,730.02
2024           250       0       3,749,291.75      (47,410.58)               0.00       3,701,881.17
2025           235       2       3,693,387.00      (90,295.81)          10,687.79       3,613,778.98
2026           201     161       1,028,788.62       (2,184.50)       2,111,478.26       3,138,082.38
----------------------------------------------------------------------------------------------------
TOTAL        1,381     164      18,372,849.71     (198,616.18)       2,125,666.05      20,299,899.58
Coverage lines: 1,834     Posted transactions: 6,085
Open includes reopened. Net paid is payments less voids. Outstanding is the case reserve.
Held payments and training claims are not included.
*** END OF REPORT ***
```

## etl\_config.ini

[Open the file](inputs/etl_config.ini) · INI file, 1 KB

```
; Loup & Platte Farmers Mutual - warehouse extract settings
; one [section] per extract job; every path hangs off root
; root can be overridden on the command line with --root

[common]
root          = D:\DW
incoming_dir  = incoming
landing_dir   = landing
state_dir     = state
log_dir       = log
delimiter     = |
encoding      = utf-8
timezone      = America/Chicago

; Policy billing (SQL Server, on premises). Live since Feb 2025.
[billing]
connection    = DRIVER={ODBC Driver 18 for SQL Server};SERVER=LPFM-SQL01;DATABASE=PolicyBilling;Trusted_Connection=yes;TrustServerCertificate=yes
landing_sub   = billing
file_prefix   = BIL
state_file    = billing_state.json
```

## extract\_billing.py

[Open the file](inputs/extract_billing.py) · Python code, 7 KB

```
"""
extract_billing.py - nightly extract from policy billing to the warehouse landing area

Writes to <root>/landing/billing :
    BIL_ACCOUNT_yyyymmdd.txt    every account, every night
    BIL_INVOICE_yyyymmdd.txt    invoices added since the last run
    BIL_RECEIPT_yyyymmdd.txt    receipts added since the last run
    BIL_CONTROL_yyyymmdd.txt    counts and totals; written LAST, the load waits for it

Invoices and receipts are never changed once they are in billing (corrections come
through as new rows), so the highest id is all we need to remember between runs.

Usage:
    python extract_billing.py --date 20260609
    python extract_billing.py --date 20260609 --mode FULL
    python extract_billing.py --date 20260609 --root C:\\temp\\dwtest

Exit code: 0 = good, 1 = failed. The scheduler pages on anything but 0.

2025-02-11  S. Williamson  first version
2025-03-04  S. Williamson  write to .tmp and rename, the load picked up half a file
2025-09-22  S. Williamson  keep the id range for each date so a re-run gives the same rows
"""
import argparse
import configparser
import csv
import json
import logging
import re
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path

import pyodbc

ACCOUNT_SQL = """
    SELECT account_id, policy_no, bill_plan_cd, status_cd, balance_amt
      FROM dbo.account
     ORDER BY account_id"""

INVOICE_SQL = """
    SELECT invoice_id, account_id, invoice_no, invoice_dt, due_dt, invoice_amt, memo
      FROM dbo.invoice
     WHERE invoice_id > ? AND invoice_id <= ?
     ORDER BY invoice_id"""

RECEIPT_SQL = """
    SELECT receipt_id, account_id, receipt_dt, method_cd, receipt_amt, check_no
      FROM dbo.receipt
     WHERE receipt_id > ? AND receipt_id <= ?
     ORDER BY receipt_id"""

CONTROL_COLS = ["file_name", "business_date", "run_type", "row_count", "amount_total",
                "window_from", "window_to", "created_at"]

log = logging.getLogger("extract_billing")


def clean_text(value):
    """Line breaks and tabs to one space, ends trimmed. None becomes empty."""
    if value is None:
        return ""
    return re.sub(r"[\r\n\t]+", " ", str(value)).strip()


def money(value):
    return "" if value is None else f"{Decimal(value):.2f}"


def iso_date(value):
    return "" if value is None else value.strftime("%Y-%m-%d")


def write_file(path, header, rows, cfg):
    """Write to .tmp beside the target; the caller renames when everything is down."""
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding=cfg["encoding"], newline="") as fh:
        out = csv.writer(fh, delimiter=cfg["delimiter"], quotechar='"',
                         quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    return tmp


def load_state(path):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"runs": {}}


def save_state(path, state):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def id_window(cur, state, run_date, mode, table, key):
    """(from, to] of ids for this run. A date already run keeps the range it had."""
    done = state["runs"].get(run_date)
    if done and done["mode"] == mode:
        return done[table]
    top = cur.execute(f"SELECT COALESCE(MAX({key}), 0) FROM dbo.{table}").fetchone()[0]
    if mode == "FULL":
        return [0, top]
    earlier = [d for d in state["runs"] if d < run_date]
    if not earlier:
        raise RuntimeError("no earlier run on file - start with --mode FULL")
    return [state["runs"][max(earlier)][table][1], top]


def run(args):
    ini = configparser.ConfigParser(interpolation=None)
    if not ini.read(args.config, encoding="utf-8"):
        raise RuntimeError(f"config not found: {args.config}")
    cfg = {**ini["common"], **ini["billing"]}
    root = Path(args.root or cfg["root"])
    landing = root / cfg["landing_dir"] / cfg["landing_sub"]
    state_path = root / cfg["state_dir"] / cfg["state_file"]
    for folder in (landing, state_path.parent, root / cfg["log_dir"]):
        folder.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(root / cfg["log_dir"] / f"extract_billing_{args.date}.log",
                                  encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)

    log.info("start date=%s mode=%s", args.date, args.mode)
    state = load_state(state_path)
    prefix = cfg["file_prefix"]
    con = pyodbc.connect(cfg["connection"], readonly=True)
    try:
        cur = con.cursor()
        inv = id_window(cur, state, args.date, args.mode, "invoice", "invoice_id")
        rec = id_window(cur, state, args.date, args.mode, "receipt", "receipt_id")

        accounts = [[r[0], clean_text(r[1]), clean_text(r[2]), clean_text(r[3]), money(r[4])]
                    for r in cur.execute(ACCOUNT_SQL)]
        invoices = [[r[0], r[1], clean_text(r[2]), iso_date(r[3]), iso_date(r[4]),
                     money(r[5]), clean_text(r[6])]
                    for r in cur.execute(INVOICE_SQL, inv)]
        receipts = [[r[0], r[1], iso_date(r[2]), clean_text(r[3]), money(r[4]),
                     clean_text(r[5])]
                    for r in cur.execute(RECEIPT_SQL, rec)]
    finally:
        con.close()

    jobs = [
        ("ACCOUNT", ["account_id", "policy_no", "bill_plan_cd", "status_cd", "balance_amt"],
         accounts, 4, ["", ""]),
        ("INVOICE", ["invoice_id", "account_id", "invoice_no", "invoice_date", "due_date",
                     "invoice_amt", "memo"], invoices, 5, inv),
        ("RECEIPT", ["receipt_id", "account_id", "receipt_date", "method_cd", "receipt_amt",
                     "check_no"], receipts, 4, rec),
    ]
    control, ready = [], []
    for name, header, rows, amt_col, window in jobs:
        target = landing / f"{prefix}_{name}_{args.date}.txt"
        ready.append((write_file(target, header, rows, cfg), target))
        total = sum((Decimal(r[amt_col]) for r in rows if r[amt_col]), Decimal("0"))
        control.append([target.name, args.date, args.mode, len(rows), f"{total:.2f}",
                        window[0], window[1], datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
        log.info("%s rows=%d total=%.2f", target.name, len(rows), total)

    target = landing / f"{prefix}_CONTROL_{args.date}.txt"
    ready.append((write_file(target, CONTROL_COLS, control, cfg), target))
    for tmp, final in ready:            # control is last in the list
        tmp.replace(final)

    state["runs"][args.date] = {"mode": args.mode, "invoice": list(inv), "receipt": list(rec)}
    save_state(state_path, state)
    log.info("done")


def main():
    ap = argparse.ArgumentParser(description="Nightly billing extract")
    ap.add_argument("--date", required=True, help="business date, yyyymmdd")
    ap.add_argument("--mode", choices=["FULL", "INCR"], default="INCR")
    ap.add_argument("--config", default=str(Path(__file__).with_name("etl_config.ini")))
    ap.add_argument("--root", help="use instead of root in the config file")
    args = ap.parse_args()
    datetime.strptime(args.date, "%Y%m%d")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        run(args)
    except Exception:
        log.exception("extract failed")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
