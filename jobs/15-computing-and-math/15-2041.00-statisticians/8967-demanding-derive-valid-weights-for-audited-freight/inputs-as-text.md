# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AP-114\_weekly\_audit\_selection\_rev7.docx

[Open the file](inputs/AP-114_weekly_audit_selection_rev7.docx) · Word document, 38 KB

#### AP-114 Weekly audit selection

*Kinzie Freight Audit & Payment, Chicago. Audit Operations. Revision 7, effective June 29, 2026. Owner: Svetlana Salazar. Replaces revision 6 (2024).*

##### 1. Purpose

This procedure says which carrier invoices the audit desk re-rates by hand each week. Every invoice passes the automatic checks at import. The desk looks for what those checks cannot see. What the desk finds is also used to estimate the overcharges in the whole register.

##### 2. Batches

A batch is every invoice imported Monday to Friday, named by its ISO week. The batch is closed and scored on Friday at 6 pm and audited the following week. Invoices do not move between batches. Reports for a month use the batches whose Friday falls in that month.

##### 3. Random number and score

3.1 At closing, the system gives each invoice in the batch a random number between 0 and 1. The numbers are uniform, independent of each other, and drawn without reference to anything on the invoice. They are stored to six decimals and never redrawn.

3.2 The audit base of an invoice is its billed amount, or \$75.00 if it billed less than that. For expedited service (EXP) the audit base is then doubled, because expedited bills have been our worst for accessorials.

3.3 Score = audit base ÷ random number, to two decimals. Every invoice in the batch is scored, and all scores stay in the register whether or not the invoice is audited.

##### 4. The list

4.1 Sort the batch by score, highest first. This is the list. Work it strictly from the top. Do not skip, and do not go back.

4.2 The list is closed after 160 invoices. This is what the desk can do in a normal week alongside top-ups.

4.3 If the list has to close at another point, write the last position and the reason in the desk log.

##### 5. Top-ups

5.1 When the list is closed, count how many invoices each client has had audited. Any client with fewer than four is topped up to four, taking that client’s next highest scores in the batch.

5.2 Top-ups are done every week for every client, however the list closed.

##### 6. Recording

6.1 For each audited invoice record the billed amount and the correct amount under the contract.

6.2 An overcharge is an invoice billed above its correct amount. The overcharge is the difference. An invoice billed below its correct amount is recorded with code UND. We do not tell the carrier and we do not net it against overcharges; for estimates it counts as an overcharge of zero.

6.3 Steps are recorded as LIST, TOP-UP or FOLLOW-UP.

##### 7. Service codes

| Code | Service                           | Audit base                   |
|------|-----------------------------------|------------------------------|
| PCL  | Parcel, consolidated weekly bills | billed, minimum \$75         |
| LTL  | Less-than-truckload               | billed, minimum \$75         |
| TL   | Truckload                         | billed, minimum \$75         |
| IML  | Intermodal                        | billed, minimum \$75         |
| EXP  | Expedited                         | twice (billed, minimum \$75) |

##### Annex A. Change record

- Rev 7, June 2026: top-ups raised from two to four. Expedited doubled.

- Rev 6, March 2024: top-ups introduced, two per client, after two small clients had gone a full quarter without an audited invoice.

- Rev 5, 2021: score replaces the fixed-interval pull. List set at 160.

- Rev 4 and earlier: fixed-interval pull on cumulative billed dollars.

##### Annex B. Follow-ups (pilot)

B.1 Follow-ups are used only in batches named for the pilot in the desk log.

B.2 After the top-ups, look at each client’s audited invoices, list and top-ups together. If any of them is an overcharge, take that client down to twelve: audit its next highest scores until twelve of the client’s invoices in the batch have been audited. A client with twelve or more already needs nothing further.

B.3 Overcharges found during follow-ups do not trigger more.

## ME-03\_overcharge\_estimate.pdf

[Open the file](inputs/ME-03_overcharge_estimate.pdf) · PDF, 4 KB

```
ME-03   Estimating overcharges from the weekly audit
Jack Wallace, Analytics. March 11, 2019. Last reviewed January 2022 (no change).
1. What it is for
The desk audits a small part of each weekly batch. We need a figure for the overcharges in the whole
batch, with a margin, for the board report and the client pages.
2. The estimate
The desk picks invoices in proportion to dollars. Each billed dollar in the batch therefore has the same
chance of being audited, and an audited invoice can be read as a fair draw from the billed dollars. For
the n invoices audited in a batch, let bi be the billed amount and vi the overcharge, zero if there is none.
The overcharge rate of an invoice is
ti = vi / bi
and with B the total billed in the batch, the estimate and its 95% margin are
V = B × mean(ti),     margin = 1.96 × B × sd(ti) / √n
All audited invoices go into the average, whatever step they came from. For a month, add the batches
and combine the margins by root sum of squares.
3. Clients
For a client page, use the same two formulas on that client’s audited invoices for the month, with B the
client’s billed total for the month. Client figures do not add exactly to the firm figure and are not
expected to.
4. Notes
The formula was written for the fixed-interval pull in AP-114 revision 4. I have not worked out what
happens when an invoice is larger than the interval. There are only a few of these in a batch.
5. Recent figures (added by S. Larson, September 8, 2026)
Month
Batches
Billed
Audited
Estimated overcharge
Margin
June 2026
4
$5,912,406
694
$139,870
± $37,900
July 2026
5
$7,104,338
883
$187,415
± $46,200
August 2026
4
$5,836,951
709
$158,220
± $41,700
```

## README\_full\_rerate\_W24.txt

[Open the file](inputs/README_full_rerate_W24.txt) · text, 1 KB

```
full_rerate_2026-W24.csv
Prepared by Susan Larson, June 30, 2026

Every invoice in batch 2026-W24 was re-rated by hand by two contract auditors
between June 15 and June 26, using the same rules the desk uses. It was paid
for as a one-time check of the automatic rules. It is complete: nothing was
sampled and nothing is missing.

Columns are as in the register, plus
  correct_usd   correct amount under the contract
  finding       same codes as the desk (OK, DUP, FSC, CLS, RAT, ACC, WGT, UND)

The random numbers and scores for W24 were not kept with this file. The volume
and mix of W24 are typical for this year.

The contractors took 11 minutes per invoice on average. The desk takes about
the same.
```

## audit\_results\_September.xlsx

[Open the file](inputs/audit_results_September.xlsx) · Excel workbook, 48 KB

**Sheet: Audited**

| batch | step | list\_pos | audited\_at | auditor | invoice\_no | client\_id | service | billed\_usd | correct\_usd | difference\_usd | finding | auditor\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-W36 | LIST | 1 | 2026-09-08 08:22 | T. Simpson | KX4411891 | KF-1070 | TL | 1712.88 | 1712.88 | 0 | OK |   |
| 2026-W36 | LIST | 2 | 2026-09-08 08:27 | J. Dominguez | KX4410725 | KF-1037 | TL | 1419.55 | 1419.55 | 0 | OK |   |
| 2026-W36 | LIST | 3 | 2026-09-08 08:45 | J. Dominguez | KX4410916 | KF-1037 | TL | 2655.5 | 2655.5 | 0 | OK |   |
| 2026-W36 | LIST | 4 | 2026-09-08 08:48 | T. Simpson | KX4412759 | KF-1079 | PCL | 37.99 | 37.99 | 0 | OK |   |
| 2026-W36 | LIST | 5 | 2026-09-08 09:00 | J. Dominguez | KX4412376 | KF-1014 | LTL | 405.45 | 280.45 | 125 | ACC |   |
| 2026-W36 | LIST | 6 | 2026-09-08 09:35 | J. Dominguez | KX4413543 | KF-1041 | LTL | 704.62 | 704.62 | 0 | OK |   |
| 2026-W36 | LIST | 7 | 2026-09-08 09:36 | T. Simpson | KX4410438 | KF-1037 | TL | 3132.32 | 3132.32 | 0 | OK |   |
| 2026-W36 | LIST | 8 | 2026-09-08 09:39 | T. Simpson | KX4416052 | KF-1086 | LTL | 1821.89 | 1821.89 | 0 | OK |   |
| 2026-W36 | LIST | 9 | 2026-09-08 09:42 | J. Dominguez | KX4411876 | KF-1037 | TL | 1891.11 | 1891.11 | 0 | OK |   |
| 2026-W36 | LIST | 10 | 2026-09-08 10:01 | J. Dominguez | KX4413970 | KF-1014 | TL | 1662.18 | 1632.19 | 29.99 | FSC | fuel % does not match contract week |
| 2026-W36 | LIST | 11 | 2026-09-08 10:08 | J. Dominguez | KX4414645 | KF-1022 | IML | 4858.95 | 4858.95 | 0 | OK |   |
| 2026-W36 | LIST | 12 | 2026-09-08 10:09 | J. Dominguez | KX4415490 | KF-1041 | TL | 4836.66 | 4836.66 | 0 | OK |   |
| 2026-W36 | LIST | 13 | 2026-09-08 10:14 | T. Simpson | KX4413319 | KF-1022 | TL | 2121.68 | 2121.68 | 0 | OK |   |
| 2026-W36 | LIST | 14 | 2026-09-08 10:15 | T. Simpson | KX4410728 | KF-1086 | TL | 1595.66 | 1595.66 | 0 | OK |   |
| 2026-W36 | LIST | 15 | 2026-09-08 10:24 | T. Simpson | KX4414876 | KF-1022 | TL | 929.47 | 929.47 | 0 | OK |   |
| 2026-W36 | LIST | 16 | 2026-09-08 10:47 | J. Dominguez | KX4413504 | KF-1022 | LTL | 1303.43 | 1303.43 | 0 | OK |   |
| 2026-W36 | LIST | 17 | 2026-09-08 10:54 | T. Simpson | KX4412959 | KF-1108 | LTL | 672.69 | 672.69 | 0 | OK |   |
| 2026-W36 | LIST | 18 | 2026-09-08 10:57 | J. Dominguez | KX4411332 | KF-1022 | IML | 1939.56 | 1939.56 | 0 | OK |   |
| 2026-W36 | LIST | 19 | 2026-09-08 11:05 | J. Dominguez | KX4412197 | KF-1037 | TL | 1458.74 | 1458.74 | 0 | OK |   |
| 2026-W36 | LIST | 20 | 2026-09-08 11:10 | T. Simpson | KX4415214 | KF-1070 | LTL | 776.29 | 724.5 | 51.79 | FSC |   |
| 2026-W36 | LIST | 21 | 2026-09-08 11:12 | T. Simpson | KX4411967 | KF-1037 | LTL | 333.7 | 333.7 | 0 | OK |   |
| 2026-W36 | LIST | 22 | 2026-09-08 11:26 | T. Simpson | KX4415836 | KF-1063 | LTL | 795 | 795 | 0 | OK |   |
| 2026-W36 | LIST | 23 | 2026-09-08 11:34 | J. Dominguez | KX4412553 | KF-1058 | TL | 3088.78 | 3088.78 | 0 | OK |   |
| 2026-W36 | LIST | 24 | 2026-09-08 11:39 | J. Dominguez | KX4415160 | KF-1014 | EXP | 6451.99 | 6451.99 | 0 | OK |   |
| 2026-W36 | LIST | 25 | 2026-09-08 11:45 | T. Simpson | KX4413115 | KF-1022 | IML | 2483.27 | 2483.27 | 0 | OK |   |
| 2026-W36 | LIST | 26 | 2026-09-08 13:00 | J. Dominguez | KX4412009 | KF-1014 | LTL | 301.88 | 285.89 | 15.99 | FSC | FSC applied to accessorials |
| 2026-W36 | LIST | 27 | 2026-09-08 13:18 | J. Dominguez | KX4413774 | KF-1037 | TL | 3913.88 | 3913.88 | 0 | OK |   |
| 2026-W36 | LIST | 28 | 2026-09-08 13:47 | T. Simpson | KX4413396 | KF-1041 | TL | 1833.82 | 1833.82 | 0 | OK |   |
| 2026-W36 | LIST | 29 | 2026-09-08 14:05 | J. Dominguez | KX4412565 | KF-1014 | TL | 1352.54 | 1352.54 | 0 | OK |   |
| 2026-W36 | LIST | 30 | 2026-09-08 14:21 | T. Simpson | KX4411620 | KF-1014 | TL | 2003.77 | 2003.77 | 0 | OK |   |
| 2026-W36 | LIST | 31 | 2026-09-08 14:25 | J. Dominguez | KX4411423 | KF-1037 | LTL | 557.64 | 557.64 | 0 | OK | BOL image poor, re-keyed |
| 2026-W36 | LIST | 32 | 2026-09-08 14:33 | T. Simpson | KX4413837 | KF-1041 | IML | 2737.43 | 2737.43 | 0 | OK |   |
| 2026-W36 | LIST | 33 | 2026-09-08 14:38 | J. Dominguez | KX4412740 | KF-1022 | TL | 2600.79 | 2600.79 | 0 | OK |   |
| 2026-W36 | LIST | 34 | 2026-09-08 14:45 | J. Dominguez | KX4412056 | KF-1108 | TL | 3403.9 | 3403.9 | 0 | OK |   |
| 2026-W36 | LIST | 35 | 2026-09-08 14:55 | T. Simpson | KX4415397 | KF-1041 | IML | 1694.93 | 1694.93 | 0 | OK |   |
| 2026-W36 | LIST | 36 | 2026-09-08 15:01 | T. Simpson | KX4410440 | KF-1058 | EXP | 1706.48 | 1706.48 | 0 | OK |   |
| 2026-W36 | LIST | 37 | 2026-09-08 15:11 | T. Simpson | KX4410829 | KF-1041 | EXP | 1091.69 | 1091.69 | 0 | OK |   |
| 2026-W36 | LIST | 38 | 2026-09-08 15:12 | J. Dominguez | KX4412205 | KF-1058 | PCL | 337.61 | 337.61 | 0 | OK |   |
| 2026-W36 | LIST | 39 | 2026-09-08 15:24 | J. Dominguez | KX4410268 | KF-1037 | TL | 998.79 | 998.79 | 0 | OK |   |
| 2026-W36 | LIST | 40 | 2026-09-08 15:40 | T. Simpson | KX4414347 | KF-1022 | IML | 4492.72 | 4492.72 | 0 | OK |   |
| 2026-W36 | LIST | 41 | 2026-09-08 15:44 | T. Simpson | KX4413231 | KF-1014 | TL | 2967.35 | 2823.2 | 144.15 | FSC |   |
| 2026-W36 | LIST | 42 | 2026-09-08 15:47 | J. Dominguez | KX4414936 | KF-1058 | EXP | 736.56 | 379.24 | 357.32 | RAT | wrong lane rate |
| 2026-W36 | LIST | 43 | 2026-09-08 15:48 | J. Dominguez | KX4410241 | KF-1070 | TL | 1891.67 | 1773.44 | 118.23 | FSC |   |
| 2026-W36 | LIST | 44 | 2026-09-08 15:54 | T. Simpson | KX4413381 | KF-1063 | EXP | 1299.47 | 1299.47 | 0 | OK | POD requested, rec'd next day |
| 2026-W36 | LIST | 45 | 2026-09-08 16:03 | J. Dominguez | KX4414390 | KF-1041 | TL | 646.99 | 646.99 | 0 | OK |   |
| 2026-W36 | LIST | 46 | 2026-09-08 16:12 | T. Simpson | KX4414678 | KF-1014 | IML | 2297.03 | 2297.03 | 0 | OK |   |
| 2026-W36 | LIST | 47 | 2026-09-08 16:13 | T. Simpson | KX4411223 | KF-1041 | TL | 2222.62 | 2222.62 | 0 | OK | POD requested, rec'd next day |
| 2026-W36 | LIST | 48 | 2026-09-08 16:27 | T. Simpson | KX4412062 | KF-1014 | IML | 1920.18 | 1079.83 | 840.35 | RAT | wrong lane rate |
| 2026-W36 | LIST | 49 | 2026-09-08 16:42 | J. Dominguez | KX4412411 | KF-1022 | TL | 1571.35 | 1571.35 | 0 | OK |   |
| 2026-W36 | LIST | 50 | 2026-09-09 08:11 | J. Dominguez | KX4410908 | KF-1041 | LTL | 852.69 | 852.69 | 0 | OK |   |
| 2026-W36 | LIST | 51 | 2026-09-09 08:20 | J. Dominguez | KX4411098 | KF-1041 | TL | 4366.15 | 4366.15 | 0 | OK |   |
| 2026-W36 | LIST | 52 | 2026-09-09 08:26 | J. Dominguez | KX4416012 | KF-1014 | TL | 1920.14 | 1920.14 | 0 | OK |   |
| 2026-W36 | LIST | 53 | 2026-09-09 08:29 | T. Simpson | KX4410787 | KF-1037 | LTL | 528.22 | 528.22 | 0 | OK |   |
| 2026-W36 | LIST | 54 | 2026-09-09 08:49 | J. Dominguez | KX4412824 | KF-1041 | TL | 2182.9 | 2182.9 | 0 | OK |   |
| 2026-W36 | LIST | 55 | 2026-09-09 08:52 | J. Dominguez | KX4412792 | KF-1058 | TL | 3946.04 | 3513.15 | 432.89 | RAT | minimum charge misapplied |
| 2026-W36 | LIST | 56 | 2026-09-09 08:55 | J. Dominguez | KX4414947 | KF-1014 | TL | 2356.74 | 2356.74 | 0 | OK |   |
| 2026-W36 | LIST | 57 | 2026-09-09 09:14 | T. Simpson | KX4412773 | KF-1014 | TL | 1755 | 1755 | 0 | OK |   |
| 2026-W36 | LIST | 58 | 2026-09-09 09:16 | J. Dominguez | KX4413079 | KF-1037 | TL | 2008.01 | 1883.01 | 125 | ACC | limited access charged in error |
| 2026-W36 | LIST | 59 | 2026-09-09 09:19 | T. Simpson | KX4411848 | KF-1014 | LTL | 278.71 | 278.71 | 0 | OK |   |

… (609 more rows in the original file)

**Sheet: Finding codes**

| code | meaning |
|---|---|
| OK | billed as contracted |
| DUP | duplicate bill, nothing owed |
| FSC | fuel surcharge wrong |
| CLS | freight class wrong |
| RAT | base rate, tariff or discount wrong |
| ACC | accessorial not owed |
| WGT | weight wrong |
| UND | carrier billed less than contract |

## client\_list.xlsx

[Open the file](inputs/client_list.xlsx) · Excel workbook, 6 KB

**Sheet: Clients**

| client\_id | client | account lead | client page | on file since |
|---|---|---|---|---|
| KF-1014 | Great Lakes Fastener &amp; Supply | Henry Gibson | monthly | 2009 |
| KF-1022 | Prairie Crossing Foods | Henry Gibson | monthly | 2014 |
| KF-1037 | Calumet Paint &amp; Coatings | Henry Gibson | monthly | 2012 |
| KF-1041 | Tri-River Paper | Henry Gibson | monthly | 2017 |
| KF-1058 | Rock Island Tool Rental | Henry Gibson | monthly | 2019 |
| KF-1063 | Harmon Brothers Candy | Henry Gibson | monthly | 2011 |
| KF-1070 | Cicero Auto Glass | Henry Gibson | monthly | 2021 |
| KF-1079 | DuPage Office Interiors | Henry Gibson | monthly | 2016 |
| KF-1086 | Kankakee Valve &amp; Fitting | Henry Gibson | monthly | 2018 |
| KF-1093 | Lakeview Pet Products | Henry Gibson | monthly | 2023 |
| KF-1102 | Bluff City Lighting | Henry Gibson | monthly | 2020 |
| KF-1108 | Sangamon Seed &amp; Feed | Henry Gibson | monthly | 2022 |
| KF-1115 | Fox Valley Dental Supply | Henry Gibson | monthly | 2015 |
| KF-1121 | St. Charles Scientific | Henry Gibson | monthly | 2024 |
| KF-1129 | Northfield Orthopedics | Henry Gibson | monthly | 2021 |

## desk\_log\_September.xlsx

[Open the file](inputs/desk_log_September.xlsx) · Excel workbook, 7 KB

**Sheet: Batch log**

| batch | audited | invoices in register | list closed after | why closed | overcharges on list | top-ups | follow-ups | signed |
|---|---|---|---|---|---|---|---|---|
| 2026-W36 | Sep 8-11 | 1960 | 160 | reached 160 | 27 | 17 |   | OL |
| 2026-W37 | Sep 14-18 | 1814 | 160 | reached 160 | 18 | 21 | 44 | SS |
| 2026-W38 | Sep 21-25 | 2011 | 97 | rate system down, see notes | 11 | 25 |   | OL |
| 2026-W39 | Sep 28-Oct 1 | 1937 | 127 | 20th overcharge, see notes | 20 | 17 |   | OL |

**Sheet: Notes**

| date | who | note |
|---|---|---|
| 2026-09-08 | Otis Lee | W36 list printed from Friday's scoring. Short week after Labor Day, two auditors. |
| 2026-09-11 | Otis Lee | W36 list done at 160 before lunch. Top-ups done same afternoon. |
| 2026-09-14 | Svetlana Salazar | W37: we try follow-ups this week, per Annex B. Decided last Thursday, before the batch was scored. I am helping on the desk. |
| 2026-09-17 | Svetlana Salazar | Top-ups finished. Follow-ups: went by the annex, any client with an overcharge so far goes down to twelve. Clients already at twelve or more from the list needed nothing. |
| 2026-09-18 | Thuy Simpson | Follow-ups finished 3:30. What turned up in the follow-ups themselves did not send us any deeper. |
| 2026-09-21 | Otis Lee | W38: regular week, no follow-ups. Full list planned. |
| 2026-09-24 | Jamal Dominguez | Rate system went down 2:35 pm, right after I closed no. 97. Vendor says weekend at the earliest. |
| 2026-09-25 | Otis Lee | System still down. Did the top-ups from paper contracts because clients need their four. Nothing past 97 on the list was looked at. Not going back, W39 starts Monday. |
| 2026-09-28 | Otis Lee | W39: agreed with Svetlana this morning before opening the list: work it in order, close it at the 20th overcharge, then top-ups as normal. No follow-ups. |
| 2026-09-30 | Otis Lee | Hit the 20th at no. 127, 3:41 pm. Closed the list. That is 33 invoices we did not have to do. |
| 2026-10-01 | Thuy Simpson | W39 top-ups done. Overcharges in the top-ups are not part of the 20. |

## full\_rerate\_2026-W24.csv

[Open the file](inputs/full_rerate_2026-W24.csv) · CSV table, 223 KB

| batch | import\_date | invoice\_no | client\_id | carrier | pro\_no | service | origin | dest | billed\_usd | correct\_usd | finding |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-W24 | 2026-06-08 | KX4188009 | KF-1058 | Illini Motor Freight | 501-831022 | LTL | Chicago IL | Gary IN | 262.84 | 262.84 | OK |
| 2026-W24 | 2026-06-08 | KX4188011 | KF-1014 | Corwith Container Services | 708-728260 | IML | Atlanta GA | Memphis TN | 4213.91 | 3979.51 | FSC |
| 2026-W24 | 2026-06-08 | KX4188015 | KF-1079 | Copper State Freightways | 463-868241 | LTL | Columbus OH | Dallas TX | 217.14 | 217.14 | OK |
| 2026-W24 | 2026-06-08 | KX4188018 | KF-1063 | Illini Motor Freight | 586-419071 | LTL | Indianapolis IN | Detroit MI | 1455.00 | 1455.00 | OK |
| 2026-W24 | 2026-06-08 | KX4188020 | KF-1037 | Illini Motor Freight | 664-596218 | LTL | St. Louis MO | St. Louis MO | 187.85 | 187.85 | OK |
| 2026-W24 | 2026-06-08 | KX4188024 | KF-1086 | Illini Motor Freight | 337-875262 | LTL | Kansas City MO | Columbus OH | 273.27 | 273.27 | OK |
| 2026-W24 | 2026-06-08 | KX4188027 | KF-1014 | Midway Parcel Express | 958-504775 | PCL | Omaha NE | Louisville KY | 73.69 | 73.69 | OK |
| 2026-W24 | 2026-06-08 | KX4188028 | KF-1014 | J. R. Maddox Trucking | 646-527522 | TL | Atlanta GA | Omaha NE | 1507.71 | 1507.71 | OK |
| 2026-W24 | 2026-06-08 | KX4188031 | KF-1014 | Penn-Ohio Motor Lines | 540-366546 | LTL | Omaha NE | Elgin IL | 736.58 | 736.58 | OK |
| 2026-W24 | 2026-06-08 | KX4188035 | KF-1041 | Great Bend LTL | 679-117403 | LTL | Grand Rapids MI | Elgin IL | 228.89 | 219.53 | FSC |
| 2026-W24 | 2026-06-08 | KX4188038 | KF-1037 | Illini Motor Freight | 238-114501 | LTL | Dallas TX | Gary IN | 445.65 | 295.65 | ACC |
| 2026-W24 | 2026-06-08 | KX4188042 | KF-1014 | Great Bend LTL | 583-686489 | LTL | Louisville KY | Kansas City MO | 99.99 | 99.99 | OK |
| 2026-W24 | 2026-06-08 | KX4188044 | KF-1058 | Illini Motor Freight | 838-968727 | LTL | Omaha NE | Dallas TX | 247.16 | 247.16 | OK |
| 2026-W24 | 2026-06-08 | KX4188048 | KF-1037 | Illini Motor Freight | 700-704165 | LTL | Atlanta GA | Detroit MI | 264.13 | 264.13 | OK |
| 2026-W24 | 2026-06-08 | KX4188051 | KF-1058 | Illini Motor Freight | 516-335200 | LTL | Memphis TN | Columbus OH | 86.43 | 86.43 | OK |
| 2026-W24 | 2026-06-08 | KX4188053 | KF-1037 | Great Bend LTL | 312-351166 | LTL | Rockford IL | Denver CO | 382.23 | 303.20 | WGT |
| 2026-W24 | 2026-06-08 | KX4188057 | KF-1022 | Skokie Valley Carriers | 901-118356 | TL | Joliet IL | Memphis TN | 3842.16 | 3842.16 | OK |
| 2026-W24 | 2026-06-08 | KX4188059 | KF-1121 | Red Arrow Expedite | 369-958791 | EXP | Rockford IL | St. Louis MO | 270.93 | 270.93 | OK |
| 2026-W24 | 2026-06-08 | KX4188061 | KF-1037 | Illini Motor Freight | 678-946608 | LTL | Minneapolis MN | Gary IN | 362.19 | 362.19 | OK |
| 2026-W24 | 2026-06-08 | KX4188066 | KF-1037 | Illini Motor Freight | 352-959901 | LTL | Columbus OH | Harrisburg PA | 118.38 | 118.38 | OK |
| 2026-W24 | 2026-06-08 | KX4188067 | KF-1093 | Illini Motor Freight | 449-877489 | LTL | Denver CO | Atlanta GA | 203.98 | 203.98 | OK |
| 2026-W24 | 2026-06-08 | KX4188070 | KF-1022 | Delta Plains Truckload | 283-766838 | TL | Denver CO | Kansas City MO | 2267.13 | 2267.13 | OK |
| 2026-W24 | 2026-06-08 | KX4188075 | KF-1086 | Illini Motor Freight | 163-412709 | LTL | Gary IN | Columbus OH | 1537.54 | 1537.54 | OK |
| 2026-W24 | 2026-06-08 | KX4188077 | KF-1037 | Red Arrow Expedite | 977-128545 | EXP | St. Louis MO | Elgin IL | 591.27 | 542.77 | ACC |
| 2026-W24 | 2026-06-08 | KX4188080 | KF-1070 | Great Bend LTL | 508-593002 | LTL | Elgin IL | Memphis TN | 212.57 | 212.57 | OK |
| 2026-W24 | 2026-06-08 | KX4188082 | KF-1079 | Illini Motor Freight | 913-886755 | LTL | Omaha NE | Elgin IL | 148.33 | 148.33 | OK |
| 2026-W24 | 2026-06-08 | KX4188086 | KF-1115 | Midway Parcel Express | 489-930038 | PCL | Grand Rapids MI | Memphis TN | 23.01 | 23.01 | OK |
| 2026-W24 | 2026-06-08 | KX4188090 | KF-1079 | Illini Motor Freight | 120-812560 | LTL | Omaha NE | St. Louis MO | 155.80 | 155.80 | OK |
| 2026-W24 | 2026-06-08 | KX4188092 | KF-1037 | Illini Motor Freight | 335-232379 | LTL | Rockford IL | Gary IN | 260.20 | 260.20 | OK |
| 2026-W24 | 2026-06-08 | KX4188094 | KF-1063 | Skokie Valley Carriers | 350-667778 | TL | St. Louis MO | Atlanta GA | 1286.39 | 1286.39 | OK |
| 2026-W24 | 2026-06-08 | KX4188099 | KF-1058 | Illini Motor Freight | 871-906302 | LTL | Kansas City MO | Detroit MI | 817.59 | 817.59 | OK |
| 2026-W24 | 2026-06-08 | KX4188100 | KF-1041 | Great Bend LTL | 452-961345 | LTL | Elgin IL | Gary IN | 381.63 | 381.63 | OK |
| 2026-W24 | 2026-06-08 | KX4188105 | KF-1041 | Illini Motor Freight | 176-774125 | LTL | Chicago IL | Omaha NE | 622.89 | 622.89 | OK |
| 2026-W24 | 2026-06-08 | KX4188108 | KF-1037 | J. R. Maddox Trucking | 986-522032 | TL | Indianapolis IN | Milwaukee WI | 1020.13 | 1020.13 | OK |
| 2026-W24 | 2026-06-08 | KX4188111 | KF-1022 | J. R. Maddox Trucking | 375-490436 | TL | Gary IN | Milwaukee WI | 2276.51 | 2276.51 | OK |
| 2026-W24 | 2026-06-08 | KX4188113 | KF-1014 | TrueNorth Parcel | 819-991057 | PCL | Memphis TN | Columbus OH | 58.75 | 58.75 | OK |
| 2026-W24 | 2026-06-08 | KX4188117 | KF-1108 | Illini Motor Freight | 876-343477 | LTL | St. Louis MO | Detroit MI | 852.45 | 752.58 | WGT |
| 2026-W24 | 2026-06-08 | KX4188118 | KF-1014 | Midway Parcel Express | 878-385073 | PCL | Milwaukee WI | Harrisburg PA | 252.19 | 252.19 | OK |
| 2026-W24 | 2026-06-08 | KX4188121 | KF-1129 | Midway Parcel Express | 202-839720 | PCL | Louisville KY | Louisville KY | 39.14 | 39.14 | OK |
| 2026-W24 | 2026-06-08 | KX4188125 | KF-1086 | Illini Motor Freight | 917-435347 | LTL | Dallas TX | Denver CO | 411.36 | 411.36 | OK |
| 2026-W24 | 2026-06-08 | KX4188128 | KF-1014 | Great Bend LTL | 519-110930 | LTL | Indianapolis IN | Gary IN | 626.43 | 523.97 | CLS |
| 2026-W24 | 2026-06-08 | KX4188131 | KF-1058 | Illini Motor Freight | 627-543422 | LTL | St. Louis MO | Detroit MI | 129.97 | 129.97 | OK |
| 2026-W24 | 2026-06-08 | KX4188135 | KF-1022 | Skokie Valley Carriers | 950-667467 | TL | Louisville KY | Louisville KY | 954.68 | 954.68 | OK |
| 2026-W24 | 2026-06-08 | KX4188138 | KF-1115 | TrueNorth Parcel | 597-842226 | PCL | Atlanta GA | Minneapolis MN | 49.22 | 49.22 | OK |
| 2026-W24 | 2026-06-08 | KX4188140 | KF-1022 | Corwith Container Services | 989-217391 | IML | Memphis TN | Rockford IL | 2533.58 | 2533.58 | OK |
| 2026-W24 | 2026-06-08 | KX4188142 | KF-1014 | Red Arrow Expedite | 485-544906 | EXP | Atlanta GA | Grand Rapids MI | 393.18 | 393.18 | OK |
| 2026-W24 | 2026-06-08 | KX4188145 | KF-1058 | Great Bend LTL | 677-554981 | LTL | Minneapolis MN | Denver CO | 296.47 | 296.47 | OK |
| 2026-W24 | 2026-06-08 | KX4188150 | KF-1014 | Nonstop Critical | 720-419821 | EXP | Atlanta GA | Gary IN | 1987.24 | 1987.24 | OK |
| 2026-W24 | 2026-06-08 | KX4188152 | KF-1108 | Great Bend LTL | 365-769391 | LTL | Elgin IL | Chicago IL | 161.21 | 141.93 | CLS |
| 2026-W24 | 2026-06-08 | KX4188156 | KF-1037 | J. R. Maddox Trucking | 127-613604 | TL | Detroit MI | Denver CO | 2486.52 | 2486.52 | OK |
| 2026-W24 | 2026-06-08 | KX4188157 | KF-1037 | Great Bend LTL | 500-474641 | LTL | Detroit MI | Chicago IL | 134.84 | 134.84 | OK |
| 2026-W24 | 2026-06-08 | KX4188161 | KF-1079 | Illini Motor Freight | 424-545082 | LTL | Minneapolis MN | Kansas City MO | 316.01 | 316.01 | OK |
| 2026-W24 | 2026-06-08 | KX4188163 | KF-1014 | Illini Motor Freight | 692-529892 | LTL | Memphis TN | St. Louis MO | 84.65 | 83.37 | FSC |
| 2026-W24 | 2026-06-08 | KX4188166 | KF-1022 | Midway Parcel Express | 946-910403 | PCL | Harrisburg PA | Columbus OH | 58.68 | 58.68 | OK |
| 2026-W24 | 2026-06-08 | KX4188170 | KF-1014 | Midway Parcel Express | 526-345759 | PCL | Denver CO | Memphis TN | 53.02 | 53.02 | OK |
| 2026-W24 | 2026-06-08 | KX4188173 | KF-1063 | Nonstop Critical | 300-277378 | EXP | Harrisburg PA | Indianapolis IN | 2036.64 | 2036.64 | OK |
| 2026-W24 | 2026-06-08 | KX4188175 | KF-1014 | Copper State Freightways | 196-850848 | LTL | Rockford IL | Memphis TN | 185.51 | 185.51 | OK |
| 2026-W24 | 2026-06-08 | KX4188179 | KF-1014 | Illini Motor Freight | 355-938918 | LTL | St. Louis MO | Minneapolis MN | 291.06 | 291.06 | OK |
| 2026-W24 | 2026-06-08 | KX4188181 | KF-1041 | Delta Plains Truckload | 244-119623 | TL | Denver CO | Grand Rapids MI | 1663.94 | 1663.94 | OK |

… (1,927 more rows in the original file)

## re\_closing\_the\_list\_early.eml

[Open the file](inputs/re_closing_the_list_early.eml) · email, 2 KB

```
From: Otis Lee <otis.lee@kinziefap.com>
To: Fatima Burns <fatima.burns@kinziefap.com>
Cc: Svetlana Salazar <svetlana.salazar@kinziefap.com>, Donna Banks <donna.banks@kinziefap.com>
Date: Fri, 02 Oct 2026 16:12:08 -0500
Subject: Re: closing the list early

Hi Fatima,

Thanks for hearing me out at lunch. Here it is in writing so it can go to
whoever checks the math.

Some weeks we have our answer long before number 160, and other weeks we
stop at 160 and the number is still all over the place. So:

  1. Do at least 60 off the list.
  2. After that, keep a running estimate on the sheet, with its 95% margin,
     using whatever formula you give me.
  3. Close the list as soon as the margin is down to half the estimate.
     If the running number is $30,000, we close once it is $30,000 give or
     take $15,000 or better. No upper limit.
  4. Top-ups as usual after that.

In W39 I did a simpler one, since we had no running sheet. We agreed on
Monday to close at the 20th overcharge, and that came up well short of 160.
It was a good week for the team and I would like to keep something like it.

What I need to know is whether I can do 1 to 4. If only the counting kind is
allowed, tell me what count gets a week's number to that same "half the
estimate", and roughly how many invoices that means on a normal week. If it
helps, the full re-rate of W24 that Susan had done in June has everything in
it. The desk can handle 160 off the list in a normal week, maybe 175 if
nobody is out.

Thanks so much, and have a lovely weekend.
Otis

--
Otis Lee
Audit Desk Supervisor, Kinzie Freight Audit & Payment
```

## register\_2026-W36\_to\_W39.csv

[Open the file](inputs/register_2026-W36_to_W39.csv) · CSV table, 913 KB

| batch | import\_date | invoice\_no | client\_id | carrier | pro\_no | service | origin | dest | billed\_usd | rand\_no | score |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-W36 | 2026-08-31 | KX4410234 | KF-1041 | Illini Motor Freight | 157-231059 | LTL | Joliet IL | Detroit MI | 329.76 | 0.663898 | 496.70 |
| 2026-W36 | 2026-08-31 | KX4410238 | KF-1063 | Illini Motor Freight | 474-309176 | LTL | Omaha NE | Minneapolis MN | 196.56 | 0.705336 | 278.68 |
| 2026-W36 | 2026-08-31 | KX4410241 | KF-1070 | J. R. Maddox Trucking | 620-335609 | TL | Detroit MI | Dallas TX | 1891.67 | 0.048150 | 39287.02 |
| 2026-W36 | 2026-08-31 | KX4410244 | KF-1058 | Penn-Ohio Motor Lines | 913-931612 | LTL | Detroit MI | Gary IN | 44.32 | 0.624482 | 120.10 |
| 2026-W36 | 2026-08-31 | KX4410247 | KF-1058 | Midway Parcel Express | 495-656231 | PCL | Kansas City MO | Memphis TN | 51.68 | 0.109021 | 687.94 |
| 2026-W36 | 2026-08-31 | KX4410250 | KF-1014 | Copper State Freightways | 518-415149 | LTL | Harrisburg PA | Joliet IL | 506.45 | 0.442649 | 1144.13 |
| 2026-W36 | 2026-08-31 | KX4410251 | KF-1022 | Illini Motor Freight | 691-383160 | LTL | Rockford IL | Indianapolis IN | 326.94 | 0.800988 | 408.17 |
| 2026-W36 | 2026-08-31 | KX4410256 | KF-1058 | Illini Motor Freight | 533-917155 | LTL | Milwaukee WI | Indianapolis IN | 408.23 | 0.769663 | 530.40 |
| 2026-W36 | 2026-08-31 | KX4410258 | KF-1058 | Nonstop Critical | 846-862562 | EXP | Elgin IL | Dallas TX | 247.05 | 0.394293 | 1253.13 |
| 2026-W36 | 2026-08-31 | KX4410262 | KF-1041 | Corwith Container Services | 740-795316 | IML | St. Louis MO | Chicago IL | 3942.60 | 0.896687 | 4396.85 |
| 2026-W36 | 2026-08-31 | KX4410263 | KF-1014 | Great Bend LTL | 748-980508 | LTL | Kansas City MO | Indianapolis IN | 44.56 | 0.412171 | 181.96 |
| 2026-W36 | 2026-08-31 | KX4410268 | KF-1037 | J. R. Maddox Trucking | 160-991354 | TL | Joliet IL | Rockford IL | 998.79 | 0.021940 | 45523.70 |
| 2026-W36 | 2026-08-31 | KX4410270 | KF-1070 | Midway Parcel Express | 369-253300 | PCL | Indianapolis IN | Omaha NE | 75.95 | 0.630369 | 120.48 |
| 2026-W36 | 2026-08-31 | KX4410274 | KF-1070 | Illini Motor Freight | 875-288216 | LTL | Gary IN | Milwaukee WI | 174.11 | 0.612915 | 284.07 |
| 2026-W36 | 2026-08-31 | KX4410277 | KF-1022 | J. R. Maddox Trucking | 411-251501 | TL | Grand Rapids MI | Indianapolis IN | 1309.32 | 0.772740 | 1694.39 |
| 2026-W36 | 2026-08-31 | KX4410280 | KF-1079 | Illini Motor Freight | 419-623280 | LTL | Harrisburg PA | Denver CO | 187.70 | 0.230684 | 813.67 |
| 2026-W36 | 2026-08-31 | KX4410283 | KF-1086 | Midway Parcel Express | 514-801841 | PCL | Atlanta GA | Dallas TX | 26.34 | 0.765798 | 97.94 |
| 2026-W36 | 2026-08-31 | KX4410286 | KF-1070 | Illini Motor Freight | 376-995781 | LTL | Rockford IL | Kansas City MO | 318.55 | 0.952655 | 334.38 |
| 2026-W36 | 2026-08-31 | KX4410287 | KF-1022 | Great Bend LTL | 606-863558 | LTL | Milwaukee WI | Joliet IL | 160.96 | 0.148860 | 1081.28 |
| 2026-W36 | 2026-08-31 | KX4410290 | KF-1037 | Copper State Freightways | 984-243865 | LTL | Rockford IL | Gary IN | 223.86 | 0.221199 | 1012.03 |
| 2026-W36 | 2026-08-31 | KX4410294 | KF-1041 | J. R. Maddox Trucking | 184-277048 | TL | Chicago IL | Harrisburg PA | 1369.21 | 0.416030 | 3291.13 |
| 2026-W36 | 2026-08-31 | KX4410297 | KF-1041 | Illini Motor Freight | 521-759253 | LTL | Memphis TN | Detroit MI | 171.83 | 0.939430 | 182.91 |
| 2026-W36 | 2026-08-31 | KX4410300 | KF-1093 | Midway Parcel Express | 957-341327 | PCL | Denver CO | Elgin IL | 58.54 | 0.088290 | 849.47 |
| 2026-W36 | 2026-08-31 | KX4410302 | KF-1022 | Illini Motor Freight | 855-982669 | LTL | Chicago IL | Columbus OH | 141.43 | 0.432124 | 327.29 |
| 2026-W36 | 2026-08-31 | KX4410305 | KF-1058 | Red Arrow Expedite | 609-244993 | EXP | Chicago IL | Rockford IL | 221.16 | 0.448267 | 986.73 |
| 2026-W36 | 2026-08-31 | KX4410310 | KF-1014 | Midway Parcel Express | 603-217626 | PCL | Milwaukee WI | Milwaukee WI | 29.08 | 0.411027 | 182.47 |
| 2026-W36 | 2026-08-31 | KX4410311 | KF-1041 | Lakes &amp; Western Intermodal | 524-154022 | IML | Omaha NE | St. Louis MO | 2504.78 | 0.118573 | 21124.37 |
| 2026-W36 | 2026-08-31 | KX4410314 | KF-1014 | Copper State Freightways | 927-522089 | LTL | Grand Rapids MI | Omaha NE | 292.88 | 0.784961 | 373.11 |
| 2026-W36 | 2026-08-31 | KX4410319 | KF-1079 | Heartland Interline | 547-907870 | LTL | Harrisburg PA | Dallas TX | 488.24 | 0.064003 | 7628.39 |
| 2026-W36 | 2026-08-31 | KX4410320 | KF-1022 | Delta Plains Truckload | 376-347566 | TL | Omaha NE | Columbus OH | 3015.46 | 0.257690 | 11701.89 |
| 2026-W36 | 2026-08-31 | KX4410325 | KF-1093 | Illini Motor Freight | 825-771719 | LTL | Rockford IL | Harrisburg PA | 112.45 | 0.904816 | 124.28 |
| 2026-W36 | 2026-08-31 | KX4410327 | KF-1014 | Midway Parcel Express | 706-291025 | PCL | Louisville KY | Omaha NE | 125.26 | 0.928992 | 134.83 |
| 2026-W36 | 2026-08-31 | KX4410331 | KF-1070 | Great Bend LTL | 554-603141 | LTL | Milwaukee WI | Milwaukee WI | 96.70 | 0.037527 | 2576.81 |
| 2026-W36 | 2026-08-31 | KX4410332 | KF-1121 | TrueNorth Parcel | 692-447354 | PCL | St. Louis MO | Denver CO | 19.41 | 0.645031 | 116.27 |
| 2026-W36 | 2026-08-31 | KX4410335 | KF-1058 | Great Bend LTL | 766-893802 | LTL | Detroit MI | Milwaukee WI | 235.69 | 0.890773 | 264.59 |
| 2026-W36 | 2026-08-31 | KX4410340 | KF-1022 | Corwith Container Services | 425-651637 | IML | Louisville KY | Denver CO | 3627.02 | 0.556005 | 6523.36 |
| 2026-W36 | 2026-08-31 | KX4410343 | KF-1022 | Illini Motor Freight | 985-476559 | LTL | Detroit MI | Harrisburg PA | 478.91 | 0.516462 | 927.29 |
| 2026-W36 | 2026-08-31 | KX4410346 | KF-1041 | Skokie Valley Carriers | 797-207208 | TL | Denver CO | Kansas City MO | 2030.53 | 0.607402 | 3342.98 |
| 2026-W36 | 2026-08-31 | KX4410348 | KF-1079 | Illini Motor Freight | 967-877681 | LTL | Omaha NE | Harrisburg PA | 402.34 | 0.065629 | 6130.52 |
| 2026-W36 | 2026-08-31 | KX4410351 | KF-1063 | Illini Motor Freight | 547-768999 | LTL | Atlanta GA | Detroit MI | 139.79 | 0.925237 | 151.09 |
| 2026-W36 | 2026-08-31 | KX4410355 | KF-1070 | Great Bend LTL | 374-202441 | LTL | Rockford IL | Grand Rapids MI | 120.44 | 0.475155 | 253.48 |
| 2026-W36 | 2026-08-31 | KX4410357 | KF-1014 | Red Arrow Expedite | 691-839666 | EXP | Detroit MI | Rockford IL | 365.85 | 0.106737 | 6855.17 |
| 2026-W36 | 2026-08-31 | KX4410361 | KF-1041 | J. R. Maddox Trucking | 800-436823 | TL | Grand Rapids MI | Kansas City MO | 1079.46 | 0.741262 | 1456.25 |
| 2026-W36 | 2026-08-31 | KX4410363 | KF-1058 | Heartland Interline | 192-913954 | LTL | Harrisburg PA | Chicago IL | 462.89 | 0.761379 | 607.96 |
| 2026-W36 | 2026-08-31 | KX4410365 | KF-1014 | Illini Motor Freight | 320-893183 | LTL | Chicago IL | Dallas TX | 753.49 | 0.104193 | 7231.68 |
| 2026-W36 | 2026-08-31 | KX4410369 | KF-1022 | Corwith Container Services | 892-499105 | IML | Chicago IL | Denver CO | 3003.73 | 0.381725 | 7868.83 |
| 2026-W36 | 2026-08-31 | KX4410373 | KF-1041 | J. R. Maddox Trucking | 558-227630 | TL | Louisville KY | Rockford IL | 1486.25 | 0.429225 | 3462.64 |
| 2026-W36 | 2026-08-31 | KX4410376 | KF-1037 | Red Arrow Expedite | 686-331003 | EXP | Milwaukee WI | Detroit MI | 668.96 | 0.729881 | 1833.07 |
| 2026-W36 | 2026-08-31 | KX4410377 | KF-1102 | Illini Motor Freight | 891-323319 | LTL | Omaha NE | Milwaukee WI | 159.90 | 0.425932 | 375.41 |
| 2026-W36 | 2026-08-31 | KX4410382 | KF-1129 | TrueNorth Parcel | 486-619765 | PCL | Louisville KY | Omaha NE | 27.74 | 0.549609 | 136.46 |
| 2026-W36 | 2026-08-31 | KX4410384 | KF-1037 | J. R. Maddox Trucking | 812-580915 | TL | Kansas City MO | Joliet IL | 2997.76 | 0.405055 | 7400.87 |
| 2026-W36 | 2026-08-31 | KX4410387 | KF-1022 | J. R. Maddox Trucking | 377-128377 | TL | Indianapolis IN | Atlanta GA | 1156.04 | 0.394927 | 2927.22 |
| 2026-W36 | 2026-08-31 | KX4410391 | KF-1022 | Skokie Valley Carriers | 547-748783 | TL | Gary IN | Omaha NE | 1600.11 | 0.600009 | 2666.81 |
| 2026-W36 | 2026-08-31 | KX4410392 | KF-1022 | J. R. Maddox Trucking | 590-627731 | TL | Kansas City MO | Milwaukee WI | 1578.62 | 0.909619 | 1735.47 |
| 2026-W36 | 2026-08-31 | KX4410396 | KF-1041 | J. R. Maddox Trucking | 665-655693 | TL | Milwaukee WI | Grand Rapids MI | 1963.53 | 0.508644 | 3860.32 |
| 2026-W36 | 2026-08-31 | KX4410399 | KF-1108 | Great Bend LTL | 632-303342 | LTL | Memphis TN | Denver CO | 183.00 | 0.657625 | 278.27 |
| 2026-W36 | 2026-08-31 | KX4410403 | KF-1102 | Great Bend LTL | 434-874881 | LTL | St. Louis MO | Memphis TN | 405.92 | 0.706279 | 574.73 |
| 2026-W36 | 2026-08-31 | KX4410406 | KF-1014 | Nonstop Critical | 920-908649 | EXP | Atlanta GA | Rockford IL | 359.61 | 0.771318 | 932.46 |
| 2026-W36 | 2026-08-31 | KX4410408 | KF-1070 | Illini Motor Freight | 395-942883 | LTL | Louisville KY | Rockford IL | 503.44 | 0.203087 | 2478.94 |

… (7,663 more rows in the original file)
