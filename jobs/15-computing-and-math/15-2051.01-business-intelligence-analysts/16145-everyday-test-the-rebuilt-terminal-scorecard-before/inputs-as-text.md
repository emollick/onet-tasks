# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BI-STD-07\_Report\_Testing\_Standard.pdf

[Open the file](inputs/BI-STD-07_Report_Testing_Standard.pdf) · PDF, 4 KB

```
BI-STD-07 rev. 4   Effective 08/18/2025   Owner: Beverly Cole, BI Manager
Page 1
BI-STD-07 Report Testing Standard
Reedy Fork Motor Freight, Business Intelligence. Applies to every new or rebuilt report before it moves from UAT
to production.
1. Who tests
The tester is a BI analyst who did not build the report. The tester works from the approved requirements document
and the source extract, not from the report code.
2. Test cases
Every numbered requirement gets at least one test case. A case states the requirement, what is being checked,
the steps, the rows tested, the expected result, the actual result and the outcome. Another analyst must be able to
repeat it from what is written.
For every figure on the report, the expected value is recalculated from the source extract and compared on every
row, including region and system rows. Spot checks are not enough. Confirm the extract is complete against its
control totals before relying on it.
3. Results
Result
Use when
Pass
Actual agrees with expected on every row tested, within the tolerance in the requirements document
Fail
Any row is outside tolerance or any stated condition is not met
Blocked
The case cannot be run because of another failure or missing access
Not run
Planned but not attempted
4. Defects
Log one defect for each root cause, not one for each wrong cell. When one defect makes several test cases fail,
every one of those cases is marked Fail and cites the same defect ID. When two defects affect the same figure,
cite both.
A defect entry lists every row and column affected, with expected and actual values, the steps to reproduce it and
the probable cause. Where the wrong figure can be reproduced from the extract, do so; it tells the developer what
to change. Number defects with the BRD number and a sequence, such as D-0263-01.
5. Severity
Severity
Definition
1 - Critical
Report does not run, shows the wrong period or wrong population throughout, or exposes restricted data
2 - Major
A figure or a status on one or more rows is wrong beyond tolerance
3 - Minor
A label, format or layout item is wrong; every figure and status is right
4 - Suggestion
Meets the requirement; an improvement is proposed
6. Exit criteria
A build may be promoted when every requirement has been tested, no test case is Blocked or Not run, and no
Severity 1 or 2 defect is open. With only Severity 3 defects open, the recommendation is "Promote with conditions"
and the conditions are listed. Otherwise it is "Do not promote". The tester recommends; the BI Manager and the
business owner sign.
7. Evidence and retest
Results are recorded on form BI-F-12. The recalculated values, the reported values and the differences go in the
same workbook on added evidence tabs. The Summary tab states which requirements must be retested when the
fixes are delivered.
```

## BRD-0263\_Terminal\_Service\_Scorecard\_v1.2.docx

[Open the file](inputs/BRD-0263_Terminal_Service_Scorecard_v1.2.docx) · Word document, 40 KB

Business requirements BRD-0263, version 1.2. Reedy Fork Motor Freight, Business Intelligence

| **Role**            | **Name**                             |
|---------------------|--------------------------------------|
| Business owner      | Donna Bryant, VP Terminal Operations |
| Requirements author | Beverly Cole, BI Manager             |
| Claims definitions  | Amber Wells, Manager, Cargo Claims   |
| Revenue definitions | Arthur Wood, Controller              |
| Developer           | Bradley Olson, BI Developer          |
| Source data         | Mason Morrison, Data Warehouse       |

| **Version** | **Date**   | **Change**                                                                                                                                                                   |
|-------------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | 11/12/2025 | Approved for development                                                                                                                                                     |
| 1.1         | 12/03/2025 | Spartanburg (SPA) merged into GSP effective 12/01/2025. SCP-3 added; terminal count reduced from 13 to 12.                                                                   |
| 1.2         | 01/27/2026 | Code CR (held at customer request) added to the customer-controlled delay codes in MET-6, at the request of Terminal Operations. Applies from the January 2026 report month. |

#### 1. Purpose

The scorecard is the monthly measure of service, yield and cargo claims at each of the 12 terminals. Gerald Nunez, COO, and the terminal managers review it in the first full week of each month. The terminal managers' quarterly incentive uses the on-time status. The report replaces a workbook that BI has prepared by hand; the January 2026 scorecard is the latest one published from that workbook.

#### 2. Sources

TMS shipments and cargo claims, both from the warehouse load on the third operating day after month end. Terminal names, regions, legacy terminal codes, delay codes and the operating calendar come from the scorecard reference data.

#### 3. Scope rules

| **ID** | **Requirement**                                                                                                                                                                           |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SCP-1  | Shipments belong to the month in which they were delivered (first through last calendar day). Claims belong to the month in which they were filed.                                        |
| SCP-2  | Only delivered shipments count (status DL). Voided bills and company material (bill type CMT) are left out of every figure.                                                               |
| SCP-3  | Shipments belong to the destination terminal. Claims belong to the responsible terminal. A legacy code in either source is translated to the current terminal before anything is counted. |
| SCP-4  | All 12 active terminals appear once each, with the code, scorecard name and region in the terminal reference table.                                                                       |

#### 4. Measures

| **ID** | **Measure**          | **Definition**                                                                                                                                                                                                                                                                             |
|--------|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MET-1  | Shipments delivered  | Count of PROs in scope.                                                                                                                                                                                                                                                                    |
| MET-2  | Billed weight        | Sum of billed weight, pounds.                                                                                                                                                                                                                                                              |
| MET-3  | Revenue              | Linehaul plus fuel surcharge. Accessorial revenue is not included.                                                                                                                                                                                                                         |
| MET-4  | Revenue per cwt      | Revenue divided by billed weight in hundredweight (pounds / 100).                                                                                                                                                                                                                          |
| MET-5  | Average transit days | For each shipment, the number of operating days after the pickup date, up to and including the delivery date. Operating days are those marked Y in the operating calendar; weekends and company holidays do not count. The measure is the average over all shipments in scope.             |
| MET-6  | On-time %            | Shipments delivered on or before the due date, divided by shipments measured. Shipments carrying a customer-controlled delay code (AP, CC or CR) are removed from both the top and the bottom, whether or not they were late. All other codes, including weather (WX), and blanks stay in. |
| MET-7  | Claims filed         | Count of claims filed in the month, all types. Withdrawn (WD) and duplicate (DU) claims are left out; open, paid and denied claims count.                                                                                                                                                  |
| MET-8  | Claims dollars       | Sum of the claimed amount on the claims counted in MET-7.                                                                                                                                                                                                                                  |
| MET-9  | Claims ratio         | Claims dollars divided by revenue, as a percentage.                                                                                                                                                                                                                                        |

#### 5. Totals, status and comparison

| **ID** | **Requirement**                                                                                                                                                                         |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ROL-1  | Region and System rows apply the Section 4 definitions to all the shipments and claims in the region or the company. They are not averages of the terminal values.                      |
| STA-1  | Status is set from the on-time % as displayed, to one decimal: Green at 97.0 or higher, Yellow from 94.0 through 96.9, Red below 94.0. It is shown on terminal, region and System rows. |
| PRM-1  | Prior month on-time % is the value published on the previous month's scorecard. It is not recalculated.                                                                                 |
| PRM-2  | Change is on-time % as displayed less prior month on-time % as displayed, in percentage points.                                                                                         |

#### 6. Layout

| **ID** | **Requirement**                                                                                                                                                                                                                                                                                                                                                                                                                    |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LAY-1  | Header shows the report title, the report month and the date and time of the warehouse load. The load is the one from the third operating day after month end.                                                                                                                                                                                                                                                                     |
| LAY-2  | Regions in the order Carolinas West, Carolinas East, Georgia-Tennessee. Terminals in alphabetical order of code within the region, then the region total. System is the last row. Columns in this order: Region, Code, Terminal, Shipments Delivered, Billed Weight (lb), Revenue (\$), Revenue per Cwt (\$), Avg Transit Days, On-Time %, Prior Month On-Time %, Change (pts), Status, Claims Filed, Claims (\$), Claims Ratio %. |
| LAY-3  | Counts, pounds, revenue and claims dollars: whole numbers with thousands separators. Revenue per cwt, average transit days and claims ratio: two decimals. On-time %, prior month and change: one decimal, change with its sign.                                                                                                                                                                                                   |
| LAY-4  | Three footnotes: (1) On-Time % excludes shipments with customer-controlled delay codes AP, CC and CR. (2) Revenue is linehaul plus fuel surcharge; accessorial charges are not included. (3) Claims are counted in the month filed and exclude withdrawn and duplicate claims.                                                                                                                                                     |

#### 7. Tolerance

Counts and pounds must agree exactly. Dollar totals must agree within \$1. Other calculated values must agree within one unit in the last displayed decimal place. Status must agree exactly with STA-1.

#### 8. Not covered here

User access and scheduled e-mail delivery are tested by Hiroshi Yazzie, IT Security, under ticket IT-22960.

#### 9. Approval

| **Name**     | **Version** | **Date**   |
|--------------|-------------|------------|
| Donna Bryant | 1.2         | 01/27/2026 |
| Beverly Cole | 1.2         | 01/27/2026 |

## Terminal\_Service\_Scorecard\_2026-01\_published.pdf

[Open the file](inputs/Terminal_Service_Scorecard_2026-01_published.pdf) · PDF, 5 KB

```
Reedy Fork Motor Freight - Terminal Service Scorecard
Report month: January 2026
Data as of: 02/04/2026 05:05 ET
Published 02/05/2026
Region
Code
Terminal
Shipments
Delivered
Billed
Weight (lb)
Revenue
($)
Revenue
per Cwt ($)
Avg Transit
Days
On-Time
%
Status
Claims
Filed
Claims
($)
Claims
Ratio %
Carolinas West
AVL
Asheville
950
865,550
280,893
32.45
1.59
96.8
Yellow
14
4,742
1.69
Carolinas West
CAE
Columbia
1,485
1,848,973
437,745
23.68
1.68
96.2
Yellow
16
3,421
0.78
Carolinas West
CLT
Charlotte
2,665
4,071,261
808,174
19.85
1.68
95.1
Yellow
29
12,215
1.51
Carolinas West
GSP
Greenville-Spartanburg
2,591
3,691,589
772,885
20.94
1.66
97.1
Green
26
8,684
1.12
Carolinas West total
7,691
10,477,373
2,299,697
21.95
1.66
96.2
Yellow
85
29,062
1.26
Carolinas East
CHS
Charleston
1,399
2,205,221
415,422
18.84
1.69
93.7
Red
9
1,732
0.42
Carolinas East
FLO
Florence
864
822,052
246,819
30.02
1.60
97.9
Green
4
561
0.23
Carolinas East
GSO
Greensboro
1,666
2,199,962
492,560
22.39
1.67
96.3
Yellow
12
3,446
0.70
Carolinas East
RDU
Raleigh-Durham
1,448
1,603,593
417,041
26.01
1.73
93.1
Red
21
7,801
1.87
Carolinas East total
5,377
6,830,828
1,571,842
23.01
1.68
95.0
Yellow
46
13,540
0.86
Georgia-Tennessee
AGS
Augusta
828
880,607
252,652
28.69
1.66
96.8
Yellow
6
1,091
0.43
Georgia-Tennessee
ATL
Atlanta
2,955
4,458,495
853,955
19.15
1.74
92.6
Red
42
10,852
1.27
Georgia-Tennessee
CHA
Chattanooga
1,093
1,280,761
329,857
25.75
1.63
95.8
Yellow
4
955
0.29
Georgia-Tennessee
TYS
Knoxville
1,133
1,200,677
338,490
28.19
1.64
96.9
Yellow
6
698
0.21
Georgia-Tennessee total
6,009
7,820,540
1,774,955
22.70
1.69
94.6
Yellow
58
13,595
0.77
System
19,077
25,128,741
5,646,494
22.47
1.68
95.3
Yellow
189
56,197
1.00
1. On-Time % excludes shipments with customer-controlled delay codes AP, CC and CR.
2. Revenue is linehaul plus fuel surcharge; accessorial charges are not included.
3. Claims are counted in the month filed and exclude withdrawn and duplicate claims.
```

## Terminal\_Service\_Scorecard\_2026-02\_UAT.xlsx

[Open the file](inputs/Terminal_Service_Scorecard_2026-02_UAT.xlsx) · Excel workbook, 8 KB

**Sheet: Scorecard**

| Reedy Fork Motor Freight - Terminal Service Scorecard |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Report month: February 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Data as of: 03/04/2026 05:10 ET |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| UAT build 1.0 RC2 - not for distribution |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Code | Terminal | Shipments Delivered | Billed Weight (lb) | Revenue (\$) | Revenue per Cwt (\$) | Avg Transit Days | On-Time % | Prior Month On-Time % | Change (pts) | Status | Claims Filed | Claims (\$) | Claims Ratio % |
| Carolinas West | AVL | Asheville | 1042 | 998298 | 321995 | 32.25 | 1.7 | 97 | 96.8 | 0.2 | Yellow | 4 | 1460 | 0.45 |
| Carolinas West | CAE | Columbia | 1414 | 1762025 | 419875 | 23.83 | 1.76 | 95.1 | 96.2 | -1.1 | Yellow | 8 | 2948 | 0.7 |
| Carolinas West | CLT | Charlotte | 2568 | 3773183 | 760361 | 20.15 | 1.76 | 93.9 | 95.1 | -1.2 | Red | 21 | 4885 | 0.64 |
| Carolinas West | GSP | Greenville | 2608 | 3631688 | 770222 | 21.21 | 1.73 | 96.2 | 97.1 | -0.9 | Yellow | 12 | 3092 | 0.4 |
| Carolinas West total |   |   | 7632 | 10165194 | 2272453 | 24.36 | 1.74 | 95.3 | 96.2 | -0.9 | Yellow | 45 | 12384 | 0.54 |
| Carolinas East | CHS | Charleston | 1384 | 2197439 | 413152 | 18.8 | 1.77 | 93.8 | 93.7 | 0.1 | Red | 11 | 3713 | 0.9 |
| Carolinas East | FLO | Florence | 865 | 754603 | 231410 | 30.67 | 1.72 | 97.5 | 97.9 | -0.4 | Green | 6 | 2210 | 0.95 |
| Carolinas East | GSO | Greensboro | 1607 | 2077138 | 471739 | 22.71 | 1.73 | 95.6 | 96.3 | -0.7 | Yellow | 12 | 4063 | 0.86 |
| Carolinas East | RDU | Raleigh-Durham | 1541 | 1675643 | 441282 | 26.34 | 1.76 | 92.5 | 93.1 | -0.6 | Red | 14 | 2788 | 0.63 |
| Carolinas East total |   |   | 5397 | 6704823 | 1557583 | 24.63 | 1.75 | 94.5 | 95 | -0.5 | Yellow | 43 | 12773 | 0.82 |
| Georgia-Tennessee | AGS | Augusta | 811 | 795277 | 231006 | 29.05 | 1.71 | 95.5 | 96.8 | -1.3 | Yellow | 5 | 1070 | 0.46 |
| Georgia-Tennessee | ATL | Atlanta | 2890 | 4467252 | 854005 | 19.12 | 1.8 | 91.1 | 92.6 | -1.5 | Red | 36 | 11336 | 1.33 |
| Georgia-Tennessee | CHA | Chattanooga | 1075 | 1142835 | 308190 | 26.97 | 1.78 | 95.9 | 95.8 | 0.1 | Yellow | 12 | 2862 | 0.93 |
| Georgia-Tennessee | TYS | Knoxville | 1148 | 1176515 | 335011 | 28.47 | 1.78 | 96.4 | 96.9 | -0.5 | Yellow | 12 | 3848 | 1.15 |
| Georgia-Tennessee total |   |   | 5924 | 7581879 | 1728213 | 25.9 | 1.78 | 93.6 | 94.6 | -1 | Red | 65 | 19116 | 1.11 |
| System |   |   | 18953 | 24451896 | 5558249 | 24.96 | 1.75 | 94.6 | 95.3 | -0.7 | Yellow | 153 | 44274 | 0.8 |
| 1. On-Time % excludes shipments with customer-controlled delay codes AP, CC and CR. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Revenue is linehaul plus fuel surcharge; accessorial charges are not included. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Claims are counted in the month filed and exclude withdrawn and duplicate claims. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

## UAT\_Test\_Results\_form\_BI-F-12.xlsx

[Open the file](inputs/UAT_Test_Results_form_BI-F-12.xlsx) · Excel workbook, 10 KB

**Sheet: Summary**

| UAT Test Results |   |
|---|---|
| Form BI-F-12 rev. 4 (see BI-STD-07) |   |
| Report | Terminal Service Scorecard |
| Requirements document | BRD-0263 v1.2 |
| Build tested | 1.0 RC2 |
| Report month tested | February 2026 |
| Ticket | BI-4817 |
| Tester |   |
| Test dates |   |
| Test cases planned |   |
| Passed |   |
| Failed |   |
| Blocked |   |
| Not run |   |
| Open defects - Severity 1 |   |
| Open defects - Severity 2 |   |
| Open defects - Severity 3 |   |
| Open defects - Severity 4 |   |
| Exit criteria met? (Y/N) |   |
| Recommendation |   |
| Basis for recommendation |   |
| Retest scope |   |
| Tester sign-off / date |   |
| BI Manager sign-off / date |   |
| Business owner sign-off / date |   |

**Sheet: Traceability**

| Req ID | Requirement | Test case ID(s) | Result | Defect ID(s) |
|---|---|---|---|---|
| SCP-1 | Report month |   |   |   |
| SCP-2 | Shipments left out |   |   |   |
| SCP-3 | Terminal assignment |   |   |   |
| SCP-4 | Terminals shown |   |   |   |
| MET-1 | Shipments delivered |   |   |   |
| MET-2 | Billed weight |   |   |   |
| MET-3 | Revenue |   |   |   |
| MET-4 | Revenue per cwt |   |   |   |
| MET-5 | Average transit days |   |   |   |
| MET-6 | On-time % |   |   |   |
| MET-7 | Claims filed |   |   |   |
| MET-8 | Claims dollars |   |   |   |
| MET-9 | Claims ratio |   |   |   |
| ROL-1 | Region and System rows |   |   |   |
| STA-1 | Status |   |   |   |
| PRM-1 | Prior month on-time % |   |   |   |
| PRM-2 | Change |   |   |   |
| LAY-1 | Header |   |   |   |
| LAY-2 | Row and column order |   |   |   |
| LAY-3 | Number formats |   |   |   |
| LAY-4 | Footnotes |   |   |   |

**Sheet: Test Cases**

| Test case ID | Req ID | Test objective | Method / steps | Rows tested | Expected result | Actual result | Result | Defect ID(s) | Evidence (tab / range) |
|---|---|---|---|---|---|---|---|---|---|

**Sheet: Defect Log**

| Defect ID | Req ID(s) | Severity | Title | Where it appears (rows / columns) | Expected | Actual | How to reproduce | Probable cause | Retest | Status |
|---|---|---|---|---|---|---|---|---|---|---|

## cargo\_claims\_20260304.csv

[Open the file](inputs/cargo_claims_20260304.csv) · CSV table, 22 KB

| claim\_no | pro\_no | filed\_dt | claim\_type | resp\_term | disp\_cd | claimed\_amt | paid\_amt |
|---|---|---|---|---|---|---|---|
| C26-00119 | 640230514 | 2026-01-02 | SHT | GSO | OP | 385.77 | 0.00 |
| C26-00120 | 640094627 | 2026-01-02 | LST | SPA | OP | 81.42 | 0.00 |
| C26-00121 | 640238245 | 2026-01-02 | LST | RDU | PD | 266.49 | 266.49 |
| C26-00122 | 640236243 | 2026-01-02 | SHT | CAE | DN | 80.00 | 0.00 |
| C26-00123 | 640205209 | 2026-01-02 | DMG | AVL | OP | 363.74 | 0.00 |
| C26-00124 | 640228269 | 2026-01-02 | SHT | ATL | DN | 202.19 | 0.00 |
| C26-00125 | 640231910 | 2026-01-02 | DMG | TYS | OP | 28.00 | 0.00 |
| C26-00126 | 640218310 | 2026-01-02 | SHT | CAE | OP | 28.00 | 0.00 |
| C26-00127 | 640234470 | 2026-01-05 | SHT | RDU | PD | 179.74 | 179.74 |
| C26-00128 | 640051701 | 2026-01-05 | SHT | ATL | WD | 376.79 | 0.00 |
| C26-00129 | 640230722 | 2026-01-05 | SHT | RDU | PD | 429.94 | 322.46 |
| C26-00130 | 640239584 | 2026-01-05 | DMG | CAE | DN | 294.12 | 0.00 |
| C26-00131 | 640205550 | 2026-01-05 | DMG | CHA | OP | 172.99 | 0.00 |
| C26-00132 | 640228056 | 2026-01-05 | LST | ATL | DN | 52.20 | 0.00 |
| C26-00133 | 640054962 | 2026-01-06 | DMG | GSO | PD | 221.01 | 221.01 |
| C26-00134 | 640197320 | 2026-01-06 | SHT | ATL | OP | 79.49 | 0.00 |
| C26-00135 | 640226486 | 2026-01-06 | SHT | GSP | OP | 328.33 | 0.00 |
| C26-00136 | 640235362 | 2026-01-06 | LST | ATL | OP | 109.19 | 0.00 |
| C26-00137 | 640234984 | 2026-01-06 | DMG | ATL | DN | 183.89 | 0.00 |
| C26-00138 | 640061115 | 2026-01-06 | DMG | ATL | OP | 65.14 | 0.00 |
| C26-00139 | 640141011 | 2026-01-06 | SHT | ATL | PD | 374.42 | 187.21 |
| C26-00140 | 640235238 | 2026-01-06 | DMG | ATL | OP | 168.52 | 0.00 |
| C26-00141 | 640232983 | 2026-01-06 | LST | CLT | OP | 276.31 | 0.00 |
| C26-00142 | 640249325 | 2026-01-07 | SHT | ATL | OP | 86.94 | 0.00 |
| C26-00143 | 640231542 | 2026-01-07 | LST | ATL | PD | 49.59 | 49.59 |
| C26-00144 | 640082606 | 2026-01-07 | DMG | CAE | PD | 75.88 | 75.88 |
| C26-00145 | 640248300 | 2026-01-07 | DMG | GSO | PD | 740.13 | 740.13 |
| C26-00146 | 640230300 | 2026-01-07 | CND | FLO | DU | 77.51 | 0.00 |
| C26-00147 | 640169749 | 2026-01-07 | DMG | GSO | WD | 69.67 | 0.00 |
| C26-00148 | 640236314 | 2026-01-07 | SHT | CLT | PD | 1271.88 | 1271.88 |
| C26-00149 | 640242496 | 2026-01-07 | LST | ATL | PD | 271.67 | 271.67 |
| C26-00150 | 640049249 | 2026-01-08 | DMG | CLT | OP | 632.50 | 0.00 |
| C26-00151 | 640247339 | 2026-01-08 | SHT | GSP | PD | 345.84 | 345.84 |
| C26-00152 | 640143569 | 2026-01-08 | DMG | AGS | OP | 80.01 | 0.00 |
| C26-00153 | 640250236 | 2026-01-08 | SHT | CAE | DN | 86.69 | 0.00 |
| C26-00154 | 640245873 | 2026-01-08 | SHT | ATL | OP | 210.49 | 0.00 |
| C26-00155 | 640097372 | 2026-01-08 | SHT | CHA | OP | 28.00 | 0.00 |
| C26-00156 | 639937655 | 2026-01-08 | LST | ATL | OP | 129.60 | 0.00 |
| C26-00157 | 640082595 | 2026-01-08 | DMG | GSO | OP | 268.22 | 0.00 |
| C26-00158 | 640225429 | 2026-01-08 | DMG | AVL | OP | 246.44 | 0.00 |
| C26-00159 | 640226313 | 2026-01-08 | DMG | GSP | OP | 167.96 | 0.00 |
| C26-00160 | 640018878 | 2026-01-08 | SHT | SPA | DN | 109.48 | 0.00 |
| C26-00161 | 640229077 | 2026-01-08 | SHT | CAE | DU | 268.81 | 0.00 |
| C26-00162 | 640033382 | 2026-01-09 | SHT | AVL | PD | 66.32 | 33.16 |
| C26-00163 | 640017960 | 2026-01-09 | DMG | SPA | DN | 167.99 | 0.00 |
| C26-00164 | 640143339 | 2026-01-09 | SHT | AVL | DN | 122.57 | 0.00 |
| C26-00165 | 640234051 | 2026-01-09 | DMG | GSO | OP | 28.00 | 0.00 |
| C26-00166 | 640238491 | 2026-01-09 | DMG | ATL | DU | 249.36 | 0.00 |
| C26-00167 | 640004142 | 2026-01-09 | SHT | GSO | OP | 356.45 | 0.00 |
| C26-00168 | 639963973 | 2026-01-09 | DMG | CLT | OP | 122.76 | 0.00 |
| C26-00169 | 639964754 | 2026-01-12 | DMG | GSP | PD | 87.51 | 87.51 |
| C26-00170 | 640213474 | 2026-01-12 | LST | GSP | OP | 739.97 | 0.00 |
| C26-00171 | 640112913 | 2026-01-12 | DMG | AGS | PD | 404.55 | 404.55 |
| C26-00172 | 640228494 | 2026-01-12 | SHT | CHA | OP | 326.14 | 0.00 |
| C26-00173 | 640036733 | 2026-01-12 | DMG | FLO | PD | 222.30 | 222.30 |
| C26-00174 | 640254528 | 2026-01-12 | SHT | CHS | PD | 564.29 | 564.29 |
| C26-00175 | 640245035 | 2026-01-12 | DMG | RDU | OP | 146.50 | 0.00 |
| C26-00176 | 640234452 | 2026-01-12 | DMG | RDU | PD | 147.20 | 147.20 |
| C26-00177 | 639944783 | 2026-01-12 | DMG | RDU | OP | 306.77 | 0.00 |

… (361 more rows in the original file)

## scorecard\_reference\_data.xlsx

[Open the file](inputs/scorecard_reference_data.xlsx) · Excel workbook, 12 KB

**Sheet: Terminals**

| terminal\_code | scorecard\_name | region | region\_order | location | doors | status |
|---|---|---|---|---|---|---|
| AVL | Asheville | Carolinas West | 1 | Asheville, NC | 24 | Active |
| CAE | Columbia | Carolinas West | 1 | West Columbia, SC | 40 | Active |
| CLT | Charlotte | Carolinas West | 1 | Charlotte, NC | 84 | Active |
| GSP | Greenville-Spartanburg | Carolinas West | 1 | Greer, SC | 92 | Active |
| CHS | Charleston | Carolinas East | 2 | North Charleston, SC | 44 | Active |
| FLO | Florence | Carolinas East | 2 | Florence, SC | 22 | Active |
| GSO | Greensboro | Carolinas East | 2 | Greensboro, NC | 52 | Active |
| RDU | Raleigh-Durham | Carolinas East | 2 | Morrisville, NC | 46 | Active |
| AGS | Augusta | Georgia-Tennessee | 3 | Augusta, GA | 20 | Active |
| ATL | Atlanta | Georgia-Tennessee | 3 | Forest Park, GA | 96 | Active |
| CHA | Chattanooga | Georgia-Tennessee | 3 | Chattanooga, TN | 28 | Active |
| TYS | Knoxville | Georgia-Tennessee | 3 | Knoxville, TN | 32 | Active |

**Sheet: Legacy\_Codes**

| legacy\_code | legacy\_name | current\_code | effective | note |
|---|---|---|---|---|
| GVL | Greenville (Mauldin Rd) | GSP | 2019-06-03 | Moved to Greer facility |
| MCN | Macon | ATL | 2023-03-27 | Closed; freight served from ATL |
| SPA | Spartanburg | GSP | 2025-12-01 | Merged into GSP. Code still arrives on EDI tenders from customers with older routing guides, and stays on claims against freight handled before the merger. |

**Sheet: Delay\_Codes**

| delay\_cd | description | customer\_controlled |
|---|---|---|
| AP | Consignee requires delivery appointment | Y |
| CC | Consignee closed | Y |
| CR | Held at customer request | Y |
| DR | Driver hours of service / driver unavailable | N |
| EQ | Equipment failure | N |
| LH | Late linehaul arrival | N |
| MS | Missorted / misloaded | N |
| SH | Short on arrival, located later | N |
| WX | Weather | N |
| (blank) | No exception recorded | N |

**Sheet: Operating\_Calendar**

| date | day | operating\_day | holiday |
|---|---|---|---|
| 2026-01-01 | Thu | N | New Year's Day |
| 2026-01-02 | Fri | Y |   |
| 2026-01-03 | Sat | N |   |
| 2026-01-04 | Sun | N |   |
| 2026-01-05 | Mon | Y |   |
| 2026-01-06 | Tue | Y |   |
| 2026-01-07 | Wed | Y |   |
| 2026-01-08 | Thu | Y |   |
| 2026-01-09 | Fri | Y |   |
| 2026-01-10 | Sat | N |   |
| 2026-01-11 | Sun | N |   |
| 2026-01-12 | Mon | Y |   |
| 2026-01-13 | Tue | Y |   |
| 2026-01-14 | Wed | Y |   |
| 2026-01-15 | Thu | Y |   |
| 2026-01-16 | Fri | Y |   |
| 2026-01-17 | Sat | N |   |
| 2026-01-18 | Sun | N |   |
| 2026-01-19 | Mon | N | Martin Luther King Jr. Day |
| 2026-01-20 | Tue | Y |   |
| 2026-01-21 | Wed | Y |   |
| 2026-01-22 | Thu | Y |   |
| 2026-01-23 | Fri | Y |   |
| 2026-01-24 | Sat | N |   |
| 2026-01-25 | Sun | N |   |
| 2026-01-26 | Mon | Y |   |
| 2026-01-27 | Tue | Y |   |
| 2026-01-28 | Wed | Y |   |
| 2026-01-29 | Thu | Y |   |
| 2026-01-30 | Fri | Y |   |
| 2026-01-31 | Sat | N |   |
| 2026-02-01 | Sun | N |   |
| 2026-02-02 | Mon | Y |   |
| 2026-02-03 | Tue | Y |   |
| 2026-02-04 | Wed | Y |   |
| 2026-02-05 | Thu | Y |   |
| 2026-02-06 | Fri | Y |   |
| 2026-02-07 | Sat | N |   |
| 2026-02-08 | Sun | N |   |
| 2026-02-09 | Mon | Y |   |
| 2026-02-10 | Tue | Y |   |
| 2026-02-11 | Wed | Y |   |
| 2026-02-12 | Thu | Y |   |
| 2026-02-13 | Fri | Y |   |
| 2026-02-14 | Sat | N |   |
| 2026-02-15 | Sun | N |   |
| 2026-02-16 | Mon | N | Presidents' Day |
| 2026-02-17 | Tue | Y |   |
| 2026-02-18 | Wed | Y |   |
| 2026-02-19 | Thu | Y |   |
| 2026-02-20 | Fri | Y |   |
| 2026-02-21 | Sat | N |   |
| 2026-02-22 | Sun | N |   |
| 2026-02-23 | Mon | Y |   |
| 2026-02-24 | Tue | Y |   |
| 2026-02-25 | Wed | Y |   |
| 2026-02-26 | Thu | Y |   |
| 2026-02-27 | Fri | Y |   |
| 2026-02-28 | Sat | N |   |

… (31 more rows in the original file)

**Sheet: Field\_Notes**

| file | field | meaning |
|---|---|---|
| tms\_shipments | pro\_no | Shipment (PRO) number. One row per PRO. |
| tms\_shipments | bill\_type | PPD prepaid, COL collect, TPB third-party, CMT company material (non-revenue) |
| tms\_shipments | status | DL delivered, OD out for delivery, IT in transit, VD voided. A voided bill keeps whatever dates it had when it was voided. |
| tms\_shipments | orig\_term / dest\_term | Origin and destination terminal as billed. Not translated from legacy codes. |
| tms\_shipments | pickup\_dt / due\_dt / deliv\_dt | Pickup date, service due date, actual delivery date. deliv\_dt is blank until delivered. TMS sets due\_dt using the operating calendar. |
| tms\_shipments | delay\_cd | Last delay code entered on the shipment; see Delay\_Codes |
| tms\_shipments | wgt\_lb | Billed weight, pounds |
| tms\_shipments | lh\_rev / fsc\_rev / acc\_rev | Linehaul, fuel surcharge and accessorial revenue, dollars |
| cargo\_claims | claim\_no / pro\_no | Claim number and the PRO claimed against. Claims may be filed up to nine months after delivery, so many PROs are older than the shipment extract. |
| cargo\_claims | filed\_dt | Date the claim was filed |
| cargo\_claims | claim\_type | DMG damage, SHT shortage, LST loss, CND concealed damage |
| cargo\_claims | resp\_term | Responsible terminal as recorded by Cargo Claims. Not translated from legacy codes. |
| cargo\_claims | disp\_cd | OP open, PD paid, DN denied, WD withdrawn, DU duplicate |
| cargo\_claims | claimed\_amt / paid\_amt | Amount claimed, amount paid, dollars |

**Sheet: Extract\_Control**

| file | measure | value |
|---|---|---|
| tms\_shipments\_20260304.csv | Warehouse load | 03/04/2026 05:10 ET |
| tms\_shipments\_20260304.csv | Selection | Delivered 01/29/2026 or later, plus bills with no delivery date picked up 01/29/2026 or later |
| tms\_shipments\_20260304.csv | Rows | 24916 |
| tms\_shipments\_20260304.csv | Distinct pro\_no | 24916 |
| tms\_shipments\_20260304.csv | Sum wgt\_lb | 32141173 |
| tms\_shipments\_20260304.csv | Sum lh\_rev | 5,629,792.64 |
| tms\_shipments\_20260304.csv | Sum fsc\_rev | 1,622,741.15 |
| tms\_shipments\_20260304.csv | Sum acc\_rev | 395766 |
| cargo\_claims\_20260304.csv | Warehouse load | 03/04/2026 05:10 ET |
| cargo\_claims\_20260304.csv | Selection | Filed 01/01/2026 or later |
| cargo\_claims\_20260304.csv | Rows | 420 |
| cargo\_claims\_20260304.csv | Sum claimed\_amt | 123035 |
| Both | Pulled by | Mason Morrison, Data Warehouse, from the same load the UAT report reads |

## tms\_shipments\_20260304.csv

[Open the file](inputs/tms_shipments_20260304.csv) · CSV table, 1.9 MB

| pro\_no | bill\_type | status | orig\_term | dest\_term | pickup\_dt | due\_dt | deliv\_dt | delay\_cd | wgt\_lb | lh\_rev | fsc\_rev | acc\_rev |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 640287127 | PPD | DL | CAE | CLT | 2026-01-22 | 2026-01-26 | 2026-01-29 | CR | 914 | 174.77 | 49.81 | 0.00 |
| 640287481 | PPD | DL | CHS | GSP | 2026-01-22 | 2026-01-26 | 2026-01-29 | AP | 3823 | 594.61 | 169.46 | 35.00 |
| 640288429 | PPD | DL | TYS | RDU | 2026-01-22 | 2026-01-27 | 2026-01-29 |   | 363 | 111.20 | 31.69 | 0.00 |
| 640288643 | TPB | DL | GSO | RDU | 2026-01-22 | 2026-01-26 | 2026-01-29 | CR | 843 | 171.16 | 48.78 | 0.00 |
| 640288969 | TPB | DL | TYS | ATL | 2026-01-22 | 2026-01-26 | 2026-01-29 | AP | 1006 | 190.40 | 54.26 | 0.00 |
| 640289052 | PPD | DL | RDU | ATL | 2026-01-22 | 2026-01-26 | 2026-01-29 | AP | 2104 | 293.39 | 83.62 | 0.00 |
| 640289293 | TPB | DL | RDU | ATL | 2026-01-22 | 2026-01-27 | 2026-01-29 |   | 5433 | 565.11 | 161.06 | 0.00 |
| 640289779 | COL | DL | GSO | AVL | 2026-01-23 | 2026-01-27 | 2026-01-29 | AP | 426 | 116.65 | 33.25 | 0.00 |
| 640289833 | TPB | DL | AGS | AVL | 2026-01-23 | 2026-01-27 | 2026-01-29 | LH | 106 | 92.00 | 26.22 | 0.00 |
| 640290014 | TPB | DL | FLO | CAE | 2026-01-23 | 2026-01-27 | 2026-01-29 | CC | 363 | 99.03 | 28.22 | 0.00 |
| 640290129 | PPD | DL | GSO | CAE | 2026-01-23 | 2026-01-28 | 2026-01-29 | CR | 298 | 92.00 | 26.22 | 0.00 |
| 640290446 | COL | DL | GSO | CLT | 2026-01-23 | 2026-01-27 | 2026-01-30 | LH | 2358 | 299.92 | 85.48 | 0.00 |
| 640290842 | COL | DL | FLO | GSP | 2026-01-23 | 2026-01-27 | 2026-01-29 | WX | 428 | 108.30 | 30.87 | 35.00 |
| 640291040 | PPD | DL | CLT | GSP | 2026-01-23 | 2026-01-27 | 2026-01-29 | AP | 398 | 92.00 | 26.22 | 0.00 |
| 640291056 | PPD | DL | AGS | GSP | 2026-01-23 | 2026-01-28 | 2026-01-29 | CC | 201 | 92.00 | 26.22 | 35.00 |
| 640291159 | TPB | DL | FLO | CHS | 2026-01-23 | 2026-01-27 | 2026-01-29 | CR | 769 | 137.49 | 39.18 | 78.50 |
| 640291479 | PPD | DL | CHA | GSO | 2026-01-23 | 2026-01-28 | 2026-02-02 | CR | 985 | 214.00 | 60.99 | 0.00 |
| 640291519 | PPD | DL | ATL | GSO | 2026-01-23 | 2026-01-28 | 2026-01-29 | MS | 437 | 94.95 | 27.06 | 0.00 |
| 640291705 | PPD | DL | CHA | GSO | 2026-01-23 | 2026-01-28 | 2026-01-29 | AP | 212 | 92.00 | 26.22 | 0.00 |
| 640292056 | TPB | DL | CHS | AGS | 2026-01-23 | 2026-01-26 | 2026-01-29 | LH | 1871 | 338.11 | 96.36 | 0.00 |
| 640292232 | PPD | DL | CHS | ATL | 2026-01-23 | 2026-01-28 | 2026-01-30 | AP | 317 | 92.00 | 26.22 | 0.00 |
| 640292362 | PPD | DL | GSP | ATL | 2026-01-23 | 2026-01-27 | 2026-01-29 | DR | 1772 | 260.32 | 74.19 | 0.00 |
| 640292371 | TPB | DL | GSO | ATL | 2026-01-23 | 2026-01-26 | 2026-01-29 | CR | 1785 | 247.20 | 70.45 | 0.00 |
| 640292443 | PPD | DL | AGS | ATL | 2026-01-23 | 2026-01-26 | 2026-01-30 | CR | 10602 | 990.78 | 282.37 | 96.00 |
| 640292526 | COL | DL | CHA | ATL | 2026-01-23 | 2026-01-26 | 2026-01-29 | DR | 735 | 125.06 | 35.64 | 78.50 |
| 640292720 | COL | DL | GSO | TYS | 2026-01-23 | 2026-01-28 | 2026-01-30 | AP | 496 | 150.82 | 42.98 | 78.50 |
| 640292921 | PPD | DL | CLT | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 244 | 92.00 | 26.22 | 96.00 |
| 640292934 | TPB | DL | CHA | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 1771 | 363.12 | 103.49 | 0.00 |
| 640292947 | TPB | DL | AGS | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 1895 | 418.14 | 119.17 | 35.00 |
| 640292962 | TPB | DL | GSP | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 310 | 92.00 | 26.22 | 0.00 |
| 640292981 | PPD | DL | GSP | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 687 | 175.89 | 50.13 | 0.00 |
| 640292999 | PPD | DL | FLO | AVL | 2026-01-26 | 2026-01-28 | 2026-01-29 | AP | 505 | 150.42 | 42.87 | 0.00 |
| 640293000 | TPB | DL | GSP | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 113 | 92.00 | 26.22 | 0.00 |
| 640293002 | TPB | DL | GSP | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 249 | 92.00 | 26.22 | 35.00 |
| 640293007 | PPD | DL | CAE | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 416 | 129.71 | 36.97 | 0.00 |
| 640293015 | PPD | DL | FLO | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 551 | 172.80 | 49.25 | 96.00 |
| 640293019 | TPB | DL | GSO | AVL | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 865 | 247.73 | 70.60 | 0.00 |
| 640293046 | PPD | DL | ATL | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 1235 | 223.48 | 63.69 | 0.00 |
| 640293093 | PPD | DL | AGS | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 2133 | 361.54 | 103.04 | 0.00 |
| 640293103 | PPD | DL | ATL | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 1749 | 282.62 | 80.55 | 0.00 |
| 640293111 | COL | DL | CLT | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 491 | 119.98 | 34.19 | 78.50 |
| 640293128 | PPD | DL | AGS | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 445 | 111.33 | 31.73 | 0.00 |
| 640293167 | COL | DL | ATL | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 1544 | 269.93 | 76.93 | 0.00 |
| 640293173 | PPD | DL | CAE | CAE | 2026-01-26 | 2026-01-27 | 2026-01-29 | CR | 607 | 120.83 | 34.44 | 0.00 |
| 640293176 | TPB | DL | ATL | CAE | 2026-01-26 | 2026-01-27 | 2026-01-30 | AP | 624 | 159.49 | 45.45 | 0.00 |
| 640293205 | PPD | DL | ATL | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 658 | 157.55 | 44.90 | 0.00 |
| 640293208 | PPD | DL | TYS | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 2528 | 391.67 | 111.63 | 0.00 |
| 640293246 | PPD | DL | AGS | CAE | 2026-01-26 | 2026-01-28 | 2026-02-02 | CR | 277 | 92.00 | 26.22 | 0.00 |
| 640293257 | PPD | DL | AVL | CAE | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 2189 | 379.70 | 108.21 | 0.00 |
| 640293300 | PPD | DL | RDU | CLT | 2026-01-26 | 2026-01-29 | 2026-01-29 | AP | 1219 | 188.35 | 53.68 | 78.50 |
| 640293301 | PPD | DL | RDU | CLT | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 168 | 92.00 | 26.22 | 0.00 |
| 640293312 | PPD | DL | RDU | CLT | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 250 | 92.00 | 26.22 | 0.00 |
| 640293326 | PPD | DL | RDU | CLT | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 1223 | 236.17 | 67.31 | 0.00 |
| 640293333 | COL | DL | AGS | CLT | 2026-01-26 | 2026-01-28 | 2026-01-29 | DR | 963 | 195.75 | 55.79 | 0.00 |
| 640293339 | TPB | DL | CHS | CLT | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 1536 | 253.86 | 72.35 | 78.50 |
| 640293348 | COL | DL | CHA | CLT | 2026-01-26 | 2026-01-28 | 2026-01-29 | DR | 718 | 138.56 | 39.49 | 0.00 |
| 640293356 | PPD | DL | CHA | CLT | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 745 | 123.04 | 35.07 | 78.50 |
| 640293368 | COL | DL | CHS | CLT | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 1435 | 226.07 | 64.43 | 0.00 |
| 640293396 | PPD | DL | FLO | CLT | 2026-01-26 | 2026-01-29 | 2026-01-29 |   | 225 | 92.00 | 26.22 | 0.00 |

… (24,857 more rows in the original file)
