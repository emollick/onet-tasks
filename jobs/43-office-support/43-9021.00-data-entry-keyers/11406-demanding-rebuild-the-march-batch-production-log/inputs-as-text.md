# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DEU-07\_Production\_Log\_Procedure.docx

[Open the file](inputs/DEU-07_Production_Log_Procedure.docx) · Word document, 38 KB

**Larchmont Production Payroll Services**

#### DEU-07 Production Log

Data Entry Unit, Background Voucher Processing, Los Angeles. Revision 6, effective 5 January 2026. Owner: S. Thompson.

##### 1. Purpose and readers

The production log is the unit’s record of batches worked and time spent. Client Services invoices completed vouchers from it. Payroll Operations and Internal Audit read it, and production accountants at client companies receive the Batch Log and Open Items tabs. It is posted to the shared site once each posting is finished.

##### 2. Tabs

| **Tab**        | **One line for**                                        | **Notes**                                     |
|----------------|---------------------------------------------------------|-----------------------------------------------|
| Batch Log      | Each batch closed: completed, split, merged or returned | Posted under the work date on which it closed |
| Operator Daily | Each operator on each shift worked                      | Work performed and hours                      |
| Non-Production | Each period an operator could not key or verify         | Nearest quarter hour                          |
| Open Items     | Each batch not closed at the end of the posting period  | Restated in full at each posting              |

##### 3. Dates and shifts

The work date is the date on which the shift began. All dates and times in the log are Los Angeles time. The day shift is 7:00 AM to 3:30 PM and the swing shift is 3:30 PM to midnight. Saturday work is posted as swing.

##### 4. Batch Log

A batch is complete when every voucher in it has been keyed, an operator who keyed no part of it has verified it, and KeyTrack has released it. All three are needed.

Vouchers is KeyTrack’s count at release. It may differ from the manifest where blanks were pulled at intake. Each voucher counts as completed once in the month. Split parents, merged batches and returns are posted with a count of 0 and the original count in Remarks; the parts of a split are posted as batches in their own right.

Keyed by shows every operator who keyed part of the batch, in order. Keyed on is the work date on which keying finished.

| **Status** | **Meaning**                              |
|------------|------------------------------------------|
| C          | Complete                                 |
| S          | Split; see parts                         |
| M          | Merged into another batch                |
| X          | Returned to client unkeyed               |
| O          | Open: keying not started or not finished |
| K          | Keyed; verification still required       |
| H          | On hold with Client Services             |

##### 5. Turnaround

Received is the courier receipt time on the scan room manifest. A batch received before 2:00 PM counts from that business day; one received at or after 2:00 PM counts from the next. Business days are Monday to Friday. Rush (R) batches are due by the end of the day they count from. Standard (S) batches are due by the end of the following business day. A batch is on time if its completion work date is on or before the due date. A batch that is reopened keeps the turnaround result of its first completion. Each part of a split takes the parent’s receipt time and priority. Turnaround for a period is on-time batches as a percentage of completed batches.

##### 6. Operator Daily

Paid hours are taken from the time clock, to the minute, less the unpaid meal period, and shown to two decimals. Productive hours are paid hours less non-production hours.

Vouchers keyed and vouchers verified record work the operator performed on the shift. Where two operators share the keying of a batch, each is credited with the vouchers he or she keyed. Every completed verification pass counts, passed or failed, at the full batch count. Correction passes are not counted. Work counts on the shift it was done, even if the batch is later keyed again, verified again or reopened.

Vouchers handled is vouchers keyed plus vouchers verified.

##### 7. Non-production time

Operators record non-production time on Form DE-12. Codes: 10 meeting; 20 training; 30 system or equipment down; 40 batch preparation; 50 scan room assist. Code 30 covers only time when no keying or verifying was possible by any means. Paid rest breaks are not posted.

##### 8. Reading the KeyTrack audit export

| **Event**                        | **Meaning**                                                                                                            |
|----------------------------------|------------------------------------------------------------------------------------------------------------------------|
| INTAKE                           | Scan room created the batch; DOCS is the count                                                                         |
| SPLIT, MERGE, VOID               | Batch divided, combined with another, or returned                                                                      |
| KEY_OPEN, KEY_RESUME             | Keying started, or picked up again                                                                                     |
| KEY_SUSPEND                      | Keying stopped part way; DOCS is the number keyed so far                                                               |
| KEY_CLOSE                        | Keying finished; DOCS is the whole batch                                                                               |
| VER_OPEN, VER_CLOSE              | Verification pass; RESULT is PASS or FAIL. KeyTrack will not let a sign-on verify a batch keyed under the same sign-on |
| FIX_OPEN, FIX_CLOSE              | Correction pass after a failed verification                                                                            |
| RELEASE                          | Batch sent to payroll                                                                                                  |
| REOPEN                           | Released batch returned to the unit                                                                                    |
| HOLD, HOLD_OFF                   | Batch held, or cleared to continue                                                                                     |
| LOAD                             | File keyed in local capture loaded to KeyTrack                                                                         |
| SIGNON, SIGNOFF, LOCKOUT, UNLOCK | Sign-on activity at a station                                                                                          |

When KeyTrack is unavailable, operators key in local capture and complete Form DE-14.

## KeyTrack\_Audit\_Export\_0302-0320.csv

[Open the file](inputs/KeyTrack_Audit_Export_0302-0320.csv) · CSV table, 201 KB

| EVENT\_ID | EVENT\_TS\_UTC | BATCH\_ID | EVENT | USER\_ID | STATION | DOCS | RESULT | REMARK |
|---|---|---|---|---|---|---|---|---|
| 8814207 | 2026-02-28T01:07:50Z | 26-2101 | INTAKE | SCAN01 | SCAN | 51 |   |   |
| 8814209 | 2026-02-28T01:08:48Z | 26-2102 | INTAKE | SCAN01 | SCAN | 51 |   |   |
| 8814211 | 2026-02-28T01:09:16Z | 26-2103 | INTAKE | SCAN01 | SCAN | 50 |   |   |
| 8814213 | 2026-02-28T01:10:26Z | 26-2104 | INTAKE | SCAN01 | SCAN | 31 |   |   |
| 8814214 | 2026-02-28T01:10:59Z | 26-2105 | INTAKE | SCAN01 | SCAN | 55 |   |   |
| 8814215 | 2026-02-28T01:11:45Z | 26-2106 | INTAKE | SCAN01 | SCAN | 29 |   |   |
| 8814216 | 2026-02-28T01:12:39Z | 26-2107 | INTAKE | SCAN01 | SCAN | 45 |   |   |
| 8814219 | 2026-02-28T01:13:28Z | 26-2108 | INTAKE | SCAN01 | SCAN | 35 |   |   |
| 8814220 | 2026-02-28T01:14:37Z | 26-2109 | INTAKE | SCAN01 | SCAN | 33 |   |   |
| 8814221 | 2026-03-02T15:00:00Z |   | SIGNON | K112 | 1 |   |   |   |
| 8814223 | 2026-03-02T15:01:00Z |   | SIGNON | K118 | 2 |   |   |   |
| 8814225 | 2026-03-02T15:01:07Z | 26-2102 | KEY\_OPEN | K112 | 1 |   |   |   |
| 8814226 | 2026-03-02T15:02:04Z | 26-2103 | KEY\_OPEN | K118 | 2 |   |   |   |
| 8814228 | 2026-03-02T15:03:00Z |   | SIGNON | K115 | 3 |   |   |   |
| 8814229 | 2026-03-02T15:04:04Z | 26-2101 | KEY\_OPEN | K115 | 3 |   |   |   |
| 8814231 | 2026-03-02T16:06:46Z | 26-2102 | KEY\_CLOSE | K112 | 1 | 51 |   |   |
| 8814232 | 2026-03-02T16:09:04Z | 26-2104 | KEY\_OPEN | K112 | 1 |   |   |   |
| 8814233 | 2026-03-02T16:10:37Z | 26-2110 | INTAKE | SCAN01 | SCAN | 38 |   |   |
| 8814235 | 2026-03-02T16:10:59Z | 26-2103 | KEY\_CLOSE | K118 | 2 | 50 |   |   |
| 8814236 | 2026-03-02T16:11:39Z | 26-2111 | INTAKE | SCAN01 | SCAN | 37 |   |   |
| 8814237 | 2026-03-02T16:12:33Z | 26-2112 | INTAKE | SCAN01 | SCAN | 48 |   |   |
| 8814238 | 2026-03-02T16:13:29Z | 26-2113 | INTAKE | SCAN01 | SCAN | 43 |   |   |
| 8814239 | 2026-03-02T16:14:06Z | 26-2114 | INTAKE | SCAN01 | SCAN | 50 |   |   |
| 8814240 | 2026-03-02T16:14:19Z | 26-2105 | KEY\_OPEN | K118 | 2 |   |   |   |
| 8814241 | 2026-03-02T16:15:00Z | 26-2115 | INTAKE | SCAN01 | SCAN | 28 |   |   |
| 8814242 | 2026-03-02T16:15:49Z | 26-2116 | INTAKE | SCAN01 | SCAN | 22 |   |   |
| 8814243 | 2026-03-02T16:16:35Z | 26-2117 | INTAKE | SCAN01 | SCAN | 44 |   |   |
| 8814244 | 2026-03-02T16:17:42Z | 26-2118 | INTAKE | SCAN01 | SCAN | 54 |   |   |
| 8814245 | 2026-03-02T16:18:09Z | 26-2119 | INTAKE | SCAN01 | SCAN | 41 |   |   |
| 8814248 | 2026-03-02T16:18:09Z | 26-2101 | KEY\_CLOSE | K115 | 3 | 51 |   |   |
| 8814249 | 2026-03-02T16:18:53Z | 26-2120 | INTAKE | SCAN01 | SCAN | 26 |   |   |
| 8814250 | 2026-03-02T16:19:26Z | 26-2121 | INTAKE | SCAN01 | SCAN | 28 |   |   |
| 8814251 | 2026-03-02T16:20:15Z | 26-2114 | KEY\_OPEN | K115 | 3 |   |   |   |
| 8814253 | 2026-03-02T16:20:19Z | 26-2122 | INTAKE | SCAN01 | SCAN | 41 |   |   |
| 8814254 | 2026-03-02T16:43:04Z | 26-2104 | KEY\_CLOSE | K112 | 1 | 31 |   |   |
| 8814256 | 2026-03-02T16:45:05Z | 26-2106 | KEY\_OPEN | K112 | 1 |   |   |   |
| 8814259 | 2026-03-02T17:12:25Z | 26-2105 | KEY\_CLOSE | K118 | 2 | 55 |   |   |
| 8814262 | 2026-03-02T17:14:34Z | 26-2102 | VER\_OPEN | K118 | 2 | 51 |   |   |
| 8814263 | 2026-03-02T17:16:27Z | 26-2106 | KEY\_CLOSE | K112 | 1 | 29 |   |   |
| 8814265 | 2026-03-02T17:17:36Z | 26-2103 | VER\_OPEN | K112 | 1 | 50 |   |   |
| 8814266 | 2026-03-02T17:17:44Z | 26-2114 | KEY\_CLOSE | K115 | 3 | 50 |   |   |
| 8814267 | 2026-03-02T17:19:47Z | 26-2104 | VER\_OPEN | K115 | 3 | 31 |   |   |
| 8814268 | 2026-03-02T17:41:45Z | 26-2104 | VER\_CLOSE | K115 | 3 | 31 | PASS |   |
| 8814270 | 2026-03-02T17:41:49Z | 26-2104 | RELEASE | SYSTEM |   | 31 |   |   |
| 8814272 | 2026-03-02T17:43:57Z | 26-2107 | KEY\_OPEN | K115 | 3 |   |   |   |
| 8814274 | 2026-03-02T17:44:00Z | 26-2102 | VER\_CLOSE | K118 | 2 | 51 | PASS |   |
| 8814275 | 2026-03-02T17:44:04Z | 26-2102 | RELEASE | SYSTEM |   | 51 |   |   |
| 8814276 | 2026-03-02T17:44:41Z | 26-2103 | VER\_CLOSE | K112 | 1 | 50 | PASS |   |
| 8814277 | 2026-03-02T17:44:45Z | 26-2103 | RELEASE | SYSTEM |   | 50 |   |   |
| 8814278 | 2026-03-02T17:45:07Z | 26-2108 | KEY\_OPEN | K118 | 2 |   |   |   |
| 8814280 | 2026-03-02T17:47:48Z | 26-2109 | KEY\_OPEN | K112 | 1 |   |   |   |
| 8814282 | 2026-03-02T18:23:39Z | 26-2108 | KEY\_CLOSE | K118 | 2 | 35 |   |   |
| 8814283 | 2026-03-02T18:23:50Z | 26-2109 | KEY\_CLOSE | K112 | 1 | 33 |   |   |
| 8814285 | 2026-03-02T18:26:54Z | 26-2101 | VER\_OPEN | K112 | 1 | 51 |   |   |
| 8814287 | 2026-03-02T18:26:57Z | 26-2114 | VER\_OPEN | K118 | 2 | 50 |   |   |
| 8814288 | 2026-03-02T18:35:24Z | 26-2107 | KEY\_CLOSE | K115 | 3 | 45 |   |   |
| 8814291 | 2026-03-02T18:37:32Z | 26-2105 | VER\_OPEN | K115 | 3 | 55 |   |   |
| 8814292 | 2026-03-02T18:54:26Z | 26-2101 | VER\_CLOSE | K112 | 1 | 51 | PASS |   |
| 8814294 | 2026-03-02T18:54:30Z | 26-2101 | RELEASE | SYSTEM |   | 51 |   |   |

… (3,374 more rows in the original file)

## Operator\_Activity\_Sheets\_March.pdf

[Open the file](inputs/Operator_Activity_Sheets_March.pdf) · PDF, 2.5 MB

21 drawn or scanned pages (2,561 KB).

## Production\_Log\_2026-03.xlsx

[Open the file](inputs/Production_Log_2026-03.xlsx) · Excel workbook, 22 KB

**Sheet: Batch Log**

| Production Log: Batch Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Data Entry Unit, Background Voucher Processing  \|  March 2026  \|  Procedure DEU-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Work date | Shift | Batch no. | Prod. | Received | Priority | Vouchers | Keyed by | Keyed on | Verified by | Released | Due | On time | Status | Remarks |
| 1 | 2026-03-02 | Day | 26-2104 | MRG | 2026-02-27 16:48 | S | 31 | K112 | 2026-03-02 | K115 | 2026-03-02 09:41 | 2026-03-03 | Y | C |   |
| 2 | 2026-03-02 | Day | 26-2102 | LTD | 2026-02-27 16:48 | R | 51 | K112 | 2026-03-02 | K118 | 2026-03-02 09:44 | 2026-03-02 | Y | C |   |
| 3 | 2026-03-02 | Day | 26-2103 | LTD | 2026-02-27 16:48 | R | 50 | K118 | 2026-03-02 | K112 | 2026-03-02 09:44 | 2026-03-02 | Y | C |   |
| 4 | 2026-03-02 | Day | 26-2101 | CTN | 2026-02-27 16:48 | S | 51 | K115 | 2026-03-02 | K112 | 2026-03-02 10:54 | 2026-03-03 | Y | C |   |
| 5 | 2026-03-02 | Day | 26-2114 | LTD | 2026-03-02 07:51 | R | 50 | K115 | 2026-03-02 | K118 | 2026-03-02 10:58 | 2026-03-02 | Y | C |   |
| 6 | 2026-03-02 | Day | 26-2105 | MRG | 2026-02-27 16:48 | S | 55 | K118 | 2026-03-02 | K115 | 2026-03-02 11:11 | 2026-03-03 | Y | C |   |
| 7 | 2026-03-02 | Day | 26-2106 | SDW | 2026-02-27 16:48 | S | 29 | K112 | 2026-03-02 | K118 | 2026-03-02 11:50 | 2026-03-03 | Y | C |   |
| 8 | 2026-03-02 | Day | 26-2108 | SDW | 2026-02-27 16:48 | S | 35 | K118 | 2026-03-02 | K115 | 2026-03-02 13:01 | 2026-03-03 | Y | C |   |
| 9 | 2026-03-02 | Day | 26-2107 | SDW | 2026-02-27 16:48 | S | 45 | K115 | 2026-03-02 | K112 | 2026-03-02 13:20 | 2026-03-03 | Y | C |   |
| 10 | 2026-03-02 | Day | 26-2109 | VLV | 2026-02-27 16:48 | S | 33 | K112 | 2026-03-02 | K118 | 2026-03-02 13:41 | 2026-03-03 | Y | C |   |
| 11 | 2026-03-02 | Day | 26-2110 | CTN | 2026-03-02 07:51 | S | 38 | K112 | 2026-03-02 | K115 | 2026-03-02 14:03 | 2026-03-03 | Y | C |   |
| 12 | 2026-03-02 | Day | 26-2111 | HBL | 2026-03-02 07:51 | S | 37 | K115 | 2026-03-02 | K112 | 2026-03-02 14:40 | 2026-03-03 | Y | C |   |
| 13 | 2026-03-02 | Day | 26-2113 | LTD | 2026-03-02 07:51 | S | 43 | K112 | 2026-03-02 | K118 | 2026-03-02 15:24 | 2026-03-03 | Y | C |   |
| 14 | 2026-03-02 | Swing | 26-2115 | MRG | 2026-03-02 07:51 | S | 28 | K115 | 2026-03-02 | K127 | 2026-03-02 16:06 | 2026-03-03 | Y | C |   |
| 15 | 2026-03-02 | Swing | 26-2112 | LTD | 2026-03-02 07:51 | S | 48 | K118 | 2026-03-02 | K130 | 2026-03-02 16:17 | 2026-03-03 | Y | C |   |
| 16 | 2026-03-02 | Swing | 26-2116 | MRG | 2026-03-02 07:51 | S | 22 | K112 | 2026-03-02 | K121 | 2026-03-02 16:20 | 2026-03-03 | Y | C |   |
| 17 | 2026-03-02 | Swing | 26-2117 | NPC | 2026-03-02 07:51 | S | 44 | K118 | 2026-03-02 | K127 | 2026-03-02 17:04 | 2026-03-03 | Y | C |   |
| 18 | 2026-03-02 | Swing | 26-2118 | PKE | 2026-03-02 07:51 | S | 54 | K115 | 2026-03-02 | K130 | 2026-03-02 17:44 | 2026-03-03 | Y | C |   |
| 19 | 2026-03-02 | Swing | 26-2119 | SDW | 2026-03-02 07:51 | S | 41 | K112 | 2026-03-02 | K121 | 2026-03-02 18:05 | 2026-03-03 | Y | C |   |
| 20 | 2026-03-02 | Swing | 26-2120 | SDW | 2026-03-02 07:51 | S | 26 | K115/K121 | 2026-03-02 | K127 | 2026-03-02 18:09 | 2026-03-03 | Y | C |   |
| 21 | 2026-03-02 | Swing | 26-2121 | VLV | 2026-03-02 07:51 | S | 28 | K127 | 2026-03-02 | K121 | 2026-03-02 19:03 | 2026-03-03 | Y | C |   |
| 22 | 2026-03-02 | Swing | 26-2140 | SDW | 2026-03-02 16:43 | R | 35 | K121 | 2026-03-02 | K130 | 2026-03-02 19:42 | 2026-03-03 | Y | C |   |
| 23 | 2026-03-02 | Swing | 26-2123 | CTN | 2026-03-02 13:01 | S | 53 | K121 | 2026-03-02 | K130 | 2026-03-02 20:12 | 2026-03-03 | Y | C |   |
| 24 | 2026-03-02 | Swing | 26-2139 | LTD | 2026-03-02 16:43 | R | 55 | K130 | 2026-03-02 | K127 | 2026-03-02 20:20 | 2026-03-03 | Y | C |   |
| 25 | 2026-03-02 | Swing | 26-2124 | HBL | 2026-03-02 13:01 | S | 35 | K127 | 2026-03-02 | K130 | 2026-03-02 20:36 | 2026-03-03 | Y | C |   |
| 26 | 2026-03-02 | Swing | 26-2122 | VLV | 2026-03-02 07:51 | S | 41 | K130 | 2026-03-02 | K127 | 2026-03-02 20:48 | 2026-03-03 | Y | C |   |
| 27 | 2026-03-02 | Swing | 26-2125 | LTD | 2026-03-02 13:01 | S | 52 | K127 | 2026-03-02 | K130 | 2026-03-02 22:02 | 2026-03-03 | Y | C |   |
| 28 | 2026-03-02 | Swing | 26-2129 | NPC | 2026-03-02 13:01 | S | 42 | K127 | 2026-03-02 | K121 | 2026-03-02 22:10 | 2026-03-03 | Y | C |   |
| 29 | 2026-03-02 | Swing | 26-2126 | MRG | 2026-03-02 13:01 | S | 43 | K121 | 2026-03-02 | K127 | 2026-03-02 22:50 | 2026-03-03 | Y | C |   |
| 30 | 2026-03-02 | Swing | 26-2127 | MRG | 2026-03-02 13:01 | S | 44 | K121 | 2026-03-02 | K130 | 2026-03-02 23:41 | 2026-03-03 | Y | C |   |
| 31 | 2026-03-02 | Swing | 26-2128 | NPC | 2026-03-02 13:01 | S | 49 | K130 | 2026-03-02 | K121 | 2026-03-02 23:52 | 2026-03-03 | Y | C |   |
| 32 | 2026-03-03 | Day | 26-2130 | PKE | 2026-03-02 13:01 | S | 35 | K121 | 2026-03-02 | K112 | 2026-03-03 07:25 | 2026-03-03 | Y | C |   |
| 33 | 2026-03-03 | Day | 26-2131 | SDW | 2026-03-02 13:01 | S | 44 | K127 | 2026-03-02 | K118 | 2026-03-03 07:35 | 2026-03-03 | Y | C |   |
| 34 | 2026-03-03 | Day | 26-2133 | CTN | 2026-03-02 16:43 | S | 48 | K121 | 2026-03-02 | K112 | 2026-03-03 07:57 | 2026-03-04 | Y | C |   |
| 35 | 2026-03-03 | Day | 26-2134 | CTN | 2026-03-02 16:43 | S | 44 | K127 | 2026-03-02 | K118 | 2026-03-03 08:03 | 2026-03-04 | Y | C |   |
| 36 | 2026-03-03 | Day | 26-2145 | LTD | 2026-03-03 07:40 | S | 0 |   |   |   |   |   |   | X | Returned to client unkeyed (49) |
| 37 | 2026-03-03 | Day | 26-2153 | SDW | 2026-03-03 07:40 | R | 38 | K112 | 2026-03-03 | K118 | 2026-03-03 10:16 | 2026-03-03 | Y | C |   |
| 38 | 2026-03-03 | Day | 26-2147 | LTD | 2026-03-03 07:40 | R | 45 | K115 | 2026-03-03 | K112 | 2026-03-03 10:23 | 2026-03-03 | Y | C |   |
| 39 | 2026-03-03 | Day | 26-2137 | HBL | 2026-03-02 16:43 | S | 33 | K118 | 2026-03-03 | K115 | 2026-03-03 10:36 | 2026-03-04 | Y | C |   |
| 40 | 2026-03-03 | Day | 26-2141 | SDW | 2026-03-02 16:43 | S | 45 | K112 | 2026-03-03 | K118 | 2026-03-03 12:20 | 2026-03-04 | Y | C |   |
| 41 | 2026-03-03 | Day | 26-2135 | HBL | 2026-03-02 16:43 | S | 45 | K127/K115 | 2026-03-03 | K112 | 2026-03-03 12:28 | 2026-03-04 | Y | C |   |
| 42 | 2026-03-03 | Day | 26-2142 | SDW | 2026-03-02 16:43 | S | 36 | K115 | 2026-03-03 | K118 | 2026-03-03 12:43 | 2026-03-04 | Y | C |   |
| 43 | 2026-03-03 | Day | 26-2138 | LTD | 2026-03-02 16:43 | S | 61 | K118 | 2026-03-03 | K115 | 2026-03-03 12:51 | 2026-03-04 | Y | C |   |
| 44 | 2026-03-03 | Day | 26-2163 | PKE | 2026-03-03 12:41 | R | 0 |   |   |   |   |   |   | S | Split at intake: 26-2163-A (46) / 26-2163-B (46) |
| 45 | 2026-03-03 | Day | 26-2144 | HBL | 2026-03-03 07:40 | S | 62 | K112 | 2026-03-03 | K118 | 2026-03-03 13:59 | 2026-03-04 | Y | C | 1 blank pulled |
| 46 | 2026-03-03 | Day | 26-2160 | LTD | 2026-03-03 12:41 | R | 32 | K112 | 2026-03-03 | K115 | 2026-03-03 14:29 | 2026-03-03 | Y | C |   |
| 47 | 2026-03-03 | Day | 26-2143 | HBL | 2026-03-03 07:40 | S | 57 | K118 | 2026-03-03 | K112 | 2026-03-03 15:00 | 2026-03-04 | Y | C |   |
| 48 | 2026-03-03 | Day | 26-2146 | LTD | 2026-03-03 07:40 | S | 48 | K115 | 2026-03-03 | K118 | 2026-03-03 15:18 | 2026-03-04 | Y | C |   |
| 49 | 2026-03-03 | Swing | 26-2163-A | PKE | 2026-03-03 12:41 | R | 46 | K118 | 2026-03-03 | K121 | 2026-03-03 16:00 | 2026-03-03 | Y | C |   |
| 50 | 2026-03-03 | Swing | 26-2163-B | PKE | 2026-03-03 12:41 | R | 46 | K115 | 2026-03-03 | K130 | 2026-03-03 16:10 | 2026-03-03 | Y | C |   |
| 51 | 2026-03-03 | Swing | 26-2148 | LTD | 2026-03-03 07:40 | S | 32 | K112 | 2026-03-03 | K127 | 2026-03-03 16:12 | 2026-03-04 | Y | C |   |
| 52 | 2026-03-03 | Swing | 26-2149 | MRG | 2026-03-03 07:40 | S | 31 | K118 | 2026-03-03 | K121 | 2026-03-03 16:19 | 2026-03-04 | Y | C |   |
| 53 | 2026-03-03 | Swing | 26-2150 | NPC | 2026-03-03 07:40 | S | 63 | K115 | 2026-03-03 | K130 | 2026-03-03 17:37 | 2026-03-04 | Y | C |   |
| 54 | 2026-03-03 | Swing | 26-2132 | VLV | 2026-03-02 13:01 | S | 60 | K130 | 2026-03-02 | K121 | 2026-03-03 17:51 | 2026-03-03 | Y | C | Failed first verification, corrected |
| 55 | 2026-03-03 | Swing | 26-2151 | NPC | 2026-03-03 07:40 | S | 38 | K112/K127 | 2026-03-03 | K121 | 2026-03-03 18:14 | 2026-03-04 | Y | C |   |
| 56 | 2026-03-03 | Swing | 26-2154 | SDW | 2026-03-03 07:40 | S | 24 | K121 | 2026-03-03 | K127 | 2026-03-03 19:01 | 2026-03-04 | Y | C |   |
| 57 | 2026-03-03 | Swing | 26-2168 | LTD | 2026-03-03 16:33 | R | 50 | K127 | 2026-03-03 | K130 | 2026-03-03 19:30 | 2026-03-04 | Y | C |   |

… (78 more rows and more columns in the original file)

**Sheet: Operator Daily**

| Production Log: Operator Daily |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Data Entry Unit, Background Voucher Processing  \|  March 2026  \|  Procedure DEU-07 |   |   |   |   |   |   |   |   |   |   |
| Work date | Shift | Operator | Paid hrs | Non-prod. hrs | Productive hrs | Vouchers keyed | Vouchers verified | Remarks | Posted by | Posted on |
| 2026-03-02 | Day | K112 | 7.97 | 0.75 | 7.22 | 288 | 183 |   | LC-1 | 2026-03-03 |
| 2026-03-02 | Day | K118 | 8.1 | 1 | 7.1 | 232 | 206 |   | LC-1 | 2026-03-03 |
| 2026-03-02 | Day | K115 | 8 | 0.25 | 7.75 | 276 | 159 |   | LC-1 | 2026-03-03 |
| 2026-03-02 | Swing | K121 | 7.98 | 0.75 | 7.23 | 273 | 182 |   | LC-1 | 2026-03-03 |
| 2026-03-02 | Swing | K127 | 7.95 | 0.25 | 7.7 | 259 | 237 |   | LC-1 | 2026-03-03 |
| 2026-03-02 | Swing | K130 | 7.98 | 0.25 | 7.73 | 215 | 321 |   | LC-1 | 2026-03-03 |
| 2026-03-03 | Day | K112 | 8 | 0.75 | 7.25 | 264 | 230 |   | LC-1 | 2026-03-04 |
| 2026-03-03 | Day | K118 | 7.98 | 0 | 7.98 | 235 | 317 |   | LC-1 | 2026-03-04 |
| 2026-03-03 | Day | K115 | 7.97 | 0 | 7.97 | 269 | 186 |   | LC-1 | 2026-03-04 |
| 2026-03-03 | Swing | K121 | 8.07 | 0 | 8.07 | 233 | 324 |   | LC-1 | 2026-03-04 |
| 2026-03-03 | Swing | K127 | 8.08 | 0.25 | 7.83 | 322 | 139 |   | LC-1 | 2026-03-04 |
| 2026-03-03 | Swing | K130 | 8.02 | 1.5 | 6.52 | 158 | 291 |   | LC-1 | 2026-03-04 |
| 2026-03-04 | Day | K112 | 8 | 0.25 | 7.75 | 241 | 318 |   | LC-1 | 2026-03-05 |
| 2026-03-04 | Day | K118 | 7.97 | 0.5 | 7.47 | 237 | 259 |   | LC-1 | 2026-03-05 |
| 2026-03-04 | Day | K115 | 8.03 | 0.75 | 7.28 | 235 | 202 |   | LC-1 | 2026-03-05 |
| 2026-03-04 | Swing | K121 | 8.02 | 0.75 | 7.27 | 249 | 243 |   | LC-1 | 2026-03-05 |
| 2026-03-04 | Swing | K127 | 8.08 | 0 | 8.08 | 254 | 259 |   | LC-1 | 2026-03-05 |
| 2026-03-04 | Swing | K130 | 7.98 | 0.25 | 7.73 | 240 | 245 |   | LC-1 | 2026-03-05 |
| 2026-03-05 | Day | K112 | 7.97 | 0.75 | 7.22 | 266 | 215 |   | LC-1 | 2026-03-06 |
| 2026-03-05 | Day | K118 | 8.02 | 0.5 | 7.52 | 247 | 212 |   | LC-1 | 2026-03-06 |
| 2026-03-05 | Day | K115 | 7.95 | 0 | 7.95 | 233 | 256 |   | LC-1 | 2026-03-06 |
| 2026-03-05 | Swing | K121 | 7.98 | 0.75 | 7.23 | 162 | 358 |   | LC-1 | 2026-03-06 |
| 2026-03-05 | Swing | K127 | 7.98 | 0.75 | 7.23 | 221 | 246 |   | LC-1 | 2026-03-06 |
| 2026-03-05 | Swing | K130 | 8.05 | 0.5 | 7.55 | 228 | 243 |   | LC-1 | 2026-03-06 |

**Sheet: Non-Production**

| Production Log: Non-Production Time |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Data Entry Unit, Background Voucher Processing  \|  March 2026  \|  Procedure DEU-07 |   |   |   |   |   |   |   |   |
| Work date | Operator | Code | Start | Stop | Hours | Remarks | Posted by | Posted on |
| 2026-03-02 | K112 | 10 | 07:15 | 07:30 | 0.25 | Team huddle | LC-1 | 2026-03-03 |
| 2026-03-02 | K112 | 20 | 14:00 | 14:30 | 0.5 | Security refresher | LC-1 | 2026-03-03 |
| 2026-03-02 | K118 | 10 | 07:15 | 07:30 | 0.25 | Team huddle | LC-1 | 2026-03-03 |
| 2026-03-02 | K118 | 30 | 13:00 | 13:30 | 0.5 | Keyboard swapped | LC-1 | 2026-03-03 |
| 2026-03-02 | K118 | 30 | 14:00 | 14:15 | 0.25 | Printer q | LC-1 | 2026-03-03 |
| 2026-03-02 | K115 | 10 | 07:15 | 07:30 | 0.25 | Team huddle | LC-1 | 2026-03-03 |
| 2026-03-02 | K121 | 10 | 15:45 | 16:00 | 0.25 | Team huddle | LC-1 | 2026-03-03 |
| 2026-03-02 | K121 | 50 | 16:30 | 16:45 | 0.25 | Helped with late bag | LC-1 | 2026-03-03 |
| 2026-03-02 | K121 | 20 | 22:15 | 22:30 | 0.25 | Security refresher | LC-1 | 2026-03-03 |
| 2026-03-02 | K127 | 10 | 15:45 | 16:00 | 0.25 | Team huddle | LC-1 | 2026-03-03 |
| 2026-03-02 | K130 | 10 | 15:45 | 16:00 | 0.25 | Team huddle | LC-1 | 2026-03-03 |
| 2026-03-03 | K112 | 40 | 14:00 | 14:45 | 0.75 | Sorted by shoot day | LC-1 | 2026-03-04 |
| 2026-03-03 | K127 | 30 | 16:30 | 16:45 | 0.25 | Printer q | LC-1 | 2026-03-04 |
| 2026-03-03 | K130 | 30 | 16:30 | 17:15 | 0.75 | Scanner 2 jam | LC-1 | 2026-03-04 |
| 2026-03-03 | K130 | 20 | 22:15 | 23:00 | 0.75 | Security refresher | LC-1 | 2026-03-04 |
| 2026-03-04 | K112 | 40 | 13:00 | 13:15 | 0.25 | Sorted by shoot day | LC-1 | 2026-03-05 |
| 2026-03-04 | K118 | 30 | 13:00 | 13:30 | 0.5 | Printer q | LC-1 | 2026-03-05 |
| 2026-03-04 | K115 | 20 | 09:45 | 10:30 | 0.75 | Security refresher | LC-1 | 2026-03-05 |
| 2026-03-04 | K121 | 40 | 21:00 | 21:45 | 0.75 | Sorted by shoot day | LC-1 | 2026-03-05 |
| 2026-03-04 | K130 | 40 | 16:30 | 16:45 | 0.25 | Sorted by shoot day | LC-1 | 2026-03-05 |
| 2026-03-05 | K112 | 20 | 13:00 | 13:45 | 0.75 | New voucher form | LC-1 | 2026-03-06 |
| 2026-03-05 | K118 | 50 | 14:00 | 14:30 | 0.5 | Covered scan desk | LC-1 | 2026-03-06 |
| 2026-03-05 | K121 | 40 | 16:30 | 17:15 | 0.75 | Sorted by shoot day | LC-1 | 2026-03-06 |
| 2026-03-05 | K127 | 30 | 16:30 | 17:15 | 0.75 | Keyboard swapped | LC-1 | 2026-03-06 |
| 2026-03-05 | K130 | 50 | 16:30 | 17:00 | 0.5 | Helped with late bag | LC-1 | 2026-03-06 |

**Sheet: Open Items**

| Production Log: Open Items |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Position at close of swing shift, Thursday 5 March 2026 |   |   |   |   |   |   |   |   |   |   |
| Batch no. | Prod. | Vouchers | Received | Priority | Due | Status | Keyed by | Reason / next action | Posted by | Posted on |
| 26-2225 | NPC | 60 | 2026-03-05 12:46 | S | 2026-03-06 | K | K127 | To verify | LC-1 | 2026-03-06 |
| 26-2233 | PKE | 42 | 2026-03-05 16:32 | S | 2026-03-09 | K | K127 | To verify | LC-1 | 2026-03-06 |
| 26-2234 | PKE | 52 | 2026-03-05 16:32 | S | 2026-03-09 | K | K121 | To verify | LC-1 | 2026-03-06 |
| 26-2237 | VLV | 35 | 2026-03-05 16:32 | S | 2026-03-09 | K | K127 | To verify | LC-1 | 2026-03-06 |

## RE\_Voucher\_withdrawal\_Marigold\_Court.eml

[Open the file](inputs/RE_Voucher_withdrawal_Marigold_Court.eml) · email, 1 KB

```
From: Jesse Goldberg <jesse.goldberg@larchmontproductionpayroll.com>
To: Sandra Thompson <sandra.thompson@larchmontproductionpayroll.com>
Cc: Abebe Matthews <abebe.matthews@larchmontproductionpayroll.com>
Date: Mon, 09 Mar 2026 14:05:41 -0700
Subject: RE: Voucher withdrawal, Marigold Court

Ms. Thompson,

Tern & Vale Productions has asked us to withdraw three vouchers from batch 26-2169. The performers were moved to the stunt payroll and will be paid there. We have not yet invoiced the batch. I am reopening it in KeyTrack now and would be grateful if your team would verify and release the remaining 52.

Kind regards,
Jesse Goldberg
Client Services Manager

> On Monday, 9 March 2026 at 11:37 AM, Sandra Thompson wrote:
>
> Mr. Goldberg,
>
> Please send me the batch number and the reason, and we will attend to it
> as soon as it is reopened.
>
> Sandra Thompson
```

## Scan\_Room\_Intake\_Manifest.xlsx

[Open the file](inputs/Scan_Room_Intake_Manifest.xlsx) · Excel workbook, 30 KB

**Sheet: Intake**

| Scan Room Intake Manifest: Background Vouchers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Courier receipts 27 February to 20 March 2026. Receipt time is the lobby time stamp. |   |   |   |   |   |   |   |   |   |
| Batch no. | Prod. | Shoot date | Voucher from | Voucher to | Count | Receipt date | Receipt time | Priority | Courier bag |
| 26-2101 | CTN | 2026-02-26 | 45075 | 45125 | 51 | 2026-02-27 | 16:48 | S | LB-40321 |
| 26-2102 | LTD | 2026-02-26 | 51200 | 51250 | 51 | 2026-02-27 | 16:48 | R | LB-40321 |
| 26-2103 | LTD | 2026-02-26 | 51251 | 51300 | 50 | 2026-02-27 | 16:48 | R | LB-40321 |
| 26-2104 | MRG | 2026-02-26 | 26120 | 26150 | 31 | 2026-02-27 | 16:48 | S | LB-40321 |
| 26-2105 | MRG | 2026-02-26 | 26151 | 26205 | 55 | 2026-02-27 | 16:48 | S | LB-40321 |
| 26-2106 | SDW | 2026-02-26 | 18840 | 18868 | 29 | 2026-02-27 | 16:48 | S | LB-40321 |
| 26-2107 | SDW | 2026-02-26 | 18869 | 18913 | 45 | 2026-02-27 | 16:48 | S | LB-40321 |
| 26-2108 | SDW | 2026-02-26 | 18916 | 18950 | 35 | 2026-02-27 | 16:48 | S | LB-40321 |
| 26-2109 | VLV | 2026-02-26 | 94300 | 94332 | 33 | 2026-02-27 | 16:48 | S | LB-40321 |
| 26-2110 | CTN | 2026-02-27 | 45126 | 45163 | 38 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2111 | HBL | 2026-02-27 | 33410 | 33446 | 37 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2112 | LTD | 2026-02-27 | 51301 | 51348 | 48 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2113 | LTD | 2026-02-27 | 51354 | 51396 | 43 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2114 | LTD | 2026-02-27 | 51397 | 51446 | 50 | 2026-03-02 | 07:51 | R | LB-40322 |
| 26-2115 | MRG | 2026-02-27 | 26208 | 26235 | 28 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2116 | MRG | 2026-02-27 | 26238 | 26259 | 22 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2117 | NPC | 2026-02-27 | 70655 | 70698 | 44 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2118 | PKE | 2026-02-27 | 80210 | 80263 | 54 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2119 | SDW | 2026-02-27 | 18956 | 18996 | 41 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2120 | SDW | 2026-02-27 | 18997 | 19022 | 26 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2121 | VLV | 2026-02-27 | 94335 | 94362 | 28 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2122 | VLV | 2026-02-27 | 94368 | 94408 | 41 | 2026-03-02 | 07:51 | S | LB-40322 |
| 26-2123 | CTN | 2026-02-27 | 45164 | 45216 | 53 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2124 | HBL | 2026-02-27 | 33447 | 33481 | 35 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2125 | LTD | 2026-02-27 | 51449 | 51500 | 52 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2126 | MRG | 2026-02-27 | 26260 | 26302 | 43 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2127 | MRG | 2026-02-27 | 26305 | 26348 | 44 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2128 | NPC | 2026-02-27 | 70701 | 70749 | 49 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2129 | NPC | 2026-02-27 | 70750 | 70791 | 42 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2130 | PKE | 2026-02-27 | 80264 | 80298 | 35 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2131 | SDW | 2026-02-27 | 19023 | 19066 | 44 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2132 | VLV | 2026-02-27 | 94411 | 94470 | 60 | 2026-03-02 | 13:01 | S | LB-40326 |
| 26-2133 | CTN | 2026-02-27 | 45219 | 45266 | 48 | 2026-03-02 | 16:43 | S | LB-40329 |
| 26-2134 | CTN | 2026-02-27 | 45269 | 45312 | 44 | 2026-03-02 | 16:43 | S | LB-40329 |
| 26-2135 | HBL | 2026-02-27 | 33482 | 33526 | 45 | 2026-03-02 | 16:43 | S | LB-40329 |
| 26-2136 | HBL | 2026-02-27 | 33527 | 33568 | 42 | 2026-03-02 | 16:43 | S | LB-40329 |
| 26-2137 | HBL | 2026-02-27 | 33569 | 33601 | 33 | 2026-03-02 | 16:43 | S | LB-40329 |
| 26-2138 | LTD | 2026-02-27 | 51506 | 51566 | 61 | 2026-03-02 | 16:43 | S | LB-40329 |
| 26-2139 | LTD | 2026-02-27 | 51567 | 51621 | 55 | 2026-03-02 | 16:43 | R | LB-40329 |
| 26-2140 | SDW | 2026-02-27 | 19069 | 19103 | 35 | 2026-03-02 | 16:43 | R | LB-40329 |
| 26-2141 | SDW | 2026-02-27 | 19104 | 19148 | 45 | 2026-03-02 | 16:43 | S | LB-40329 |
| 26-2142 | SDW | 2026-02-27 | 19149 | 19184 | 36 | 2026-03-02 | 16:43 | S | LB-40329 |
| 26-2143 | HBL | 2026-03-02 | 33602 | 33658 | 57 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2144 | HBL | 2026-03-02 | 33659 | 33721 | 63 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2145 | LTD | 2026-03-02 | 51622 | 51670 | 49 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2146 | LTD | 2026-03-02 | 51673 | 51720 | 48 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2147 | LTD | 2026-03-02 | 51721 | 51765 | 45 | 2026-03-03 | 07:40 | R | LB-40330 |
| 26-2148 | LTD | 2026-03-02 | 51766 | 51797 | 32 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2149 | MRG | 2026-03-02 | 26351 | 26381 | 31 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2150 | NPC | 2026-03-02 | 70792 | 70854 | 63 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2151 | NPC | 2026-03-02 | 70857 | 70894 | 38 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2152 | PKE | 2026-03-02 | 80304 | 80349 | 46 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2153 | SDW | 2026-03-02 | 19187 | 19224 | 38 | 2026-03-03 | 07:40 | R | LB-40330 |
| 26-2154 | SDW | 2026-03-02 | 19225 | 19248 | 24 | 2026-03-03 | 07:40 | S | LB-40330 |
| 26-2155 | CTN | 2026-03-02 | 45318 | 45346 | 29 | 2026-03-03 | 12:41 | S | LB-40332 |
| 26-2156 | CTN | 2026-03-02 | 45352 | 45395 | 44 | 2026-03-03 | 12:41 | S | LB-40332 |
| 26-2157 | LTD | 2026-03-02 | 51798 | 51823 | 26 | 2026-03-03 | 12:41 | S | LB-40332 |

… (473 more rows in the original file)

## Service\_Desk\_Closed\_Tickets.eml

[Open the file](inputs/Service_Desk_Closed_Tickets.eml) · email, 1 KB

```
From: IT Service Desk <servicedesk@larchmontproductionpayroll.com>
To: Sandra Thompson <sandra.thompson@larchmontproductionpayroll.com>
Date: Fri, 20 Mar 2026 16:12:08 -0700
Subject: Closed tickets for your cost center, 1 to 20 March

Ms. Thompson,

The following tickets for the Data Entry Unit closed in this period. All times are Pacific.

INC-0048213  KeyTrack server unavailable
Opened 11 March, 5:44 PM. Server lost 5:42 PM, restored 12:48 AM on 12 March. Local capture was enabled on stations 5, 6 and 7 at 6:20 PM. 16 batch files were recorded on the stations and 15 were loaded from 6:31 AM on 12 March. File 7-04 was damaged and could not be recovered. Files were loaded under the service account, so the audit export shows the load time and SVC_LOAD for these batches. Operator and keying times were not carried across. Files are named by station and by order of keying.

INC-0048377  Password expired, account locked
User K127, station 6. Locked 17 March, 5:56 PM. User called 9:31 PM, password reset and account unlocked 9:38 PM.

INC-0048390  Station 5 does not time out when idle
Opened 18 March, 8:20 AM. The automatic sign-off policy was not applied after the February update. Corrected 19 March, 2:15 PM.

INC-0048402  Scanner 2 paper jams
Feed rollers replaced 18 March.

IT Service Desk
```

## Shift\_Handover\_Notes\_March.docx

[Open the file](inputs/Shift_Handover_Notes_March.docx) · Word document, 38 KB

#### Data Entry Unit: Shift Handover Notes

6 March to 20 March 2026. Entered by the outgoing shift.

**Friday 6 March, day shift** P. Santiago

Heavy drop from every show today, 12:50 bag was two trips. Saturday overtime is confirmed, 6:00 PM start, Jonathan, Jason and Nathan. Leaving 16 to key and 6 keyed but not cleared.

**Friday 6 March, swing shift** J. Cole

26-2236 Velvet Static failed verify late last night. Nathan corrected it at the start of shift and Amy passed it. 26-2260 Marigold Court is on hold: voucher 26877 reads SSN 666-41-4471 and payroll has 666-41-4417. Sent to Client Services. The 4:40 bag is large, leaving it for Saturday. Leaving 24 to key and 8 keyed but not cleared.

**Saturday 7 March, swing shift** N. James

Kept to the Friday backlog. Worked 6:00 to 3:30 with one lunch. Leaving 7 to key and 6 keyed but not cleared.

**Monday 9 March, day shift** A. Matthews

Client Services has reopened 26-2169 (Marigold Court). Three vouchers are being withdrawn by the client. Priya will re-verify in the morning. Oversize Sundowner batch was split at intake. Leaving 14 to key and 5 keyed but not cleared.

**Monday 9 March, swing shift** A. Hunter

Quiet. Huddle covered the new voucher form. 26-2260 still with Client Services. Leaving 6 to key and 8 keyed but not cleared.

**Tuesday 10 March, day shift** P. Santiago

26-2169 re-verified first thing at 52 and released. 26-2260 cleared and done. 26-2324 Sundowner is on hold, no rate on voucher 20031. Two small Ninth Precinct batches were combined by the scan room. Leaving 14 to key and 5 keyed but not cleared.

**Tuesday 10 March, swing shift** J. Cole

Nothing unusual. 26-2324 is still with Client Services. Leaving 9 to key and 6 keyed but not cleared.

**Wednesday 11 March, day shift** J. Espinoza

Big morning. 26-2324 cleared and done. Leaving 19 to key and 5 keyed but not cleared.

**Wednesday 11 March, swing shift** N. James

KeyTrack went down at about 5:40 and stayed down. Service Desk had the three of us on local capture from about 6:20 and we keyed on that for the rest of the night. No verifying possible. Tally sheets are with the weekly sheets. Batches open when it dropped show as suspended. I did not take lunch.

**Thursday 12 March, day shift** A. Matthews

Service Desk loaded last night’s files around 6:30. 26-2377 did not come across, so Priya keyed it again from the paper. Mostly verifying today. A second envelope from Lowtide for the 3/9 shoot came up in the 12:50 bag (looks like the production’s copies). Scan room gave it its own batch number and it is in the queue. Leaving 24 to key and 5 keyed but not cleared.

**Thursday 12 March, swing shift** A. Hunter

Finished what was left to verify from the outage, then back to keying. Leaving 16 to key and 4 keyed but not cleared.

**Friday 13 March, day shift** J. Espinoza

26-2426 Ninth Precinct is on hold: voucher 72718 is a minor (DOB 4/12/2017) and the work permit has expired. Client Services to call the guardian, 323-555-0148. One Lowtide batch went back to the client unkeyed. Jason is off tonight. Leaving 16 to key and 6 keyed but not cleared.

**Friday 13 March, swing shift** N. James

Two of us tonight. 26-2431 Marigold Court on hold, two vouchers with no out time. 26-2426 still with Client Services. Leaving 10 to key and 8 keyed but not cleared.

**Monday 16 March, day shift** P. Santiago

26-2431 cleared this afternoon and still needs verifying. Split one oversize Lowtide batch. Leaving 17 to key and 9 keyed but not cleared.

**Monday 16 March, swing shift** J. Cole

26-2431 done. Scanner was slow again early on. Leaving 12 to key and 6 keyed but not cleared.

**Tuesday 17 March, day shift** A. Matthews

26-2426 cleared and done. One Parkside Emergency batch is going back to the client unkeyed. Rest of the queue is in order. Leaving 18 to key and 5 keyed but not cleared.

**Tuesday 17 March, swing shift** N. James

26-2496 Ninth Precinct on hold, voucher 73301 unsigned. Amy went home at 6:05 with a migraine. Jason was locked out of KeyTrack just before that and did not get his sign-on back until after 9:30. He worked at station 5 in the meantime. Station 5 had been left signed on, I closed it down at about 11:30. Leaving 12 to key and 16 keyed but not cleared.

**Wednesday 18 March, day shift** P. Santiago

Good start on verifying last night’s work. 26-2496 still with Client Services. One oversize Lowtide batch split, two Parkside Emergency batches combined. Leaving 21 to key and 8 keyed but not cleared.

**Wednesday 18 March, swing shift** A. Hunter

Back tonight. Verified what was waiting before we started keying. Leaving 11 to key and 8 keyed but not cleared.

**Thursday 19 March, day shift** A. Matthews

26-2496 cleared and done. 26-2569 Harbor Lane, rush, is on hold: vouchers 36003 to 36005 are minors (DOB 8/30/2018, 8/30/2018 and 2/2/2020) and there is no permit copy. Client Services has it. Jonathan is off. Leaving 25 to key and 3 keyed but not cleared.

**Thursday 19 March, swing shift** J. Cole

26-2563 Sundowner on hold: voucher 21260 carries SSN 666-27-0938, which belongs to another performer on file. Leaving 16 to key and 7 keyed but not cleared.

**Friday 20 March, day shift** P. Santiago

Steady. No answer yet on 26-2563 or 26-2569. Leaving 25 to key and 6 keyed but not cleared.

**Friday 20 March, swing shift** A. Hunter

Large last bag at 4:40, most of it not started. 26-2563 and 26-2569 are still with Client Services. Leaving 23 to key and 9 keyed but not cleared.

## Timeclock\_Punches\_0306-0320.csv

[Open the file](inputs/Timeclock_Punches_0306-0320.csv) · CSV table, 14 KB

| EMPLOYEE\_NO | EMPLOYEE\_NAME | CLOCK | PUNCH\_DATE | PUNCH\_TIME | PUNCH\_TYPE |
|---|---|---|---|---|---|
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/06/2026 | 06:58 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/06/2026 | 11:01 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/06/2026 | 11:33 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/06/2026 | 15:28 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/07/2026 | 17:58 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/07/2026 | 22:00 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/07/2026 | 22:30 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/08/2026 | 03:31 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/09/2026 | 07:03 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/09/2026 | 11:31 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/09/2026 | 12:02 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/09/2026 | 15:35 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/10/2026 | 07:02 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/10/2026 | 11:31 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/10/2026 | 12:03 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/10/2026 | 15:32 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/11/2026 | 07:00 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/11/2026 | 10:59 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/11/2026 | 11:30 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/11/2026 | 15:31 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/12/2026 | 06:58 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/12/2026 | 11:03 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/12/2026 | 11:34 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/12/2026 | 15:35 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/13/2026 | 07:02 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/13/2026 | 11:28 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/13/2026 | 11:58 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/13/2026 | 15:31 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/16/2026 | 07:01 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/16/2026 | 11:28 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/16/2026 | 11:58 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/16/2026 | 15:32 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/17/2026 | 06:59 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/17/2026 | 11:15 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/17/2026 | 11:46 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/17/2026 | 15:35 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/18/2026 | 07:02 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/18/2026 | 11:02 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/18/2026 | 11:33 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/18/2026 | 15:29 | OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/20/2026 | 06:58 | IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/20/2026 | 11:00 | MEAL OUT |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/20/2026 | 11:31 | MEAL IN |
| E19930 | ESPINOZA, JONATHAN | CLK-3A | 03/20/2026 | 15:35 | OUT |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/06/2026 | 07:00 | IN |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/06/2026 | 11:32 | MEAL OUT |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/06/2026 | 12:04 | MEAL IN |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/06/2026 | 15:35 | OUT |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/09/2026 | 07:02 | IN |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/09/2026 | 11:28 | MEAL OUT |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/09/2026 | 12:00 | MEAL IN |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/09/2026 | 15:29 | OUT |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/10/2026 | 06:57 | IN |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/10/2026 | 10:58 | MEAL OUT |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/10/2026 | 11:28 | MEAL IN |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/10/2026 | 15:32 | OUT |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/11/2026 | 07:03 | IN |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/11/2026 | 11:14 | MEAL OUT |
| E20417 | SANTIAGO, PRIYA | CLK-3A | 03/11/2026 | 11:44 | MEAL IN |

… (203 more rows in the original file)

## Unit\_Roster\_and\_Production\_Codes.xlsx

[Open the file](inputs/Unit_Roster_and_Production_Codes.xlsx) · Excel workbook, 7 KB

**Sheet: Roster**

| Data Entry Unit: Roster |   |   |   |   |   |
|---|---|---|---|---|---|
| Effective 1 March 2026 |   |   |   |   |   |
| Name | Employee no. | KeyTrack sign-on | Role | Shift | Station |
| Sandra Thompson | E11208 |   | Supervisor, Data Entry | Day |   |
| Martha Huang | E14093 |   | Lead, log custodian | Day (transferred 9 March) |   |
| Priya Santiago | E20417 | K112 | Data Entry Operator | Day, 7:00 AM to 3:30 PM | 1 |
| Abebe Matthews | E21866 | K118 | Data Entry Operator | Day, 7:00 AM to 3:30 PM | 2 |
| Jonathan Espinoza | E19930 | K115 | Data Entry Operator | Day, 7:00 AM to 3:30 PM | 3 |
| Amy Hunter | E22104 | K121 | Data Entry Operator | Swing, 3:30 PM to midnight | 5 |
| Jason Cole | E23351 | K127 | Data Entry Operator | Swing, 3:30 PM to midnight | 6 |
| Nathan James | E21752 | K130 | Data Entry Operator | Swing, 3:30 PM to midnight | 7 |

**Sheet: Productions**

| Production Codes |   |   |   |
|---|---|---|---|
| Background voucher clients, March 2026 |   |   |   |
| Code | Production | Client company | Job no. |
| LTD | Lowtide | Breakwater Television, Inc. | 26-3270 |
| SDW | Sundowner | Coldwater Scripted LLC | 26-3674 |
| HBL | Harbor Lane | Breakwater Television, Inc. | 26-3810 |
| NPC | Ninth Precinct | Figueroa Street Pictures | 26-3258 |
| MRG | Marigold Court | Tern &amp; Vale Productions | 26-3688 |
| VLV | Velvet Static | Velvet Static Film, LLC | 26-3414 |
| CTN | Copper Town | Coldwater Scripted LLC | 26-3236 |
| PKE | Parkside Emergency | Figueroa Street Pictures | 26-3161 |
