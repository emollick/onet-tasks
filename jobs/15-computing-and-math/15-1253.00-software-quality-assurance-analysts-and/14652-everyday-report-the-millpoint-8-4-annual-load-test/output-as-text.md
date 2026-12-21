# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MP84\_Performance\_Test\_Report\_2026.pdf

[Open the file](output/MP84_Performance_Test_Report_2026.pdf) · PDF, 669 KB

```
--- page 1 of 8 ---
MillPoint 8.4: Annual Performance Test 2026
For Three Runs Joint Tax Bureau, under Schedule C of Agreement TR-2022-07
Issued June 22, 2026. Prepared by Ama Yang, Quality Assurance. Test runs by Jose Woods.
Overall result: Does not meet Schedule C
Three of the six requirements were met and three were not. With the number of users the agreement 
calls for, taxpayers could sign in, search and pay within the time limits, but opening the tax bill took 
too long. With half as many users again, bills and receipts were very slow and some were refused.
Requirement
Required
Measured
Result
C-1 Load
300 taxpayers and 20 counter staff 
using the system at once for 60 
minutes
300 and 20 throughout, 10:10 to 11:10 
a.m., June 16
Met
C-2 Response time
95 of every 100 transactions of each 
type finish within that type’s time limit
View bill: 4.71 seconds; the limit is 4.00. 
The other 10 types were within their limits
Not met
C-3 Failed 
transactions
No more than 0.50% of all 
transactions and 0.25% of payments
0.11% of all (35 of 31,276); 0.18% of 
payments (4 of 2,259)
Met
C-4 Payments 
completed
At least 1,500 online payments in the 
hour
1,734
Met
C-5 Load at 150 
percent
450 taxpayers and 30 counter staff 
for 15 minutes: each type within 1.5 
times its limit; no more than 1.00% 
failed
View bill 14.88, online receipt 13.06 and 
counter receipt 12.74 seconds; the limit for 
each is 6.00. 1.92% failed (214 of 11,118)
Not met
C-6 Servers
Over the hour, no server averages 
more than 70% processor use or 
85% memory use
Highest processor 73.3% (DOC1, the 
server that makes the PDF bills and 
receipts); highest memory 75.7% (DB1)
Not met
What this would mean for a taxpayer

Viewing a bill with 300 taxpayers online at once. Every bill opened, but about 1 in 9 took longer 
than 4 seconds. The slowest took 9.11 seconds.

Viewing a bill with 450 online. Bills that opened typically took about 12 seconds. About 1 in 12 
requests was refused, so the taxpayer would get an error in place of the bill.

Paying a bill. Payment stayed within its time limit at both levels. With 450 online, all 577 payments in 
the 15 minutes were accepted, but about 1 in 11 online receipts was then refused. That taxpayer’s 
payment would have gone through with no receipt shown.
Cause and next step
The server that makes the PDF bills and receipts does not have enough processor capacity for the work 
version 8.4 gives it. The evidence is in section 8. It does not settle which of two changes in 8.4 added the 
work: the new two-page bill, or the new version of the software that makes the PDFs.
As of June 18, Fallowfield had not decided on or scheduled a correction. Once one is made, the 
agreement requires all six requirements to be tested again. Version 8.4 is planned to go into service on 
June 27. Bills are mailed on July 1.
Fallowfield Municipal Software, Inc.   MillPoint 8.4 Annual Performance Test, June 2026
Page 1

--- page 2 of 8 ---
1. What was tested
Build 8.4.0.2217, the build planned for production on July 1, 2026. The test was run with Apache JMeter 5.6.3 from a 
separate machine (LG1), using the test plan MP84_peak_step.jmx. “Session” below means one simulated user.
Table 1. Periods counted (Eastern Daylight Time)
Period and use
Date
Counted
Minutes
Taxpayer + 
counter 
sessions
Transactions
C-1 to C-4, C-6: the measured hour
Tue, June 16
10:10:00 up to 11:10:00
60
300 + 20
31,276
C-5: 150 percent load
Wed, June 17
10:25:00 up to 10:40:00
15
450 + 30
11,118
For information: repeat at 100 percent
Wed, June 17
10:05:00 up to 10:20:00
15
300 + 20
7,822
For information: 200 percent load
Wed, June 17
10:45:00 up to 11:00:00
15
600 + 40
14,974
Start-up and shut-down time is left out, as C-7(a) requires. On June 16 the last session started at 10:09:58, on June 17 the last 
sessions for 100, 150 and 200 percent started at 10:04:59, 10:24:58 and 10:44:58. Every transaction that started in a counted 
period is included, even if it ended later.
A first attempt at the peak run on June 15 was stopped after six minutes because the payment simulator still had its 
2025 certificate and every payment was failing. No measured period was reached and its results file was deleted. 
Nothing from it is used here.
2. Test environment and how it differed from production
The test ran in MP-PERF, checked against production on June 12. Every server in MP-PERF has the same 
processors, memory and operating system (Windows Server 2022) as its production counterpart. One production 
server, DB2, has no counterpart.
Table 2. Servers
Server
Role
Processors (vCPU)
Memory, GB
WEB1
Web server, taxpayer portal
4
16
WEB2
Web server, taxpayer portal and counter
4
16
APP1
Application services
8
32
DOC1
PDF bills, online receipts, counter receipts
4
16
DB1
SQL Server database
8
64
DB2 (production only)
Read-only copy for staff reports
4
32
Software was the same as planned for production on July 1: MillPoint 8.4.0.2217, SQL Server 2022 CU18, IIS 10.0, document 
service 3.1.0 with 4 render workers and a queue limit of 30, and a payment time-out of 30 seconds. Production is on MillPoint 
8.2.6.2011 until the upgrade planned for June 27. That version was not part of this test.
Table 3. Every recorded difference from production
Item
In the test
In production
Bearing on the results
Payment 
processor
Simulator. Answers in a fixed 1.2 seconds 
and approves every payment
Live card and e-check 
processor
Submit payment will be faster or 
slower as the live processor is. 
Declined payments were not tested.
Receipt e-mail
Captured, not sent
Sent through the mail 
relay
Delivery of e-mail was not tested.
DB2
Not present
Used for staff reports
The pages tested do not read from it.
Firewall
Test traffic started inside the network and 
did not cross the web application firewall
All taxpayer traffic 
crosses it
Any delay from the firewall or the 
public internet is not in these times.
Data
Copy of production from May 29, 2026: all 
41,212 parcels, with names and account 
numbers masked; 2026 bills from the June 
3 trial billing run; test passwords
Live data
Same number of parcels, bills 
(41,212) and logins (23,874). 
Payments after May 29 are missing. 
6,000 accounts were used.
Fallowfield Municipal Software, Inc.   MillPoint 8.4 Annual Performance Test, June 2026
Page 2

--- page 3 of 8 ---
3. The measured hour
Tuesday, June 16, 2026, 10:10 to 11:10 a.m., with 300 taxpayer and 20 counter sessions.
Table 4. Response time by transaction, in seconds
Transaction
Run
Failed
Mean
Median
95th pct
Longest
C-2 limit
Result
T01 Open home page
4,884
1
0.66
0.61
1.12
2.40
2.00
Met
T02 Sign in
4,901
15
1.13
1.06
1.94
3.84
3.00
Met
T03 Parcel search
4,917
15
1.32
1.22
2.34
4.52
3.00
Met
T04 View bill
4,912
0
2.86
2.63
4.71
9.11
4.00
Not met
T05 Payment entry
1,740
0
0.94
0.88
1.59
2.60
3.00
Met
T06 Submit payment
1,738
4
3.39
3.23
4.99
6.61
6.00
Met
T07 Online receipt
1,728
0
1.09
0.73
2.83
6.31
4.00
Met
T08 Sign out
4,892
0
0.36
0.34
0.60
1.58
2.00
Met
K01 Counter lookup
521
0
0.76
0.71
1.30
1.90
2.00
Met
K02 Post counter payment
521
0
1.23
1.16
2.09
4.11
3.00
Met
K03 Print counter receipt
522
0
1.10
0.71
2.77
6.84
4.00
Met
All
31,276
35
Times are for successful transactions (C-7(d)), on the same footing as last year. The 4 failed Submit payment transactions each ran 
for 30 seconds, the longest 30.11, before timing out. Of the 4,912 bill views, 558 (11.36%) took longer than 4.00 seconds.
4. Failed transactions
A failed transaction is one JMeter recorded as failed. None has been left out because of its cause (C-7(e)).
Table 5. Failed transactions by response code
Transaction
Code
Measured 
hour
150%
200%
What is known of the cause
T01 Open home page
502
1
0
1
Not known. A dropped connection at WEB2. Nothing in the 
logs.
T02 Sign in
500
15
2
7
Session table lock when two sign-ins arrive together (APP1 
log). Known defect MP-3127, open since 8.2. A second try 
works.
T03 Parcel search
200
15
4
7
A fault in the test, not in MillPoint. The page came back 
complete, but these parcels are tax exempt and show “No 
tax due”; the test looks for “Amount due.” The check is to be 
changed before the test is next used (MP-3391). Counted 
as failed.
T04 View bill
503
0
145
726
DOC1 refused the request because 30 were already 
waiting. See section 8.
T06 Submit payment
504
4
0
0
The payment simulator restarted at 10:47:18 and was back 
at 10:47:30. These four payments were submitted from 
10:47:20 to 10:47:23 and got no answer in 30 seconds. Not 
a MillPoint fault. A check that day found no payment 
approved and not posted.
T07 Online receipt
503
0
53
241
As T04.
K03 Print counter receipt
503
0
10
74
As T04.
All
35
214
1,056
Against C-3: 0.11% of all transactions failed (limit 0.50%). Of payment transactions, T06 and K02 together, 0.18% failed, 4 of 2,259 
(limit 0.25%).
Fallowfield Municipal Software, Inc.   MillPoint 8.4 Annual Performance Test, June 2026
Page 3

--- page 4 of 8 ---
5. The measured hour in charts
Figure 1. T04, T06, T07 and K03: 95th percentile response time for each five minutes
View bill was over 4.00 seconds in 11 of the 12 five-minute intervals. The first was the slowest, at 6.65 seconds, but 
the requirement would have been missed without it.
Figure 2. The other seven transactions: 95th percentile response time for each five minutes
Figure 3. Processor use by server, each minute
Fallowfield Municipal Software, Inc.   MillPoint 8.4 Annual Performance Test, June 2026
Page 4

--- page 5 of 8 ---
Table 6. Servers, average over the measured hour
Server
Processor, % (limit 70)
Memory, % (limit 85)
Result
WEB1
27.3
56.4
Met
WEB2
28.2
56.9
Met
APP1
45.9
66.0
Met
DOC1
73.3
56.3
Not met
DB1
42.1
75.7
Met
6. Load above 100 percent
150 percent: 450 taxpayer and 30 counter sessions
Wednesday, June 17, 2026, 10:25 to 10:40 a.m. 11,118 transactions were run and 214 failed (1.92%; the limit is 
1.00%).
Table 7. 150 percent load, in seconds
Transaction
Run
Failed
Median
95th pct
Longest
C-5 limit
Result
2025, 
95th pct
T01 Open home page
1,753
0
0.65
1.20
1.81
3.00
Met
1.18
T02 Sign in
1,768
2
1.13
2.14
4.28
4.50
Met
2.16
T03 Parcel search
1,774
4
1.33
2.55
4.72
4.50
Met
2.58
T04 View bill
1,780
145
11.91
14.88
16.75
6.00
Not met
2.97
T05 Payment entry
588
0
0.95
1.61
2.96
4.50
Met
1.66
T06 Submit payment
577
0
3.53
5.64
7.87
9.00
Met
5.41
T07 Online receipt
579
53
10.21
13.06
14.45
6.00
Not met
1.44
T08 Sign out
1,754
0
0.34
0.60
1.06
3.00
Met
0.60
K01 Counter lookup
181
0
0.74
1.49
2.53
3.00
Met
1.47
K02 Post counter payment
183
0
1.27
2.31
3.20
4.50
Met
2.35
K03 Print counter receipt
181
10
10.19
12.74
14.12
6.00
Not met
1.39
200 percent: 600 taxpayer and 40 counter sessions
June 17, 2026, 10:45 to 11:00 a.m. This load was run for information and no limit applies to it. 14,974 transactions 
were run and 1,056 failed (7.05%). About 3 in 10 requests for a PDF bill or receipt were refused.
Table 8. 200 percent load, in seconds
Transaction
Run
Failed
Median
95th pct
Longest
T01 Open home page
2,341
1
0.69
1.24
2.14
T02 Sign in
2,358
7
1.20
2.26
4.73
T03 Parcel search
2,372
7
1.46
2.75
5.26
T04 View bill
2,364
726
13.10
15.13
17.18
T05 Payment entry
821
0
0.99
1.83
3.88
T06 Submit payment
810
0
3.68
5.78
10.46
T07 Online receipt
806
241
11.33
13.28
14.23
T08 Sign out
2,350
0
0.36
0.64
1.26
K01 Counter lookup
250
0
0.84
1.59
2.30
K02 Post counter payment
248
0
1.37
2.62
3.53
K03 Print counter receipt
254
74
11.33
13.21
14.24
Fallowfield Municipal Software, Inc.   MillPoint 8.4 Annual Performance Test, June 2026
Page 5

--- page 6 of 8 ---
Table 9. Servers above 100 percent load, averages
Server
150%: processor, %
150%: memory, %
200%: processor, %
200%: memory, %
WEB1
37.6
57.2
49.2
58.2
WEB2
38.8
57.6
51.2
58.6
APP1
63.4
66.8
83.3
67.9
DOC1
96.6
58.4
96.8
61.0
DB1
57.5
76.6
74.6
77.5
At 200 percent, APP1 and DB1 also averaged more than 70 percent processor use. C-6 applies only to the measured hour.
7. Comparison with 2025
The 2025 test of MillPoint 8.2 (build 8.2.3.1904) used the same load, the same length of time and the same servers, 
so the two can be compared directly. The 2025 figures are copied from last year’s report; its result files were not 
rechecked.
Table 10. Measured hour, 2025 and 2026, in seconds
Transaction
Run 2025
Run 2026
Failed 
2025
Failed 
2026
Median 
2025
Median 
2026
95th 
2025
95th 
2026
Change, 
95th
T01 Open home page
4,902
4,884
1
1
0.60
0.61
1.09
1.12
+0.03
T02 Sign in
4,914
4,901
13
15
1.04
1.06
1.95
1.94
−0.01
T03 Parcel search
4,921
4,917
11
15
1.23
1.22
2.37
2.34
−0.03
T04 View bill
4,917
4,912
0
0
1.41
2.63
2.31
4.71
+2.40
T05 Payment entry
1,749
1,740
0
0
0.86
0.88
1.55
1.59
+0.04
T06 Submit payment
1,755
1,738
2
4
3.18
3.23
4.78
4.99
+0.21
T07 Online receipt
1,751
1,728
0
0
0.69
0.73
1.21
2.83
+1.62
T08 Sign out
4,908
4,892
0
0
0.34
0.34
0.59
0.60
+0.01
K01 Counter lookup
524
521
0
0
0.72
0.71
1.34
1.30
−0.04
K02 Post counter payment
522
521
1
0
1.14
1.16
2.06
2.09
+0.03
K03 Print counter receipt
523
522
0
0
0.66
0.71
1.16
2.77
+1.61
All
31,386
31,276
28
35
Table 11. Servers and requirements, 2025 and 2026
2025 (MillPoint 8.2)
2026 (MillPoint 8.4)
WEB1: processor / memory, %
26.8 / 55.9
27.3 / 56.4
WEB2: processor / memory, %
27.5 / 56.3
28.2 / 56.9
APP1: processor / memory, %
45.1 / 65.2
45.9 / 66.0
DOC1: processor / memory, %
35.6 / 52.7
73.3 / 56.3
DB1: processor / memory, %
41.3 / 74.9
42.1 / 75.7
Failed, all transactions
0.09%
0.11%
Failed, payment transactions
0.13%
0.18%
Online payments completed
1,753
1,734
Failed at 150 percent load
0.11%
1.92%
Overall result
Meets Schedule C
Does not meet Schedule C
Only the three transactions that use DOC1 changed by more than a quarter of a second at the 95th percentile: View bill, Online 
receipt and Print counter receipt. DOC1’s average processor use doubled. The other servers rose by about one point or less. The 
11 failed parcel searches in 2025 had the same symptom as this year’s 15. Their cause was not investigated at the time.
Fallowfield Municipal Software, Inc.   MillPoint 8.4 Annual Performance Test, June 2026
Page 6

--- page 7 of 8 ---
8. Requirements not met: cause and retest
Table 12. Requirements not met
Requirement
What was not met
Cause
Retest
C-2 Response time
T04 View bill
DOC1 short of processor capacity
C-1 to C-6, all
C-5 Load at 150 percent
T04, T07 and K03 response times; 
failure rate
DOC1 at full capacity; queue full; 
requests refused
C-1 to C-6, all
C-6 Servers
DOC1 average processor use
Making PDFs on DOC1
C-1 to C-6, all
What the evidence shows

The slowdown is only where DOC1 is used. T04, T07 and K03 each fetch a PDF made on DOC1. They are the 
three that slowed. The other eight stayed within their limits even at 150 percent.

The same number of PDFs took twice the processor use. DOC1 handled 7,162 PDF requests in the 
measured hour this year and 7,191 last year. Its average processor use was 73.3% against 35.6%.

The processor is what ran short. By process, the render workers (the part of the document service that makes 
PDFs) accounted for nearly all of DOC1’s processor use in the measured hour. Its disk averaged 7.8% busy and 
its memory 56.3%.

DOC1 tops out at about 155 to 160 PDFs a minute. At 150 percent load it was asked for 169 a minute and 
made 155. At 200 percent it was asked for 228 and made 159. Its processor averaged about 97% at both. At that 
rate, a request joining a full queue waits about 11 to 12 seconds, in line with the medians of 10 to 12 seconds for 
these transactions in Table 7.

Refusals follow the queue limit. The document service refuses a request with code 503 when 30 are waiting. Its 
log shows refusals from 10:22 on June 17, and the first 503 in the results file is at 10:22:41. In the measured hour 
the queue peaked at 16 and nothing was refused.

It happened on both days. In the 15 minutes at 100 percent on June 17, View bill’s 95th percentile was 4.41 
seconds and DOC1 averaged 74.7% processor use.
Figure 4. June 17: PDFs asked for and made each minute, with DOC1 processor use and queue
Requests are shown by the minute they started. Shaded bands are the counted periods.
What the evidence does not show
Two changes to DOC1 went into 8.4 together: the bill was redesigned to two pages with three payment coupons and a 
QR code on each (MP-3302), and the document service was upgraded from 2.7.4 to 3.1.0 (MP-3318). They were not 
tested apart, so this test cannot say how much each contributes.
Fallowfield Municipal Software, Inc.   MillPoint 8.4 Annual Performance Test, June 2026
Page 7

--- page 8 of 8 ---
Two signs point toward the bill. Receipts are made by the same new service, yet their median times barely moved 
(T07 from 0.69 to 0.73 seconds, K03 from 0.66 to 0.71), while View bill’s went from 1.41 to 2.63. The bill is also 
bigger: a View bill transaction brought back 286 KB on average (page and PDF together), where last year’s report 
gives 118 KB for the one-page bill. These are indications and not proof. Making the old and new bills on both versions 
of the service, one at a time, would settle it.
Correction and retest
The run log for June 18 records that no correction for DOC1 has been decided or scheduled. Under C-9, once the 
software or a server has been changed, C-1 to C-6 must all be tested again on the changed system, including the 
three met this time. No retest date has been set.
9. How the figures were worked out

Source. Response times and failures: MP84_peak_20260616.jtl and MP84_step_20260617.jtl. Server figures: 
MP84_server_counters.csv, one row per server per minute, using the rows that begin within the counted period 
(60 for the measured hour, 15 for each other period).

Selecting rows. A transaction counts if its timeStamp (its start) is at or after the beginning of the period and 
before the end. The bounds in epoch milliseconds are:
Table 13. Period bounds in the result files
Period
File
timeStamp from
timeStamp before
Measured hour
peak
1781619000000
1781622600000
100 percent repeat
step
1781705100000
1781706000000
150 percent
step
1781706300000
1781707200000
200 percent
step
1781707500000
1781708400000

Response time. The elapsed column, which leaves out think time. The plan sets 20 to 50 seconds between 
taxpayer steps and 25 to 65 at the counter. T04 covers both the bill page and the PDF.

Percentiles. Nearest rank, from successful transactions only: sort the n times and take number 0.95 × n, rounded 
up. The median is done the same way with 0.50. “Met” is decided on the millisecond values; rounding to two 
decimals is for display.

Sessions. Every transaction in the measured hour was recorded with 320 sessions running, 300 taxpayer and 20 
counter (allThreads and grpThreads). JMeter notes these when a transaction ends, so a few that started just 
before the next load step was added show up to 5 more.

What counts as success. T02 to T07 and K03 also check for expected text in the page or PDF. T01, T08, K01 
and K02 are judged by response code alone.
The results workbook, MP84_Performance_Test_Results_2026.xlsx, holds the figures behind every table and chart, 
and a list of every failed transaction in the counted periods.
Fallowfield Municipal Software, Inc.   MillPoint 8.4 Annual Performance Test, June 2026
Page 8
```

## MP84\_Performance\_Test\_Results\_2026.xlsx

[Open the file](output/MP84_Performance_Test_Results_2026.xlsx) · Excel workbook, 107 KB

**Sheet: Summary**

| MillPoint 8.4 Annual Performance Test 2026: results against Schedule C |   |   |   |   |   |
|---|---|---|---|---|---|
| Agreement TR-2022-07. Measured values and results are formulas that read the sheet named in the last column. C-1 is read from the result file. |   |   |   |   |   |
| Requirement | Required | Measured | Limit | Result | Read from |
| C-1 Load | 300 taxpayer and 20 counter sessions for 60 minutes: lowest number running in the measured hour | 320 | 320 | Met | allThreads, peak file |
| C-2 Response time | 95th percentile of each transaction within its limit: number over limit | 1 | 0 | Not met | Measured hour |
| C-3 Failed, all | No more than 0.50% of all transactions | 0.0011 | 0.005 | Met | Measured hour |
| C-3 Failed, payments | No more than 0.25% of payment transactions | 0.0018 | 0.0025 | Met | Measured hour |
| C-4 Payments completed | At least 1,500 successful online payments (T06) | 1734 | 1500 | Met | Measured hour |
| C-5 150 percent, response | 95th percentile of each transaction within 1.5 times its limit: number over limit | 3 | 0 | Not met | Load 150 |
| C-5 150 percent, failed | No more than 1.00% of all transactions | 0.0192 | 0.01 | Not met | Load 150 |
| C-6 Servers | No server above 70% processor or 85% memory on average: number over either | 1 | 0 | Not met | Server averages |
| Overall result (C-9) | “Meets Schedule C” only if every requirement is met |   |   | Does not meet Schedule C |   |
| What was over the limit |   |   |   |   |   |
| Item | Period | Measured | Limit | Result |   |
| T04 View bill, 95th pct, s | Measured hour | 4.714 | 4 | Not met |   |
| T04 View bill, 95th pct, s | 150 percent | 14.884 | 6 | Not met |   |
| T07 Online receipt, 95th pct, s | 150 percent | 13.055 | 6 | Not met |   |
| K03 Print counter receipt, 95th pct, s | 150 percent | 12.737 | 6 | Not met |   |
| DOC1 average processor, % | Measured hour | 73.2917 | 70 | Not met |   |
| The measured values were calculated from the JMeter result files under C-7; section 9 of the report gives the method. |   |   |   |   |   |
| Counts, response times and limits are values. Percentages, server averages and results are formulas. |   |   |   |   |   |

**Sheet: Periods**

| Periods counted (report Tables 1 and 13) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A transaction counts if its timeStamp is at or after “from” and before “before”. Times are Eastern Daylight Time. |   |   |   |   |   |   |   |   |   |   |   |
| Period | Result file | From | Before | timeStamp from (ms) | timeStamp before (ms) | Minutes | Taxpayer sessions | Counter sessions | Transactions | Failed | Last session started |
| Measured hour (C-1 to C-4, C-6) | MP84\_peak\_20260616.jtl | 2026-06-16 10:10 | 2026-06-16 11:10 | 1781619000000 | 1781622600000 | 60 | 300 | 20 | 31276 | 35 | 2026-06-16 10:09 |
| 150 percent load (C-5) | MP84\_step\_20260617.jtl | 2026-06-17 10:25 | 2026-06-17 10:40 | 1781706300000 | 1781707200000 | 15 | 450 | 30 | 11118 | 214 | 2026-06-17 10:24 |
| 100 percent repeat (information) | MP84\_step\_20260617.jtl | 2026-06-17 10:05 | 2026-06-17 10:20 | 1781705100000 | 1781706000000 | 15 | 300 | 20 | 7822 | 7 | 2026-06-17 10:04 |
| 200 percent load (information) | MP84\_step\_20260617.jtl | 2026-06-17 10:45 | 2026-06-17 11:00 | 1781707500000 | 1781708400000 | 15 | 600 | 40 | 14974 | 1056 | 2026-06-17 10:44 |

**Sheet: Measured hour**

| Measured hour, June 16, 2026 (report Table 4) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Times in seconds, from successful transactions only, nearest rank. Cells hold full milliseconds and show two decimals. |   |   |   |   |   |   |   |   |   |   |   |
| 2026-06-16 10:10:00 up to 11:10:00 EDT. “Rank” is the position of the 95th percentile when the successful times are sorted: 0.95 × successful, rounded up. |   |   |   |   |   |   |   |   |   |   |   |
| Transaction | Run | Failed | Failed, % | Successful | Rank | Mean | Median | 95th pct | Longest | C-2 limit | Result |
| T01 Open home page | 4884 | 1 | 0.0002 | 4883 | 4639 | 0.6586 | 0.613 | 1.115 | 2.398 | 2 | Met |
| T02 Sign in | 4901 | 15 | 0.0031 | 4886 | 4642 | 1.1338 | 1.063 | 1.937 | 3.842 | 3 | Met |
| T03 Parcel search | 4917 | 15 | 0.0031 | 4902 | 4657 | 1.3163 | 1.221 | 2.343 | 4.52 | 3 | Met |
| T04 View bill | 4912 | 0 | 0 | 4912 | 4667 | 2.858 | 2.626 | 4.714 | 9.11 | 4 | Not met |
| T05 Payment entry | 1740 | 0 | 0 | 1740 | 1653 | 0.9386 | 0.88 | 1.585 | 2.595 | 3 | Met |
| T06 Submit payment | 1738 | 4 | 0.0023 | 1734 | 1648 | 3.3877 | 3.226 | 4.994 | 6.609 | 6 | Met |
| T07 Online receipt | 1728 | 0 | 0 | 1728 | 1642 | 1.0925 | 0.732 | 2.834 | 6.314 | 4 | Met |
| T08 Sign out | 4892 | 0 | 0 | 4892 | 4648 | 0.3605 | 0.338 | 0.6 | 1.581 | 2 | Met |
| K01 Counter lookup | 521 | 0 | 0 | 521 | 495 | 0.7581 | 0.709 | 1.295 | 1.897 | 2 | Met |
| K02 Post counter payment | 521 | 0 | 0 | 521 | 495 | 1.2281 | 1.156 | 2.09 | 4.108 | 3 | Met |
| K03 Print counter receipt | 522 | 0 | 0 | 522 | 496 | 1.1025 | 0.714 | 2.772 | 6.839 | 4 | Met |
| All | 31276 | 35 | 0.0011 | 31241 |   |   |   |   |   |   |   |
| Payments (T06 + K02) | 2259 | 4 | 0.0018 |   |   |   |   |   |   |   |   |
| T04 longer than 4.00 s | 4912 | 558 | 0.1136 | Column C here is the number over the limit, not failed. |   |   |   |   |   |   |   |
| T06, longest failed (time-out) |   |   |   |   |   |   |   |   | 30.108 |   |   |
| T04, mean bytes received | 285956 | Bill page and PDF together. 2025 report: 118 KB for the one-page bill. |   |   |   |   |   |   |   |   |   |

**Sheet: Failed by code**

| Failed transactions by response code (report Table 5) |   |   |   |   |   |
|---|---|---|---|---|---|
| Counted from the sheet “Failed list”. |   |   |   |   |   |
| Transaction | Code | Measured hour | 150 percent | 200 percent | What is known of the cause |
| T01 Open home page | 502 | 1 | 0 | 1 | Not known. A dropped connection at WEB2. Nothing in the logs. |
| T02 Sign in | 500 | 15 | 2 | 7 | Session table lock when two sign-ins arrive together (APP1 log). Known defect MP-3127, open since 8.2. A second try works. |
| T03 Parcel search | 200 | 15 | 4 | 7 | A fault in the test, not in MillPoint. The page came back complete, but these parcels are tax exempt and show “No tax due”; the test looks for “Amount due.” The check is to be changed before the test is next used (MP-3391). Counted as failed. |
| T04 View bill | 503 | 0 | 145 | 726 | DOC1 refused the request because 30 were already waiting. See report section 8. |
| T06 Submit payment | 504 | 4 | 0 | 0 | The payment simulator restarted at 10:47:18 and was back at 10:47:30. These four payments were submitted from 10:47:20 to 10:47:23 and got no answer in 30 seconds. Not a MillPoint fault. A check that day found no payment approved and not posted. |
| T07 Online receipt | 503 | 0 | 53 | 241 | As T04. |
| K03 Print counter receipt | 503 | 0 | 10 | 74 | As T04. |
| All |   | 35 | 214 | 1056 |   |
| Check against transaction sheets |   | agrees | agrees | agrees |   |

**Sheet: Response by 5 min**

| Measured hour: 95th percentile response time for each five minutes, seconds (report Figures 1 and 2) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Nearest rank, successful transactions, by start time. The number of successful transactions in each interval is in the second block. |   |   |   |   |   |   |   |   |   |   |   |
| Interval begins | T01 | T02 | T03 | T04 | T05 | T06 | T07 | T08 | K01 | K02 | K03 |
| 2026-06-16 10:10 | 1.059 | 1.893 | 2.346 | 6.65 | 1.583 | 5.343 | 5.332 | 0.569 | 1.402 | 1.847 | 5.019 |
| 2026-06-16 10:15 | 1.115 | 1.939 | 2.466 | 4.401 | 1.498 | 4.89 | 2.198 | 0.589 | 1.34 | 2.077 | 2.309 |
| 2026-06-16 10:20 | 1.128 | 1.851 | 2.331 | 3.923 | 1.454 | 5.059 | 2.191 | 0.587 | 1.1 | 2.515 | 2.185 |
| 2026-06-16 10:25 | 1.11 | 1.824 | 2.465 | 4.695 | 1.527 | 5.162 | 2.981 | 0.621 | 1.111 | 2.107 | 3.149 |
| 2026-06-16 10:30 | 1.2 | 1.938 | 2.33 | 4.314 | 1.563 | 4.767 | 2.898 | 0.579 | 1.152 | 2.16 | 2.494 |
| 2026-06-16 10:35 | 1.153 | 1.947 | 2.405 | 4.427 | 1.544 | 5.03 | 2.429 | 0.606 | 1.273 | 1.801 | 2.253 |
| 2026-06-16 10:40 | 1.074 | 2.09 | 2.211 | 4.305 | 1.526 | 4.994 | 2.2 | 0.619 | 1.096 | 1.931 | 2.787 |
| 2026-06-16 10:45 | 1.143 | 1.903 | 2.308 | 4.4 | 1.62 | 4.847 | 2.932 | 0.633 | 1.178 | 2.35 | 2.851 |
| 2026-06-16 10:50 | 1.089 | 1.857 | 2.151 | 4.896 | 1.733 | 4.703 | 3.033 | 0.607 | 1.633 | 1.917 | 2.781 |
| 2026-06-16 10:55 | 1.121 | 1.916 | 2.473 | 4.331 | 1.61 | 4.921 | 2.348 | 0.568 | 1.254 | 1.868 | 2.123 |
| 2026-06-16 11:00 | 1.098 | 1.891 | 2.15 | 4.393 | 1.639 | 4.869 | 2.251 | 0.598 | 1.369 | 2.1 | 2.323 |
| 2026-06-16 11:05 | 1.107 | 2.07 | 2.307 | 4.957 | 1.609 | 5.138 | 2.868 | 0.63 | 1.35 | 1.957 | 2.276 |
| Intervals over C-2 limit | 0 | 0 | 0 | 11 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Successful transactions |   |   |   |   |   |   |   |   |   |   |   |
| Interval begins | T01 | T02 | T03 | T04 | T05 | T06 | T07 | T08 | K01 | K02 | K03 |
| 2026-06-16 10:10 | 385 | 404 | 410 | 426 | 146 | 138 | 138 | 403 | 44 | 41 | 45 |
| 2026-06-16 10:15 | 426 | 416 | 409 | 405 | 137 | 141 | 142 | 412 | 44 | 50 | 40 |
| 2026-06-16 10:20 | 410 | 403 | 404 | 411 | 141 | 145 | 141 | 417 | 44 | 41 | 46 |
| 2026-06-16 10:25 | 416 | 418 | 430 | 418 | 123 | 125 | 123 | 412 | 39 | 43 | 42 |
| 2026-06-16 10:30 | 393 | 404 | 405 | 404 | 161 | 152 | 155 | 390 | 45 | 42 | 49 |
| 2026-06-16 10:35 | 412 | 387 | 392 | 404 | 156 | 153 | 145 | 413 | 45 | 44 | 40 |
| 2026-06-16 10:40 | 397 | 402 | 400 | 403 | 152 | 160 | 166 | 398 | 43 | 43 | 43 |
| 2026-06-16 10:45 | 415 | 423 | 419 | 421 | 129 | 130 | 128 | 424 | 43 | 42 | 43 |
| 2026-06-16 10:50 | 416 | 416 | 417 | 407 | 134 | 134 | 139 | 409 | 45 | 46 | 44 |
| 2026-06-16 10:55 | 415 | 398 | 404 | 403 | 151 | 149 | 150 | 411 | 40 | 42 | 42 |
| 2026-06-16 11:00 | 399 | 408 | 408 | 410 | 151 | 149 | 148 | 400 | 44 | 41 | 48 |
| 2026-06-16 11:05 | 399 | 407 | 404 | 400 | 159 | 158 | 153 | 403 | 45 | 46 | 40 |

**Sheet: Server averages**

| Servers, average over each period (report Tables 6, 9 and 11) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Averages are formulas over “Servers by minute”. C-6 applies to the measured hour only. |   |   |   |   |   |   |   |   |   |
| Server | Processor, %, hour | Memory, %, hour | C-6 result | Processor, %, 100 repeat | Memory, %, 100 repeat | Processor, %, 150 | Memory, %, 150 | Processor, %, 200 | Memory, %, 200 |
| WEB1 | 27.305 | 56.3833 | Met | 27.02 | 56.4333 | 37.5733 | 57.16 | 49.1667 | 58.2067 |
| WEB2 | 28.1667 | 56.8667 | Met | 28.1467 | 56.8333 | 38.8133 | 57.5667 | 51.1933 | 58.5667 |
| APP1 | 45.9217 | 65.9833 | Met | 45.76 | 65.9867 | 63.4 | 66.7733 | 83.3467 | 67.9 |
| DOC1 | 73.2917 | 56.3283 | Not met | 74.7267 | 56.3267 | 96.6333 | 58.3867 | 96.7933 | 60.98 |
| DB1 | 42.12 | 75.665 | Met | 41.9333 | 75.6667 | 57.4533 | 76.5667 | 74.5933 | 77.52 |
| DOC1 disk busy, % | 7.8167 | Average, measured hour |   |   |   |   |   |   |   |
| DOC1 longest queue | 16 | Highest, measured hour (limit 30) |   |   |   |   |   |   |   |

**Sheet: Servers by minute**

| Server counters for every counted period (report Figure 3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From MP84\_server\_counters.csv. Each row covers the minute that begins at the time shown. Averages of these rows are on “Server averages”. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period | Minute begins | WEB1 processor, % | WEB2 processor, % | APP1 processor, % | DOC1 processor, % | DB1 processor, % | WEB1 memory, % | WEB2 memory, % | APP1 memory, % | DOC1 memory, % | DB1 memory, % | DOC1 disk busy, % | DOC1 longest queue | DB1 connections |
| Measured hour | 2026-06-16 10:10 | 27.4 | 28.5 | 47.3 | 81.3 | 43.8 | 57.2 | 56.8 | 66 | 56 | 75.3 | 8.1 | 16 | 33 |
| Measured hour | 2026-06-16 10:11 | 25 | 26 | 43 | 88.4 | 42 | 56.1 | 56.2 | 66.2 | 56.6 | 75.3 | 7.3 | 14 | 34 |
| Measured hour | 2026-06-16 10:12 | 25.5 | 26.7 | 46.6 | 60.2 | 41.6 | 57.1 | 57 | 66.3 | 56.1 | 75.8 | 7.2 | 3 | 34 |
| Measured hour | 2026-06-16 10:13 | 27.2 | 28.2 | 45.4 | 65.2 | 41.2 | 56.1 | 56.4 | 66.1 | 56.8 | 75.5 | 7.6 | 10 | 35 |
| Measured hour | 2026-06-16 10:14 | 26.6 | 29.2 | 44.2 | 83.9 | 41.6 | 55.9 | 57.1 | 65.9 | 56.1 | 75.5 | 8.1 | 11 | 32 |
| Measured hour | 2026-06-16 10:15 | 26.6 | 28.5 | 45 | 67.5 | 41.2 | 57.1 | 57 | 65.6 | 56 | 75.9 | 7.5 | 6 | 35 |
| Measured hour | 2026-06-16 10:16 | 28.2 | 30.2 | 46 | 72.9 | 43.9 | 56.6 | 57.4 | 66.4 | 56.5 | 75.6 | 7.5 | 5 | 33 |
| Measured hour | 2026-06-16 10:17 | 27.6 | 28.4 | 46.1 | 78.9 | 42.7 | 56 | 56.8 | 66.4 | 56.4 | 75.9 | 8.5 | 8 | 34 |
| Measured hour | 2026-06-16 10:18 | 29.3 | 29.5 | 48.9 | 70.7 | 43.1 | 56.3 | 56.9 | 66.1 | 56.5 | 76.6 | 7.5 | 5 | 36 |
| Measured hour | 2026-06-16 10:19 | 27.9 | 28.5 | 45.7 | 72 | 40.6 | 56.2 | 57 | 65.2 | 56.5 | 74.8 | 7.3 | 3 | 35 |
| Measured hour | 2026-06-16 10:20 | 26.4 | 28.6 | 43.7 | 71.5 | 41.6 | 56.6 | 56.8 | 65.1 | 56.2 | 75.6 | 8.3 | 4 | 33 |
| Measured hour | 2026-06-16 10:21 | 25.5 | 29.8 | 46.8 | 76.8 | 43.4 | 56.7 | 57.1 | 65.9 | 55.9 | 76 | 7.5 | 6 | 35 |
| Measured hour | 2026-06-16 10:22 | 28.3 | 28.9 | 44.8 | 71.2 | 42.7 | 56.4 | 57.2 | 65.9 | 56.1 | 75.4 | 7.9 | 6 | 37 |
| Measured hour | 2026-06-16 10:23 | 27 | 26.4 | 45.9 | 69.3 | 40.8 | 56.3 | 56.6 | 66.5 | 56.6 | 75.4 | 7.5 | 7 | 34 |
| Measured hour | 2026-06-16 10:24 | 28.1 | 28.9 | 47.4 | 72.4 | 42.3 | 56.5 | 57 | 66.4 | 57.1 | 76 | 8.3 | 5 | 37 |
| Measured hour | 2026-06-16 10:25 | 26.5 | 27.9 | 46.8 | 69.7 | 41.5 | 55.8 | 56.6 | 64.9 | 56.4 | 75.8 | 7.7 | 5 | 35 |
| Measured hour | 2026-06-16 10:26 | 27.8 | 28.5 | 47 | 85.6 | 41.7 | 56.1 | 56.8 | 66.7 | 55.9 | 76 | 7.4 | 9 | 33 |
| Measured hour | 2026-06-16 10:27 | 27.8 | 25.9 | 44.9 | 73.9 | 44.2 | 56 | 56.8 | 65.9 | 56.4 | 75.5 | 7.2 | 7 | 36 |
| Measured hour | 2026-06-16 10:28 | 26.5 | 27.8 | 45.3 | 72.7 | 42.5 | 56.4 | 56.8 | 66 | 56.7 | 75.6 | 7.3 | 9 | 33 |
| Measured hour | 2026-06-16 10:29 | 29.6 | 26.8 | 46.5 | 77 | 42 | 56.4 | 56.8 | 65.9 | 56.3 | 76.1 | 7.9 | 6 | 34 |
| Measured hour | 2026-06-16 10:30 | 27.9 | 29.9 | 44.2 | 84.7 | 42.5 | 56.6 | 57.1 | 66.3 | 55.8 | 75.3 | 7.7 | 8 | 34 |
| Measured hour | 2026-06-16 10:31 | 27.8 | 28.6 | 46.6 | 75.7 | 41.6 | 56.1 | 57.2 | 65.7 | 56.6 | 75.1 | 8.2 | 9 | 34 |
| Measured hour | 2026-06-16 10:32 | 25.4 | 27 | 45.2 | 65.7 | 42.1 | 56.3 | 57.1 | 66 | 56.7 | 75.9 | 8.8 | 9 | 35 |
| Measured hour | 2026-06-16 10:33 | 28.7 | 28.6 | 46.4 | 72.2 | 41.2 | 56.3 | 56.7 | 66.9 | 56.2 | 75.8 | 8.3 | 5 | 35 |
| Measured hour | 2026-06-16 10:34 | 26.9 | 27.6 | 44.2 | 73.8 | 42.5 | 56.3 | 57.1 | 65.8 | 56.1 | 75.7 | 7.9 | 6 | 37 |
| Measured hour | 2026-06-16 10:35 | 25.8 | 28.5 | 47.1 | 70.8 | 42.8 | 56.2 | 57 | 66.7 | 56.2 | 76.2 | 7.7 | 4 | 33 |
| Measured hour | 2026-06-16 10:36 | 27 | 28.1 | 46 | 66.9 | 42.3 | 56.9 | 56.6 | 66 | 56.9 | 75.7 | 7.5 | 7 | 34 |
| Measured hour | 2026-06-16 10:37 | 27.1 | 28.3 | 45.9 | 68.1 | 42.1 | 56.1 | 56.5 | 66.2 | 55.8 | 75.2 | 7.3 | 3 | 33 |
| Measured hour | 2026-06-16 10:38 | 27.8 | 29.2 | 46.4 | 80.5 | 41.6 | 56.2 | 57 | 66.1 | 56.2 | 75.7 | 7.8 | 7 | 35 |
| Measured hour | 2026-06-16 10:39 | 25.9 | 28.2 | 44.5 | 71.8 | 41.2 | 56.2 | 56.7 | 66 | 56 | 75.6 | 7.4 | 6 | 33 |
| Measured hour | 2026-06-16 10:40 | 26.3 | 27.9 | 47.1 | 69.2 | 42.8 | 56.6 | 56.7 | 66.2 | 56.6 | 75.3 | 8 | 8 | 35 |
| Measured hour | 2026-06-16 10:41 | 27.5 | 27.7 | 49.1 | 75.5 | 43.7 | 56.6 | 56.4 | 66 | 56.8 | 75.5 | 7.7 | 10 | 33 |
| Measured hour | 2026-06-16 10:42 | 26.1 | 26.3 | 45.2 | 68.8 | 41.9 | 56.3 | 57.4 | 66.1 | 56.3 | 75.8 | 7.3 | 6 | 36 |
| Measured hour | 2026-06-16 10:43 | 26.5 | 28 | 47.9 | 69.5 | 39.1 | 56.4 | 57.3 | 66.6 | 56.1 | 75 | 7.8 | 8 | 34 |
| Measured hour | 2026-06-16 10:44 | 28.6 | 27.7 | 45.4 | 76 | 41.3 | 56.4 | 56.9 | 65.4 | 56.3 | 74.8 | 7.2 | 6 | 35 |
| Measured hour | 2026-06-16 10:45 | 30 | 27.7 | 45.1 | 67.7 | 42 | 57.1 | 56.9 | 65.5 | 56.4 | 75.6 | 8.2 | 5 | 36 |
| Measured hour | 2026-06-16 10:46 | 27.4 | 28.8 | 44.6 | 73.7 | 41.3 | 56.4 | 56.4 | 66 | 56.2 | 76.1 | 7.7 | 5 | 35 |
| Measured hour | 2026-06-16 10:47 | 26.9 | 29.8 | 46.5 | 82.5 | 42.6 | 57.1 | 56.9 | 65.4 | 56.4 | 76 | 8.9 | 7 | 35 |
| Measured hour | 2026-06-16 10:48 | 27.5 | 26.8 | 45.8 | 75.5 | 42.5 | 56 | 57 | 66.5 | 56.4 | 75 | 8.4 | 10 | 34 |
| Measured hour | 2026-06-16 10:49 | 27.1 | 27.7 | 46.2 | 72.9 | 42 | 57.1 | 56.7 | 65.9 | 57.3 | 76.4 | 7.5 | 7 | 37 |
| Measured hour | 2026-06-16 10:50 | 25.3 | 27.6 | 47.9 | 65.5 | 43.5 | 56.5 | 55.9 | 65.8 | 56.6 | 75.8 | 7.8 | 7 | 33 |
| Measured hour | 2026-06-16 10:51 | 27.3 | 28 | 46.9 | 76.7 | 41.2 | 56.3 | 57 | 66.4 | 56.6 | 75.5 | 7.7 | 9 | 37 |
| Measured hour | 2026-06-16 10:52 | 28.3 | 29.4 | 45.9 | 82.3 | 43 | 56.5 | 57.7 | 65.8 | 55.8 | 75.3 | 7.8 | 7 | 33 |
| Measured hour | 2026-06-16 10:53 | 29.5 | 29.1 | 45.8 | 62.2 | 40.6 | 56.5 | 56.1 | 66.6 | 56.2 | 75.8 | 8.7 | 4 | 34 |
| Measured hour | 2026-06-16 10:54 | 30.4 | 28.3 | 45.5 | 82.2 | 42.2 | 56.4 | 56.5 | 66.4 | 56.2 | 76 | 8.4 | 8 | 35 |
| Measured hour | 2026-06-16 10:55 | 26.5 | 29.4 | 47.8 | 75.1 | 43.2 | 56.1 | 56.2 | 66 | 56.2 | 75.8 | 7.7 | 5 | 36 |
| Measured hour | 2026-06-16 10:56 | 27.2 | 27.3 | 45.7 | 67.7 | 42.2 | 56 | 57 | 66 | 55.9 | 76.1 | 8.4 | 8 | 37 |
| Measured hour | 2026-06-16 10:57 | 26.1 | 26.9 | 45.2 | 82.5 | 43 | 56.2 | 57.4 | 65.7 | 56.7 | 75.2 | 8.1 | 6 | 36 |
| Measured hour | 2026-06-16 10:58 | 27.3 | 27.5 | 45.2 | 72.9 | 43.3 | 56.3 | 57.1 | 65.7 | 55.8 | 75.9 | 7.6 | 3 | 36 |
| Measured hour | 2026-06-16 10:59 | 26.6 | 27.8 | 46.7 | 66.5 | 41.8 | 55.8 | 57 | 66 | 56.2 | 75.4 | 7.4 | 6 | 34 |
| Measured hour | 2026-06-16 11:00 | 27.5 | 29.9 | 44.7 | 74.2 | 41.8 | 56.3 | 56.9 | 66.4 | 56 | 76.1 | 7.2 | 6 | 37 |
| Measured hour | 2026-06-16 11:01 | 28.7 | 27.8 | 47 | 81.1 | 42 | 56.1 | 56.5 | 65.8 | 57.2 | 76 | 7.3 | 9 | 35 |
| Measured hour | 2026-06-16 11:02 | 27.4 | 27.6 | 46.8 | 67.7 | 40.8 | 56.4 | 57.3 | 65.7 | 56.3 | 76 | 8.5 | 6 | 36 |
| Measured hour | 2026-06-16 11:03 | 26.8 | 27.1 | 45.2 | 66.4 | 41.2 | 56.5 | 56.8 | 65.9 | 55.6 | 75 | 8.5 | 6 | 34 |
| Measured hour | 2026-06-16 11:04 | 28.4 | 28.2 | 45.9 | 78.3 | 42.6 | 56.5 | 57.7 | 65.6 | 56 | 75.7 | 7.4 | 5 | 37 |
| Measured hour | 2026-06-16 11:05 | 28.8 | 28.3 | 45.7 | 70.2 | 43.1 | 55.6 | 56.8 | 65.6 | 56.2 | 75.6 | 7.7 | 11 | 35 |
| Measured hour | 2026-06-16 11:06 | 26.3 | 28.4 | 44.4 | 79.8 | 44.6 | 56.5 | 57 | 65.7 | 56.4 | 76.1 | 7.6 | 10 | 38 |

… (48 more rows in the original file)

**Sheet: Load 150**

| 150 percent load, June 17, 2026 (report Table 7) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Times in seconds, from successful transactions only, nearest rank. Cells hold full milliseconds and show two decimals. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-06-17 10:25:00 up to 10:40:00 EDT. “Rank” is the position of the 95th percentile when the successful times are sorted: 0.95 × successful, rounded up. |   |   |   |   |   |   |   |   |   |   |   |   |
| Transaction | Run | Failed | Failed, % | Successful | Rank | Mean | Median | 95th pct | Longest | C-5 limit (1.5 × C-2) | Result | 2025, 95th pct |
| T01 Open home page | 1753 | 0 | 0 | 1753 | 1666 | 0.6929 | 0.648 | 1.2 | 1.812 | 3 | Met | 1.18 |
| T02 Sign in | 1768 | 2 | 0.0011 | 1766 | 1678 | 1.2179 | 1.125 | 2.137 | 4.284 | 4.5 | Met | 2.16 |
| T03 Parcel search | 1774 | 4 | 0.0023 | 1770 | 1682 | 1.4354 | 1.33 | 2.552 | 4.723 | 4.5 | Met | 2.58 |
| T04 View bill | 1780 | 145 | 0.0815 | 1635 | 1554 | 11.4557 | 11.908 | 14.884 | 16.748 | 6 | Not met | 2.97 |
| T05 Payment entry | 588 | 0 | 0 | 588 | 559 | 1.0006 | 0.946 | 1.611 | 2.96 | 4.5 | Met | 1.66 |
| T06 Submit payment | 577 | 0 | 0 | 577 | 549 | 3.7078 | 3.526 | 5.638 | 7.868 | 9 | Met | 5.41 |
| T07 Online receipt | 579 | 53 | 0.0915 | 526 | 500 | 9.7009 | 10.211 | 13.055 | 14.451 | 6 | Not met | 1.44 |
| T08 Sign out | 1754 | 0 | 0 | 1754 | 1667 | 0.3649 | 0.341 | 0.603 | 1.061 | 3 | Met | 0.6 |
| K01 Counter lookup | 181 | 0 | 0 | 181 | 172 | 0.8282 | 0.735 | 1.487 | 2.529 | 3 | Met | 1.47 |
| K02 Post counter payment | 183 | 0 | 0 | 183 | 174 | 1.3471 | 1.272 | 2.311 | 3.204 | 4.5 | Met | 2.35 |
| K03 Print counter receipt | 181 | 10 | 0.0552 | 171 | 163 | 9.7768 | 10.188 | 12.737 | 14.118 | 6 | Not met | 1.39 |
| All | 11118 | 214 | 0.0192 | 10904 |   |   |   |   |   |   |   |   |

**Sheet: Load 200**

| 200 percent load, June 17, 2026, for information (report Table 8) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Times in seconds, from successful transactions only, nearest rank. Cells hold full milliseconds and show two decimals. |   |   |   |   |   |   |   |   |   |
| 2026-06-17 10:45:00 up to 11:00:00 EDT. “Rank” is the position of the 95th percentile when the successful times are sorted: 0.95 × successful, rounded up. |   |   |   |   |   |   |   |   |   |
| Transaction | Run | Failed | Failed, % | Successful | Rank | Mean | Median | 95th pct | Longest |
| T01 Open home page | 2341 | 1 | 0.0004 | 2340 | 2223 | 0.7332 | 0.688 | 1.237 | 2.135 |
| T02 Sign in | 2358 | 7 | 0.003 | 2351 | 2234 | 1.2894 | 1.196 | 2.256 | 4.725 |
| T03 Parcel search | 2372 | 7 | 0.003 | 2365 | 2247 | 1.5735 | 1.463 | 2.747 | 5.26 |
| T04 View bill | 2364 | 726 | 0.3071 | 1638 | 1557 | 13.0078 | 13.096 | 15.133 | 17.176 |
| T05 Payment entry | 821 | 0 | 0 | 821 | 780 | 1.0545 | 0.99 | 1.831 | 3.877 |
| T06 Submit payment | 810 | 0 | 0 | 810 | 770 | 3.8547 | 3.68 | 5.777 | 10.455 |
| T07 Online receipt | 806 | 241 | 0.299 | 565 | 537 | 11.2413 | 11.333 | 13.276 | 14.231 |
| T08 Sign out | 2350 | 0 | 0 | 2350 | 2233 | 0.3823 | 0.361 | 0.636 | 1.261 |
| K01 Counter lookup | 250 | 0 | 0 | 250 | 238 | 0.9125 | 0.84 | 1.587 | 2.298 |
| K02 Post counter payment | 248 | 0 | 0 | 248 | 236 | 1.4758 | 1.366 | 2.615 | 3.528 |
| K03 Print counter receipt | 254 | 74 | 0.2913 | 180 | 171 | 11.2462 | 11.327 | 13.207 | 14.242 |
| All | 14974 | 1056 | 0.0705 | 13918 |   |   |   |   |   |

**Sheet: Repeat 100**

| 100 percent repeat, June 17, 2026, for information (report section 8) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Times in seconds, from successful transactions only, nearest rank. Cells hold full milliseconds and show two decimals. |   |   |   |   |   |   |   |   |   |
| 2026-06-17 10:05:00 up to 10:20:00 EDT. “Rank” is the position of the 95th percentile when the successful times are sorted: 0.95 × successful, rounded up. |   |   |   |   |   |   |   |   |   |
| Transaction | Run | Failed | Failed, % | Successful | Rank | Mean | Median | 95th pct | Longest |
| T01 Open home page | 1207 | 0 | 0 | 1207 | 1147 | 0.6598 | 0.621 | 1.087 | 2.036 |
| T02 Sign in | 1218 | 4 | 0.0033 | 1214 | 1154 | 1.1303 | 1.063 | 1.972 | 3.514 |
| T03 Parcel search | 1229 | 3 | 0.0024 | 1226 | 1165 | 1.303 | 1.195 | 2.33 | 4.114 |
| T04 View bill | 1247 | 0 | 0 | 1247 | 1185 | 2.7945 | 2.626 | 4.409 | 6.722 |
| T05 Payment entry | 437 | 0 | 0 | 437 | 416 | 0.9381 | 0.873 | 1.583 | 3.566 |
| T06 Submit payment | 429 | 0 | 0 | 429 | 408 | 3.3434 | 3.197 | 4.733 | 6.039 |
| T07 Online receipt | 428 | 0 | 0 | 428 | 407 | 1.0282 | 0.775 | 2.192 | 4.066 |
| T08 Sign out | 1237 | 0 | 0 | 1237 | 1176 | 0.3562 | 0.339 | 0.582 | 0.9 |
| K01 Counter lookup | 132 | 0 | 0 | 132 | 126 | 0.8055 | 0.744 | 1.392 | 1.782 |
| K02 Post counter payment | 130 | 0 | 0 | 130 | 124 | 1.1997 | 1.139 | 2.072 | 2.706 |
| K03 Print counter receipt | 128 | 0 | 0 | 128 | 122 | 0.9306 | 0.715 | 2.235 | 4.114 |
| All | 7822 | 7 | 0.0009 | 7815 |   |   |   |   |   |

**Sheet: Comparison 2025**

| Measured hour, 2025 and 2026 (report Tables 10 and 11) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025 figures are copied from the MillPoint 8.2 report of June 23, 2025. Change is between the two-decimal figures. |   |   |   |   |   |   |   |   |   |   |   |   |
| Transaction | Run 2025 | Run 2026 | Failed 2025 | Failed 2026 | Mean 2025 | Mean 2026 | Median 2025 | Median 2026 | 95th pct 2025 | 95th pct 2026 | Change, 95th pct | C-2 limit |
| T01 Open home page | 4902 | 4884 | 1 | 1 | 0.65 | 0.6586 | 0.6 | 0.613 | 1.09 | 1.115 | 0.03 | 2 |
| T02 Sign in | 4914 | 4901 | 13 | 15 | 1.12 | 1.1338 | 1.04 | 1.063 | 1.95 | 1.937 | -0.01 | 3 |
| T03 Parcel search | 4921 | 4917 | 11 | 15 | 1.34 | 1.3163 | 1.23 | 1.221 | 2.37 | 2.343 | -0.03 | 3 |
| T04 View bill | 4917 | 4912 | 0 | 0 | 1.48 | 2.858 | 1.41 | 2.626 | 2.31 | 4.714 | 2.4 | 4 |
| T05 Payment entry | 1749 | 1740 | 0 | 0 | 0.92 | 0.9386 | 0.86 | 0.88 | 1.55 | 1.585 | 0.04 | 3 |
| T06 Submit payment | 1755 | 1738 | 2 | 4 | 3.31 | 3.3877 | 3.18 | 3.226 | 4.78 | 4.994 | 0.21 | 6 |
| T07 Online receipt | 1751 | 1728 | 0 | 0 | 0.74 | 1.0925 | 0.69 | 0.732 | 1.21 | 2.834 | 1.62 | 4 |
| T08 Sign out | 4908 | 4892 | 0 | 0 | 0.36 | 0.3605 | 0.34 | 0.338 | 0.59 | 0.6 | 0.01 | 2 |
| K01 Counter lookup | 524 | 521 | 0 | 0 | 0.77 | 0.7581 | 0.72 | 0.709 | 1.34 | 1.295 | -0.04 | 2 |
| K02 Post counter payment | 522 | 521 | 1 | 0 | 1.21 | 1.2281 | 1.14 | 1.156 | 2.06 | 2.09 | 0.03 | 3 |
| K03 Print counter receipt | 523 | 522 | 0 | 0 | 0.71 | 1.1025 | 0.66 | 0.714 | 1.16 | 2.772 | 1.61 | 4 |
| All | 31386 | 31276 | 28 | 35 |   |   |   |   |   |   |   |   |
| Servers and requirements | 2025 | 2026 |   |   |   |   |   |   |   |   |   |   |
| WEB1: average processor, % | 26.8 | 27.305 |   |   |   |   |   |   |   |   |   |   |
| WEB1: average memory, % | 55.9 | 56.3833 |   |   |   |   |   |   |   |   |   |   |
| WEB2: average processor, % | 27.5 | 28.1667 |   |   |   |   |   |   |   |   |   |   |
| WEB2: average memory, % | 56.3 | 56.8667 |   |   |   |   |   |   |   |   |   |   |
| APP1: average processor, % | 45.1 | 45.9217 |   |   |   |   |   |   |   |   |   |   |
| APP1: average memory, % | 65.2 | 65.9833 |   |   |   |   |   |   |   |   |   |   |
| DOC1: average processor, % | 35.6 | 73.2917 |   |   |   |   |   |   |   |   |   |   |
| DOC1: average memory, % | 52.7 | 56.3283 |   |   |   |   |   |   |   |   |   |   |
| DB1: average processor, % | 41.3 | 42.12 |   |   |   |   |   |   |   |   |   |   |
| DB1: average memory, % | 74.9 | 75.665 |   |   |   |   |   |   |   |   |   |   |
| Failed, all transactions | 0.0009 | 0.0011 |   |   |   |   |   |   |   |   |   |   |
| Failed, payment transactions | 0.0013 | 0.0018 |   |   |   |   |   |   |   |   |   |   |
| Online payments completed | 1753 | 1734 |   |   |   |   |   |   |   |   |   |   |
| Failed at 150 percent load | 0.0011 | 0.0192 |   |   |   |   |   |   |   |   |   |   |
| PDF requests in the hour (T04 + T07 + K03) | 7191 | 7162 |   |   |   |   |   |   |   |   |   |   |
| Overall result | Meets Schedule C | Does not meet Schedule C |   |   |   |   |   |   |   |   |   |   |

**Sheet: DOC1 evidence**

| DOC1: PDFs asked for and made (report section 8 and Figure 4) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PDF requests are T04, T07 and K03. “Made” is successful, “refused” is code 503. The service refuses a request when 30 are waiting. |   |   |   |   |   |   |
| Period | Asked for | Made | Refused | Asked for, per minute | Made, per minute | DOC1 processor, % |
| Measured hour (C-1 to C-4, C-6) | 7162 | 7162 | 0 | 119.367 | 119.367 | 73.2917 |
| 100 percent repeat (information) | 1803 | 1803 | 0 | 120.2 | 120.2 | 74.7267 |
| 150 percent load (C-5) | 2540 | 2332 | 208 | 169.333 | 155.467 | 96.6333 |
| 200 percent load (information) | 3424 | 2383 | 1041 | 228.267 | 158.867 | 96.7933 |
| Wait behind a full queue at 150, s | 11.578 |   |   |   |   |   |
| Wait behind a full queue at 200, s | 11.3303 |   |   |   |   |   |
| June 17, each minute |   |   |   |   |   |   |
| Minute begins | Asked for | Made | Refused | DOC1 processor, % | Longest queue |   |
| 2026-06-17 10:00 | 0 | 0 | 0 | 3.1 | 0 |   |
| 2026-06-17 10:01 | 12 | 12 | 0 | 12.3 | 0 |   |
| 2026-06-17 10:02 | 67 | 67 | 0 | 53.7 | 2 |   |
| 2026-06-17 10:03 | 73 | 73 | 0 | 54.5 | 2 |   |
| 2026-06-17 10:04 | 99 | 99 | 0 | 60.8 | 5 |   |
| 2026-06-17 10:05 | 126 | 126 | 0 | 81.3 | 6 |   |
| 2026-06-17 10:06 | 118 | 118 | 0 | 75.9 | 7 |   |
| 2026-06-17 10:07 | 108 | 108 | 0 | 67 | 4 |   |
| 2026-06-17 10:08 | 129 | 129 | 0 | 78.9 | 7 |   |
| 2026-06-17 10:09 | 116 | 116 | 0 | 79.3 | 6 |   |
| 2026-06-17 10:10 | 137 | 137 | 0 | 79.4 | 5 |   |
| 2026-06-17 10:11 | 104 | 104 | 0 | 64.3 | 5 |   |
| 2026-06-17 10:12 | 118 | 118 | 0 | 72.1 | 4 |   |
| 2026-06-17 10:13 | 132 | 132 | 0 | 81.7 | 9 |   |
| 2026-06-17 10:14 | 104 | 104 | 0 | 59.6 | 6 |   |
| 2026-06-17 10:15 | 127 | 127 | 0 | 74.6 | 6 |   |
| 2026-06-17 10:16 | 128 | 128 | 0 | 82.9 | 7 |   |
| 2026-06-17 10:17 | 98 | 98 | 0 | 65.4 | 7 |   |
| 2026-06-17 10:18 | 134 | 134 | 0 | 78.1 | 6 |   |
| 2026-06-17 10:19 | 124 | 124 | 0 | 80.4 | 5 |   |
| 2026-06-17 10:20 | 103 | 103 | 0 | 58.5 | 5 |   |
| 2026-06-17 10:21 | 140 | 140 | 0 | 82.2 | 11 |   |
| 2026-06-17 10:22 | 153 | 146 | 7 | 95.9 | 30 |   |
| 2026-06-17 10:23 | 144 | 135 | 9 | 96 | 30 |   |
| 2026-06-17 10:24 | 165 | 165 | 0 | 94 | 14 |   |
| 2026-06-17 10:25 | 169 | 165 | 4 | 96 | 30 |   |
| 2026-06-17 10:26 | 187 | 159 | 28 | 96.5 | 30 |   |
| 2026-06-17 10:27 | 169 | 145 | 24 | 96.7 | 30 |   |
| 2026-06-17 10:28 | 164 | 163 | 1 | 96.7 | 29 |   |
| 2026-06-17 10:29 | 169 | 166 | 3 | 96.3 | 30 |   |
| 2026-06-17 10:30 | 175 | 155 | 20 | 97.1 | 30 |   |
| 2026-06-17 10:31 | 162 | 155 | 7 | 95 | 30 |   |
| 2026-06-17 10:32 | 158 | 147 | 11 | 97.4 | 30 |   |
| 2026-06-17 10:33 | 189 | 152 | 37 | 97.2 | 30 |   |
| 2026-06-17 10:34 | 147 | 142 | 5 | 97.1 | 30 |   |
| 2026-06-17 10:35 | 168 | 168 | 0 | 97.4 | 28 |   |
| 2026-06-17 10:36 | 183 | 153 | 30 | 96.8 | 30 |   |
| 2026-06-17 10:37 | 154 | 151 | 3 | 96.3 | 30 |   |
| 2026-06-17 10:38 | 187 | 165 | 22 | 97.5 | 30 |   |
| 2026-06-17 10:39 | 159 | 146 | 13 | 95.5 | 30 |   |
| 2026-06-17 10:40 | 179 | 172 | 7 | 96.1 | 30 |   |
| 2026-06-17 10:41 | 170 | 152 | 18 | 96.8 | 30 |   |
| 2026-06-17 10:42 | 221 | 162 | 59 | 96.3 | 30 |   |
| 2026-06-17 10:43 | 192 | 155 | 37 | 97.2 | 30 |   |
| 2026-06-17 10:44 | 215 | 161 | 54 | 98 | 30 |   |
| 2026-06-17 10:45 | 245 | 157 | 88 | 95.8 | 30 |   |
| 2026-06-17 10:46 | 206 | 146 | 60 | 97.2 | 30 |   |
| 2026-06-17 10:47 | 244 | 168 | 76 | 96.7 | 30 |   |
| 2026-06-17 10:48 | 220 | 157 | 63 | 98 | 30 |   |

… (11 more rows in the original file)

… (2 more sheets in the original file: Environment, Failed list)
