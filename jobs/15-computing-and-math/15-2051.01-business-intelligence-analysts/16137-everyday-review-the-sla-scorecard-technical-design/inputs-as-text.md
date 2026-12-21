# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI\_design\_standards\_and\_review\_guide\_v4.pdf

[Open the file](inputs/BI_design_standards_and_review_guide_v4.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
BI design standards and review guide    v4
BI design standards and review guide
Business Intelligence team. Version 4, effective March 2, 2026. Owner: Katherine Baker
1. When a design gets reviewed
Every new report or dataset that goes outside the BI team needs a technical design document (TDD) and a peer 
review before build. The reviewer is an analyst who did not write it. The question to answer is simple: if the 
developer builds exactly what this says, will the report do what the approved requirements say?
2. Design standards
1.
Work from the latest approved BRD. The traceability table lists every requirement and where the design 
meets it.
2.
Name objects as they appear in the EDW data dictionary. New objects go in schema RPT; views start with 
VW_.
3.
State the grain of every table and view.
4.
EDW time stamps are UTC. Convert to the time zone of the facility with CONVERT_TIMEZONE before taking a 
date or a month from one.
5.
Ratios: store the numerator and denominator. Calculate the percentage in the semantic model.
6.
Percentages in RPT and in the model are fractions (0.985), shown with a % format.
7.
Contract terms, targets and other values that differ by client come from the EDW. They are never typed into 
code.
8.
Elapsed time: take the difference in minutes or seconds, then convert. DATEDIFF on hours or days counts 
boundaries crossed, not time elapsed.
9.
Jobs that read the EDW start from the EDW_DAILY_COMPLETE event, not from a clock time. The dataset 
refresh is called by the last load step.
10. Row-level security reads the SEC_ tables, which Data Governance maintains. Match on 
USERPRINCIPALNAME(). A user in two roles sees the rows of both.
11. Acceptance tests name the data, the expected result and the pass mark.
3. Doing the review

Log every finding in the review log, one row each, with the section and the BRD reference.

If the fix is clear from the BRD, the dictionary or these standards, the reviewer writes it into the design. 
Changes stay visible. SQL and DAX are corrected in full so that the developer can copy them.

If the fix needs a decision from the business, leave it open in the log and say who has to decide.

Answer the author's open items where the documents answer them.

Update the version number, document control and traceability table. A reviewed draft goes up by 0.1. 
Version 1.0 is set when the BI Manager signs.
4. Severity
Severity
Meaning
Blocker
Built as written, the report would show wrong numbers or show data to people who should not see it.
Major
A requirement or standard is not met, but the numbers shown would be right.
Basin & Range Logistics, Reno, NV. Internal.    Page 1

--- page 2 of 2 ---
BI design standards and review guide    v4
Severity
Meaning
Minor
Wording, labels, housekeeping. No effect on what gets built or on acceptance.
5. Outcome
Outcome
When
Approved
No findings, or minor ones only.
Approved with changes
Every Blocker and Major has its fix written into the design. Build can start on the new 
version.
Returned for rework
At least one Blocker or Major is still open. Build waits.
Basin & Range Logistics, Reno, NV. Internal.    Page 2
```

## BRD-0417\_Client\_SLA\_Scorecard\_v1.1\_approved.pdf

[Open the file](inputs/BRD-0417_Client_SLA_Scorecard_v1.1_approved.pdf) · PDF, 68 KB

```
--- page 1 of 2 ---
BRD-0417 Client SLA Scorecard    v1.1 APPROVED
BRD-0417 Client SLA Scorecard
Business requirements, version 1.1, approved September 4, 2026
Version
Date
Change
1.0
2026-08-12
First approved version
1.1
2026-09-04
Trend lengthened from 12 to 13 months (R-10). Late reason added to the missed item list 
(R-11). Month lock added (R-13). Site general managers and backup account managers 
added to access (R-14). Acceptance made exact (R-16). No change to the metric definitions.
Approved by
Role
Date
Christine Wheeler
Director of Client Services, business owner
2026-09-04
Frances Fox
Manager, Inventory Control
2026-09-03
Rosemary Dubois
Manager, Contract Administration
2026-09-04
Marilyn Gutierrez
Data Governance Lead
2026-09-04
Katherine Baker
BI Manager
2026-09-04
1. Background
Every client contract sets service levels for shipping, receiving and inventory. We send each client a scorecard 
after month end, and a miss below the credit floor can cost us a fee credit. The scorecards are built by hand 
today. We want the same scorecards, with the same numbers, produced from the warehouse data, and a daily 
view so that account managers see trouble before the month is over.
2. Who uses it

Account managers: their own clients, daily, and the final version to send out.

Site general managers: their own building, daily.

Client Services leadership and Contract Administration: every client, monthly.
3. Requirements
3.1 Metrics
Ref
Requirement
R-01
One scorecard per client per calendar month. Figures for each facility that serves the client, plus a client 
total.
R-02
On-time ship (OTS). Orders shipped on time divided by orders due. We count orders, not lines. An order 
belongs to the month of its ship-by date. It is on time when the whole order has left the building on or 
before the ship-by date, going by the clock at the facility. If it goes out in more than one shipment, the last 
one counts. An order that has not shipped, or still has a balance open at month-end close, is late.
R-03
Unit fill rate (UFR). Units shipped divided by units ordered, for the same orders as R-02. Where a line ships 
more than was ordered, count it only up to the quantity ordered.
R-04
Dock to stock (D2S). Receipts put away within the contract hours divided by receipts that arrived. The clock 
starts when the trailer is checked in at the dock and stops when the last unit is put away. Clock hours, nights 
and weekends included, measured to the minute. The hours allowed are in each contract. A receipt belongs 
to the month it arrived, facility time. A receipt not put away by month-end close counts as late.
R-05
Inventory accuracy (INV). 1 minus (units of difference divided by units on the system), from final cycle 
counts dated in the month. Overs and shorts each count as a difference. They do not cancel out.
Basin & Range Logistics, Reno, NV. Internal.    Page 1

--- page 2 of 2 ---
BRD-0417 Client SLA Scorecard    v1.1 APPROVED
Ref
Requirement
R-06
Leave out of OTS and UFR: cancelled orders, and orders the client had us hold (hold codes starting with C). 
Orders held for our own reasons stay in.
3.2 Targets and status
Ref
Requirement
R-07
Show the contract target and credit floor in force for the month being reported. Contract changes always 
start on the first of a month. Earlier months keep the target that applied then.
R-08
Status for each figure. Met: at or above target. Missed: below target, at or above the credit floor. Credit: 
below the credit floor. Show one decimal, but judge on the unrounded figure. The client total is judged 
against the same target.
3.3 Roll-ups and history
Ref
Requirement
R-09
Client totals and year-to-date figures are worked out from the underlying counts, not by averaging 
percentages. Year to date shows the actual only, with no target or status.
R-10
Trend of each metric over 13 months, the reporting month and the 12 before it, so the same month last 
year is on the chart.
R-11
From any OTS or D2S figure, open the list of missed orders or receipts behind it: order or receipt number, 
when it was due, when it actually finished (facility time), and the late reason entered by the site.
R-12
Daily: month-to-date figures ready by 07:00 Pacific, marked Preliminary. They cover orders with a ship-by 
date up to the day before, and receipts that are put away or past their contract hours. Monthly: final figures 
for the prior month ready by 08:00 Pacific on business day 2.
R-13
Once a month is final it does not change, even if source data or targets are corrected later. A restatement 
needs a request approved by Client Services. A restated month carries an "R" next to its name.
3.4 Access, presentation and acceptance
Ref
Requirement
R-14
Account managers see the clients assigned to them, as primary or backup, at every facility. Site general 
managers see every client at their own facility. Client Services leadership, Contract Administration and BI 
see everything.
R-15
Where a facility had no activity for a metric in the month, show "n/a" with no status. Not 0% and not 100%.
R-16
Acceptance: August 2026 for Alder & Finch Home (C1047) and Pinecrest Pet Supply (C1122). Counts match 
the manual scorecards exactly and percentages agree to one decimal.
R-17
One landscape letter page per client, exportable to PDF, with a page that explains the metrics in plain 
words.
4. Out of scope
Dollar value of SLA credits, carrier transit time after the trailer leaves us, returns processing.
Basin & Range Logistics, Reno, NV. Internal.    Page 2
```

## Client\_scorecards\_Aug2026\_manual.pdf

[Open the file](inputs/Client_scorecards_Aug2026_manual.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Basin & Range Logistics: Client SLA Scorecard
Alder & Finch Home (C1047)    August 2026    Final, issued September 2, 2026
Facility
Measure
Basis
Count
Result
Target
Credit floor
Status
CMH1 Groveport, OH
On-time ship
orders on time / orders due
293 / 297
98.7%
98.0%
96.0%
Met
Unit fill rate
units shipped / units ordered
8,967 / 9,004
99.6%
99.0%
98.0%
Met
Dock to stock
receipts within 24 h / receipts
36 / 39
92.3%
95.0%
90.0%
Missed
Inventory accuracy
units correct / units on system
17,289 / 17,324
99.8%
99.5%
99.0%
Met
RNO2 Sparks, NV
On-time ship
orders on time / orders due
407 / 418
97.4%
98.0%
96.0%
Missed
Unit fill rate
units shipped / units ordered
13,238 / 13,324
99.4%
99.0%
98.0%
Met
Dock to stock
receipts within 24 h / receipts
45 / 47
95.7%
95.0%
90.0%
Met
Inventory accuracy
units correct / units on system
24,919 / 24,996
99.7%
99.5%
99.0%
Met
Client total
On-time ship
orders on time / orders due
700 / 715
97.9%
98.0%
96.0%
Missed
Unit fill rate
units shipped / units ordered
22,205 / 22,328
99.4%
99.0%
98.0%
Met
Dock to stock
receipts within 24 h / receipts
81 / 86
94.2%
95.0%
90.0%
Missed
Inventory accuracy
units correct / units on system
42,208 / 42,320
99.7%
99.5%
99.0%
Met
Dates and times are facility time. Cancelled orders and orders on client hold are left out. Status is judged before rounding.
Prepared by Cheyenne Medina, Account Manager. Approved by Christine Wheeler, Director of Client Services.

--- page 2 of 2 ---
Basin & Range Logistics: Client SLA Scorecard
Pinecrest Pet Supply (C1122)    August 2026    Final, issued September 2, 2026
Facility
Measure
Basis
Count
Result
Target
Credit floor
Status
CMH1 Groveport, OH
On-time ship
orders on time / orders due
159 / 171
93.0%
96.0%
94.0%
Credit
Unit fill rate
units shipped / units ordered
6,157 / 6,266
98.3%
98.5%
97.5%
Missed
Dock to stock
receipts within 48 h / receipts
25 / 28
89.3%
92.0%
88.0%
Missed
Inventory accuracy
units correct / units on system
11,145 / 11,200
99.5%
99.7%
99.2%
Missed
RNO2 Sparks, NV
On-time ship
orders on time / orders due
246 / 254
96.9%
96.0%
94.0%
Met
Unit fill rate
units shipped / units ordered
8,711 / 8,861
98.3%
98.5%
97.5%
Missed
Dock to stock
receipts within 48 h / receipts
34 / 35
97.1%
92.0%
88.0%
Met
Inventory accuracy
units correct / units on system
17,157 / 17,208
99.7%
99.7%
99.2%
Met
Client total
On-time ship
orders on time / orders due
405 / 425
95.3%
96.0%
94.0%
Missed
Unit fill rate
units shipped / units ordered
14,868 / 15,127
98.3%
98.5%
97.5%
Missed
Dock to stock
receipts within 48 h / receipts
59 / 63
93.7%
92.0%
88.0%
Met
Inventory accuracy
units correct / units on system
28,302 / 28,408
99.6%
99.7%
99.2%
Missed
Dates and times are facility time. Cancelled orders and orders on client hold are left out. Status is judged before rounding.
Prepared by Cheyenne Medina, Account Manager. Approved by Christine Wheeler, Director of Client Services.
```

## EDW\_data\_dictionary\_SLA\_subset.xlsx

[Open the file](inputs/EDW_data_dictionary_SLA_subset.xlsx) · Excel workbook, 12 KB

**Sheet: About**

| EDW data dictionary |   |
|---|---|
| Subset | Tables behind TDD-0417 Client SLA Scorecard |
| Platform | Snowflake, database EDW\_PRD, schema EDW (read) and RPT (BI owned) |
| Owner | Abebe McCoy, Data Engineering |
| Exported | 2026-09-08 |
| Time stamps | Every column ending \_TS is TIMESTAMP\_NTZ in UTC. Columns ending \_DT are plain dates in the calendar of the facility. |
| Load times | Typical completion, Pacific time, last 60 days. The scheduler posts EDW\_DAILY\_COMPLETE once all tables below are in, usually 05:45 and no later than 06:05. |

**Sheet: Tables**

| TABLE\_NAME | GRAIN | PRIMARY\_KEY | HISTORY | ROWS (approx.) | LOAD | TYPICAL\_COMPLETE\_PT | NOTES |
|---|---|---|---|---|---|---|---|
| DIM\_CLIENT | One row per client | CLIENT\_ID | Type 1 (current only) | 212 | Daily | 03:30 | Includes inactive clients |
| DIM\_FACILITY | One row per facility | FACILITY\_CD | Type 1 (current only) | 14 | Daily | 03:30 | TZ\_NAME is an IANA name, usable in CONVERT\_TIMEZONE |
| DIM\_CLIENT\_SLA | One row per client, metric and effective period | CLIENT\_ID, METRIC\_CD, EFF\_FROM\_DT | Effective-dated; periods do not overlap | 1436 | Daily | 03:35 | Keyed from signed contracts and amendments by Contract Administration (R. Dubois). Future-dated rows are loaded as soon as an amendment is signed. |
| FACT\_ORDER\_HDR | One row per order | ORDER\_ID | Current state of the order | 74200000 | Daily, incremental | 04:40 |   |
| FACT\_ORDER\_LINE | One row per order line | ORDER\_ID, LINE\_NBR | Current state of the line | 171000000 | Daily, incremental | 04:50 |   |
| FACT\_SHIPMENT | One row per shipment (one trailer or parcel manifest entry) | SHIPMENT\_ID | Insert only; voids are flagged, not removed | 78900000 | Daily, incremental | 05:15 | An order can have more than one shipment |
| FACT\_RECEIPT | One row per inbound receipt | RECEIPT\_ID | Current state of the receipt | 1930000 | Daily, incremental | 05:05 |   |
| FACT\_CYCLE\_COUNT | One row per count of one location and SKU | COUNT\_ID | Insert only; recounts get a new COUNT\_ID | 12400000 | Daily, incremental | 05:40 | Last table in. Month-end adjustments post on the evening of business day 1. |
| SEC\_USER\_CLIENT | One row per user and client | USER\_EMAIL, CLIENT\_ID | Current only | 688 | Daily | 03:40 | Maintained by Data Governance (M. Gutierrez) |
| SEC\_USER\_FACILITY | One row per user and facility | USER\_EMAIL, FACILITY\_CD | Current only | 61 | Daily | 03:40 | Maintained by Data Governance (M. Gutierrez) |

**Sheet: Columns**

| TABLE\_NAME | COLUMN\_NAME | DATA\_TYPE | NULLABLE | DESCRIPTION |
|---|---|---|---|---|
| DIM\_CLIENT | CLIENT\_ID | VARCHAR(8) | N | Client number, C + 4 digits |
| DIM\_CLIENT | CLIENT\_NAME | VARCHAR(80) | N | Trading name |
| DIM\_CLIENT | ACCT\_MGR\_EMAIL | VARCHAR(120) | Y | Primary account manager only. Backups are in SEC\_USER\_CLIENT. |
| DIM\_CLIENT | ACTIVE\_FLG | CHAR(1) | N | Y/N |
| DIM\_FACILITY | FACILITY\_CD | VARCHAR(6) | N | Site code |
| DIM\_FACILITY | FACILITY\_NAME | VARCHAR(60) | N | Site name |
| DIM\_FACILITY | STATE\_CD | CHAR(2) | N | State |
| DIM\_FACILITY | TZ\_NAME | VARCHAR(40) | N | IANA time zone of the site |
| DIM\_FACILITY | ACTIVE\_FLG | CHAR(1) | N | Y/N |
| DIM\_CLIENT\_SLA | CLIENT\_ID | VARCHAR(8) | N | Client number |
| DIM\_CLIENT\_SLA | METRIC\_CD | CHAR(3) | N | See Codes |
| DIM\_CLIENT\_SLA | TARGET\_PCT | NUMBER(5,2) | N | Contract target in percentage points, e.g. 98.00 |
| DIM\_CLIENT\_SLA | CREDIT\_FLOOR\_PCT | NUMBER(5,2) | N | Below this the contract credit clause applies. Percentage points, e.g. 96.00 |
| DIM\_CLIENT\_SLA | SLA\_HOURS | NUMBER(3,0) | Y | Contract hours allowed. D2S rows only; null for the rest. |
| DIM\_CLIENT\_SLA | EFF\_FROM\_DT | DATE | N | First day the row is in force (always the first of a month) |
| DIM\_CLIENT\_SLA | EFF\_TO\_DT | DATE | N | Last day the row is in force, inclusive. 9999-12-31 if open. |
| DIM\_CLIENT\_SLA | CONTRACT\_REF | VARCHAR(40) | Y | Contract schedule, amendment or letter |
| FACT\_ORDER\_HDR | ORDER\_ID | NUMBER(10,0) | N | WMS order number |
| FACT\_ORDER\_HDR | CLIENT\_ID | VARCHAR(8) | N | Client number |
| FACT\_ORDER\_HDR | FACILITY\_CD | VARCHAR(6) | N | Shipping site |
| FACT\_ORDER\_HDR | CLIENT\_PO\_NBR | VARCHAR(30) | Y | Client order or PO reference |
| FACT\_ORDER\_HDR | RELEASE\_TS | TIMESTAMP\_NTZ | N | Order released to the floor (UTC) |
| FACT\_ORDER\_HDR | SHIP\_BY\_DT | DATE | N | Date the order is due to leave, facility calendar. WMS sets it from the client cut-off time and working calendar. |
| FACT\_ORDER\_HDR | ORDER\_STATUS\_CD | CHAR(2) | N | Current status, see Codes |
| FACT\_ORDER\_HDR | HOLD\_CD | CHAR(2) | Y | Last hold placed on the order, null if never held. See Codes. |
| FACT\_ORDER\_HDR | LATE\_REASON\_CD | CHAR(2) | Y | Entered by the site when an order misses its ship-by date. See Codes. |
| FACT\_ORDER\_LINE | ORDER\_ID | NUMBER(10,0) | N | WMS order number |
| FACT\_ORDER\_LINE | LINE\_NBR | NUMBER(5,0) | N | Line within the order |
| FACT\_ORDER\_LINE | SKU | VARCHAR(40) | N | Client item number |
| FACT\_ORDER\_LINE | ORDERED\_QTY | NUMBER(9,0) | N | Units ordered |
| FACT\_ORDER\_LINE | SHIPPED\_QTY | NUMBER(9,0) | N | Units shipped to date, 0 until shipped. Can exceed ORDERED\_QTY on full-case rounding. |
| FACT\_SHIPMENT | SHIPMENT\_ID | NUMBER(10,0) | N | Shipment number |
| FACT\_SHIPMENT | ORDER\_ID | NUMBER(10,0) | N | WMS order number |
| FACT\_SHIPMENT | CARRIER\_SCAC | CHAR(4) | N | Carrier code |
| FACT\_SHIPMENT | CARTON\_CNT | NUMBER(5,0) | N | Cartons or pallets on the shipment |
| FACT\_SHIPMENT | SHIP\_CONFIRM\_TS | TIMESTAMP\_NTZ | N | Trailer closed and shipment confirmed (UTC) |
| FACT\_SHIPMENT | VOID\_FLG | CHAR(1) | N | Y if the shipment was voided and relabeled |
| FACT\_RECEIPT | RECEIPT\_ID | NUMBER(10,0) | N | Receipt number |
| FACT\_RECEIPT | CLIENT\_ID | VARCHAR(8) | N | Client number |
| FACT\_RECEIPT | FACILITY\_CD | VARCHAR(6) | N | Receiving site |
| FACT\_RECEIPT | ASN\_NBR | VARCHAR(20) | Y | Advance ship notice |
| FACT\_RECEIPT | ASN\_CREATE\_TS | TIMESTAMP\_NTZ | Y | ASN received from the client (UTC) |
| FACT\_RECEIPT | DOCK\_ARRIVAL\_TS | TIMESTAMP\_NTZ | N | Trailer checked in at the dock door (UTC) |
| FACT\_RECEIPT | UNLOAD\_COMPLETE\_TS | TIMESTAMP\_NTZ | Y | Trailer empty (UTC) |
| FACT\_RECEIPT | PUTAWAY\_COMPLETE\_TS | TIMESTAMP\_NTZ | Y | Last unit of the receipt put away (UTC). Null while open. |
| FACT\_RECEIPT | RECEIVED\_UNITS | NUMBER(9,0) | N | Units received |
| FACT\_RECEIPT | DELAY\_REASON\_CD | CHAR(2) | Y | Entered by the site when a receipt runs over its contract hours. See Codes. |
| FACT\_CYCLE\_COUNT | COUNT\_ID | NUMBER(10,0) | N | Count number |
| FACT\_CYCLE\_COUNT | CLIENT\_ID | VARCHAR(8) | N | Client number |
| FACT\_CYCLE\_COUNT | FACILITY\_CD | VARCHAR(6) | N | Site |
| FACT\_CYCLE\_COUNT | LOCATION\_ID | VARCHAR(12) | N | Bin location |
| FACT\_CYCLE\_COUNT | SKU | VARCHAR(40) | N | Client item number |
| FACT\_CYCLE\_COUNT | COUNT\_DT | DATE | N | Date counted, facility calendar |
| FACT\_CYCLE\_COUNT | SYSTEM\_QTY | NUMBER(9,0) | N | Units on the system when counted |
| FACT\_CYCLE\_COUNT | COUNTED\_QTY | NUMBER(9,0) | N | Units found |
| FACT\_CYCLE\_COUNT | VARIANCE\_QTY | NUMBER(9,0) | N | COUNTED\_QTY minus SYSTEM\_QTY, signed |
| FACT\_CYCLE\_COUNT | COUNT\_STATUS\_CD | CHAR(1) | N | See Codes |
| SEC\_USER\_CLIENT | USER\_EMAIL | VARCHAR(120) | N | Sign-in address, lower case |
| SEC\_USER\_CLIENT | CLIENT\_ID | VARCHAR(8) | N | Client the user may see |

… (3 more rows in the original file)

**Sheet: Codes**

| COLUMN\_NAME | CODE | MEANING |
|---|---|---|
| METRIC\_CD | OTS | On-time ship |
| METRIC\_CD | UFR | Unit fill rate |
| METRIC\_CD | D2S | Dock to stock |
| METRIC\_CD | INV | Inventory accuracy |
| ORDER\_STATUS\_CD | 10 | Released |
| ORDER\_STATUS\_CD | 40 | Picking |
| ORDER\_STATUS\_CD | 70 | Packed |
| ORDER\_STATUS\_CD | 85 | Partly shipped, balance still open |
| ORDER\_STATUS\_CD | 90 | Shipped and closed (includes orders closed short) |
| ORDER\_STATUS\_CD | 99 | Cancelled |
| HOLD\_CD | C1 | Client asked us to hold |
| HOLD\_CD | C2 | Client credit hold |
| HOLD\_CD | C3 | Address or routing query with client |
| HOLD\_CD | W1 | Warehouse: stock discrepancy |
| HOLD\_CD | W2 | Warehouse: labor or capacity |
| HOLD\_CD | W3 | Warehouse: waiting on carrier |
| LATE\_REASON\_CD | L1 | Carrier did not collect |
| LATE\_REASON\_CD | L2 | Pick or pack backlog |
| LATE\_REASON\_CD | L3 | Stock not found or short |
| LATE\_REASON\_CD | L4 | System or label outage |
| DELAY\_REASON\_CD | R1 | Dock or labor congestion |
| DELAY\_REASON\_CD | R2 | ASN did not match freight |
| DELAY\_REASON\_CD | R3 | No putaway location |
| COUNT\_STATUS\_CD | F | Final |
| COUNT\_STATUS\_CD | R | Recount ordered, replaced by a later count |
| COUNT\_STATUS\_CD | V | Void |

## EDW\_extract\_Aug2026\_C1047\_C1122.xlsx

[Open the file](inputs/EDW_extract_Aug2026_C1047_C1122.xlsx) · Excel workbook, 240 KB

**Sheet: About**

| EDW extract |   |
|---|---|
| Prepared by | Abebe McCoy, Data Engineering |
| Pulled | 2026-09-02 05:45 PT, right after the EDW\_DAILY\_COMPLETE event (August close position) |
| Clients | C1047 Alder &amp; Finch Home; C1122 Pinecrest Pet Supply |
| Facilities used | RNO2, CMH1 (the only two sites these clients ship from) |
| Window | Orders with a ship-by date 2026-07-30 to 2026-09-01; receipts arriving 2026-07-30 to 2026-09-01; cycle counts dated August 2026. Every order line and shipment belonging to those orders is included. |
| Time stamps | As stored in EDW. No conversion applied. See the data dictionary for what each column holds. |
| Columns | Only the columns the SLA scorecard uses. The SEC\_ tables are left out (staff names). |
| Rows | DIM\_CLIENT 2; DIM\_FACILITY 14; DIM\_CLIENT\_SLA 11; FACT\_ORDER\_HDR 1,289; FACT\_ORDER\_LINE 3,097; FACT\_SHIPMENT 1,357; FACT\_RECEIPT 161; FACT\_CYCLE\_COUNT 849 |

**Sheet: DIM\_CLIENT**

| CLIENT\_ID | CLIENT\_NAME | ACCT\_MGR\_EMAIL | ACTIVE\_FLG |
|---|---|---|---|
| C1047 | Alder &amp; Finch Home | cmedina@basinrangelogistics.com | Y |
| C1122 | Pinecrest Pet Supply | cmedina@basinrangelogistics.com | Y |

**Sheet: DIM\_FACILITY**

| FACILITY\_CD | FACILITY\_NAME | STATE\_CD | TZ\_NAME | ACTIVE\_FLG |
|---|---|---|---|---|
| RNO1 | Reno Stead | NV | America/Los\_Angeles | Y |
| RNO2 | Sparks / USA Parkway | NV | America/Los\_Angeles | Y |
| RNO3 | Fernley | NV | America/Los\_Angeles | Y |
| LAS1 | North Las Vegas | NV | America/Los\_Angeles | Y |
| SCK1 | Stockton | CA | America/Los\_Angeles | Y |
| ONT1 | Redlands | CA | America/Los\_Angeles | Y |
| PHX1 | Goodyear | AZ | America/Phoenix | Y |
| SLC1 | West Valley City | UT | America/Denver | Y |
| DFW1 | Grand Prairie | TX | America/Chicago | Y |
| DFW2 | Alliance | TX | America/Chicago | Y |
| MEM1 | Olive Branch | MS | America/Chicago | Y |
| CMH1 | Groveport | OH | America/New\_York | Y |
| ABE1 | Breinigsville | PA | America/New\_York | Y |
| SAC1 | West Sacramento (closed 3/2025) | CA | America/Los\_Angeles | N |

**Sheet: DIM\_CLIENT\_SLA**

| CLIENT\_ID | METRIC\_CD | TARGET\_PCT | CREDIT\_FLOOR\_PCT | SLA\_HOURS | EFF\_FROM\_DT | EFF\_TO\_DT | CONTRACT\_REF |
|---|---|---|---|---|---|---|---|
| C1047 | OTS | 97 | 95 |   | 2024-07-01 | 2026-07-31 | MSA-1047 Sch B |
| C1047 | OTS | 98 | 96 |   | 2026-08-01 | 9999-12-31 | MSA-1047 Amd 3 |
| C1047 | UFR | 99 | 98 |   | 2024-07-01 | 9999-12-31 | MSA-1047 Sch B |
| C1047 | D2S | 95 | 90 | 24 | 2024-07-01 | 9999-12-31 | MSA-1047 Sch B |
| C1047 | INV | 99.5 | 99 |   | 2024-07-01 | 9999-12-31 | MSA-1047 Sch B |
| C1122 | OTS | 96 | 94 |   | 2025-02-01 | 9999-12-31 | MSA-1122 Sch C |
| C1122 | UFR | 98.5 | 97.5 |   | 2025-02-01 | 9999-12-31 | MSA-1122 Sch C |
| C1122 | D2S | 92 | 88 | 48 | 2025-02-01 | 2026-09-30 | MSA-1122 Sch C |
| C1122 | D2S | 95 | 90 | 36 | 2026-10-01 | 9999-12-31 | MSA-1122 Amd 1 |
| C1122 | INV | 99.5 | 99 |   | 2025-02-01 | 2025-12-31 | MSA-1122 Sch C |
| C1122 | INV | 99.7 | 99.2 |   | 2026-01-01 | 9999-12-31 | MSA-1122 LOA 2025-11 |

**Sheet: FACT\_ORDER\_HDR**

| ORDER\_ID | CLIENT\_ID | FACILITY\_CD | CLIENT\_PO\_NBR | RELEASE\_TS | SHIP\_BY\_DT | ORDER\_STATUS\_CD | HOLD\_CD | LATE\_REASON\_CD |
|---|---|---|---|---|---|---|---|---|
| 84510233 | C1047 | RNO2 | AF485515 | 2026-07-29 22:43 | 2026-07-30 | 90 |   | L2 |
| 84510240 | C1047 | RNO2 | AF486082 | 2026-07-30 17:28 | 2026-07-30 | 90 |   | L1 |
| 84510249 | C1047 | RNO2 | AF484256 | 2026-07-30 01:02 | 2026-07-30 | 90 |   |   |
| 84510251 | C1047 | RNO2 | AF428029 | 2026-07-29 21:59 | 2026-07-30 | 90 |   |   |
| 84510252 | C1047 | RNO2 | AF400405 | 2026-07-30 19:18 | 2026-07-30 | 90 |   |   |
| 84510253 | C1047 | RNO2 | AF419601 | 2026-07-29 22:04 | 2026-07-30 | 90 |   |   |
| 84510257 | C1047 | RNO2 | AF414076 | 2026-07-30 00:29 | 2026-07-30 | 90 |   |   |
| 84510259 | C1047 | RNO2 | AF435288 | 2026-07-30 19:53 | 2026-07-30 | 90 |   |   |
| 84510265 | C1047 | RNO2 | AF408114 | 2026-07-31 01:13 | 2026-07-31 | 90 |   | L1 |
| 84510268 | C1047 | RNO2 | AF490944 | 2026-07-30 23:03 | 2026-07-31 | 90 |   | L4 |
| 84510274 | C1047 | RNO2 | AF428903 | 2026-07-31 00:44 | 2026-07-31 | 90 |   | L4 |
| 84510275 | C1047 | RNO2 | AF460530 | 2026-07-31 18:06 | 2026-07-31 | 90 |   | L2 |
| 84510284 | C1047 | RNO2 | AF412363 | 2026-07-31 00:12 | 2026-07-31 | 90 |   |   |
| 84510286 | C1047 | RNO2 | AF465238 | 2026-07-31 13:41 | 2026-07-31 | 90 |   |   |
| 84510294 | C1047 | RNO2 | AF426475 | 2026-07-30 21:11 | 2026-07-31 | 90 |   |   |
| 84510303 | C1047 | RNO2 | AF498373 | 2026-08-01 01:54 | 2026-08-03 | 90 |   |   |
| 84510310 | C1047 | RNO2 | AF418196 | 2026-08-03 14:41 | 2026-08-03 | 90 |   |   |
| 84510317 | C1047 | RNO2 | AF448311 | 2026-08-03 16:57 | 2026-08-03 | 90 |   |   |
| 84510319 | C1047 | RNO2 | AF494935 | 2026-08-01 01:18 | 2026-08-03 | 90 |   |   |
| 84510322 | C1047 | RNO2 | AF490336 | 2026-07-31 23:11 | 2026-08-03 | 90 |   |   |
| 84510329 | C1047 | RNO2 | AF477734 | 2026-08-01 01:36 | 2026-08-03 | 90 |   |   |
| 84510334 | C1047 | RNO2 | AF452435 | 2026-07-31 21:13 | 2026-08-03 | 90 |   |   |
| 84510343 | C1047 | RNO2 | AF418003 | 2026-07-31 22:06 | 2026-08-03 | 90 |   |   |
| 84510346 | C1047 | RNO2 | AF465899 | 2026-08-03 17:56 | 2026-08-03 | 90 |   |   |
| 84510349 | C1047 | RNO2 | AF404392 | 2026-07-31 21:39 | 2026-08-03 | 90 |   |   |
| 84510356 | C1047 | RNO2 | AF470263 | 2026-08-03 13:38 | 2026-08-03 | 90 |   |   |
| 84510362 | C1047 | RNO2 | AF423601 | 2026-07-31 21:34 | 2026-08-03 | 90 |   | L2 |
| 84510364 | C1047 | RNO2 | AF452031 | 2026-08-03 14:46 | 2026-08-03 | 90 |   |   |
| 84510368 | C1047 | RNO2 | AF499847 | 2026-08-03 15:14 | 2026-08-03 | 90 |   |   |
| 84510370 | C1047 | RNO2 | AF485113 | 2026-08-03 15:25 | 2026-08-03 | 90 |   |   |
| 84510377 | C1047 | RNO2 | AF491000 | 2026-08-01 01:03 | 2026-08-03 | 90 |   |   |
| 84510381 | C1047 | RNO2 | AF423744 | 2026-08-03 19:43 | 2026-08-03 | 90 |   |   |
| 84510385 | C1047 | RNO2 | AF498857 | 2026-07-31 22:33 | 2026-08-03 | 90 |   |   |
| 84510391 | C1047 | RNO2 | AF415987 | 2026-08-03 15:24 | 2026-08-03 | 90 | C1 |   |
| 84510397 | C1047 | RNO2 | AF440416 | 2026-07-31 21:17 | 2026-08-03 | 90 | C3 |   |
| 84510399 | C1047 | RNO2 | AF437802 | 2026-08-04 01:08 | 2026-08-04 | 90 |   |   |
| 84510400 | C1047 | RNO2 | AF463744 | 2026-08-04 00:31 | 2026-08-04 | 90 |   |   |
| 84510404 | C1047 | RNO2 | AF499078 | 2026-08-04 14:35 | 2026-08-04 | 90 |   |   |
| 84510413 | C1047 | RNO2 | AF411644 | 2026-08-04 01:00 | 2026-08-04 | 90 |   |   |
| 84510422 | C1047 | RNO2 | AF477795 | 2026-08-04 01:28 | 2026-08-04 | 90 |   |   |
| 84510424 | C1047 | RNO2 | AF474501 | 2026-08-04 19:18 | 2026-08-04 | 90 |   |   |
| 84510432 | C1047 | RNO2 | AF412967 | 2026-08-04 01:01 | 2026-08-04 | 90 |   |   |
| 84510441 | C1047 | RNO2 | AF453041 | 2026-08-04 16:23 | 2026-08-04 | 90 |   |   |
| 84510446 | C1047 | RNO2 | AF439267 | 2026-08-04 15:45 | 2026-08-04 | 90 |   |   |
| 84510449 | C1047 | RNO2 | AF452832 | 2026-08-04 17:38 | 2026-08-04 | 90 |   |   |
| 84510451 | C1047 | RNO2 | AF489041 | 2026-08-04 19:19 | 2026-08-04 | 90 |   |   |
| 84510453 | C1047 | RNO2 | AF470958 | 2026-08-04 19:14 | 2026-08-04 | 90 |   |   |
| 84510454 | C1047 | RNO2 | AF446126 | 2026-08-04 15:29 | 2026-08-04 | 90 |   |   |
| 84510456 | C1047 | RNO2 | AF488702 | 2026-08-04 16:22 | 2026-08-04 | 90 |   |   |
| 84510464 | C1047 | RNO2 | AF429695 | 2026-08-04 01:12 | 2026-08-04 | 90 |   |   |
| 84510471 | C1047 | RNO2 | AF494764 | 2026-08-04 15:15 | 2026-08-04 | 90 |   |   |
| 84510475 | C1047 | RNO2 | AF477861 | 2026-08-03 21:11 | 2026-08-04 | 90 |   |   |
| 84510477 | C1047 | RNO2 | AF427507 | 2026-08-04 19:36 | 2026-08-04 | 90 |   |   |
| 84510483 | C1047 | RNO2 | AF448579 | 2026-08-03 21:00 | 2026-08-04 | 90 |   |   |
| 84510488 | C1047 | RNO2 | AF459887 | 2026-08-04 14:35 | 2026-08-04 | 90 |   |   |
| 84510495 | C1047 | RNO2 | AF480403 | 2026-08-04 15:34 | 2026-08-04 | 90 |   |   |
| 84510502 | C1047 | RNO2 | AF466661 | 2026-08-03 22:44 | 2026-08-04 | 90 |   |   |
| 84510507 | C1047 | RNO2 | AF491496 | 2026-08-04 13:22 | 2026-08-04 | 90 |   |   |
| 84510512 | C1047 | RNO2 | AF452295 | 2026-08-05 18:06 | 2026-08-05 | 90 |   |   |

… (1,230 more rows in the original file)

**Sheet: FACT\_ORDER\_LINE**

| ORDER\_ID | LINE\_NBR | SKU | ORDERED\_QTY | SHIPPED\_QTY |
|---|---|---|---|---|
| 84510233 | 1 | AF-90769 | 2 | 2 |
| 84510240 | 1 | AF-40012 | 2 | 2 |
| 84510249 | 1 | AF-15287 | 12 | 12 |
| 84510249 | 2 | AF-92535 | 12 | 12 |
| 84510251 | 1 | AF-15676 | 48 | 48 |
| 84510251 | 2 | AF-59153 | 12 | 12 |
| 84510252 | 1 | AF-70872 | 12 | 12 |
| 84510252 | 2 | AF-16270 | 2 | 2 |
| 84510253 | 1 | AF-89302 | 6 | 6 |
| 84510253 | 2 | AF-72710 | 2 | 2 |
| 84510257 | 1 | AF-77492 | 3 | 3 |
| 84510257 | 2 | AF-33376 | 12 | 12 |
| 84510257 | 3 | AF-88341 | 48 | 48 |
| 84510259 | 1 | AF-15347 | 12 | 12 |
| 84510259 | 2 | AF-94187 | 12 | 12 |
| 84510259 | 3 | AF-63902 | 12 | 12 |
| 84510265 | 1 | AF-57146 | 3 | 3 |
| 84510265 | 2 | AF-13672 | 2 | 2 |
| 84510268 | 1 | AF-35784 | 1 | 1 |
| 84510268 | 2 | AF-73699 | 2 | 2 |
| 84510268 | 3 | AF-13309 | 2 | 2 |
| 84510274 | 1 | AF-64806 | 1 | 1 |
| 84510275 | 1 | AF-55698 | 24 | 24 |
| 84510275 | 2 | AF-56037 | 24 | 24 |
| 84510284 | 1 | AF-90769 | 12 | 12 |
| 84510286 | 1 | AF-70225 | 1 | 1 |
| 84510286 | 2 | AF-94187 | 2 | 2 |
| 84510286 | 3 | AF-13672 | 12 | 12 |
| 84510286 | 4 | AF-88679 | 48 | 48 |
| 84510286 | 5 | AF-58596 | 6 | 6 |
| 84510294 | 1 | AF-46404 | 36 | 36 |
| 84510294 | 2 | AF-15287 | 36 | 36 |
| 84510294 | 3 | AF-33527 | 48 | 48 |
| 84510294 | 4 | AF-36202 | 4 | 4 |
| 84510303 | 1 | AF-83144 | 1 | 1 |
| 84510303 | 2 | AF-80088 | 2 | 2 |
| 84510303 | 3 | AF-90769 | 4 | 4 |
| 84510310 | 1 | AF-94257 | 4 | 4 |
| 84510317 | 1 | AF-86380 | 24 | 24 |
| 84510319 | 1 | AF-39964 | 24 | 24 |
| 84510319 | 2 | AF-58596 | 24 | 24 |
| 84510322 | 1 | AF-58596 | 6 | 6 |
| 84510322 | 2 | AF-75691 | 12 | 12 |
| 84510322 | 3 | AF-58685 | 1 | 1 |
| 84510322 | 4 | AF-13309 | 24 | 24 |
| 84510322 | 5 | AF-45985 | 48 | 48 |
| 84510329 | 1 | AF-33056 | 12 | 12 |
| 84510329 | 2 | AF-63902 | 36 | 36 |
| 84510329 | 3 | AF-13672 | 12 | 12 |
| 84510329 | 4 | AF-63433 | 48 | 48 |
| 84510334 | 1 | AF-31948 | 4 | 4 |
| 84510334 | 2 | AF-25267 | 3 | 3 |
| 84510334 | 3 | AF-67963 | 6 | 6 |
| 84510343 | 1 | AF-74828 | 6 | 6 |
| 84510346 | 1 | AF-80042 | 48 | 48 |
| 84510346 | 2 | AF-38009 | 12 | 12 |
| 84510349 | 1 | AF-24883 | 36 | 36 |
| 84510349 | 2 | AF-31419 | 6 | 6 |
| 84510349 | 3 | AF-49476 | 6 | 6 |

… (3,038 more rows in the original file)

**Sheet: FACT\_SHIPMENT**

| SHIPMENT\_ID | ORDER\_ID | CARRIER\_SCAC | CARTON\_CNT | SHIP\_CONFIRM\_TS | VOID\_FLG |
|---|---|---|---|---|---|
| 55201871 | 84510233 | XPOL | 2 | 2026-07-31 22:56 | N |
| 55201877 | 84510240 | FXFE | 6 | 2026-07-31 21:23 | N |
| 55201880 | 84510249 | XPOL | 6 | 2026-07-31 03:02 | N |
| 55201886 | 84510251 | FXFE | 3 | 2026-07-30 23:17 | N |
| 55201887 | 84510252 | XPOL | 3 | 2026-07-31 03:24 | N |
| 55201888 | 84510253 | UPSN | 2 | 2026-07-30 22:55 | N |
| 55201893 | 84510257 | FDEG | 2 | 2026-07-30 23:35 | N |
| 55201895 | 84510259 | FXFE | 2 | 2026-07-31 00:47 | N |
| 55201897 | 84510265 | ODFL | 3 | 2026-08-05 00:43 | N |
| 55201903 | 84510268 | SAIA | 4 | 2026-08-04 00:15 | N |
| 55201910 | 84510274 | ODFL | 3 | 2026-08-04 02:11 | N |
| 55201916 | 84510275 | SAIA | 3 | 2026-08-03 22:27 | N |
| 55201918 | 84510284 | XPOL | 4 | 2026-07-31 03:28 | N |
| 55201924 | 84510286 | ODFL | 7 | 2026-07-31 22:35 | N |
| 55201930 | 84510294 | SAIA | 5 | 2026-08-01 00:33 | N |
| 55201934 | 84510303 | FDEG | 1 | 2026-08-04 03:08 | N |
| 55201938 | 84510310 | UPSN | 6 | 2026-08-04 01:32 | N |
| 55201942 | 84510317 | ODFL | 3 | 2026-08-03 22:41 | N |
| 55201948 | 84510319 | UPSN | 8 | 2026-08-03 20:03 | N |
| 55201955 | 84510322 | FDEG | 3 | 2026-08-04 00:33 | N |
| 55201959 | 84510329 | SAIA | 7 | 2026-08-04 00:41 | N |
| 55201966 | 84510334 | UPSN | 9 | 2026-08-03 23:42 | N |
| 55201971 | 84510343 | SAIA | 2 | 2026-08-03 23:04 | N |
| 55201972 | 84510346 | UPSN | 7 | 2026-08-03 22:47 | N |
| 55201976 | 84510349 | UPSN | 4 | 2026-08-03 21:55 | N |
| 55201982 | 84510356 | SAIA | 8 | 2026-08-03 23:46 | N |
| 55201989 | 84510362 | FXFE | 1 | 2026-08-05 00:17 | N |
| 55201992 | 84510364 | UPSN | 3 | 2026-08-04 02:14 | N |
| 55201996 | 84510368 | ODFL | 7 | 2026-08-04 01:34 | N |
| 55202003 | 84510370 | FDEG | 7 | 2026-08-04 01:33 | N |
| 55202009 | 84510377 | ODFL | 8 | 2026-08-04 00:57 | N |
| 55202016 | 84510381 | XPOL | 6 | 2026-08-03 23:03 | N |
| 55202020 | 84510381 | FDEG | 8 | 2026-08-04 00:16 | N |
| 55202027 | 84510385 | ODFL | 8 | 2026-08-03 21:48 | N |
| 55202029 | 84510391 | UPSN | 5 | 2026-08-05 22:18 | N |
| 55202036 | 84510397 | XPOL | 8 | 2026-08-05 01:39 | N |
| 55202040 | 84510399 | ODFL | 8 | 2026-08-05 00:24 | N |
| 55202044 | 84510400 | FDEG | 6 | 2026-08-04 21:28 | N |
| 55202051 | 84510400 | XPOL | 6 | 2026-08-04 22:42 | N |
| 55202057 | 84510404 | FDEG | 7 | 2026-08-04 23:04 | N |
| 55202059 | 84510413 | ODFL | 6 | 2026-08-04 18:44 | N |
| 55202061 | 84510422 | SAIA | 8 | 2026-08-05 02:39 | N |
| 55202068 | 84510424 | FDEG | 6 | 2026-08-05 04:43 | N |
| 55202075 | 84510432 | FXFE | 3 | 2026-08-04 22:31 | N |
| 55202080 | 84510432 | XPOL | 2 | 2026-08-04 23:29 | N |
| 55202084 | 84510441 | FXFE | 5 | 2026-08-04 22:08 | N |
| 55202089 | 84510446 | UPSN | 4 | 2026-08-05 04:37 | N |
| 55202094 | 84510449 | XPOL | 3 | 2026-08-05 02:38 | N |
| 55202096 | 84510451 | FDEG | 7 | 2026-08-05 04:30 | N |
| 55202100 | 84510453 | ODFL | 3 | 2026-08-05 00:42 | N |
| 55202106 | 84510454 | FXFE | 5 | 2026-08-05 03:21 | N |
| 55202111 | 84510456 | FDEG | 6 | 2026-08-05 02:09 | N |
| 55202118 | 84510464 | SAIA | 4 | 2026-08-04 22:28 | N |
| 55202121 | 84510464 | ODFL | 8 | 2026-08-05 01:45 | N |
| 55202123 | 84510471 | SAIA | 4 | 2026-08-05 01:19 | N |
| 55202128 | 84510475 | SAIA | 6 | 2026-08-04 22:23 | N |
| 55202132 | 84510475 | SAIA | 8 | 2026-08-04 23:57 | N |
| 55202138 | 84510477 | XPOL | 5 | 2026-08-05 02:28 | N |
| 55202145 | 84510483 | UPSN | 5 | 2026-08-03 22:39 | N |

… (1,298 more rows in the original file)

**Sheet: FACT\_RECEIPT**

| RECEIPT\_ID | CLIENT\_ID | FACILITY\_CD | ASN\_NBR | ASN\_CREATE\_TS | DOCK\_ARRIVAL\_TS | UNLOAD\_COMPLETE\_TS | PUTAWAY\_COMPLETE\_TS | RECEIVED\_UNITS | DELAY\_REASON\_CD |
|---|---|---|---|---|---|---|---|---|---|
| 7704113 | C1047 | RNO2 | ASN7181418 | 2026-07-26 20:28 | 2026-07-30 19:04 | 2026-07-30 21:30 | 2026-07-31 08:00 | 2843 |   |
| 7704117 | C1047 | RNO2 | ASN2255606 | 2026-07-27 20:33 | 2026-08-01 05:17 | 2026-08-01 08:49 | 2026-08-02 04:23 | 2570 |   |
| 7704121 | C1047 | RNO2 | ASN4987517 | 2026-07-30 | 2026-08-01 21:58 | 2026-08-02 02:46 | 2026-08-02 16:26 | 743 |   |
| 7704127 | C1047 | RNO2 | ASN1260644 | 2026-08-01 06:08 | 2026-08-03 14:01 | 2026-08-03 16:54 | 2026-08-03 20:53 | 4120 |   |
| 7704128 | C1047 | RNO2 | ASN4911540 | 2026-08-02 21:09 | 2026-08-03 23:13 | 2026-08-04 00:08 | 2026-08-04 20:01 | 282 |   |
| 7704131 | C1047 | RNO2 | ASN9293591 | 2026-07-29 10:45 | 2026-08-03 15:33 | 2026-08-03 18:03 | 2026-08-03 21:39 | 2146 |   |
| 7704132 | C1047 | RNO2 | ASN5718603 | 2026-08-03 01:26 | 2026-08-04 18:45 | 2026-08-05 00:06 | 2026-08-05 07:36 | 2772 |   |
| 7704135 | C1047 | RNO2 | ASN4525426 | 2026-08-03 02:55 | 2026-08-05 12:02 | 2026-08-05 16:06 | 2026-08-06 11:17 | 315 |   |
| 7704137 | C1047 | RNO2 | ASN4305311 | 2026-08-04 13:17 | 2026-08-05 21:05 | 2026-08-05 22:41 | 2026-08-06 04:06 | 3927 |   |
| 7704141 | C1047 | RNO2 | ASN1669942 | 2026-08-03 15:51 | 2026-08-06 19:40 | 2026-08-06 20:43 | 2026-08-07 17:15 | 1506 |   |
| 7704146 | C1047 | RNO2 | ASN1980844 | 2026-08-05 22:59 | 2026-08-06 22:58 | 2026-08-07 02:35 | 2026-08-07 10:22 | 1354 |   |
| 7704152 | C1047 | RNO2 | ASN4254451 | 2026-08-01 14:21 | 2026-08-06 19:24 | 2026-08-06 21:59 | 2026-08-07 11:36 | 1475 |   |
| 7704153 | C1047 | RNO2 | ASN2427470 | 2026-08-04 01:57 | 2026-08-07 21:11 | 2026-08-08 00:25 | 2026-08-08 14:42 | 3335 |   |
| 7704155 | C1047 | RNO2 | ASN6414038 | 2026-08-02 16:21 | 2026-08-07 22:10 | 2026-08-07 23:42 | 2026-08-08 06:10 | 175 |   |
| 7704157 | C1047 | RNO2 | ASN2185041 | 2026-08-05 23:52 | 2026-08-07 17:57 | 2026-08-07 19:26 | 2026-08-08 09:56 | 2486 |   |
| 7704158 | C1047 | RNO2 | ASN9280620 | 2026-08-05 19:51 | 2026-08-08 17:07 | 2026-08-08 20:20 | 2026-08-09 01:57 | 3878 |   |
| 7704160 | C1047 | RNO2 | ASN4721505 | 2026-08-06 14:01 | 2026-08-10 22:52 | 2026-08-11 04:00 | 2026-08-11 19:18 | 1897 |   |
| 7704165 | C1047 | RNO2 | ASN8273399 | 2026-08-06 19:32 | 2026-08-10 21:50 | 2026-08-11 00:52 | 2026-08-11 14:16 | 2573 |   |
| 7704169 | C1047 | RNO2 | ASN8076209 | 2026-08-06 06:06 | 2026-08-10 12:08 | 2026-08-10 14:14 | 2026-08-11 02:44 | 882 |   |
| 7704173 | C1047 | RNO2 | ASN2132900 | 2026-08-05 23:11 | 2026-08-10 19:10 | 2026-08-10 20:24 | 2026-08-11 14:15 | 2042 |   |
| 7704177 | C1047 | RNO2 | ASN1458566 | 2026-08-06 08:36 | 2026-08-11 16:01 | 2026-08-11 20:14 | 2026-08-12 03:47 | 2418 |   |
| 7704178 | C1047 | RNO2 | ASN5697953 | 2026-08-09 07:02 | 2026-08-11 21:53 | 2026-08-11 22:48 | 2026-08-12 12:53 | 3879 |   |
| 7704183 | C1047 | RNO2 | ASN2448456 | 2026-08-06 17:38 | 2026-08-11 22:07 | 2026-08-12 01:40 | 2026-08-12 20:36 | 1674 |   |
| 7704187 | C1047 | RNO2 | ASN1543312 | 2026-08-07 18:53 | 2026-08-12 23:42 | 2026-08-13 02:56 | 2026-08-13 19:44 | 2957 |   |
| 7704192 | C1047 | RNO2 | ASN5706344 | 2026-08-12 22:38 | 2026-08-13 20:02 | 2026-08-13 22:11 | 2026-08-14 05:44 | 2833 |   |
| 7704198 | C1047 | RNO2 | ASN9359464 | 2026-08-09 11:28 | 2026-08-14 13:01 | 2026-08-14 17:47 | 2026-08-15 04:18 | 2663 |   |
| 7704202 | C1047 | RNO2 | ASN1984125 | 2026-08-11 04:43 | 2026-08-15 12:33 | 2026-08-15 13:26 | 2026-08-16 05:34 | 3216 |   |
| 7704204 | C1047 | RNO2 | ASN4847779 | 2026-08-15 07:50 | 2026-08-18 13:05 | 2026-08-18 15:09 | 2026-08-19 16:24 | 2540 | R2 |
| 7704205 | C1047 | RNO2 | ASN6694352 | 2026-08-17 00:45 | 2026-08-18 14:57 | 2026-08-18 16:44 | 2026-08-18 22:24 | 1662 |   |
| 7704208 | C1047 | RNO2 | ASN8218491 | 2026-08-16 09:30 | 2026-08-18 19:14 | 2026-08-18 23:31 | 2026-08-19 13:04 | 1500 |   |
| 7704209 | C1047 | RNO2 | ASN7530039 | 2026-08-17 06:03 | 2026-08-19 17:44 | 2026-08-19 22:07 | 2026-08-20 13:32 | 540 |   |
| 7704210 | C1047 | RNO2 | ASN9066933 | 2026-08-15 18:51 | 2026-08-19 16:54 | 2026-08-19 21:46 | 2026-08-20 11:59 | 1825 |   |
| 7704216 | C1047 | RNO2 | ASN3501857 | 2026-08-17 16:28 | 2026-08-20 12:54 | 2026-08-20 15:03 | 2026-08-21 03:39 | 1649 |   |
| 7704221 | C1047 | RNO2 | ASN1517824 | 2026-08-20 13:31 | 2026-08-21 18:07 | 2026-08-21 19:34 | 2026-08-22 15:51 | 411 |   |
| 7704222 | C1047 | RNO2 | ASN4978741 | 2026-08-18 17:45 | 2026-08-22 15:59 | 2026-08-22 20:07 | 2026-08-23 10:18 | 2909 |   |
| 7704227 | C1047 | RNO2 | ASN4060882 | 2026-08-23 12:54 | 2026-08-25 16:19 | 2026-08-25 17:38 | 2026-08-25 22:54 | 1828 |   |
| 7704228 | C1047 | RNO2 | ASN8972768 | 2026-08-22 11:28 | 2026-08-25 18:50 | 2026-08-25 23:00 | 2026-08-26 18:14 | 2289 |   |
| 7704233 | C1047 | RNO2 | ASN3862281 | 2026-08-24 05:00 | 2026-08-25 20:32 | 2026-08-25 23:30 | 2026-08-26 16:43 | 523 |   |
| 7704237 | C1047 | RNO2 | ASN7155332 | 2026-08-25 04:34 | 2026-08-26 14:22 | 2026-08-26 17:42 | 2026-08-27 13:17 | 781 |   |
| 7704242 | C1047 | RNO2 | ASN1775109 | 2026-08-24 17:51 | 2026-08-26 16:17 | 2026-08-26 17:47 | 2026-08-27 09:22 | 3672 |   |
| 7704246 | C1047 | RNO2 | ASN8287479 | 2026-08-23 19:44 | 2026-08-27 18:40 | 2026-08-27 23:10 | 2026-08-28 13:25 | 3959 |   |
| 7704248 | C1047 | RNO2 | ASN3668536 | 2026-08-28 00:52 | 2026-08-28 22:47 | 2026-08-29 03:45 | 2026-08-30 02:05 | 917 | R3 |
| 7704254 | C1047 | RNO2 | ASN2758777 | 2026-08-26 14:46 | 2026-08-28 16:03 | 2026-08-28 20:03 | 2026-08-29 11:31 | 329 |   |
| 7704257 | C1047 | RNO2 | ASN3448816 | 2026-08-27 14:19 | 2026-08-28 23:25 | 2026-08-29 02:36 | 2026-08-29 16:31 | 3652 |   |
| 7704261 | C1047 | RNO2 | ASN4178941 | 2026-08-25 00:36 | 2026-08-28 19:38 | 2026-08-28 22:13 | 2026-08-29 04:35 | 1673 |   |
| 7704262 | C1047 | RNO2 | ASN9193863 | 2026-08-25 07:15 | 2026-08-29 18:44 | 2026-08-29 20:11 | 2026-08-30 14:17 | 4024 |   |
| 7704268 | C1047 | RNO2 | ASN2250305 | 2026-08-27 18:10 | 2026-08-29 18:03 | 2026-08-29 23:26 | 2026-08-30 08:30 | 133 |   |
| 7704270 | C1047 | RNO2 | ASN1072675 | 2026-08-28 15:09 | 2026-08-29 17:52 | 2026-08-29 21:11 | 2026-08-30 14:36 | 1184 |   |
| 7704273 | C1047 | RNO2 | ASN5332250 | 2026-08-29 02:47 | 2026-09-01 05:02 | 2026-09-01 08:18 | 2026-09-01 14:08 | 2242 |   |
| 7704275 | C1047 | RNO2 | ASN4916988 | 2026-08-30 19:38 | 2026-09-01 22:43 | 2026-09-02 00:56 |   | 2702 |   |
| 7704281 | C1047 | CMH1 | ASN9047908 | 2026-07-28 21:16 | 2026-07-30 10:02 | 2026-07-30 11:09 | 2026-07-31 02:37 | 3473 |   |
| 7704285 | C1047 | CMH1 | ASN2557838 | 2026-07-30 22:27 | 2026-08-01 02:21 | 2026-08-01 06:47 | 2026-08-02 01:28 | 1758 |   |
| 7704290 | C1047 | CMH1 | ASN1997705 | 2026-08-01 14:29 | 2026-08-03 16:16 | 2026-08-03 21:21 | 2026-08-04 13:10 | 1096 |   |
| 7704295 | C1047 | CMH1 | ASN4499086 | 2026-07-30 20:24 | 2026-08-04 17:34 | 2026-08-04 18:38 | 2026-08-05 08:41 | 1274 |   |
| 7704301 | C1047 | CMH1 | ASN2872088 | 2026-08-01 20:16 | 2026-08-04 09:17 | 2026-08-04 14:34 | 2026-08-05 06:27 | 527 |   |
| 7704302 | C1047 | CMH1 | ASN2641381 | 2026-08-03 12:05 | 2026-08-05 10:57 | 2026-08-05 15:40 | 2026-08-05 17:19 | 729 |   |
| 7704303 | C1047 | CMH1 | ASN2965989 | 2026-08-03 22:13 | 2026-08-05 18:04 | 2026-08-05 20:38 | 2026-08-06 11:54 | 2910 |   |
| 7704309 | C1047 | CMH1 | ASN2039568 | 2026-08-02 17:01 | 2026-08-05 13:24 | 2026-08-05 14:15 | 2026-08-06 05:06 | 40 |   |
| 7704313 | C1047 | CMH1 | ASN1592684 | 2026-08-06 08:21 | 2026-08-07 18:22 | 2026-08-07 21:05 | 2026-08-08 12:31 | 2433 |   |

… (102 more rows in the original file)

**Sheet: FACT\_CYCLE\_COUNT**

| COUNT\_ID | CLIENT\_ID | FACILITY\_CD | LOCATION\_ID | SKU | COUNT\_DT | SYSTEM\_QTY | COUNTED\_QTY | VARIANCE\_QTY | COUNT\_STATUS\_CD |
|---|---|---|---|---|---|---|---|---|---|
| 3310479 | C1047 | RNO2 | C28-29-6 | AF-80042 | 2026-08-03 | 180 | 180 | 0 | F |
| 3310482 | C1047 | RNO2 | B05-26-1 | AF-13309 | 2026-08-03 | 48 | 48 | 0 | F |
| 3310484 | C1047 | RNO2 | D28-60-5 | AF-20948 | 2026-08-03 | 60 | 60 | 0 | F |
| 3310487 | C1047 | RNO2 | D04-41-1 | AF-11394 | 2026-08-03 | 96 | 96 | 0 | F |
| 3310488 | C1047 | RNO2 | F13-26-1 | AF-58685 | 2026-08-03 | 36 | 36 | 0 | F |
| 3310489 | C1047 | RNO2 | H05-49-6 | AF-87242 | 2026-08-03 | 72 | 72 | 0 | F |
| 3310490 | C1047 | RNO2 | A08-32-2 | AF-12738 | 2026-08-03 | 36 | 36 | 0 | F |
| 3310491 | C1047 | RNO2 | E38-12-5 | AF-74828 | 2026-08-03 | 180 | 180 | 0 | F |
| 3310494 | C1047 | RNO2 | A08-19-2 | AF-56037 | 2026-08-03 | 60 | 60 | 0 | F |
| 3310497 | C1047 | RNO2 | B42-34-4 | AF-91010 | 2026-08-03 | 120 | 125 | 5 | F |
| 3310500 | C1047 | RNO2 | H39-53-5 | AF-79251 | 2026-08-03 | 36 | 36 | 0 | F |
| 3310501 | C1047 | RNO2 | H10-07-5 | AF-25267 | 2026-08-03 | 40 | 40 | 0 | F |
| 3310502 | C1047 | RNO2 | E05-27-6 | AF-19614 | 2026-08-03 | 72 | 72 | 0 | F |
| 3310503 | C1047 | RNO2 | B37-01-3 | AF-33376 | 2026-08-03 | 48 | 48 | 0 | F |
| 3310504 | C1047 | RNO2 | F13-31-5 | AF-63433 | 2026-08-04 | 24 | 24 | 0 | F |
| 3310505 | C1047 | RNO2 | D39-09-3 | AF-92752 | 2026-08-04 | 72 | 72 | 0 | F |
| 3310507 | C1047 | RNO2 | D11-59-2 | AF-19614 | 2026-08-04 | 120 | 120 | 0 | F |
| 3310508 | C1047 | RNO2 | F39-55-1 | AF-88660 | 2026-08-04 | 60 | 60 | 0 | F |
| 3310512 | C1047 | RNO2 | G01-05-4 | AF-12464 | 2026-08-04 | 36 | 36 | 0 | F |
| 3310515 | C1047 | RNO2 | A11-39-1 | AF-24883 | 2026-08-04 | 48 | 48 | 0 | F |
| 3310516 | C1047 | RNO2 | B26-46-2 | AF-67780 | 2026-08-04 | 180 | 178 | -2 | F |
| 3310518 | C1047 | RNO2 | H32-57-2 | AF-65236 | 2026-08-04 | 180 | 180 | 0 | F |
| 3310520 | C1047 | RNO2 | C23-51-4 | AF-98851 | 2026-08-04 | 72 | 72 | 0 | F |
| 3310522 | C1047 | RNO2 | H35-50-5 | AF-63433 | 2026-08-04 | 40 | 40 | 0 | F |
| 3310526 | C1047 | RNO2 | E23-41-6 | AF-19614 | 2026-08-04 | 96 | 96 | 0 | F |
| 3310528 | C1047 | RNO2 | B35-13-2 | AF-15676 | 2026-08-04 | 180 | 180 | 0 | F |
| 3310532 | C1047 | RNO2 | B08-25-5 | AF-86004 | 2026-08-04 | 12 | 12 | 0 | F |
| 3310534 | C1047 | RNO2 | A05-50-6 | AF-54561 | 2026-08-04 | 240 | 240 | 0 | F |
| 3310536 | C1047 | RNO2 | H24-52-3 | AF-94187 | 2026-08-04 | 240 | 240 | 0 | F |
| 3310537 | C1047 | RNO2 | C05-03-6 | AF-74913 | 2026-08-04 | 12 | 12 | 0 | F |
| 3310540 | C1047 | RNO2 | A32-11-2 | AF-86420 | 2026-08-04 | 40 | 40 | 0 | F |
| 3310543 | C1047 | RNO2 | B08-46-6 | AF-79841 | 2026-08-04 | 24 | 24 | 0 | F |
| 3310547 | C1047 | RNO2 | C06-38-6 | AF-52081 | 2026-08-04 | 240 | 240 | 0 | F |
| 3310551 | C1047 | RNO2 | A05-05-6 | AF-20948 | 2026-08-04 | 24 | 24 | 0 | F |
| 3310555 | C1047 | RNO2 | E07-20-3 | AF-24883 | 2026-08-05 | 240 | 240 | 0 | F |
| 3310559 | C1047 | RNO2 | G15-31-5 | AF-73024 | 2026-08-05 | 48 | 48 | 0 | F |
| 3310562 | C1047 | RNO2 | C21-30-5 | AF-92535 | 2026-08-05 | 12 | 12 | 0 | F |
| 3310565 | C1047 | RNO2 | H13-55-1 | AF-80042 | 2026-08-05 | 120 | 120 | 0 | F |
| 3310566 | C1047 | RNO2 | B05-54-1 | AF-15287 | 2026-08-05 | 240 | 240 | 0 | F |
| 3310568 | C1047 | RNO2 | B10-52-1 | AF-40012 | 2026-08-05 | 180 | 180 | 0 | F |
| 3310569 | C1047 | RNO2 | G38-31-5 | AF-96297 | 2026-08-05 | 48 | 48 | 0 | F |
| 3310573 | C1047 | RNO2 | C10-32-2 | AF-62105 | 2026-08-05 | 120 | 120 | 0 | F |
| 3310575 | C1047 | RNO2 | H28-60-6 | AF-70872 | 2026-08-05 | 24 | 24 | 0 | F |
| 3310579 | C1047 | RNO2 | F33-49-5 | AF-33376 | 2026-08-05 | 60 | 60 | 0 | F |
| 3310581 | C1047 | RNO2 | G26-09-4 | AF-42949 | 2026-08-05 | 60 | 60 | 0 | F |
| 3310582 | C1047 | RNO2 | F04-09-2 | AF-86420 | 2026-08-05 | 120 | 120 | 0 | F |
| 3310585 | C1047 | RNO2 | D19-18-2 | AF-88679 | 2026-08-05 | 36 | 28 | -8 | F |
| 3310589 | C1047 | RNO2 | G20-29-3 | AF-90769 | 2026-08-05 | 36 | 36 | 0 | F |
| 3310592 | C1047 | RNO2 | E04-28-3 | AF-13672 | 2026-08-05 | 12 | 12 | 0 | F |
| 3310594 | C1047 | RNO2 | H01-28-1 | AF-15287 | 2026-08-05 | 40 | 40 | 0 | F |
| 3310596 | C1047 | RNO2 | C03-22-3 | AF-86380 | 2026-08-06 | 12 | 12 | 0 | F |
| 3310599 | C1047 | RNO2 | G12-39-6 | AF-79841 | 2026-08-06 | 24 | 24 | 0 | F |
| 3310602 | C1047 | RNO2 | A32-32-5 | AF-75691 | 2026-08-06 | 24 | 24 | 0 | F |
| 3310605 | C1047 | RNO2 | G36-33-5 | AF-30733 | 2026-08-06 | 240 | 240 | 0 | F |
| 3310607 | C1047 | RNO2 | F13-30-5 | AF-55698 | 2026-08-06 | 60 | 60 | 0 | F |
| 3310608 | C1047 | RNO2 | E17-15-4 | AF-25267 | 2026-08-06 | 120 | 120 | 0 | F |
| 3310611 | C1047 | RNO2 | D06-11-2 | AF-40379 | 2026-08-06 | 24 | 24 | 0 | F |
| 3310614 | C1047 | RNO2 | F36-39-5 | AF-16270 | 2026-08-06 | 12 | 12 | 0 | F |
| 3310617 | C1047 | RNO2 | A26-60-2 | AF-92752 | 2026-08-06 | 120 | 120 | 0 | F |

… (790 more rows in the original file)

## TDD-0417\_Client\_SLA\_Scorecard\_v0.3.docx

[Open the file](inputs/TDD-0417_Client_SLA_Scorecard_v0.3.docx) · Word document, 75 KB

Technical design document, version 0.3 (draft for peer review)

#### 1. Document control

| **Version** | **Date**   | **Author**  | **Change**                                                            |
|-------------|------------|-------------|-----------------------------------------------------------------------|
| 0.1         | 2026-08-18 | Miguel Rose | First outline                                                         |
| 0.2         | 2026-08-27 | Miguel Rose | Views and target table added                                          |
| 0.3         | 2026-09-03 | Miguel Rose | Measures, refresh, security, validation added. Ready for peer review. |

| **Role**         | **Name**                                       | **Sign-off** |
|------------------|------------------------------------------------|--------------|
| Author           | Miguel Rose, BI Analyst                        | 2026-09-03   |
| Peer reviewer    |                                                |              |
| BI Manager       | Katherine Baker                                |              |
| Data Engineering | Abebe McCoy                                    |              |
| Business owner   | Christine Wheeler, Director of Client Services |              |
| Report developer | Bradley Rios, BI Developer                     | n/a          |

Reference documents: BRD-0417 Client SLA Scorecard v1.0 (2026-08-12); EDW data dictionary; BI design standards and review guide.

#### 2. Purpose and scope

Client Services builds the monthly SLA scorecards by hand from WMS screens and spreadsheets, about 160 of them, and it ties up the whole team for the first two business days of the month. This design replaces the spreadsheets with one Power BI report fed from the EDW. It covers four contract measures per client and facility: on-time ship (OTS), unit fill rate (UFR), dock to stock (D2S) and inventory accuracy (INV).

Out of scope: dollar value of SLA credits (stays with Contract Administration), carrier transit performance, and returns.

#### 3. Solution overview

(picture)

- Snowflake views in the RPT schema turn order, receipt and count data into monthly figures.

- A Snowflake task, SLA_LOAD, writes the figures and contract targets to RPT.SLA_SCORECARD_MONTHLY.

- A Power BI import model reads that one table plus the date, client and facility dimensions.

- Expected size: 160 active clients x about 2.3 facilities x 4 metrics x 12 months, roughly 17,700 rows.

#### 4. Source objects

| **Source table (EDW)** | **Used for**                       | **Join to**            |
|------------------------|------------------------------------|------------------------|
| DIM_CLIENT             | Client name, account manager       | CLIENT_ID              |
| DIM_FACILITY           | Facility name                      | FACILITY_CD            |
| DIM_CLIENT_SLA         | Target and credit floor per metric | CLIENT_ID, METRIC_CD   |
| FACT_ORDER_HDR         | Ship-by date, status, holds        | ORDER_ID               |
| FACT_ORDER_LINE        | Units ordered and shipped          | ORDER_ID               |
| FACT_SHIPMENT          | Ship confirm time                  | ORDER_ID               |
| FACT_RECEIPT           | Receiving and putaway times        | CLIENT_ID, FACILITY_CD |
| FACT_CYCLE_COUNT       | Cycle count results                | CLIENT_ID, FACILITY_CD |

#### 5. Target table

RPT.SLA_SCORECARD_MONTHLY. One row per reporting month, client, facility and metric. Primary key: REPORT_MONTH, CLIENT_ID, FACILITY_CD, METRIC_CD.

| **Column**       | **Type**      | **Source**                      | **Rule**                                 |
|------------------|---------------|---------------------------------|------------------------------------------|
| REPORT_MONTH     | DATE          | Views in section 6              | First day of the month                   |
| CLIENT_ID        | VARCHAR(8)    | Views in section 6              | Direct                                   |
| CLIENT_NAME      | VARCHAR(80)   | DIM_CLIENT.CLIENT_NAME          | Direct                                   |
| FACILITY_CD      | VARCHAR(6)    | Views in section 6              | Direct                                   |
| METRIC_CD        | CHAR(3)       | Constant per view               | OTS, UFR, D2S, INV                       |
| ACTUAL_PCT       | NUMBER(7,4)   | Views in section 6              | Metric result as a fraction, e.g. 0.9850 |
| TARGET_PCT       | NUMBER(5,2)   | DIM_CLIENT_SLA.TARGET_PCT       | Direct                                   |
| CREDIT_FLOOR_PCT | NUMBER(5,2)   | DIM_CLIENT_SLA.CREDIT_FLOOR_PCT | Direct                                   |
| LOAD_TS          | TIMESTAMP_NTZ | System                          | CURRENT_TIMESTAMP()                      |

#### 6. Transformation logic

##### 6.1 Orders: OTS and UFR

Both order metrics come from one view so the shipment and line tables are read once. Cancelled orders (status 99) and client holds (hold codes C1 to C3) are left out. Warehouse holds stay in. Voided shipments are ignored. Shipped units are capped at ordered units per line.

[TABLE]

OTS = ORDERS_ON_TIME / ORDERS_DUE. UFR = UNITS_SHIPPED / UNITS_ORDERED.

##### 6.2 Receipts: D2S

A receipt passes when it is put away within 24 hours. Receipts that are still open have no putaway time and count as not passed.

[TABLE]

D2S = RECEIPTS_IN_SLA / RECEIPTS.

##### 6.3 Cycle counts: INV

Final counts only (status F). Recounts ordered and voids are left out.

[TABLE]

INV = 1 - (VARIANCE_UNITS / SYSTEM_UNITS).

##### 6.4 Combined view and load

RPT.VW_SLA_METRIC_MONTH stacks the three views (UNION ALL) into one row per client, facility, month and metric, with ACTUAL_PCT worked out as above. Task SLA_LOAD then rebuilds the table each night.

[TABLE]

#### 7. Semantic model and measures

Import mode. Star schema: Scorecard (SLA_SCORECARD_MONTHLY) joined many-to-one to Date on REPORT_MONTH, Client on CLIENT_ID and Facility on FACILITY_CD. Single-direction filters. Metric is a small label table joined on METRIC_CD for names and sort order.

[TABLE]

All percentages use format 0.0%. Status compares the unrounded values.

#### 8. Report pages

| **Page**         | **Content**                                                                                                                                                                                                                        | **Source**  |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| 8.1 Scorecard    | One client per page. Matrix: facilities down, four metrics across, with actual, target and status color. Client total row and YTD column. Current month titled "Preliminary" until final. Landscape letter, set up for PDF export. | Scorecard   |
| 8.2 Trend        | Line per metric with target line, rolling 12 months, facility slicer.                                                                                                                                                              | Scorecard   |
| 8.3 Missed items | Drillthrough from any OTS or D2S figure. Table: order or receipt number, due date, actual date and time.                                                                                                                           | Scorecard   |
| 8.4 Definitions  | Plain wording of each metric, from the BRD.                                                                                                                                                                                        | Static text |

#### 9. Refresh and scheduling

| **Step**                 | **Schedule (Pacific)**                                                                       | **Run time**     |
|--------------------------|----------------------------------------------------------------------------------------------|------------------|
| Snowflake task SLA_LOAD  | Daily 04:30, cron                                                                            | About 10 minutes |
| Power BI dataset refresh | Daily 04:50, scheduled refresh                                                               | About 15 minutes |
| Month-end final          | The refresh on business day 2 is the final version. Client Services exports PDFs from 08:00. |                  |

If a step fails, the on-call BI analyst gets an email from the scheduler and reruns it by hand.

#### 10. Security

Access is through the Client Services Power BI app. One row-level security role:

| **Role**        | **Table** | **Filter**                               |
|-----------------|-----------|------------------------------------------|
| Account Manager | Client    | \[ACCT_MGR_EMAIL\] = USERPRINCIPALNAME() |

Client Services leadership and the BI team are outside the role and see every client.

#### 11. Validation

##### 11.1 Approach

Bradley runs the finished report for August 2026, clients C1047 (Alder & Finch Home) and C1122 (Pinecrest Pet Supply), and compares it with the manual scorecards Client Services issued on September 2. Test passes if each percentage is within 1 point of the manual scorecard.

##### 11.2 Expected results, August 2026

To be filled in at peer review from the reviewed logic and the August extract. Bradley builds to these numbers.

| **Client** | **Facility** | **Metric** | **Numerator** | **Denominator** | **Actual %** | **Target %** | **Status** |
|------------|--------------|------------|---------------|-----------------|--------------|--------------|------------|
| C1047      | CMH1         | OTS        |               |                 |              |              |            |
| C1047      | CMH1         | UFR        |               |                 |              |              |            |
| C1047      | CMH1         | D2S        |               |                 |              |              |            |
| C1047      | CMH1         | INV        |               |                 |              |              |            |
| C1047      | RNO2         | OTS        |               |                 |              |              |            |
| C1047      | RNO2         | UFR        |               |                 |              |              |            |
| C1047      | RNO2         | D2S        |               |                 |              |              |            |
| C1047      | RNO2         | INV        |               |                 |              |              |            |
| C1047      | Total        | OTS        |               |                 |              |              |            |
| C1047      | Total        | UFR        |               |                 |              |              |            |
| C1047      | Total        | D2S        |               |                 |              |              |            |
| C1047      | Total        | INV        |               |                 |              |              |            |
| C1122      | CMH1         | OTS        |               |                 |              |              |            |
| C1122      | CMH1         | UFR        |               |                 |              |              |            |
| C1122      | CMH1         | D2S        |               |                 |              |              |            |
| C1122      | CMH1         | INV        |               |                 |              |              |            |
| C1122      | RNO2         | OTS        |               |                 |              |              |            |
| C1122      | RNO2         | UFR        |               |                 |              |              |            |
| C1122      | RNO2         | D2S        |               |                 |              |              |            |
| C1122      | RNO2         | INV        |               |                 |              |              |            |
| C1122      | Total        | OTS        |               |                 |              |              |            |
| C1122      | Total        | UFR        |               |                 |              |              |            |
| C1122      | Total        | D2S        |               |                 |              |              |            |
| C1122      | Total        | INV        |               |                 |              |              |            |

#### 12. Requirement traceability

Numbers follow BRD v1.0.

| **BRD ref** | **Requirement**                          | **Design section** | **Reviewer check** |
|-------------|------------------------------------------|--------------------|--------------------|
| R-01        | Monthly scorecard by client and facility | 5, 8.1             |                    |
| R-02        | On-time ship                             | 6.1                |                    |
| R-03        | Unit fill rate                           | 6.1                |                    |
| R-04        | Dock to stock                            | 6.2                |                    |
| R-05        | Inventory accuracy                       | 6.3                |                    |
| R-06        | Exclusions                               | 6.1                |                    |
| R-07        | Contract targets                         | 6.4                |                    |
| R-08        | Status                                   | 7                  |                    |
| R-09        | Roll-ups and YTD                         | 7                  |                    |
| R-10        | Trend                                    | 8.2                |                    |
| R-11        | Missed item list                         | 8.3                |                    |
| R-12        | Timing                                   | 9                  |                    |
| R-13        | (not in v1.0)                            |                    |                    |
| R-14        | Access                                   | 10                 |                    |
| R-15        | No activity                              | See OI-1           |                    |
| R-16        | Acceptance                               | 11                 |                    |
| R-17        | One page per client, PDF                 | 8.1                |                    |

#### 13. Open items

| **No.** | **Question**                                                                               | **Raised** | **Answer** |
|---------|--------------------------------------------------------------------------------------------|------------|------------|
| OI-1    | Facility had no receipts (or orders, or counts) in a month. Show 0%, 100% or blank?        | 2026-08-27 |            |
| OI-2    | If a target changes mid-year, which one does the YTD column get compared with?             | 2026-09-01 |            |
| OI-3    | Some lines ship more than was ordered (full-case rounding). Capped at ordered for now. OK? | 2026-09-01 |            |

## TDR\_review\_log\_template.xlsx

[Open the file](inputs/TDR_review_log_template.xlsx) · Excel workbook, 7 KB

**Sheet: Review log**

| Technical design review log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Document |   | TDD-0417 Client SLA Scorecard |   | Version reviewed | v0.3 |   |   |
| Author |   | Miguel Rose |   | Version returned |   |   |   |
| Reviewer |   |   |   | BRD version used |   |   |   |
| Review date |   |   |   | Outcome |   |   |   |
| Outcome note |   |   |   |   |   |   |   |
| No. | TDD section | BRD ref | Severity | Finding | Change made in the design | Effect / evidence | Status |

**Sheet: Lists**

| Severity | Status | Outcome |
|---|---|---|
| Blocker | Fixed | Approved |
| Major | Open | Approved with changes |
| Minor | No change | Returned for rework |
