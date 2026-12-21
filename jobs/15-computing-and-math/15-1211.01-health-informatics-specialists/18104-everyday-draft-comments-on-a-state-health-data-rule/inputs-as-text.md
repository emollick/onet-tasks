# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-05-14\_EVV\_comment\_letter\_FINAL.docx

[Open the file](inputs/2026-05-14_EVV_comment_letter_FINAL.docx) · Word document, 40 KB

May 14, 2026

EVV Program Office  
Division of TennCare  
310 Great Circle Road  
Nashville, TN 37243  
  
By electronic mail

**Re: Draft Electronic Visit Verification Data Specification, version 3.0, released April 6, 2026**

To the EVV Program Office:

Cumberland Home Care and Hospice Alliance represents 68 licensed home health agencies and hospices across Tennessee. Most are small businesses, and more than half have their main office in a rural county. Our member agencies send visit verification data to the State every day and will have to build whatever the final specification requires.

We support version 3.0. Its new error messages will save agencies many hours of guesswork. We ask for three changes before it is final.

##### Summary of recommendations

| **Section** | **Recommendation**                                           |
|-------------|--------------------------------------------------------------|
| 4.2         | Accept visits recorded offline and uploaded within 72 hours. |
| 5.1         | Send rejected visits back with the field that failed.        |
| 7.3         | Allow 120 days from final specification to go-live.          |

##### Comments

##### 1. Section 4.2, upload time

**What the draft says.** Visit records must reach the aggregator within 24 hours of clock-out.

**Why it matters.** Aides in areas without cell service record visits on a device that uploads when it next finds a signal. In our March member poll, 19 of 44 agencies had at least one aide whose device regularly goes more than 24 hours between uploads. Those visits happened, and the location and times were captured when they happened. Rejecting them creates manual corrections without making the data any truer.

**Recommended wording.**

> Visit records shall be received by the aggregator within ~~twenty-four (24)~~*seventy-two (72)* hours of clock-out*, provided that the record shows the time and location captured at clock-in and clock-out*.

##### 2. Section 5.1, rejected visits

**What the draft says.** The aggregator returns a daily count of rejected visits by agency.

**Why it matters.** A count tells the agency that something is wrong but not which visit or which field. Agencies now compare files by hand to find out.

**Recommended wording.**

> The aggregator shall return each day ~~a count of rejected visits~~*a file listing each rejected visit, the field that failed and the reason*.

##### 3. Section 7.3, go-live

**What the draft says.** Agencies must send version 3.0 files 45 days after the final specification is released.

**Why it matters.** Agencies do not write this software. Their vendors cannot start until the specification is final, and the four vendors our members use most told us they need 90 to 110 days to build, test and release. At 45 days, agencies would be out of compliance for reasons they cannot control.

**Recommended wording.**

> Providers shall submit files in the version 3.0 format beginning ~~forty-five (45)~~*one hundred twenty (120)* days after release of the final specification.

Thank you for the chance to comment. We would be glad to arrange a call between your technical staff and member agencies that have offered to test the new format.

Sincerely,

Rosemary Castillo  
Executive Director  
rcastillo@chhalliance-tn.org

## member\_data\_care\_transitions.xlsx

[Open the file](inputs/member_data_care_transitions.xlsx) · Excel workbook, 26 KB

**Sheet: README**

| Member data for the care transition notice rule (1200-38-01) |   |
|---|---|
| Compiled by Selam Butler, Member Services. Last updated November 24, 2026. |   |
| SURVEY TAB |   |
| Sent November 9, 2026 to the primary contact at all 68 member agencies. Closed November 20. One row per submission. |   |
| One agency sent a second form when its quote arrived. The first is marked Superseded. Use the Final rows. |   |
| Volumes are calendar year 2025. FTE is all employees as of October 31, 2026 and is what we use for the 50-or-fewer size test. |   |
| Each start, resumption, transfer and discharge is one notice under the proposed rule. Deaths are counted in Discharges. |   |
| Blank dollar fields mean the agency has no quote (vendor has not answered, or there is no EHR). Leave those agencies out of cost figures and keep them in everything else. A zero is a real zero. |   |
| Vendor dollars do not include the Exchange's own fees in 1200-38-01-.08. |   |
| TIMING TAB |   |
| Chart pull by six volunteer agencies: a random 28 to 48 starts and resumptions of care from each, visits September 8 to October 22, 2026. |   |
| Visit end to Synced is how long before the office system had the visit. Visit end to Med rec signed is how long before the RN had compared the list with all sources, settled discrepancies with the prescriber, and signed. |   |
| Med rec signed is blank where the patient left service before it was finished (5 rows). Leave those out of the signed-time figures. |   |
| WHAT CAN LEAVE THE OFFICE |   |
| We told members their answers would go to the State by member code only. These may be shared row by row: member code, service line, rural flag, FTE, volumes, certified, can send ADT, Exchange connection, dollars, minutes, after-hours fields, hours to learn. |   |
| These stay here: county, EHR product, comments. Comments may be paraphrased without saying who wrote them. The timing tab stays here too; totals and percentages from it are fine. |   |
| CODES |   |
| Service line | HH = home health. HOS = hospice. BOTH = licensed for both. |
| Rural | Y if the base office is in a non-metro county. |
| Certified | Is the EHR certified under the ONC program? Y, N, or UNK (agency does not know). |
| Can send ADT | Y = can send HL7 ADT messages now. ADDON = vendor sells it as an extra. N = cannot. |
| Exchange now | NONE. VIEW = staff can log in and look. TWO-WAY = sends and receives. |
| One-time \$ | Vendor's charge to build and test the interface to the Exchange. |
| Annual \$ | Vendor's yearly charge for the interface after that. |
| Basis | Q = written quote. E = vendor's estimate by phone or email. |
| Min per notice | Staff minutes to prepare, check and send one notice with the interface running. |
| After-hours staff | Is there someone on nights and weekends now who could send a notice? |
| After-hours \$ | Added yearly cost to cover nights and weekends under a two-hour deadline. Members were told to count nothing if the deadline were 24 hours. |
| Hrs to learn | Typical (median) hours before the agency learns of an unplanned hospital admission, from its 2025 QA log. |

**Sheet: Survey**

| Received | Status | Member code | Service line | Base county | Rural | FTE | Starts of care | Resumptions | Transfers | Discharges | EHR product | Certified | Can send ADT | Exchange now | One-time \$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-09 | Final | M-125 | BOTH | Grundy | Y | 74 | 869 | 72 | 101 | 779 | Tessera Post-Acute | Y | Y | NONE | 10000 |
| 2026-11-09 | Final | M-135 | HH | Cocke | Y | 36 | 389 | 39 | 56 | 366 | Homeward Clinical | N | ADDON | NONE | 18000 |
| 2026-11-09 | Final | M-149 | HH | Knox | N | 214 | 2449 | 400 | 560 | 2276 | Larkstone | N | ADDON | NONE | 21250 |
| 2026-11-09 | Final | M-153 | HH | White | Y | 33 | 434 | 63 | 95 | 393 | HomeTrak 7 | N | N | NONE | 22500 |
| 2026-11-09 | Final | M-159 | HH | Claiborne | Y | 22 | 267 | 44 | 62 | 260 | Brightwell HC | Y | Y | VIEW | 7750 |
| 2026-11-10 | Final | M-101 | HH | Bledsoe | Y | 31 | 352 | 37 | 53 | 333 | Homeward Clinical | N | ADDON | NONE | 18250 |
| 2026-11-10 | Superseded | M-102 | HH | Davidson | N | 44 | 618 | 81 | 125 | 569 | Brightwell HC | Y | ADDON | VIEW |   |
| 2026-11-10 | Final | M-124 | HH | Henry | Y | 68 | 826 | 90 | 141 | 788 | FieldNurse 4 | N | N | VIEW | 26500 |
| 2026-11-10 | Final | M-143 | HH | Franklin | Y | 56 | 515 | 61 | 80 | 460 | Larkstone | N | ADDON | NONE |   |
| 2026-11-10 | Final | M-165 | HH | Wayne | Y | 24 | 244 | 25 | 38 | 222 | Larkstone | N | ADDON | VIEW | 11000 |
| 2026-11-11 | Final | M-103 | HOS | Giles | Y | 14 | 112 | 3 | 7 | 104 | Homeward Clinical | N | ADDON | VIEW | 14500 |
| 2026-11-11 | Final | M-108 | HH | Warren | Y | 26 | 337 | 36 | 50 | 323 | Homeward Clinical | N | ADDON | VIEW | 15500 |
| 2026-11-12 | Final | M-109 | HOS | Johnson | Y | 12.5 | 94 | 2 | 7 | 89 | Brightwell HC | Y | ADDON | VIEW | 8000 |
| 2026-11-12 | Final | M-111 | BOTH | Lincoln | Y | 21 | 239 | 24 | 35 | 216 | Tessera Post-Acute | Y | ADDON | NONE |   |
| 2026-11-12 | Final | M-154 | HH | Knox | N | 126 | 1813 | 266 | 361 | 1697 | Tessera Post-Acute | Y | Y | TWO-WAY | 3000 |
| 2026-11-12 | Final | M-166 | BOTH | Hamilton | N | 112 | 971 | 76 | 114 | 940 | Homeward Clinical | N | ADDON | VIEW | 26250 |
| 2026-11-13 | Final | M-114 | HOS | Washington | N | 49 | 397 | 15 | 27 | 364 | Homeward Clinical | N | ADDON | NONE | 14750 |
| 2026-11-13 | Final | M-139 | HH | Davidson | N | 34 | 449 | 61 | 98 | 411 | Homeward Clinical | N | ADDON | NONE | 15000 |
| 2026-11-13 | Final | M-145 | HH | Carroll | Y | 29 | 389 | 49 | 70 | 365 | Tessera Post-Acute | Y | ADDON | VIEW | 7500 |
| 2026-11-13 | Final | M-163 | HH | Williamson | N | 158 | 1807 | 301 | 471 | 1674 | Tessera Post-Acute | Y | Y | TWO-WAY | 0 |
| 2026-11-16 | Final | M-117 | HOS | Lawrence | Y | 9 | 71 | 3 | 6 | 68 | None (paper) | N | N | NONE |   |
| 2026-11-16 | Final | M-132 | HOS | Madison | N | 61 | 488 | 18 | 24 | 468 | Brightwell HC | Y | ADDON | NONE | 13000 |
| 2026-11-17 | Final | M-121 | BOTH | Fentress | Y | 46 | 396 | 41 | 55 | 365 | Brightwell HC | Y | ADDON | NONE | 11000 |
| 2026-11-17 | Final | M-127 | BOTH | Macon | Y | 15 | 131 | 13 | 24 | 114 | Brightwell HC | Y | Y | VIEW | 9000 |
| 2026-11-17 | Final | M-144 | HH | Rutherford | N | 27 | 358 | 54 | 82 | 330 | Tessera Post-Acute | Y | ADDON | NONE | 7250 |
| 2026-11-18 | Final | M-134 | HH | McMinn | Y | 17 | 208 | 27 | 41 | 198 | Homeward Clinical | UNK | ADDON | VIEW | 15500 |
| 2026-11-18 | Final | M-148 | HH | Obion | Y | 19 | 178 | 27 | 43 | 155 | Brightwell HC | Y | ADDON | VIEW | 8250 |
| 2026-11-19 | Final | M-110 | HH | Scott | Y | 41 | 456 | 75 | 107 | 399 | Larkstone | N | ADDON | NONE | 12250 |
| 2026-11-19 | Final | M-115 | HH | Hardin | Y | 18.5 | 218 | 22 | 32 | 199 | Larkstone | N | ADDON | VIEW | 11750 |
| 2026-11-19 | Final | M-118 | HH | Sumner | N | 183 | 1846 | 188 | 241 | 1755 | Larkstone | N | ADDON | VIEW | 21500 |
| 2026-11-19 | Final | M-138 | HH | Polk | Y | 38.5 | 398 | 67 | 100 | 379 | Larkstone | N | ADDON | NONE | 14250 |
| 2026-11-19 | Final | M-167 | HOS | Shelby | N | 97 | 706 | 18 | 29 | 641 | Larkstone | N | ADDON | NONE | 19000 |
| 2026-11-20 | Final | M-102 | HH | Davidson | N | 44 | 618 | 81 | 125 | 569 | Brightwell HC | Y | ADDON | VIEW | 10500 |
| 2026-11-20 | Final | M-104 | BOTH | Sullivan | N | 43 | 420 | 32 | 47 | 398 | Homeward Clinical | UNK | ADDON | VIEW |   |
| 2026-11-20 | Final | M-107 | HH | Shelby | N | 90 | 1002 | 158 | 197 | 961 | Larkstone | N | ADDON | NONE | 15250 |
| 2026-11-20 | Final | M-112 | HH | Perry | Y | 11 | 127 | 14 | 23 | 115 | None (paper) | N | N | NONE |   |
| 2026-11-20 | Final | M-142 | HH | Weakley | Y | 82 | 891 | 99 | 131 | 867 | Larkstone | N | ADDON | NONE | 16250 |
| 2026-11-20 | Final | M-151 | BOTH | Montgomery | N | 141 | 1384 | 149 | 197 | 1346 | Brightwell HC | Y | Y | TWO-WAY | 2500 |
| 2026-11-20 | Final | M-160 | HOS | Haywood | Y | 47.5 | 400 | 15 | 25 | 377 | Kestrel Hospice Suite | N | N | NONE | 22000 |
| 2026-11-20 | Final | M-164 | HH | Overton | Y | 24.5 | 254 | 35 | 49 | 224 | Larkstone | N | ADDON | NONE | 10750 |

… (more columns in the original file)

**Sheet: SOC timing**

| Member code | Service line | Rural | Event | Visit start | Visit end | Synced | Med discrepancies found | Med rec signed |
|---|---|---|---|---|---|---|---|---|
| M-139 | HH | N | SOC | 2026-09-08 08:30 | 2026-09-08 10:09 | 2026-09-08 10:36 | 1 | 2026-09-09 08:25 |
| M-139 | HH | N | ROC | 2026-09-08 08:50 | 2026-09-08 11:04 | 2026-09-08 11:36 | 5 | 2026-09-10 08:32 |
| M-151 | BOTH | N | SOC | 2026-09-08 09:15 | 2026-09-08 10:47 | 2026-09-08 12:32 | 2 | 2026-09-09 08:53 |
| M-142 | HH | Y | SOC | 2026-09-08 10:00 | 2026-09-08 11:36 | 2026-09-08 12:06 | 0 | 2026-09-08 13:32 |
| M-142 | HH | Y | SOC | 2026-09-08 10:10 | 2026-09-08 12:45 | 2026-09-08 13:26 | 0 | 2026-09-09 09:08 |
| M-154 | HH | N | SOC | 2026-09-08 10:35 | 2026-09-08 13:02 | 2026-09-08 13:46 | 1 | 2026-09-09 14:50 |
| M-114 | HOS | N | SOC | 2026-09-08 13:05 | 2026-09-08 14:37 | 2026-09-09 07:43 | 0 | 2026-09-10 16:35 |
| M-139 | HH | N | SOC | 2026-09-08 13:10 | 2026-09-08 15:25 | 2026-09-08 15:34 | 4 | 2026-09-10 14:37 |
| M-114 | HOS | N | SOC | 2026-09-08 14:40 | 2026-09-08 16:53 | 2026-09-08 17:04 | 2 | 2026-09-10 07:43 |
| M-151 | BOTH | N | SOC | 2026-09-09 08:45 | 2026-09-09 10:12 | 2026-09-09 10:30 | 0 | 2026-09-09 14:39 |
| M-114 | HOS | N | SOC | 2026-09-09 09:40 | 2026-09-09 10:59 | 2026-09-09 11:54 | 0 | 2026-09-10 09:40 |
| M-151 | BOTH | N | SOC | 2026-09-09 10:55 | 2026-09-09 12:25 | 2026-09-09 12:27 | 0 | 2026-09-09 17:29 |
| M-151 | BOTH | N | SOC | 2026-09-09 11:40 | 2026-09-09 13:03 | 2026-09-09 13:17 | 1 | 2026-09-10 08:59 |
| M-154 | HH | N | ROC | 2026-09-09 12:05 | 2026-09-09 13:51 | 2026-09-09 14:42 | 1 | 2026-09-10 19:56 |
| M-151 | BOTH | N | SOC | 2026-09-09 12:10 | 2026-09-09 14:37 | 2026-09-10 08:24 | 1 | 2026-09-12 07:38 |
| M-139 | HH | N | SOC | 2026-09-09 12:50 | 2026-09-09 14:13 | 2026-09-09 14:43 | 0 | 2026-09-09 19:54 |
| M-142 | HH | Y | SOC | 2026-09-09 12:50 | 2026-09-09 14:02 | 2026-09-09 14:09 | 1 | 2026-09-10 07:31 |
| M-142 | HH | Y | SOC | 2026-09-09 12:50 | 2026-09-09 14:44 | 2026-09-09 14:50 | 3 | 2026-09-10 14:22 |
| M-124 | HH | Y | SOC | 2026-09-10 10:45 | 2026-09-10 11:53 | 2026-09-10 19:48 | 1 |   |
| M-142 | HH | Y | SOC | 2026-09-10 12:15 | 2026-09-10 13:22 | 2026-09-10 14:03 | 1 | 2026-09-12 17:19 |
| M-151 | BOTH | N | SOC | 2026-09-10 15:00 | 2026-09-10 16:13 | 2026-09-10 17:06 | 1 | 2026-09-11 06:06 |
| M-114 | HOS | N | SOC | 2026-09-11 09:45 | 2026-09-11 12:18 | 2026-09-11 12:52 | 2 | 2026-09-11 16:43 |
| M-124 | HH | Y | SOC | 2026-09-11 10:10 | 2026-09-11 12:22 | 2026-09-11 12:55 | 2 | 2026-09-13 09:31 |
| M-139 | HH | N | SOC | 2026-09-11 10:25 | 2026-09-11 12:45 | 2026-09-11 19:52 | 5 | 2026-09-13 07:39 |
| M-142 | HH | Y | ROC | 2026-09-11 11:25 | 2026-09-11 13:01 | 2026-09-11 14:54 | 0 | 2026-09-11 16:30 |
| M-151 | BOTH | N | SOC | 2026-09-11 13:55 | 2026-09-11 15:41 | 2026-09-11 15:49 | 0 | 2026-09-12 09:19 |
| M-142 | HH | Y | SOC | 2026-09-11 14:55 | 2026-09-11 17:07 | 2026-09-11 17:17 | 0 | 2026-09-11 20:24 |
| M-154 | HH | N | SOC | 2026-09-11 15:10 | 2026-09-11 16:52 | 2026-09-11 17:25 | 0 | 2026-09-12 07:55 |
| M-124 | HH | Y | SOC | 2026-09-11 16:35 | 2026-09-11 17:49 | 2026-09-11 18:14 | 3 | 2026-09-13 07:37 |
| M-154 | HH | N | SOC | 2026-09-12 13:40 | 2026-09-12 16:01 | 2026-09-12 16:05 | 0 | 2026-09-13 07:45 |
| M-154 | HH | N | SOC | 2026-09-14 08:20 | 2026-09-14 10:51 | 2026-09-14 10:57 | 2 | 2026-09-16 07:36 |
| M-114 | HOS | N | SOC | 2026-09-14 08:50 | 2026-09-14 09:56 | 2026-09-14 10:18 | 1 | 2026-09-15 08:59 |
| M-124 | HH | Y | ROC | 2026-09-14 09:25 | 2026-09-14 10:59 | 2026-09-14 22:53 | 1 | 2026-09-16 17:05 |
| M-151 | BOTH | N | SOC | 2026-09-14 13:00 | 2026-09-14 15:21 | 2026-09-14 16:11 | 1 | 2026-09-15 06:23 |
| M-124 | HH | Y | SOC | 2026-09-14 13:40 | 2026-09-14 15:11 | 2026-09-15 08:41 | 3 | 2026-09-16 16:25 |
| M-114 | HOS | N | SOC | 2026-09-14 13:55 | 2026-09-14 16:04 | 2026-09-14 16:18 | 1 | 2026-09-15 07:40 |
| M-139 | HH | N | SOC | 2026-09-14 14:15 | 2026-09-14 15:28 | 2026-09-14 15:42 | 2 | 2026-09-15 07:48 |
| M-151 | BOTH | N | SOC | 2026-09-14 15:30 | 2026-09-14 17:22 | 2026-09-14 21:16 | 2 | 2026-09-16 15:34 |
| M-151 | BOTH | N | SOC | 2026-09-14 16:05 | 2026-09-14 18:03 | 2026-09-14 18:36 | 2 | 2026-09-15 09:24 |
| M-139 | HH | N | SOC | 2026-09-15 10:40 | 2026-09-15 13:01 | 2026-09-16 09:12 | 7 | 2026-09-18 08:10 |
| M-124 | HH | Y | SOC | 2026-09-15 11:00 | 2026-09-15 12:10 | 2026-09-15 18:26 | 2 | 2026-09-16 06:23 |
| M-139 | HH | N | SOC | 2026-09-15 11:30 | 2026-09-15 13:15 | 2026-09-15 13:31 | 4 | 2026-09-16 08:46 |
| M-154 | HH | N | SOC | 2026-09-15 12:20 | 2026-09-15 14:00 | 2026-09-15 14:31 | 3 | 2026-09-16 08:28 |
| M-124 | HH | Y | SOC | 2026-09-15 12:50 | 2026-09-15 14:50 | 2026-09-15 18:47 | 2 | 2026-09-16 20:55 |
| M-151 | BOTH | N | SOC | 2026-09-15 13:35 | 2026-09-15 15:59 | 2026-09-15 16:34 | 1 | 2026-09-16 07:06 |
| M-154 | HH | N | SOC | 2026-09-15 14:20 | 2026-09-15 16:27 | 2026-09-15 17:12 | 1 | 2026-09-16 12:10 |
| M-124 | HH | Y | SOC | 2026-09-15 15:05 | 2026-09-15 17:11 | 2026-09-15 22:47 | 4 | 2026-09-16 20:10 |
| M-114 | HOS | N | SOC | 2026-09-15 15:45 | 2026-09-15 17:39 | 2026-09-15 18:22 | 0 | 2026-09-16 07:06 |
| M-142 | HH | Y | SOC | 2026-09-15 16:25 | 2026-09-15 18:31 | 2026-09-15 19:04 | 0 | 2026-09-16 08:53 |
| M-124 | HH | Y | SOC | 2026-09-15 16:40 | 2026-09-15 18:02 | 2026-09-16 08:38 | 2 | 2026-09-16 15:46 |
| M-124 | HH | Y | SOC | 2026-09-16 09:15 | 2026-09-16 10:29 | 2026-09-17 09:40 | 0 | 2026-09-17 09:58 |
| M-139 | HH | N | SOC | 2026-09-16 10:30 | 2026-09-16 12:49 | 2026-09-16 12:58 | 2 | 2026-09-17 07:31 |
| M-139 | HH | N | SOC | 2026-09-16 12:20 | 2026-09-16 14:20 | 2026-09-16 14:38 | 2 | 2026-09-18 09:01 |
| M-114 | HOS | N | SOC | 2026-09-16 12:30 | 2026-09-16 14:11 | 2026-09-16 14:57 | 0 | 2026-09-16 15:41 |
| M-139 | HH | N | SOC | 2026-09-16 12:30 | 2026-09-16 15:04 | 2026-09-17 06:02 | 1 | 2026-09-20 07:22 |
| M-151 | BOTH | N | ROC | 2026-09-16 13:50 | 2026-09-16 15:51 | 2026-09-16 16:11 | 2 | 2026-09-17 08:22 |
| M-124 | HH | Y | SOC | 2026-09-16 14:45 | 2026-09-16 16:19 | 2026-09-16 17:10 | 1 | 2026-09-24 07:11 |
| M-142 | HH | Y | SOC | 2026-09-16 15:40 | 2026-09-16 16:52 | 2026-09-17 08:26 | 4 | 2026-09-18 19:16 |
| M-154 | HH | N | SOC | 2026-09-16 15:45 | 2026-09-16 17:16 | 2026-09-16 17:28 | 4 | 2026-09-18 06:54 |

… (187 more rows in the original file)

## notice\_of\_rulemaking\_HIP-2026-04.pdf

[Open the file](inputs/notice_of_rulemaking_HIP-2026-04.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Docket HIP-2026-04    Proposed Chapter 1200-38-01
Page 1
STATE OF TENNESSEE
DEPARTMENT OF HEALTH
Division of Health Information Policy
NOTICE OF RULEMAKING HEARING
Proposed Chapter 1200-38-01
Electronic Care Transition Notices by Home Care Organizations
Docket
HIP-2026-04
Filed
October 30, 2026
Authority
Public Chapter 1047, Acts of 2026; T.C.A. § 4-5-202
Hearing
Wednesday, December 16, 2026, 10:00 a.m. Central, Andrew Johnson Tower, Nashville
Written comments
Accepted through 4:30 p.m. Central, Friday, December 18, 2026
Send comments to
Alexander Barnes, Rules Coordinator, Division of Health Information Policy, 710 James
Robertson Parkway, Nashville, TN 37243. hip.rules@tn-dhip.gov
I. Background
Public Chapter 1047 directs the Department to adopt rules under which home health agencies and
hospices will send electronic notice of care transitions to the statewide health information exchange.
The General Assembly found that physicians, hospitals and emergency departments often do not know
that a patient is receiving care at home, or what medications the patient is taking there.
Since 2021 the Department has contracted for the Volunteer Health Exchange (the "Exchange"). All
acute care hospitals in the State now send admission, discharge and transfer messages to the Exchange.
Home care organizations are not required to take part, and few do. The Department proposes the rules
in Part IV to close that gap. The Exchange will publish an implementation guide for home care
organizations no later than May 1, 2027.
II. Comments
Comments may be made at the hearing or in writing. The Department can act most readily on written
comments that:
1.
show the docket number, the commenter's name, organization, address and telephone
number, and whether the commenter is, or represents, small businesses;
2.
cite the paragraph of the rule addressed, and give the wording the commenter would
substitute;
3.
are no longer than eight pages, not counting attachments;
4.
if they give cost figures, attach an electronic spreadsheet showing the calculation, so that
Department staff can reproduce the figures.
All comments and attachments are public records and will be posted as received. Do not include
information that identifies a patient.

--- page 2 of 4 ---
Docket HIP-2026-04    Proposed Chapter 1200-38-01
Page 2
III. Questions on which comment is requested
Q1.
Is notice within two hours of a care transition workable for all types of transition? If not, what
period is, and from what event should it run?
Q2.
Is a reconciled medication list available within four hours of the start of care? The Department is
interested in actual timing data.
Q3.
Are the data elements in Rule .04 the right ones for patient matching and for safe care? Which
should be removed or added?
Q4.
How many home care organizations use certified health information technology? If an
organization does not, how could it comply?
Q5.
What will compliance cost, particularly for organizations with 50 or fewer employees, and how
does that compare with Part V?
Q6.
Are the limits on use, disclosure and retention in Rule .06 sufficient, including for records that
have special protection under federal law?
Q7.
Is the compliance date of July 1, 2027 achievable?
IV. Text of proposed rules
CHAPTER 1200-38-01
ELECTRONIC CARE TRANSITION NOTICES BY HOME CARE ORGANIZATIONS
1200-38-01-.01 PURPOSE AND SCOPE.
(1)
These rules provide for timely electronic notice of care transitions so that those treating a patient
know where the patient is receiving care and what medications the patient is taking.
(2)
These rules apply to every home care organization licensed in this State to provide home health
services or hospice services.
1200-38-01-.02 DEFINITIONS.
(1)
"Care transition" means a patient's start of care, transfer to an inpatient facility, resumption of
care after an inpatient stay, discharge, or death. A start or resumption of care occurs when the
first visit ends.
(2)
"Certified health information technology" means health information technology certified under
the ONC Health IT Certification Program, 45 C.F.R. Part 170.
(3)
"Exchange" means the Volunteer Health Exchange or its successor under contract with the
Department.
(4)
"Organization" means a home care organization described in Rule .01(2).
(5)
"Participant" means a person or entity that has signed the Exchange's participation agreement.
(6)
"Reconciled medication list" means a list of all prescription and nonprescription medications the
patient is taking, which a registered nurse has compared with every available source and on
which discrepancies have been resolved with the prescriber.
1200-38-01-.03 DUTY TO SEND NOTICE; DEADLINES.
(1)
An organization shall transmit a care transition notice to the Exchange within two (2) hours after
each care transition, at any hour and on any day.
(2)
For a start or resumption of care, the organization shall transmit the patient's reconciled
medication list to the Exchange within four (4) hours after the care transition.
(3)
The organization shall transmit a corrected notice within two (2) hours after it finds an error in a
notice.

--- page 3 of 4 ---
Docket HIP-2026-04    Proposed Chapter 1200-38-01
Page 3
1200-38-01-.04 CONTENT OF NOTICE.
(1)
Each care transition notice shall contain:
(a)
the patient's full name, date of birth, sex, home address and telephone number;
(b)
the patient's full Social Security number;
(c)
the patient's payer and member identification number;
(d)
the type, date and time of the care transition, and the name of any facility the patient is
transferred to or from;
(e)
all of the patient's diagnoses, including mental health and substance use disorder
diagnoses;
(f)
the name, National Provider Identifier and telephone number of the practitioner
responsible for the plan of care;
(g)
the full text of the patient's most recent comprehensive assessment; and
(h)
the names and telephone numbers of all persons living in the household who assist in the
patient's care.
(2)
Diagnoses shall be coded in ICD-10-CM and medications in RxNorm.
1200-38-01-.05 TRANSMISSION STANDARDS.
(1)
Notices shall be sent as HL7 Version 2.5.1 ADT messages. Medication lists and assessments
shall be sent as HL7 C-CDA documents.
(2)
Notices, lists and assessments shall be generated and sent by certified health information
technology.
(3)
Notice by web form, facsimile, telephone or electronic mail does not satisfy these rules.
1200-38-01-.06 USE, DISCLOSURE AND RETENTION BY THE EXCHANGE.
(1)
The Exchange shall make information received under these rules available to participants for
treatment and care coordination.
(2)
The Department and the Exchange may use and disclose information received under these rules
for any other purpose the Commissioner finds to be in the public interest.
(3)
The Exchange shall retain information received under these rules indefinitely.
(4)
The Exchange shall maintain administrative, physical and technical safeguards consistent with
45 C.F.R. Part 164, Subpart C.
(5)
An organization shall tell each patient at the start of care that notices will be sent to the
Exchange. A patient may not decline.
1200-38-01-.07 DOWNTIME.
(1)
An organization that cannot transmit because of a failure of its system, its internet service or the
Exchange shall report the failure to the Exchange by telephone within one (1) hour.
(2)
A failure under paragraph (1) does not extend any deadline in Rule .03.
1200-38-01-.08 FEES.
(1)
Each organization shall pay the Exchange a one-time onboarding fee of $1,500.
(2)
Each organization shall pay the Exchange an annual participation fee of $1,200, beginning with
its first year of participation.
1200-38-01-.09 COMPLIANCE DATE; PENALTIES.
(1)
Each organization shall comply with these rules beginning July 1, 2027.

--- page 4 of 4 ---
Docket HIP-2026-04    Proposed Chapter 1200-38-01
Page 4
(2)
The Department may assess a civil penalty of $500 for each notice or medication list that is late,
incomplete or not sent.
V. Economic impact statement for small businesses
Businesses affected. There are 148 licensed home care organizations in the scope of the rule. The
Department believes 112 of them have 50 or fewer employees.
Probable cost. The Department estimates the cost of compliance for a typical organization as follows.
Item
One-time
Each year
Basis
Vendor interface
$4,000
$600
Typical hospital-owned physician practice
interface, 2023
Exchange fees, Rule .08
$1,500
$1,200
Proposed rule
Staff time
$620
400 notices a year, 3 minutes each, at $31.00 an
hour with benefits
Total
$5,500
$2,420
First year: $7,920
Assumptions. About 90 percent of home care organizations already use certified health information
technology, by analogy to physician practices. Two-hour notice will not require added staff, because
notices will be generated automatically at the end of the visit. Organizations learn of inpatient transfers
promptly from the patient, the family or the hospital.
Probable benefit. Fewer duplicate services, fewer medication errors after transition, and faster
follow-up after hospital discharge.
Less burdensome alternatives. The Department considered a later compliance date for small
organizations and will weigh comments on that alternative.
Comparison with federal law. Federal conditions of participation require home health agencies and
hospices to complete assessments and to send certain summaries, but do not require electronic notice to
a health information exchange.
```

## policy\_committee\_positions\_2026-12-03.docx

[Open the file](inputs/policy_committee_positions_2026-12-03.docx) · Word document, 39 KB

#### Policy Committee: positions on 1200-38-01

**Cumberland Home Care and Hospice Alliance**  
Thursday, December 3, 2026, 2:00 to 3:40 p.m., by video

Present: Kenneth Aguilar (chair), Samantha Reid, RN (clinical director, member agency), Julia Lewis (administrator, member agency), Folake Allen (hospice director, member agency), Rosemary Castillo, Selam Butler, Austin Ross (minutes)

The board delegated final positions on this docket to the committee on November 12. These are final. "Staff to draft" means the committee agreed on the aim and left the wording and the reasoning to staff.

##### 1. Overall

Support the purpose. Support the rule with amendments. Nobody wants the letter to read as a no: hospitals knowing we are in the home is good for patients, and several members have wanted this for years.

##### 2. Positions by paragraph

[TABLE]

##### 3. Cost figures

- Set ours beside the Department's Part V table: one-time, each year, first year. Give mean and median, for all agencies with a vendor price and for those with 50 or fewer employees.

- Use the Department's own \$31.00 an hour for staff time, so the rate is not in dispute. Use each agency's own volumes and minutes.

- Show the rule as proposed, then with our changes. Our changes take out the after-hours cost for everyone and the Exchange fees for agencies with 50 or fewer employees. Leave everything else alone. The web form will save small agencies money too, but we have no figure for it.

- Do not project to all 148 licensed agencies. Our respondents are not a random sample and Department staff will say so.

##### 4. Clinical points raised by Samantha Reid

- Federal home health rules already set the pace for this work: first visit within 48 hours of referral or return home (42 C.F.R. 484.55(a)), comprehensive assessment with drug regimen review within 5 calendar days of start of care (484.55(b) and (c)), and a transfer summary within 2 business days of learning of an unplanned transfer (484.110(a)(6)). Hospice has 48 hours for the first assessment and 5 calendar days for the comprehensive one (418.54(a) and (b)).

- Hospital discharge lists are often wrong by the time the patient is home. The nurse has to look at the bottles and then reach a prescriber. A list signed at hour four has usually not had that call.

##### 5. Hearing

Kenneth Aguilar will speak at the December 16 hearing from his own notes. The written letter goes out over Rosemary Castillo's signature.

## vendor\_reply\_interface\_capability.eml

[Open the file](inputs/vendor_reply_interface_capability.eml) · email, 3 KB

```
From: Chidi Smith <chidi.smith@larkstonehomecare.com>
To: Austin Ross <aross@chhalliance-tn.org>
Cc: Selam Butler <sbutler@chhalliance-tn.org>
Date: Mon, 30 Nov 2026 14:22:08 -0600
Subject: RE: Tennessee care transition rule, what Larkstone can and can't do

Austin,

Answers below in your order. You can use any of this in your comments. Please say "an EHR vendor" and not our name.

1. Certification. We are not ONC certified and have no plan to be. The criteria were written around hospitals and physician offices, and the federal incentive payments that pushed those markets to certify never covered home health or hospice. Customers have not asked for it. Most of our direct competitors are in the same place.

2. Formats. We can meet the formats without it. The current release sends HL7 2.5.1 ADT (A01, A03, A08) and exports a C-CDA CCD with the medication list. Both run in production with exchanges in two other states.

3. RxNorm. Anything picked from the drug database carries an RxNorm code. Anything the nurse types by hand does not, which is mostly herbals and store-brand OTC.

4. Timing from the field. The tablet stores the visit and syncs when it has a signal. Nothing can leave our system until the sync is done. There is no way for us to send from a house with no coverage.

5. Lead time. Five to seven months from the day we have the Exchange's final implementation guide. That is build, test with the Exchange, then roll out customer by customer. We can't start from a draft. We did that once and built it twice.

6. Substance use records. If the agency flags a chart, we can hold back the whole document (the medication list, say) and still send the ADT with no diagnosis on it. We cannot drop one diagnosis or one drug and send the rest. Tagging at that level (DS4P) is planned for version 9, late 2027.

7. Reconciled or not. The CCD can carry a status note at the top of the medication section. If the State wants "not yet reconciled" shown there, that is easy.

Chidi

Chidi Smith
Director of Interoperability, Larkstone Homecare Software


-----Original Message-----
From: Austin Ross
Sent: Tuesday, November 24, 2026 9:47 AM
To: Chidi Smith
Subject: Tennessee care transition rule, what Larkstone can and can't do

Chidi,

Proposed rule attached. Eleven of the agencies that answered our survey run Larkstone, so your answers matter. Before Dec 2 if you can:

1. Are you ONC certified, and if not, why not?
2. Can you send the formats in .05(1) anyway?
3. Do all meds carry an RxNorm code?
4. What happens when the nurse has no signal?
5. How long to build once the Exchange publishes its guide?
6. Can you hold back substance use treatment information?
7. Can a med list be marked as not yet reconciled?

Thanks,
Austin
```
