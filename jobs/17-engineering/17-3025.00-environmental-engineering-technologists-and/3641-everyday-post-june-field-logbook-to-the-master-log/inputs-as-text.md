# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENV-SOP-114\_Rev4.pdf

[Open the file](inputs/ENV-SOP-114_Rev4.pdf) · PDF, 74 KB

```
--- page 1 of 3 ---
Meridian Pacific Petroleum Company
ENV-SOP-114 Rev 4
Project Logbooks and O&M Records
Number
ENV-SOP-114
Revision
4
Effective
12 January 2026
Replaces
Rev 3, 4 March 2024
Applies to
Remediation systems at Anchorage, Nikiski and 
Kenai
Review due
January 2028
Owner
Linda Sanchez, Manager, Environmental 
Remediation
Document 
control
Silvia Watson
1  Purpose and scope
This procedure sets out how field logbooks are kept and how their contents are posted to the master log 
for each remediation system. The logbook is the original record. The master log is the working record 
used for reports, and every line in it must trace back to a logbook page, an HMI record or a lab report.
2  Field logbook
2.1
Use bound, page-numbered books and waterproof ink. Book numbers carry the system code, for 
example TF2-14.
2.2
Write times in local time, 24-hour.
2.3
To fix an error, draw one line through it, write the right value beside it, initial and date. The struck 
value is not used. A fix made this way in the field needs no line on the Corrections tab.
2.4
Write a missed entry on the current page as a late entry, with the date the work was done.
2.5
Line out unused space and initial it. Sign and date the foot of every page.
3  Posting to the master log
3.1
Post each month by the 10th of the next month. Post every visit, including call-outs. Every row 
cites the logbook page where the entry is written.
3.2
A reporting month runs from the last month-end reading to this one. Readings and volumes go to 
the month of the reading date. Downtime goes to the month in which it started.
3.3
Late entries are posted under the date the work was done and cite the page they are written on.
3.4
A call-out with no full set of readings is posted to Visits, Downtime and Maintenance only.
3.5
Compare every totalizer and hour-meter reading with the HMI midnight totals. The reading must 
fall between the totals before and after it. If it does not, see section 6.
3.6
When a totalizer is replaced, post two rows for that visit. The M-out row carries the old meter's 
final reading. The M-in row carries the new meter's starting reading, repeats the other totals, and 
has zero hours and zero gallons. The next visit is then calculated from the M-in row.
3.7
Continue the number series on each tab (V, D, M, PC, C) in date order. For work on a schedule, 
set the next due date from the date the work was done.
3.8
Calibration: post as-found and as-left values for every check. An instrument outside its acceptance 
limit as found is posted as a fail even when it was recalibrated on the spot.
3.9
Samples: post one row per sample, including duplicates and trip blanks, in ug/L. Show non-
detects as < the LOQ. Post estimated (J) results as the number and name the analyte in the Flags 
column. Use the lab's total xylenes.
3.10
Equipment: when something is replaced, moved or reprogrammed, update its status. Keep the 
removed item on the list and add a new row for its replacement.
Controlled copy on the Environmental Remediation share. Page 1

--- page 2 of 3 ---
Meridian Pacific Petroleum Company
ENV-SOP-114 Rev 4
4  Downtime
4.1
HMI times govern. The HMI clock stays on Alaska Standard Time all year. From March to 
November add one hour to get local time, and watch for events that cross midnight. Post to the 
minute and drop the seconds.
4.2
Log every stop of GWETS or SVE that lasts 10 minutes or longer, one row per system, with the 
HMI event numbers of the STATE records for stopped and running. Shorter stops are not logged.
4.3
An outage of one recovery well for maintenance is logged under the well tag. It does not count 
against GWETS uptime.
4.4
Use the codes on the Lists tab. Code the cause, not the alarm: a high-level trip caused by a failed 
pump is coded to the pump.
4.5
At month-end, SVE clock hours less blower run hours should agree with logged SVE downtime 
within 0.5 hour.
5  PLC program files
5.1
Every change to a running program gets a new revision number and is saved to the system's PLC 
folder the same day. Files are named SYSTEM_PLC_YYYYMMDD_Rnn.ACD. Old revisions are 
never deleted or overwritten.
5.2
Post each revision to the PLC Register under one change number, with one row per parameter 
changed. Take the saved time and file size from the folder listing. Check old and new values 
against the HMI setpoint events.
5.3
The controller line on the Equipment tab shows the revision now running.
6  Corrections and open items
6.1
If a logbook value is wrong and the HMI record makes the intended value plain, post the intended 
value. Put the correction number in the Notes column, and enter the value as written, the value 
posted and the basis on the Corrections tab.
6.2
Never change the logbook scan or a closed month. A fault found later in a closed month gets its 
own line on the Corrections tab.
6.3
Check that each page posted is signed and dated. List any that is not as an open item for the 
technician to sign.
7  Month-end close
7.1
Copy the prior month's column across on the Monthly tab and set the period dates and PLC 
revision.
7.2
Fill in the Cover posting line. The project engineer fills in Checked by and Date checked.
7.3
Save as a new file named SYSTEM_OM_Master_Log_YYYY-MM.xlsx, where MM is the month 
just posted. Keep the prior month's file.
Controlled copy on the Environmental Remediation share. Page 2

--- page 3 of 3 ---
Meridian Pacific Petroleum Company
ENV-SOP-114 Rev 4
Abbreviations
Term
Meaning
Term
Meaning
AS-1
Air stripper
KO
Knock-out tank (condensate)
BF
Bag filter
LAH / LSHH
High-level alarm / high-high level trip
CM / PM
Corrective / preventive maintenance
LGAC
Liquid-phase granular activated 
carbon
dP
Differential pressure
LOQ
Limit of quantitation
FQ
Flow totalizer
OWS
Oil-water separator
GWETS
Groundwater extraction and treatment 
system
PID
Photoionization detector
HMI
Operator screen and event historian
SVE
Soil vapor extraction
Revision history
Rev
Date
Change
2
9 May 2022
Added PLC program register.
3
4 Mar 2024
Added M-out and M-in rows for meter changes.
4
12 Jan 2026
10-minute limit for downtime. HMI event numbers required. Abbreviations 
added.
Approved
Name
Date
Manager, Environmental Remediation
Linda Sanchez
8 Jan 2026
Project Engineer
Kathleen Gomez
8 Jan 2026
Document Control
Silvia Watson
12 Jan 2026
Controlled copy on the Environmental Remediation share. Page 3
```

## HMI\_events\_2026-06.csv

[Open the file](inputs/HMI_events_2026-06.csv) · CSV table, 5 KB

| EVENT\_ID | TIMESTAMP\_AKST | TAG | TYPE | DESCRIPTION | VALUE | USER |
|---|---|---|---|---|---|---|
| 117340 | 2026-05-29 10:04:07 | AD-01 | INFO | AUTODIALER TEST CALL | 4 OF 4 | SYSTEM |
| 117341 | 2026-05-30 09:17:38 | TAH-BLDG | ALARM | BUILDING TEMP HIGH | 86 | SYSTEM |
| 117342 | 2026-05-30 10:17:38 | TAH-BLDG | RTN | BUILDING TEMP NORMAL |   | SYSTEM |
| 117345 | 2026-05-31 13:36:20 | PDAH-BF1 | ALARM | BAG FILTER DIFF PRESSURE HIGH | 12.0 | SYSTEM |
| 117346 | 2026-06-01 10:32:22 | PDAH-BF1 | RTN | BAG FILTER DIFF PRESSURE NORMAL | 3.0 | SYSTEM |
| 117348 | 2026-06-03 08:14:57 | COMM-RTU | ALARM | RADIO LINK LOST - WELL VAULT RTU |   | SYSTEM |
| 117350 | 2026-06-03 08:16:16 | COMM-RTU | RTN | RADIO LINK RESTORED |   | SYSTEM |
| 117352 | 2026-06-04 09:03:18 | GWETS\_STOP | CMD | GWETS STOP COMMAND | 1 | AMEYER |
| 117355 | 2026-06-04 09:03:22 | GWETS\_STATE | STATE | GWETS STOPPED - OPERATOR | 0 | SYSTEM |
| 117357 | 2026-06-04 11:51:42 | GWETS\_START | CMD | GWETS START COMMAND | 1 | AMEYER |
| 117358 | 2026-06-04 11:51:47 | GWETS\_STATE | STATE | GWETS RUNNING | 1 | SYSTEM |
| 117359 | 2026-06-08 12:08:11 | SVE\_STOP | CMD | SVE STOP COMMAND | 1 | AMEYER |
| 117360 | 2026-06-08 12:08:15 | SVE\_STATE | STATE | SVE STOPPED - OPERATOR | 0 | SYSTEM |
| 117361 | 2026-06-08 13:26:28 | SVE\_START | CMD | SVE START COMMAND | 1 | AMEYER |
| 117362 | 2026-06-08 13:26:33 | SVE\_STATE | STATE | SVE RUNNING | 1 | SYSTEM |
| 117365 | 2026-06-11 09:18:40 | P-RW3 | STATE | RW-3 PUMP OFF - HAND | 0 | AMEYER |
| 117366 | 2026-06-11 10:33:57 | TOT\_RW3 | SP | RW-3 TOTAL PRESET | 12 gal | RKAPLAN |
| 117368 | 2026-06-11 10:36:05 | P-RW3 | STATE | RW-3 PUMP RUNNING - AUTO | 1 | AMEYER |
| 117369 | 2026-06-13 15:11:26 | LAH-201 | ALARM | KO-201 HIGH LEVEL | 22.0 | SYSTEM |
| 117370 | 2026-06-13 16:48:26 | LSHH-201 | TRIP | KO-201 HIGH-HIGH LEVEL | 26.0 | SYSTEM |
| 117371 | 2026-06-13 16:48:26 | SVE\_STATE | STATE | SVE STOPPED - LSHH-201 | 0 | SYSTEM |
| 117372 | 2026-06-13 16:49:27 | AD-01 | INFO | AUTODIALER CALL SENT |   | SYSTEM |
| 117373 | 2026-06-13 16:54:26 | AD-01 | ACK | AUTODIALER ACKNOWLEDGED |   | CDUNN |
| 117375 | 2026-06-14 12:19:43 | PDAH-BF1 | ALARM | BAG FILTER DIFF PRESSURE HIGH | 12.0 | SYSTEM |
| 117376 | 2026-06-15 08:01:31 | LSHH-201 | RTN | KO-201 HIGH-HIGH LEVEL CLEAR | 3.1 | SYSTEM |
| 117379 | 2026-06-15 08:04:46 | SVE\_START | CMD | SVE START COMMAND | 1 | AMEYER |
| 117382 | 2026-06-15 08:04:51 | SVE\_STATE | STATE | SVE RUNNING | 1 | SYSTEM |
| 117383 | 2026-06-15 11:48:48 | PDAH-BF1 | RTN | BAG FILTER DIFF PRESSURE NORMAL | 3.0 | SYSTEM |
| 117384 | 2026-06-18 09:50:20 | LSH-201 | SP | P-201 START LEVEL CHANGED | 18 -&gt; 14 in | RKAPLAN |
| 117387 | 2026-06-18 09:51:55 | LAH-201 | SP | KO-201 HIGH PRE-ALARM CHANGED | 22 -&gt; 20 in | RKAPLAN |
| 117388 | 2026-06-18 09:56:12 | PLC-1 | INFO | PROGRAM R17 ACTIVE | R17 | RKAPLAN |
| 117390 | 2026-06-19 22:07:51 | VFD-102 | ALARM | P-102 VFD FAULT - OVERCURRENT | F012 | SYSTEM |
| 117393 | 2026-06-19 22:10:27 | LAH-102 | ALARM | AS-1 SUMP HIGH LEVEL | 30.0 | SYSTEM |
| 117394 | 2026-06-19 22:12:19 | LSHH-102 | TRIP | AS-1 SUMP HIGH-HIGH LEVEL | 36.0 | SYSTEM |
| 117396 | 2026-06-19 22:12:19 | GWETS\_STATE | STATE | GWETS STOPPED - LSHH-102 | 0 | SYSTEM |
| 117397 | 2026-06-19 22:13:19 | AD-01 | INFO | AUTODIALER CALL SENT |   | SYSTEM |
| 117400 | 2026-06-19 22:15:36 | AD-01 | ACK | AUTODIALER ACKNOWLEDGED |   | AMEYER |
| 117401 | 2026-06-20 09:35:08 | VFD-102 | RTN | P-102 VFD FAULT RESET | 0 | AMEYER |
| 117403 | 2026-06-20 09:41:38 | LSHH-102 | RTN | AS-1 SUMP HIGH-HIGH LEVEL CLEAR | 21.5 | SYSTEM |
| 117404 | 2026-06-20 09:46:03 | GWETS\_START | CMD | GWETS START COMMAND | 1 | AMEYER |
| 117405 | 2026-06-20 09:46:08 | GWETS\_STATE | STATE | GWETS RUNNING | 1 | SYSTEM |
| 117408 | 2026-06-22 12:20:20 | LSH-102 | SP | P-102 START LEVEL CHANGED | 24 -&gt; 20 in | RKAPLAN |
| 117409 | 2026-06-22 12:21:55 | VFD-102 | SP | P-102 VFD AUTO-RESET ATTEMPTS CHANGED | 0 -&gt; 2 ea | RKAPLAN |
| 117411 | 2026-06-22 12:26:12 | PLC-1 | INFO | PROGRAM R18 ACTIVE | R18 | RKAPLAN |
| 117412 | 2026-06-22 20:23:41 | TAH-BLDG | ALARM | BUILDING TEMP HIGH | 86 | SYSTEM |
| 117413 | 2026-06-22 21:26:41 | TAH-BLDG | RTN | BUILDING TEMP NORMAL |   | SYSTEM |
| 117416 | 2026-06-24 15:36:50 | PDAH-BF1 | ALARM | BAG FILTER DIFF PRESSURE HIGH | 12.0 | SYSTEM |
| 117419 | 2026-06-25 07:52:26 | GWETS\_STOP | CMD | GWETS STOP COMMAND | 1 | AMEYER |
| 117420 | 2026-06-25 07:52:30 | GWETS\_STATE | STATE | GWETS STOPPED - OPERATOR | 0 | SYSTEM |
| 117421 | 2026-06-25 13:21:11 | GWETS\_START | CMD | GWETS START COMMAND | 1 | AMEYER |
| 117423 | 2026-06-25 13:21:16 | GWETS\_STATE | STATE | GWETS RUNNING | 1 | SYSTEM |
| 117424 | 2026-06-25 13:34:30 | PDAH-BF1 | RTN | BAG FILTER DIFF PRESSURE NORMAL | 3.0 | SYSTEM |
| 117427 | 2026-06-26 23:36:07 | PWR\_UTIL | ALARM | UTILITY POWER LOST |   | SYSTEM |
| 117430 | 2026-06-26 23:36:10 | GWETS\_STATE | STATE | GWETS STOPPED - POWER FAIL | 0 | SYSTEM |
| 117433 | 2026-06-26 23:36:10 | SVE\_STATE | STATE | SVE STOPPED - POWER FAIL | 0 | SYSTEM |
| 117434 | 2026-06-26 23:40:28 | PWR\_UTIL | RTN | UTILITY POWER NORMAL |   | SYSTEM |
| 117437 | 2026-06-26 23:41:32 | GWETS\_STATE | STATE | GWETS RUNNING - AUTO RESTART | 1 | SYSTEM |
| 117439 | 2026-06-27 07:15:20 | SVE\_START | CMD | SVE START COMMAND | 1 | CDUNN |
| 117441 | 2026-06-27 07:15:24 | SVE\_STATE | STATE | SVE RUNNING | 1 | SYSTEM |

… (5 more rows in the original file)

## HMI\_midnight\_totals\_2026-06.csv

[Open the file](inputs/HMI_midnight_totals_2026-06.csv) · CSV table, 2 KB

| SNAPSHOT\_AKST | TOT\_RW1\_GAL | TOT\_RW2\_GAL | TOT\_RW3\_GAL | TOT\_RW4\_GAL | TOT\_FT301\_GAL | B201\_RUN\_HRS |
|---|---|---|---|---|---|---|
| 2026-05-29 00:00 | 485469 | 7610209 | 4292093 | 5507784 | 22255143 | 24815.5 |
| 2026-05-30 00:00 | 491946 | 7620095 | 4295957 | 5515575 | 22282787 | 24839.5 |
| 2026-05-31 00:00 | 498150 | 7630389 | 4299773 | 5523314 | 22310543 | 24863.5 |
| 2026-06-01 00:00 | 504259 | 7640414 | 4303504 | 5530892 | 22337743 | 24887.5 |
| 2026-06-02 00:00 | 510438 | 7650164 | 4307201 | 5538170 | 22364331 | 24911.5 |
| 2026-06-03 00:00 | 516754 | 7660217 | 4310998 | 5545828 | 22391939 | 24935.5 |
| 2026-06-04 00:00 | 522788 | 7670188 | 4314726 | 5553257 | 22418866 | 24959.5 |
| 2026-06-05 00:00 | 528267 | 7678986 | 4318097 | 5559980 | 22443142 | 24983.5 |
| 2026-06-06 00:00 | 534463 | 7688988 | 4321882 | 5567324 | 22470102 | 25007.5 |
| 2026-06-07 00:00 | 540808 | 7698974 | 4325804 | 5574926 | 22497806 | 25031.5 |
| 2026-06-08 00:00 | 547033 | 7709204 | 4329657 | 5582348 | 22525375 | 25055.5 |
| 2026-06-09 00:00 | 552853 | 7719453 | 4333476 | 5589790 | 22552377 | 25078.2 |
| 2026-06-10 00:00 | 558794 | 7729324 | 4337230 | 5597177 | 22579040 | 25102.2 |
| 2026-06-11 00:00 | 564658 | 7739600 | 4340932 | 5604613 | 22606112 | 25126.2 |
| 2026-06-12 00:00 | 570539 | 7749460 | 2129 | 5611985 | 22632631 | 25150.2 |
| 2026-06-13 00:00 | 576697 | 7759342 | 5824 | 5619482 | 22659684 | 25174.2 |
| 2026-06-14 00:00 | 582742 | 7769441 | 9653 | 5626860 | 22686777 | 25191.0 |
| 2026-06-15 00:00 | 588789 | 7779297 | 13415 | 5634324 | 22713610 | 25191.0 |
| 2026-06-16 00:00 | 595014 | 7788861 | 16987 | 5641926 | 22740349 | 25206.9 |
| 2026-06-17 00:00 | 601291 | 7798685 | 20688 | 5649439 | 22767528 | 25230.9 |
| 2026-06-18 00:00 | 607358 | 7808504 | 24314 | 5656701 | 22794012 | 25254.9 |
| 2026-06-19 00:00 | 613410 | 7818196 | 28023 | 5664179 | 22820738 | 25278.9 |
| 2026-06-20 00:00 | 619004 | 7827187 | 31374 | 5670698 | 22844945 | 25302.9 |
| 2026-06-21 00:00 | 622518 | 7833081 | 33559 | 5675150 | 22860870 | 25326.9 |
| 2026-06-22 00:00 | 628452 | 7842689 | 37278 | 5682359 | 22887013 | 25350.9 |
| 2026-06-23 00:00 | 634338 | 7852818 | 41104 | 5689813 | 22914150 | 25374.9 |
| 2026-06-24 00:00 | 640337 | 7862154 | 44929 | 5696949 | 22940194 | 25398.9 |
| 2026-06-25 00:00 | 646406 | 7871872 | 48508 | 5704086 | 22966500 | 25422.9 |
| 2026-06-26 00:00 | 651040 | 7879274 | 51352 | 5709813 | 22987000 | 25446.9 |
| 2026-06-27 00:00 | 657021 | 7889289 | 55160 | 5717198 | 23014039 | 25470.5 |
| 2026-06-28 00:00 | 663010 | 7898836 | 58921 | 5724369 | 23040444 | 25487.3 |
| 2026-06-29 00:00 | 668843 | 7908413 | 62644 | 5731449 | 23066429 | 25511.3 |
| 2026-06-30 00:00 | 674807 | 7918108 | 66337 | 5738999 | 23093065 | 25535.3 |
| 2026-07-01 00:00 | 680933 | 7927865 | 70059 | 5746354 | 23119809 | 25559.3 |

## Logbook\_TF2-14\_pp47-64.pdf

[Open the file](inputs/Logbook_TF2-14_pp47-64.pdf) · PDF, 1.9 MB

9 drawn or scanned pages (1,936 KB).

## PLC\_folder\_listing\_2026-07-01.txt

[Open the file](inputs/PLC_folder_listing_2026-07-01.txt) · text, 1 KB

```
 Volume in drive \\MPP-ANC-FS02\ENV is ENV_PROJECTS

 Directory of \\MPP-ANC-FS02\ENV\TF2\PLC

06/22/2026  01:51 PM    <DIR>          .
06/22/2026  01:51 PM    <DIR>          ..
08/12/2021  09:31 AM         284 KB    TF2_IO_list_2021.xlsx
08/12/2021  09:14 AM       1,702 KB    TF2_PLC_20210812_R09.ACD
09/27/2022  03:40 PM       1,733 KB    TF2_PLC_20220927_R10.ACD
05/03/2023  10:22 AM       1,790 KB    TF2_PLC_20230503_R11.ACD
07/18/2024  01:08 PM       1,838 KB    TF2_PLC_20240718_R12.ACD
06/17/2025  02:31 PM       1,846 KB    TF2_PLC_20250617_R13.ACD
10/15/2025  01:52 PM       1,851 KB    TF2_PLC_20251015_R14.ACD
02/12/2026  11:06 AM       1,853 KB    TF2_PLC_20260212_R15.ACD
04/09/2026  11:49 AM       1,862 KB    TF2_PLC_20260409_R16.ACD
06/18/2026  11:12 AM       1,864 KB    TF2_PLC_20260618_R17.ACD
06/22/2026  01:47 PM       1,869 KB    TF2_PLC_20260622_R18.ACD
06/22/2026  01:51 PM          47 KB    TF2_tag_export_R18.csv
              12 File(s)    18,539 KB

Listed 07/01/2026 08:05 AM  rkaplan
```

## TAL26-2874\_EDD.csv

[Open the file](inputs/TAL26-2874_EDD.csv) · CSV table, 8 KB

| LAB\_WO | LAB\_SAMPLE\_ID | CLIENT\_SAMPLE\_ID | COC\_NO | MATRIX | COLLECTED | RECEIVED | ANALYZED | METHOD | CAS\_NO | ANALYTE | RESULT | UNITS | LOQ | DL | DILUTION |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-18 | AK101 | GRO | Gasoline Range Organics | 4.39 | mg/L | 0.5 | 0.155 | 5 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-19 | AK102 | DRO | Diesel Range Organics | 1.96 | mg/L | 0.6 | 0.18 | 1 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 71-43-2 | Benzene | 352 | ug/L | 2 | 0.6 | 5 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 108-88-3 | Toluene | 143 | ug/L | 5 | 1.55 | 5 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 100-41-4 | Ethylbenzene | 101 | ug/L | 5 | 1.55 | 5 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 179601-23-1 | Xylenes, m- &amp; p- | 375 | ug/L | 10 | 3.1 | 5 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 95-47-6 | Xylene, o- | 153 | ug/L | 5 | 1.55 | 5 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 1330-20-7 | Xylenes, Total | 528 | ug/L | 15 | 4.65 | 5 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-18 | AK101 |   | 4-Bromofluorobenzene (surr) | 100 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-19 | AK102 |   | o-Terphenyl (surr) | 88 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-01 | TF2-INF-0626 | 26-0615 | WG | 2026-06-15 11:40 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D |   | Toluene-d8 (surr) | 92 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-18 | AK101 | GRO | Gasoline Range Organics | 4.51 | mg/L | 0.5 | 0.155 | 5 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-19 | AK102 | DRO | Diesel Range Organics | 2.04 | mg/L | 0.6 | 0.18 | 1 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 71-43-2 | Benzene | 358 | ug/L | 2 | 0.6 | 5 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 108-88-3 | Toluene | 147 | ug/L | 5 | 1.55 | 5 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 100-41-4 | Ethylbenzene | 103 | ug/L | 5 | 1.55 | 5 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 179601-23-1 | Xylenes, m- &amp; p- | 381 | ug/L | 10 | 3.1 | 5 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 95-47-6 | Xylene, o- | 156 | ug/L | 5 | 1.55 | 5 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 1330-20-7 | Xylenes, Total | 537 | ug/L | 15 | 4.65 | 5 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-18 | AK101 |   | 4-Bromofluorobenzene (surr) | 98 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-19 | AK102 |   | o-Terphenyl (surr) | 98 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-02 | TF2-DUP-0626 | 26-0615 | WG | 2026-06-15 11:45 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D |   | Toluene-d8 (surr) | 108 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-18 | AK101 | GRO | Gasoline Range Organics | 0.241 | mg/L | 0.1 | 0.031 | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-19 | AK102 | DRO | Diesel Range Organics | ND | mg/L | 0.6 | 0.18 | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 71-43-2 | Benzene | 38.4 | ug/L | 0.4 | 0.12 | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 108-88-3 | Toluene | 4.60 | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 100-41-4 | Ethylbenzene | 0.70 | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 179601-23-1 | Xylenes, m- &amp; p- | 5.10 | ug/L | 2 | 0.62 | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 95-47-6 | Xylene, o- | 2.10 | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 1330-20-7 | Xylenes, Total | 7.20 | ug/L | 3 | 0.93 | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-18 | AK101 |   | 4-Bromofluorobenzene (surr) | 89 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-19 | AK102 |   | o-Terphenyl (surr) | 103 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-03 | TF2-MID-0626 | 26-0615 | WW | 2026-06-15 11:55 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D |   | Toluene-d8 (surr) | 98 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-18 | AK101 | GRO | Gasoline Range Organics | ND | mg/L | 0.1 | 0.031 | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-19 | AK102 | DRO | Diesel Range Organics | ND | mg/L | 0.6 | 0.18 | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 71-43-2 | Benzene | ND | ug/L | 0.4 | 0.12 | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 108-88-3 | Toluene | ND | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 100-41-4 | Ethylbenzene | ND | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 179601-23-1 | Xylenes, m- &amp; p- | ND | ug/L | 2 | 0.62 | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 95-47-6 | Xylene, o- | ND | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 1330-20-7 | Xylenes, Total | ND | ug/L | 3 | 0.93 | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-18 | AK101 |   | 4-Bromofluorobenzene (surr) | 92 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-19 | AK102 |   | o-Terphenyl (surr) | 94 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-04 | TF2-EFF-0626 | 26-0615 | WW | 2026-06-15 12:10 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D |   | Toluene-d8 (surr) | 107 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-18 | AK101 | GRO | Gasoline Range Organics | ND | mg/L | 0.1 | 0.031 | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 71-43-2 | Benzene | ND | ug/L | 0.4 | 0.12 | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 108-88-3 | Toluene | ND | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 100-41-4 | Ethylbenzene | ND | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 179601-23-1 | Xylenes, m- &amp; p- | ND | ug/L | 2 | 0.62 | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 95-47-6 | Xylene, o- | ND | ug/L | 1 | 0.31 | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D | 1330-20-7 | Xylenes, Total | ND | ug/L | 3 | 0.93 | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-18 | AK101 |   | 4-Bromofluorobenzene (surr) | 107 | %REC |   |   | 1 |
| TAL26-2874 | TAL26-2874-05 | TF2-TB-0626 | 26-0615 | WQ | 2026-06-15 00:00 | 2026-06-15 15:40 | 2026-06-17 | EPA 8260D |   | Toluene-d8 (surr) | 89 | %REC |   |   | 1 |

… (more columns in the original file)

## TF2\_OM\_Master\_Log\_2026-05.xlsx

[Open the file](inputs/TF2_OM_Master_Log_2026-05.xlsx) · Excel workbook, 60 KB

**Sheet: Cover**

| TF2 Remediation System - O&amp;M Master Log 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Owner | Meridian Pacific Petroleum Company, Environmental Remediation Group |   |   |   |   |
| Site | Anchorage Terminal, Tank Farm 2 (TF2), Port of Alaska, Anchorage, AK |   |   |   |   |
| ADEC file | 2100.38.417 |   |   |   |   |
| System | Groundwater extraction and treatment (GWETS): RW-1 to RW-4, OWS-1, AS-1, bag filters, LGAC-1/2, FT-301 to AWWU sewer |   |   |   |   |
|   | Soil vapor extraction (SVE): KO-201, B-201, two vapor carbon vessels |   |   |   |   |
| Project engineer | Kathleen Gomez |   |   |   |   |
| Field technician | Andrew Meyer |   |   |   |   |
| Controls | Randy Kaplan |   |   |   |   |
| Log kept by | Priya Simpson |   |   |   |   |
| Procedure | ENV-SOP-114 Rev 4, Project Logbooks and O&amp;M Records |   |   |   |   |
| Times | Anchorage local time, 24-hour |   |   |   |   |
| Posting record |   |   |   |   |   |
| Rpt month | Logbook pages posted | Posted by | Date posted | Checked by | Date checked |
| Jan | TF2-13 p.72-86 | P. Simpson | 2026-02-03 | K. Gomez | 2026-02-05 |
| Feb | TF2-13 p.87-96; TF2-14 p.1-4 | P. Simpson | 2026-03-03 | K. Gomez | 2026-03-05 |
| Mar | TF2-14 p.5-18 | P. Simpson | 2026-04-02 | K. Gomez | 2026-04-07 |
| Apr | TF2-14 p.19-33 | P. Simpson | 2026-05-04 | K. Gomez | 2026-05-06 |
| May | TF2-14 p.34-46 | P. Simpson | 2026-06-02 | K. Gomez | 2026-06-04 |
| Jun |   |   |   |   |   |
| Jul |   |   |   |   |   |
| Aug |   |   |   |   |   |
| Sep |   |   |   |   |   |
| Oct |   |   |   |   |   |
| Nov |   |   |   |   |   |
| Dec |   |   |   |   |   |

**Sheet: Visits**

| Site visits |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per visit. Local time. |   |   |   |   |   |   |   |   |   |   |
| Rpt month | Visit no. | Date | Type | Arrive | Depart | Hours on site | Tech | Weather | Logbook pages | Summary |
| Jan | V26-01 | 2026-01-05 | Routine | 09:00 | 12:10 | 3.1667 | A. Meyer | ovc 14F, lt snow | TF2-13 p.72-73 | Full readings. PID bump. |
| Jan | V26-02 | 2026-01-08 | Routine | 09:10 | 11:20 | 2.1667 | A. Meyer | snow 24F | TF2-13 p.74 | Water readings. BF-1B bags changed. |
| Jan | V26-03 | 2026-01-12 | Routine | 09:10 | 12:10 | 3 | A. Meyer | ovc 22F | TF2-13 p.75-76 | Full readings. PID bump. |
| Jan | V26-04 | 2026-01-14 | Call-out | 09:50 | 12:00 | 2.1667 | A. Meyer | clr 3F | TF2-13 p.77 | GWETS down, effluent line frozen. Thawed, breaker reset, restarted. |
| Jan | V26-05 | 2026-01-15 | Routine | 09:05 | 11:20 | 2.25 | A. Meyer | ovc 14F, lt snow | TF2-13 p.78 | Water readings. |
| Jan | V26-06 | 2026-01-19 | Routine | 08:55 | 13:20 | 4.4167 | A. Meyer | clr 3F | TF2-13 p.79-80 | Full readings. PID bump. pH check, monthly samples. BF-1A bags changed. |
| Jan | V26-07 | 2026-01-22 | Routine | 09:10 | 11:20 | 2.1667 | A. Meyer | ovc 22F | TF2-13 p.81 | Water readings. |
| Jan | V26-08 | 2026-01-26 | Routine | 09:15 | 12:10 | 2.9167 | A. Meyer | clr -6F | TF2-13 p.82-83 | Full readings. PID bump. |
| Jan | V26-09 | 2026-01-27 | Call-out | 20:50 | 22:15 | 1.4167 | A. Meyer | ovc 22F | TF2-13 p.84 | Utility outage. Both systems restarted after power back. |
| Jan | V26-10 | 2026-01-30 | Month-end | 08:45 | 12:10 | 3.4167 | A. Meyer | ovc 14F, lt snow | TF2-13 p.85-86 | Month-end readings. PID bump. BF-1B bags changed. Autodialer test. |
| Feb | V26-11 | 2026-02-02 | Routine | 08:55 | 12:10 | 3.25 | A. Meyer | clr 6F | TF2-13 p.87-88 | Full readings. PID bump. |
| Feb | V26-12 | 2026-02-05 | Routine | 08:55 | 11:20 | 2.4167 | A. Meyer | pt cldy 12F | TF2-13 p.89 | Water readings. |
| Feb | V26-13 | 2026-02-09 | Routine | 09:05 | 12:10 | 3.0833 | A. Meyer | pt cldy 12F | TF2-13 p.90-91 | Full readings. PID bump. BF-1A bags changed. |
| Feb | V26-14 | 2026-02-10 | Call-out | 10:55 | 13:05 | 2.1667 | A. Meyer | clr 6F | TF2-13 p.92 | GWETS down, LSHH-102 trip on P-102 VFD fault. Reset and restarted. |
| Feb | V26-15 | 2026-02-12 | Routine | 09:20 | 11:20 | 2 | A. Meyer | snow 27F | TF2-13 p.93 | Water readings. PLC R15 loaded with R. Kaplan. |
| Feb | V26-16 | 2026-02-16 | Routine | 09:25 | 13:20 | 3.9167 | A. Meyer | snow 27F | TF2-13 p.94-95 | Full readings. PID bump. pH check, monthly samples. |
| Feb | V26-17 | 2026-02-19 | Routine | 08:15 | 15:40 | 7.4167 | A. Meyer | ovc 21F | TF2-13 p.96 | Water readings. BF-1B bags changed. LGAC-2 carbon change-out, lead/lag swap. |
| Feb | V26-18 | 2026-02-23 | Routine | 08:15 | 12:10 | 3.9167 | A. Meyer | ovc 21F | TF2-14 p.1-2 | Full readings. PID bump. SVE found down; KO-201 drain thawed. |
| Feb | V26-19 | 2026-02-27 | Month-end | 08:50 | 12:10 | 3.3333 | A. Meyer | ovc 21F | TF2-14 p.3-4 | Month-end readings. PID bump. Autodialer test. |
| Mar | V26-20 | 2026-03-02 | Routine | 09:05 | 12:10 | 3.0833 | A. Meyer | clr 9F | TF2-14 p.5-6 | Full readings. PID bump. BF-1A bags changed. |
| Mar | V26-21 | 2026-03-05 | Routine | 09:20 | 14:00 | 4.6667 | A. Meyer | pt cldy 19F | TF2-14 p.7 | Water readings. Stripper trays cleaned (PM-07). |
| Mar | V26-22 | 2026-03-09 | Routine | 08:50 | 14:40 | 5.8333 | A. Meyer | pt cldy 19F | TF2-14 p.8-9 | Full readings. PID bump. Blower grease (PM-03). |
| Mar | V26-23 | 2026-03-12 | Routine | 08:45 | 12:20 | 3.5833 | A. Meyer | clr 24F | TF2-14 p.10 | Water readings. BF-1B bags changed. RW-1 flow meter replaced with R. Kaplan. |
| Mar | V26-24 | 2026-03-16 | Routine | 09:20 | 13:20 | 4 | A. Meyer | clr 24F | TF2-14 p.11-12 | Full readings. PID bump. pH check, monthly samples. |
| Mar | V26-25 | 2026-03-19 | Routine | 08:45 | 11:20 | 2.5833 | A. Meyer | ovc 30F, snow | TF2-14 p.13 | Water readings. |
| Mar | V26-26 | 2026-03-23 | Routine | 08:50 | 12:10 | 3.3333 | A. Meyer | ovc 30F, snow | TF2-14 p.14-15 | Full readings. PID bump. BF-1A bags changed. |
| Mar | V26-27 | 2026-03-26 | Routine | 09:10 | 11:20 | 2.1667 | A. Meyer | clr 9F | TF2-14 p.16 | Water readings. |
| Mar | V26-28 | 2026-03-31 | Month-end | 09:25 | 12:10 | 2.75 | A. Meyer | ovc 30F, snow | TF2-14 p.17-18 | Month-end readings. PID bump. Autodialer test. |
| Apr | V26-29 | 2026-04-02 | Routine | 08:45 | 11:20 | 2.5833 | A. Meyer | pt cldy 43F | TF2-14 p.19 | Water readings. BF-1B bags changed. |
| Apr | V26-30 | 2026-04-06 | Routine | 08:45 | 12:10 | 3.4167 | A. Meyer | pt cldy 43F | TF2-14 p.20-21 | Full readings. PID bump. SVE found down; KO-201 pumped down, restarted. |
| Apr | V26-31 | 2026-04-09 | Routine | 08:55 | 11:20 | 2.4167 | A. Meyer | rain 41F | TF2-14 p.22 | Water readings. PLC R16 loaded with R. Kaplan. |
| Apr | V26-32 | 2026-04-13 | Routine | 08:50 | 12:10 | 3.3333 | A. Meyer | rain 41F | TF2-14 p.23-24 | Full readings. PID bump. BF-1A bags changed. |
| Apr | V26-33 | 2026-04-16 | Routine | 09:25 | 14:40 | 5.25 | A. Meyer | ovc 37F | TF2-14 p.25 | Water readings. FT-301 pulled and cleaned. |
| Apr | V26-34 | 2026-04-20 | Routine | 09:20 | 13:20 | 4 | A. Meyer | ovc 37F | TF2-14 p.26-27 | Full readings. PID bump. pH check, monthly samples. |
| Apr | V26-35 | 2026-04-23 | Routine | 09:10 | 11:20 | 2.1667 | A. Meyer | clr 39F, windy | TF2-14 p.28 | Water readings. BF-1B bags changed. |
| Apr | V26-36 | 2026-04-27 | Routine | 09:00 | 12:10 | 3.1667 | A. Meyer | clr 39F, windy | TF2-14 p.29-30 | Full readings. PID bump. |
| Apr | V26-37 | 2026-04-28 | Call-out | 09:40 | 11:05 | 1.4167 | A. Meyer | ovc 37F | TF2-14 p.31 | SVE down on KO-201 high-high level. Pumped down, restarted. |
| Apr | V26-38 | 2026-04-30 | Month-end | 09:15 | 12:10 | 2.9167 | A. Meyer | pt cldy 43F | TF2-14 p.32-33 | Month-end readings. PID bump. Autodialer test. |
| May | V26-39 | 2026-05-04 | Routine | 08:50 | 12:10 | 3.3333 | A. Meyer | clr 54F | TF2-14 p.34-35 | Full readings. PID bump. BF-1A bags changed. |
| May | V26-40 | 2026-05-07 | Routine | 09:00 | 11:20 | 2.3333 | A. Meyer | pt cldy 49F | TF2-14 p.36 | Water readings. |
| May | V26-41 | 2026-05-11 | Routine | 09:05 | 12:10 | 3.0833 | A. Meyer | pt cldy 49F | TF2-14 p.37-38 | Full readings. PID bump. |
| May | V26-42 | 2026-05-14 | Routine | 08:40 | 11:20 | 2.6667 | A. Meyer | clr 58F | TF2-14 p.39 | Water readings. SVE found down; KO-201 pumped down, restarted. |
| May | V26-43 | 2026-05-18 | Routine | 09:20 | 13:20 | 4 | A. Meyer | clr 58F | TF2-14 p.40-41 | Full readings. PID bump. pH check, monthly samples. |
| May | V26-44 | 2026-05-21 | Routine | 09:10 | 11:20 | 2.1667 | A. Meyer | ovc 47F, lt rain | TF2-14 p.42 | Water readings. BF-1B bags changed. |
| May | V26-45 | 2026-05-26 | Routine | 09:10 | 12:10 | 3 | A. Meyer | clr 58F | TF2-14 p.43-44 | Full readings. PID bump. |
| May | V26-46 | 2026-05-29 | Month-end | 08:50 | 12:10 | 3.3333 | A. Meyer | ovc 47F, lt rain | TF2-14 p.45-46 | Month-end readings. PID bump. Autodialer test. |

**Sheet: GW Readings**

| Groundwater extraction and treatment - readings and volumes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded columns are formulas. Gallons are for the interval since the row above. Local time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rpt month | Meter row | Date | Time | Elapsed hr | RW-1 tot, gal | RW-2 tot, gal | RW-3 tot, gal | RW-4 tot, gal | FT-301 effl tot, gal | RW-1 gal | RW-2 gal | RW-3 gal | RW-4 gal | Total extracted, gal | Effluent, gal |
| C/F |   | 2025-12-31 | 10:15 |   | 5914885 | 6160088 | 3743378 | 4423997 | 18315603 |   |   |   |   |   |   |
| Jan |   | 2026-01-05 | 09:20 | 119.083 | 5944044 | 6207830 | 3761711 | 4460004 | 18445695 | 29159 | 47742 | 18333 | 36007 | 131241 | 130092 |
| Jan |   | 2026-01-08 | 09:30 | 72.1667 | 5961561 | 6236981 | 3772857 | 4481959 | 18524813 | 17517 | 29151 | 11146 | 21955 | 79769 | 79118 |
| Jan |   | 2026-01-12 | 09:30 | 96 | 5985624 | 6276200 | 3787617 | 4511077 | 18631268 | 24063 | 39219 | 14760 | 29118 | 107160 | 106455 |
| Jan |   | 2026-01-15 | 09:25 | 71.9167 | 6001501 | 6302017 | 3797497 | 4530547 | 18701625 | 15877 | 25817 | 9880 | 19470 | 71044 | 70357 |
| Jan |   | 2026-01-19 | 09:15 | 95.8333 | 6025576 | 6340536 | 3812228 | 4559600 | 18806820 | 24075 | 38519 | 14731 | 29053 | 106378 | 105195 |
| Jan |   | 2026-01-22 | 09:30 | 72.25 | 6043338 | 6369489 | 3823200 | 4581257 | 18885442 | 17762 | 28953 | 10972 | 21657 | 79344 | 78622 |
| Jan |   | 2026-01-26 | 09:35 | 96.0833 | 6067200 | 6407825 | 3837826 | 4610090 | 18990123 | 23862 | 38336 | 14626 | 28833 | 105657 | 104681 |
| Jan |   | 2026-01-30 | 09:05 | 95.5 | 6089823 | 6444462 | 3851847 | 4637369 | 19089777 | 22623 | 36637 | 14021 | 27279 | 100560 | 99654 |
| Feb |   | 2026-02-02 | 09:15 | 72.1667 | 6107701 | 6473103 | 3862631 | 4658579 | 19167517 | 17878 | 28641 | 10784 | 21210 | 78513 | 77740 |
| Feb |   | 2026-02-05 | 09:15 | 72 | 6125422 | 6501868 | 3873376 | 4679957 | 19245257 | 17721 | 28765 | 10745 | 21378 | 78609 | 77740 |
| Feb |   | 2026-02-09 | 09:25 | 96.1667 | 6148548 | 6539993 | 3887503 | 4708109 | 19347964 | 23126 | 38125 | 14127 | 28152 | 103530 | 102707 |
| Feb |   | 2026-02-12 | 09:40 | 72.25 | 6164578 | 6565567 | 3897121 | 4727248 | 19417793 | 16030 | 25574 | 9618 | 19139 | 70361 | 69829 |
| Feb |   | 2026-02-16 | 09:45 | 96.0833 | 6187606 | 6602256 | 3911374 | 4754776 | 19518498 | 23028 | 36689 | 14253 | 27528 | 101498 | 100705 |
| Feb |   | 2026-02-19 | 08:35 | 70.8333 | 6204684 | 6629715 | 3921720 | 4775752 | 19593630 | 17078 | 27459 | 10346 | 20976 | 75859 | 75132 |
| Feb |   | 2026-02-23 | 09:40 | 97.0833 | 6226399 | 6664772 | 3935192 | 4801960 | 19689185 | 21715 | 35057 | 13472 | 26208 | 96452 | 95555 |
| Feb |   | 2026-02-27 | 09:10 | 95.5 | 6248550 | 6700996 | 3949085 | 4829418 | 19787993 | 22151 | 36224 | 13893 | 27458 | 99726 | 98808 |
| Mar |   | 2026-03-02 | 09:25 | 72.25 | 6265661 | 6728889 | 3959637 | 4850337 | 19863920 | 17111 | 27893 | 10552 | 20919 | 76475 | 75927 |
| Mar |   | 2026-03-05 | 09:40 | 72.25 | 6283070 | 6756621 | 3970128 | 4871385 | 19939918 | 17409 | 27732 | 10491 | 21048 | 76680 | 75998 |
| Mar |   | 2026-03-09 | 09:10 | 94.5 | 6305054 | 6791850 | 3983551 | 4897397 | 20035779 | 21984 | 35229 | 13423 | 26012 | 96648 | 95861 |
| Mar | M-out | 2026-03-12 | 09:05 | 71.9167 | 6322061 | 6819656 | 3994056 | 4918056 | 20110870 | 17007 | 27806 | 10505 | 20659 | 75977 | 75091 |
| Mar | M-in | 2026-03-12 | 09:05 | 0 | 8 | 6819656 | 3994056 | 4918056 | 20110870 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mar |   | 2026-03-16 | 09:40 | 96.5833 | 22241 | 6857350 | 4008286 | 4946382 | 20212723 | 22233 | 37694 | 14230 | 28326 | 102483 | 101853 |
| Mar |   | 2026-03-19 | 09:05 | 71.4167 | 39414 | 6885700 | 4018884 | 4967359 | 20289262 | 17173 | 28350 | 10598 | 20977 | 77098 | 76539 |
| Mar |   | 2026-03-23 | 09:10 | 96.0833 | 62995 | 6923966 | 4033247 | 4995887 | 20393210 | 23581 | 38266 | 14363 | 28528 | 104738 | 103948 |
| Mar |   | 2026-03-26 | 09:30 | 72.3333 | 80532 | 6952679 | 4044280 | 5017328 | 20471074 | 17537 | 28713 | 11033 | 21441 | 78724 | 77864 |
| Mar |   | 2026-03-31 | 09:45 | 120.25 | 110256 | 7002605 | 4062707 | 5053155 | 20603832 | 29724 | 49926 | 18427 | 35827 | 133904 | 132758 |
| Apr |   | 2026-04-02 | 09:05 | 47.3333 | 122001 | 7021947 | 4070140 | 5067603 | 20656332 | 11745 | 19342 | 7433 | 14448 | 52968 | 52500 |
| Apr |   | 2026-04-06 | 09:05 | 96 | 145850 | 7062062 | 4084770 | 5097477 | 20763731 | 23849 | 40115 | 14630 | 29874 | 108468 | 107399 |
| Apr |   | 2026-04-09 | 09:15 | 72.1667 | 164241 | 7092022 | 4096225 | 5120042 | 20845433 | 18391 | 29960 | 11455 | 22565 | 82371 | 81702 |
| Apr |   | 2026-04-13 | 09:10 | 95.9167 | 189011 | 7132553 | 4111503 | 5150365 | 20955325 | 24770 | 40531 | 15278 | 30323 | 110902 | 109892 |
| Apr |   | 2026-04-16 | 09:45 | 72.5833 | 207782 | 7163960 | 4122915 | 5173690 | 21039400 | 18771 | 31407 | 11412 | 23325 | 84915 | 84075 |
| Apr |   | 2026-04-20 | 09:40 | 95.9167 | 233536 | 7204867 | 4138225 | 5204443 | 21151092 | 25754 | 40907 | 15310 | 30753 | 112724 | 111692 |
| Apr |   | 2026-04-23 | 09:30 | 71.8333 | 252956 | 7235941 | 4150327 | 5227550 | 21236031 | 19420 | 31074 | 12102 | 23107 | 85703 | 84939 |
| Apr |   | 2026-04-27 | 09:20 | 95.8333 | 278747 | 7278592 | 4166266 | 5258656 | 21350358 | 25791 | 42651 | 15939 | 31106 | 115487 | 114327 |
| Apr |   | 2026-04-30 | 09:35 | 72.25 | 298590 | 7310316 | 4178484 | 5282667 | 21437373 | 19843 | 31724 | 12218 | 24011 | 87796 | 87015 |
| May |   | 2026-05-04 | 09:10 | 95.5833 | 324696 | 7352384 | 4194310 | 5314663 | 21552331 | 26106 | 42068 | 15826 | 31996 | 115996 | 114958 |
| May |   | 2026-05-07 | 09:20 | 72.1667 | 344247 | 7384201 | 4206544 | 5339037 | 21639422 | 19551 | 31817 | 12234 | 24374 | 87976 | 87091 |
| May |   | 2026-05-11 | 09:25 | 96.0833 | 370991 | 7426552 | 4222792 | 5371289 | 21755791 | 26744 | 42351 | 16248 | 32252 | 117595 | 116369 |
| May |   | 2026-05-14 | 09:30 | 72.0833 | 390905 | 7457927 | 4234829 | 5395226 | 21842317 | 19914 | 31375 | 12037 | 23937 | 87263 | 86526 |
| May |   | 2026-05-18 | 09:40 | 96.1667 | 417130 | 7499848 | 4250689 | 5426229 | 21956274 | 26225 | 41921 | 15860 | 31003 | 115009 | 113957 |
| May |   | 2026-05-21 | 09:30 | 71.8333 | 436492 | 7531557 | 4262167 | 5448878 | 22040791 | 19362 | 31709 | 11478 | 22649 | 85198 | 84517 |
| May |   | 2026-05-26 | 09:30 | 120 | 468537 | 7582585 | 4281814 | 5487461 | 22180833 | 32045 | 51028 | 19647 | 38583 | 141303 | 140042 |
| May |   | 2026-05-29 | 09:10 | 71.6667 | 487675 | 7613576 | 4293409 | 5510438 | 22264558 | 19138 | 30991 | 11595 | 22977 | 84701 | 83725 |

… (more columns in the original file)

**Sheet: SVE Readings**

| Soil vapor extraction - readings, run time and mass removed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded columns are formulas. scfm = acfm x (407 - vac)/407 x 528/(460 + T). Mass at MW 100 on PID influent. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rpt month | Date | Time | Elapsed clock hr | B-201 hour meter | Run hr | Uptime, % | Vacuum, in wc | Flow, acfm | Temp, F | Flow, scfm | PID inf, ppmv | PID mid, ppmv | PID eff, ppmv | Mass rate, lb/day | Mass removed, lb |
| C/F | 2025-12-31 | 11:00 |   | 21315.6 |   |   | 50.6 | 314 | 46 | 286.917 | 87.1 | 1.1 | 0.2 | 9.4826 |   |
| Jan | 2026-01-05 | 10:25 | 119.417 | 21435 | 119.4 | 99.986 | 48.7 | 312 | 46 | 286.609 | 86.2 | 1.5 | 0.1 | 9.3745 | 46.9069 |
| Jan | 2026-01-12 | 10:50 | 168.417 | 21603.4 | 168.4 | 99.9901 | 50.3 | 315 | 48 | 286.939 | 81.4 | 1.5 | 0.1 | 8.8627 | 63.9821 |
| Jan | 2026-01-19 | 10:35 | 167.75 | 21771.2 | 167.8 | 100.03 | 52.4 | 308 | 47 | 279.461 | 82.5 | 1.5 | 0.3 | 8.7483 | 61.5652 |
| Jan | 2026-01-26 | 10:45 | 168.167 | 21939.4 | 168.2 | 100.02 | 49.7 | 308 | 50 | 279.932 | 82.6 | 1.3 | 0.2 | 8.7737 | 61.4002 |
| Jan | 2026-01-30 | 10:25 | 95.6667 | 22032.1 | 92.7 | 96.899 | 49.4 | 318 | 50 | 289.264 | 82 | 1.5 | 0.3 | 9.0003 | 34.3261 |
| Feb | 2026-02-02 | 10:35 | 72.1667 | 22104.3 | 72.2 | 100.046 | 52 | 304 | 49 | 275.058 | 84.4 | 1.5 | 0.1 | 8.8088 | 26.7879 |
| Feb | 2026-02-09 | 10:35 | 168 | 22272.3 | 168 | 100 | 50.5 | 319 | 50 | 289.281 | 82.4 | 1.8 | 0.3 | 9.0448 | 62.4875 |
| Feb | 2026-02-16 | 10:55 | 168.333 | 22440.6 | 168.3 | 99.9802 | 49.2 | 318 | 53 | 287.733 | 78.9 | 1.7 | 0.3 | 8.6142 | 61.9169 |
| Feb | 2026-02-23 | 10:40 | 167.75 | 22600.8 | 160.2 | 95.4993 | 50.8 | 316 | 52 | 285.201 | 76.5 | 1.7 | 0.2 | 8.2787 | 56.3802 |
| Feb | 2026-02-27 | 10:55 | 96.25 | 22697 | 96.2 | 99.9481 | 51.5 | 305 | 53 | 274.196 | 78.8 | 2 | 0.3 | 8.1986 | 33.0232 |
| Mar | 2026-03-02 | 10:20 | 71.4167 | 22768.5 | 71.5 | 100.117 | 49.9 | 308 | 52 | 278.683 | 81.6 | 2 | 0.3 | 8.6288 | 25.0658 |
| Mar | 2026-03-09 | 10:40 | 167.333 | 22935.8 | 167.3 | 99.9801 | 51.8 | 307 | 52 | 276.3 | 75.9 | 1.8 | 0 | 7.9574 | 57.81 |
| Mar | 2026-03-16 | 10:20 | 167.667 | 23102.8 | 167 | 99.6024 | 51.3 | 309 | 56 | 276.333 | 75.9 | 2.1 | 0.2 | 7.9584 | 55.3738 |
| Mar | 2026-03-23 | 10:30 | 168.167 | 23270.9 | 168.1 | 99.9604 | 51.3 | 313 | 55 | 280.453 | 71.5 | 2.3 | 0.1 | 7.6088 | 54.5176 |
| Mar | 2026-03-31 | 10:15 | 191.75 | 23462.7 | 191.8 | 100.026 | 49.8 | 313 | 54 | 282.184 | 72.2 | 2 | 0 | 7.7307 | 61.2943 |
| Apr | 2026-04-06 | 10:40 | 144.417 | 23578 | 115.3 | 79.8384 | 52.2 | 312 | 56 | 278.31 | 101.8 | 2.4 | 0.2 | 10.7504 | 44.3933 |
| Apr | 2026-04-13 | 10:30 | 167.833 | 23745.8 | 167.8 | 99.9801 | 50.1 | 315 | 56 | 282.649 | 74.5 | 2.6 | 0.2 | 7.9901 | 65.5139 |
| Apr | 2026-04-20 | 10:55 | 168.417 | 23914.2 | 168.4 | 99.9901 | 49.9 | 306 | 58 | 273.666 | 68.5 | 2.7 | 0.4 | 7.1132 | 52.9874 |
| Apr | 2026-04-27 | 10:10 | 167.25 | 24081.5 | 167.3 | 100.03 | 50.4 | 312 | 59 | 278.104 | 71.2 | 2.6 | 0.1 | 7.5134 | 50.9798 |
| Apr | 2026-04-30 | 10:10 | 72 | 24141.7 | 60.2 | 83.6111 | 48.8 | 313 | 61 | 279.172 | 69.4 | 2.5 | 0.2 | 7.3516 | 18.6432 |
| May | 2026-05-04 | 10:55 | 96.75 | 24238.5 | 96.8 | 100.052 | 51 | 312 | 59 | 277.637 | 66.4 | 3 | 0.2 | 6.9951 | 28.9326 |
| May | 2026-05-11 | 10:50 | 167.917 | 24406.4 | 167.9 | 99.9901 | 51.3 | 316 | 57 | 282.046 | 66.6 | 2.6 | 0.2 | 7.1276 | 49.4002 |
| May | 2026-05-18 | 10:50 | 168 | 24561.3 | 154.9 | 92.2024 | 50.8 | 316 | 63 | 279.202 | 65.3 | 3.2 | 0.3 | 6.918 | 45.3265 |
| May | 2026-05-26 | 10:10 | 191.333 | 24752.7 | 191.4 | 100.035 | 51.1 | 314 | 60 | 278.801 | 63.9 | 3.1 | 0.4 | 6.76 | 54.5411 |
| May | 2026-05-29 | 10:40 | 72.5 | 24825.2 | 72.5 | 100 | 50.7 | 306 | 62 | 270.961 | 63.6 | 3 | 0.2 | 6.539 | 20.0871 |

… (more columns in the original file)

**Sheet: Downtime**

| Downtime log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Local time, to the minute. Codes are on the Lists tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rpt month | No. | System | Down date | Down time | Restart date | Restart time | Hours down | Code | Planned / Unplanned | HMI stop event | HMI run event | Cause and action | Logbook page |
| Jan | D-26-01 | GWETS | 2026-01-14 | 03:20 | 2026-01-14 | 11:05 | 7.75 | FRZ | Unplanned | 117029 | 117041 | Effluent line froze at wall penetration; heat trace breaker found tripped. Reset, thawed, restarted. | TF2-13 p.77 |
| Jan | D-26-02 | GWETS | 2026-01-27 | 18:42 | 2026-01-27 | 21:30 | 2.8 | PWR | Unplanned | 117052 | 117058 | Utility outage, terminal-wide. | TF2-13 p.84 |
| Jan | D-26-03 | SVE | 2026-01-27 | 18:42 | 2026-01-27 | 21:36 | 2.9 | PWR | Unplanned | 117053 | 117061 | Utility outage, terminal-wide. Blower restarted by hand. | TF2-13 p.84 |
| Feb | D-26-04 | GWETS | 2026-02-10 | 05:57 | 2026-02-10 | 12:20 | 6.3833 | MEC | Unplanned | 117089 | 117097 | LSHH-102 trip. P-102 VFD faulted on overcurrent; fault reset, pump checked, restarted. | TF2-13 p.92 |
| Feb | D-26-05 | GWETS | 2026-02-19 | 09:05 | 2026-02-19 | 14:40 | 5.5833 | CAR | Planned | 117118 | 117123 | LGAC-2 carbon change-out, lead/lag swap. | TF2-13 p.96 |
| Feb | D-26-06 | SVE | 2026-02-23 | 01:15 | 2026-02-23 | 08:50 | 7.5833 | FRZ | Unplanned | 117128 | 117137 | KO-201 drain line froze, LSHH-201 trip. Thawed and heat tape replaced. | TF2-14 p.2 |
| Mar | D-26-07 | GWETS | 2026-03-05 | 10:10 | 2026-03-05 | 13:05 | 2.9167 | PM | Planned | 117154 | 117160 | PM-07 stripper tray cleaning. | TF2-14 p.7 |
| Mar | D-26-08 | SVE | 2026-03-09 | 13:05 | 2026-03-09 | 13:45 | 0.6667 | PM | Planned | 117167 | 117171 | PM-03 blower grease and inspection. | TF2-14 p.9 |
| Mar | D-26-09 | RW-1 | 2026-03-12 | 10:05 | 2026-03-12 | 11:20 | 1.25 | INS | Planned | 117180 | 117183 | FQ-RW1 meter replaced. One well only. | TF2-14 p.10 |
| Apr | D-26-10 | SVE | 2026-04-05 | 04:12 | 2026-04-06 | 09:20 | 29.1333 | LVL | Unplanned | 117215 | 117223 | KO-201 high-high level, LSHH-201 trip. Tank pumped down. | TF2-14 p.21 |
| Apr | D-26-11 | GWETS | 2026-04-16 | 13:00 | 2026-04-16 | 13:40 | 0.6667 | INS | Planned | 117245 | 117250 | FT-301 pulled and cleaned. | TF2-14 p.25 |
| Apr | D-26-12 | SVE | 2026-04-27 | 22:30 | 2026-04-28 | 10:15 | 11.75 | LVL | Unplanned | 117271 | 117281 | KO-201 high-high level, LSHH-201 trip. Tank pumped down. | TF2-14 p.31 |
| May | D-26-13 | SVE | 2026-05-13 | 20:06 | 2026-05-14 | 09:10 | 13.0667 | LVL | Unplanned | 117301 | 117308 | KO-201 high-high level, LSHH-201 trip. Tank pumped down. | TF2-14 p.39 |

**Sheet: Maintenance**

| Maintenance log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| PM = scheduled, CM = corrective. PM list is on the Lists tab. |   |   |   |   |   |   |   |   |   |   |
| Rpt month | No. | Date | Equipment | PM / CM | PM no. | Work done | Parts used | Done by | Next due | Logbook page |
| Jan | M-26-01 | 2026-01-08 | BF-1B | PM | PM-09 | Bags changed at 12 psi. Switched to BF-1A. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-13 p.74 |
| Jan | M-26-02 | 2026-01-14 | HT-FT301 | CM |   | Heat trace breaker tripped; reset, line thawed with heat gun. |   | A. Meyer |   | TF2-13 p.77 |
| Jan | M-26-03 | 2026-01-19 | BF-1A | PM | PM-09 | Bags changed at 14 psi. Switched to BF-1B. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-13 p.80 |
| Jan | M-26-04 | 2026-01-30 | BF-1B | PM | PM-09 | Bags changed at 13 psi. Switched to BF-1A. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-13 p.86 |
| Jan | M-26-05 | 2026-01-30 | AD-01 | PM | PM-15 | Autodialer test, all 4 numbers answered. |   | A. Meyer | Due Feb 2026 | TF2-13 p.86 |
| Feb | M-26-06 | 2026-02-09 | BF-1A | PM | PM-09 | Bags changed at 13 psi. Switched to BF-1B. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-13 p.91 |
| Feb | M-26-07 | 2026-02-10 | P-102 | CM |   | VFD overcurrent fault reset. Pump spun by hand, free. Amps 6.1 at full speed. |   | A. Meyer |   | TF2-13 p.92 |
| Feb | M-26-08 | 2026-02-19 | BF-1B | PM | PM-09 | Bags changed at 12 psi. Switched to BF-1A. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-13 p.96 |
| Feb | M-26-09 | 2026-02-19 | LGAC-2 | PM | PM-11 | Carbon changed, 1,000 lb virgin coconut 8x30. LGAC-1 to lead, LGAC-2 to lag. | 1,000 lb carbon; 1 manway gasket | A. Meyer / Susitna Carbon &amp; Media | On breakthrough | TF2-13 p.96 |
| Feb | M-26-10 | 2026-02-23 | KO-201 | CM |   | Drain line thawed, heat tape replaced. | 12 ft heat tape | A. Meyer |   | TF2-14 p.2 |
| Feb | M-26-11 | 2026-02-27 | AD-01 | PM | PM-15 | Autodialer test, all 4 numbers answered. |   | A. Meyer | Due Mar 2026 | TF2-14 p.4 |
| Mar | M-26-12 | 2026-03-02 | BF-1A | PM | PM-09 | Bags changed at 14 psi. Switched to BF-1B. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-14 p.6 |
| Mar | M-26-13 | 2026-03-05 | AS-1 | PM | PM-07 | 4 trays pulled, scaled and rinsed. Gasket good. |   | A. Meyer | Due 5 Jun 2026 | TF2-14 p.7 |
| Mar | M-26-14 | 2026-03-09 | B-201 | PM | PM-03 | Bearings greased, belts and guard checked. |   | A. Meyer | Due 9 Jun 2026 | TF2-14 p.9 |
| Mar | M-26-15 | 2026-03-12 | BF-1B | PM | PM-09 | Bags changed at 12 psi. Switched to BF-1A. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-14 p.10 |
| Mar | M-26-16 | 2026-03-12 | FQ-RW1 | CM |   | Meter replaced, pulse head dead. Out S/N 80417733 at 6,322,061; in S/N 91206418 at 8. | 1 ea T-10 1-in meter | A. Meyer / R. Kaplan |   | TF2-14 p.10 |
| Mar | M-26-17 | 2026-03-23 | BF-1A | PM | PM-09 | Bags changed at 14 psi. Switched to BF-1B. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-14 p.15 |
| Mar | M-26-18 | 2026-03-31 | AD-01 | PM | PM-15 | Autodialer test, all 4 numbers answered. |   | A. Meyer | Due Apr 2026 | TF2-14 p.18 |
| Apr | M-26-19 | 2026-04-02 | BF-1B | PM | PM-09 | Bags changed at 12 psi. Switched to BF-1A. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-14 p.19 |
| Apr | M-26-20 | 2026-04-06 | KO-201 | CM |   | Tank pumped down to OWS-1 after high-high trip. |   | A. Meyer |   | TF2-14 p.21 |
| Apr | M-26-21 | 2026-04-13 | BF-1A | PM | PM-09 | Bags changed at 12 psi. Switched to BF-1B. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-14 p.24 |
| Apr | M-26-22 | 2026-04-16 | FT-301 | CM |   | Meter body pulled, scale cleaned from liner, zero checked. | 2 ea 2-in flange gaskets | A. Meyer |   | TF2-14 p.25 |
| Apr | M-26-23 | 2026-04-23 | BF-1B | PM | PM-09 | Bags changed at 12 psi. Switched to BF-1A. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-14 p.28 |
| Apr | M-26-24 | 2026-04-28 | KO-201 | CM |   | Tank pumped down to OWS-1 after high-high trip. |   | A. Meyer |   | TF2-14 p.31 |
| Apr | M-26-25 | 2026-04-30 | AD-01 | PM | PM-15 | Autodialer test, all 4 numbers answered. |   | A. Meyer | Due May 2026 | TF2-14 p.33 |
| May | M-26-26 | 2026-05-04 | BF-1A | PM | PM-09 | Bags changed at 14 psi. Switched to BF-1B. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-14 p.35 |
| May | M-26-27 | 2026-05-14 | KO-201 | CM |   | Tank pumped down to OWS-1 after high-high trip. Asked controls to look at P-201 start level. |   | A. Meyer |   | TF2-14 p.39 |
| May | M-26-28 | 2026-05-21 | BF-1B | PM | PM-09 | Bags changed at 13 psi. Switched to BF-1A. | 8 ea 10-micron #2 bags | A. Meyer | At 12 psi | TF2-14 p.42 |
| May | M-26-29 | 2026-05-29 | AD-01 | PM | PM-15 | Autodialer test, all 4 numbers answered. |   | A. Meyer | Due Jun 2026 | TF2-14 p.46 |

**Sheet: Calibration**

| Instrument calibration log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Rpt month | Date | Instrument | Serial no. | Standard / lot / expiry | Standard value | As found | As left | Acceptance | Result | Logbook page |
| Jan | 2026-01-05 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 100 | 100 | +/-10% | Pass | TF2-13 p.73 |
| Jan | 2026-01-12 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 101 | 101 | +/-10% | Pass | TF2-13 p.76 |
| Jan | 2026-01-19 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 96 | 100 | +/-10% | Pass | TF2-13 p.80 |
| Jan | 2026-01-19 | pH-1 | K7-20533 | Buffers 4/7/10 lot 5AK1127, exp Nov 2026 | 7.00 | 7.02 | 7 | +/-0.10 | Pass | TF2-13 p.80 |
| Jan | 2026-01-26 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 97 | 100 | +/-10% | Pass | TF2-13 p.83 |
| Jan | 2026-01-30 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 103 | 100 | +/-10% | Pass | TF2-13 p.86 |
| Feb | 2026-02-02 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 99 | 99 | +/-10% | Pass | TF2-13 p.88 |
| Feb | 2026-02-09 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 97 | 100 | +/-10% | Pass | TF2-13 p.91 |
| Feb | 2026-02-16 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 99 | 99 | +/-10% | Pass | TF2-13 p.95 |
| Feb | 2026-02-16 | pH-1 | K7-20533 | Buffers 4/7/10 lot 5AK1127, exp Nov 2026 | 7.00 | 7.02 | 7 | +/-0.10 | Pass | TF2-13 p.95 |
| Feb | 2026-02-23 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 98 | 98 | +/-10% | Pass | TF2-14 p.2 |
| Feb | 2026-02-27 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 101 | 101 | +/-10% | Pass | TF2-14 p.4 |
| Mar | 2026-03-02 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 103 | 100 | +/-10% | Pass | TF2-14 p.6 |
| Mar | 2026-03-09 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 99 | 99 | +/-10% | Pass | TF2-14 p.9 |
| Mar | 2026-03-16 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 102 | 102 | +/-10% | Pass | TF2-14 p.12 |
| Mar | 2026-03-16 | pH-1 | K7-20533 | Buffers 4/7/10 lot 5AK1127, exp Nov 2026 | 7.00 | 7.06 | 7 | +/-0.10 | Pass | TF2-14 p.12 |
| Mar | 2026-03-23 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 87 | 100 | +/-10% | Fail as found; recalibrated | TF2-14 p.15 |
| Mar | 2026-03-31 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 98 | 98 | +/-10% | Pass | TF2-14 p.18 |
| Apr | 2026-04-06 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 99 | 99 | +/-10% | Pass | TF2-14 p.21 |
| Apr | 2026-04-13 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 97 | 100 | +/-10% | Pass | TF2-14 p.24 |
| Apr | 2026-04-20 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 99 | 99 | +/-10% | Pass | TF2-14 p.27 |
| Apr | 2026-04-20 | pH-1 | K7-20533 | Buffers 4/7/10 lot 5AK1127, exp Nov 2026 | 7.00 | 7.05 | 7 | +/-0.10 | Pass | TF2-14 p.27 |
| Apr | 2026-04-27 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 102 | 102 | +/-10% | Pass | TF2-14 p.30 |
| Apr | 2026-04-30 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 100 | 100 | +/-10% | Pass | TF2-14 p.33 |
| May | 2026-05-04 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 99 | 99 | +/-10% | Pass | TF2-14 p.35 |
| May | 2026-05-11 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 102 | 102 | +/-10% | Pass | TF2-14 p.38 |
| May | 2026-05-18 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 99 | 99 | +/-10% | Pass | TF2-14 p.41 |
| May | 2026-05-18 | pH-1 | K7-20533 | Buffers 4/7/10 lot 5AK1127, exp Nov 2026 | 7.00 | 7.05 | 7 | +/-0.10 | Pass | TF2-14 p.41 |
| May | 2026-05-26 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 98 | 98 | +/-10% | Pass | TF2-14 p.44 |
| May | 2026-05-29 | PID-3 | 592-914477 | IB-100 lot 25-0883-12, exp 30 Jun 2026 | 100 ppm | 99 | 99 | +/-10% | Pass | TF2-14 p.46 |

**Sheet: Samples**

| Monthly water samples and lab results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Turnagain Analytical Laboratories. All results in ug/L. ND is shown as &lt;LOQ. INF = before AS-1, MID = between LGAC vessels, EFF = FT-301 tap. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rpt month | Date | Time | Sample ID | Location | COC no. | Lab WO | GRO (AK101), ug/L | DRO (AK102), ug/L | Benzene, ug/L | Toluene, ug/L | Ethyl-benzene, ug/L | Total xylenes, ug/L | Flags | Logbook page |
| Jan | 2026-01-19 | 11:25 | TF2-INF-0126 | INF | 26-0119 | TAL26-0211 | 5210 | 2380 | 412 | 188 | 121 | 634 |   | TF2-13 p.80 |
| Jan | 2026-01-19 | 11:30 | TF2-DUP-0126 | DUP | 26-0119 | TAL26-0211 | 5060 | 2290 | 405 | 184 | 118 | 619 |   | TF2-13 p.80 |
| Jan | 2026-01-19 | 11:40 | TF2-MID-0126 | MID | 26-0119 | TAL26-0211 | &lt;100 | &lt;600 | 2.1 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-13 p.80 |
| Jan | 2026-01-19 | 11:55 | TF2-EFF-0126 | EFF | 26-0119 | TAL26-0211 | &lt;100 | &lt;600 | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-13 p.80 |
| Jan | 2026-01-19 | -- | TF2-TB-0126 | TB | 26-0119 | TAL26-0211 | &lt;100 | NA | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-13 p.80 |
| Feb | 2026-02-16 | 11:10 | TF2-INF-0226 | INF | 26-0216 | TAL26-0587 | 4980 | 2240 | 396 | 171 | 117 | 601 |   | TF2-13 p.95 |
| Feb | 2026-02-16 | 11:15 | TF2-DUP-0226 | DUP | 26-0216 | TAL26-0587 | 5100 | 2310 | 401 | 176 | 119 | 612 |   | TF2-13 p.95 |
| Feb | 2026-02-16 | 11:25 | TF2-MID-0226 | MID | 26-0216 | TAL26-0587 | &lt;100 | &lt;600 | 0.9 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-13 p.95 |
| Feb | 2026-02-16 | 11:40 | TF2-EFF-0226 | EFF | 26-0216 | TAL26-0587 | &lt;100 | &lt;600 | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-13 p.95 |
| Feb | 2026-02-16 | -- | TF2-TB-0226 | TB | 26-0216 | TAL26-0587 | &lt;100 | NA | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-13 p.95 |
| Mar | 2026-03-16 | 11:40 | TF2-INF-0326 | INF | 26-0316 | TAL26-1034 | 4870 | 2310 | 388 | 166 | 112 | 590 |   | TF2-14 p.12 |
| Mar | 2026-03-16 | 11:45 | TF2-DUP-0326 | DUP | 26-0316 | TAL26-1034 | 4720 | 2260 | 379 | 161 | 110 | 577 |   | TF2-14 p.12 |
| Mar | 2026-03-16 | 11:55 | TF2-MID-0326 | MID | 26-0316 | TAL26-1034 | &lt;100 | &lt;600 | 3.4 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-14 p.12 |
| Mar | 2026-03-16 | 12:10 | TF2-EFF-0326 | EFF | 26-0316 | TAL26-1034 | &lt;100 | &lt;600 | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-14 p.12 |
| Mar | 2026-03-16 | -- | TF2-TB-0326 | TB | 26-0316 | TAL26-1034 | &lt;100 | NA | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-14 p.12 |
| Apr | 2026-04-20 | 11:30 | TF2-INF-0426 | INF | 26-0420 | TAL26-1702 | 5430 | 2690 | 431 | 197 | 126 | 655 |   | TF2-14 p.27 |
| Apr | 2026-04-20 | 11:35 | TF2-DUP-0426 | DUP | 26-0420 | TAL26-1702 | 5520 | 2740 | 438 | 203 | 128 | 667 |   | TF2-14 p.27 |
| Apr | 2026-04-20 | 11:45 | TF2-MID-0426 | MID | 26-0420 | TAL26-1702 | &lt;100 | &lt;600 | 9.8 | 0.8 | &lt;1.0 | &lt;3.0 | T = J | TF2-14 p.27 |
| Apr | 2026-04-20 | 12:00 | TF2-EFF-0426 | EFF | 26-0420 | TAL26-1702 | &lt;100 | &lt;600 | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-14 p.27 |
| Apr | 2026-04-20 | -- | TF2-TB-0426 | TB | 26-0420 | TAL26-1702 | &lt;100 | NA | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-14 p.27 |
| May | 2026-05-18 | 12:05 | TF2-INF-0526 | INF | 26-0518 | TAL26-2266 | 4660 | 2120 | 371 | 152 | 108 | 561 |   | TF2-14 p.41 |
| May | 2026-05-18 | 12:10 | TF2-DUP-0526 | DUP | 26-0518 | TAL26-2266 | 4580 | 2050 | 366 | 149 | 106 | 552 |   | TF2-14 p.41 |
| May | 2026-05-18 | 12:20 | TF2-MID-0526 | MID | 26-0518 | TAL26-2266 | 162 | &lt;600 | 21.6 | 2.7 | &lt;1.0 | 3.9 |   | TF2-14 p.41 |
| May | 2026-05-18 | 12:35 | TF2-EFF-0526 | EFF | 26-0518 | TAL26-2266 | &lt;100 | &lt;600 | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-14 p.41 |
| May | 2026-05-18 | -- | TF2-TB-0526 | TB | 26-0518 | TAL26-2266 | &lt;100 | NA | &lt;0.40 | &lt;1.0 | &lt;1.0 | &lt;3.0 |   | TF2-14 p.41 |

**Sheet: PLC Register**

| PLC program change register - TF2 CompactLogix |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per parameter. Files are kept in \\\\MPP-ANC-FS02\\ENV\\TF2\\PLC. Local time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change no. | Rev | Date loaded | Time loaded | Program file | File saved | Size, KB | Tag | Parameter | Old value | New value | Units | Reason | Made by | Authorized by | Logbook page |
| PC-25-01 | R13 | 2025-06-17 | 14:05 | TF2\_PLC\_20250617\_R13.ACD | 2025-06-17 14:31 | 1846 | TMR-AD01 | Autodialer delay | 120 | 60 | s | Faster call-out after trip | R. Kaplan | K. Gomez | TF2-12 p.31 |
| PC-25-02 | R14 | 2025-10-15 | 13:20 | TF2\_PLC\_20251015\_R14.ACD | 2025-10-15 13:52 | 1851 | LSL-102 | P-102 stop level | 10 | 8 | in | Short cycling of P-102 | R. Kaplan | K. Gomez | TF2-12 p.88 |
| PC-26-01 | R15 | 2026-02-12 | 10:40 | TF2\_PLC\_20260212\_R15.ACD | 2026-02-12 11:06 | 1853 | VFD-102 | P-102 accel time | 5 | 8 | s | P-102 VFD overcurrent trip 10 Feb | R. Kaplan | K. Gomez | TF2-13 p.93 |
| PC-26-02 | R16 | 2026-04-09 | 11:15 | TF2\_PLC\_20260409\_R16.ACD | 2026-04-09 11:49 | 1862 | LAH-201 | KO-201 high pre-alarm | (none) | 22 | in | New pre-alarm ahead of LSHH-201 (26 in) | R. Kaplan | K. Gomez | TF2-14 p.22 |
| PC-26-02 | R16 | 2026-04-09 | 11:15 | TF2\_PLC\_20260409\_R16.ACD | 2026-04-09 11:49 | 1862 | TMR-P201 | P-201 max run time | 180 | 300 | s | Pump-out not finishing in one cycle | R. Kaplan | K. Gomez | TF2-14 p.22 |

**Sheet: Equipment**

| Equipment and instrument status |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Current status. Removed items stay on the list. |   |   |   |   |   |   |
| Tag | Description | Make / model | Serial no. | In service | Status | Last change, ref |
| RW-1 | Recovery well 1 pump | Grundfos 5SQ05 | P11-40218 | 2019 | Running |   |
| RW-2 | Recovery well 2 pump | Grundfos 10SQ05 | P11-40221 | 2019 | Running |   |
| RW-3 | Recovery well 3 pump | Grundfos 5SQ05 | P14-11876 | 2022 | Running |   |
| RW-4 | Recovery well 4 pump | Grundfos 10SQ05 | P11-40230 | 2019 | Running |   |
| FQ-RW1 | RW-1 flow meter, totalizing, 1-in | Neptune T-10 w/ pulse head | 80417733 | 2019 | Removed 12 Mar 2026 | TF2-14 p.10 |
| FQ-RW1 | RW-1 flow meter, totalizing, 1-in | Neptune T-10 w/ pulse head | 91206418 | 2026-03-12 | In service | TF2-14 p.10 |
| FQ-RW2 | RW-2 flow meter, totalizing, 1-in | Neptune T-10 w/ pulse head | 80417734 | 2019 | In service |   |
| FQ-RW3 | RW-3 flow meter, totalizing, 1-in | Neptune T-10 w/ pulse head | 80417735 | 2019 | In service |   |
| FQ-RW4 | RW-4 flow meter, totalizing, 1-in | Neptune T-10 w/ pulse head | 80417736 | 2019 | In service |   |
| FT-301 | Effluent magmeter, 2-in | Badger M2000 | 14220871 | 2020 | In service; cleaned 16 Apr 2026 | TF2-14 p.25 |
| OWS-1 | Oil-water separator, 30 gpm | Hydro-Quip HQ-30 | 3317 | 2018 | In service |   |
| AS-1 | Air stripper, 4-tray | QED EZ-Tray 8.4 | E8-0926 | 2018 | In service |   |
| P-102 | Stripper sump transfer pump, 1.5 hp, VFD | Goulds NPE | G7719043 | 2018 | In service |   |
| BF-1A / 1B | Duplex bag filter, #2 bags | Rosedale 8-30 | R20455 / R20456 | 2018 | In service, one on line |   |
| LGAC-1 | Liquid carbon vessel, 1,000 lb | Carbonair PC-7 | C-2281 | 2018 | LEAD since 19 Feb 2026; carbon 15 Oct 2025 | TF2-13 p.96 |
| LGAC-2 | Liquid carbon vessel, 1,000 lb | Carbonair PC-7 | C-2282 | 2018 | LAG; carbon 19 Feb 2026 | TF2-13 p.96 |
| B-201 | SVE blower, 10 hp, belt drive | Roots URAI 59 | 1104563-27 | 2018 | In service; belts 8 Dec 2025 | TF2-13 p.55 |
| KO-201 | Condensate knock-out tank, 120 gal, with P-201 | Shop fab | -- | 2018 | In service; LSHH-201 at 26 in |   |
| PLC-1 | Controller | AB CompactLogix 1769-L33ER | 60A3C17F | 2021 | Program R16 loaded 9 Apr 2026 | TF2-14 p.22 |
| AD-01 | Autodialer, 4 numbers | RACO Verbatim | VB-88140 | 2018 | In service |   |
| PID-3 | Photoionization detector, 10.6 eV | RAE MiniRAE 3000 | 592-914477 | 2021 | In service; cal gas lot 25-0883-12 | TF2-13 p.21 |
| pH-1 | pH / temp meter | Oakton pH 450 | K7-20533 | 2022 | In service; buffers lot 5AK1127 |   |

**Sheet: Corrections**

| Corrections and open items |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Nothing is corrected in the log without a line here. |   |   |   |   |   |   |   |   |   |   |
| Rpt month | No. | Type | Logged | Tab / item | Logbook page | As written | Corrected to | Basis | Status | By |
| Jan | C-26-01 | Correction | 2026-02-03 | GW Readings, 22 Jan, FT-301 | TF2-13 p.81 | 18884542 | 18885442 | Digits reversed. HMI 00:00 totals for 22 and 23 Jan bracket the corrected figure. | Closed | PS |
| Feb | C-26-02 | Correction | 2026-03-03 | SVE Readings, 9 Feb, B-201 hour meter | TF2-13 p.91 | 22172.3 | 22272.3 | Hundreds digit misread. HMI run hours for 9 and 10 Feb bracket the corrected figure. | Closed | PS |
| Feb | C-26-03 | Open item | 2026-03-03 | Logbook page not signed | TF2-13 p.92 | -- | -- | Call-out page has no signature or date at the foot. | Closed 5 Mar, A. Meyer signed | PS |
| Apr | C-26-04 | Correction | 2026-05-04 | Samples, 20 Apr, COC no. | TF2-14 p.27 | 26-0402 | 26-0420 | Lab report and COC copy both show 26-0420. | Closed | PS |
| May | C-26-05 | Correction | 2026-06-02 | Maintenance, 21 May, BF vessel | TF2-14 p.42 | BF-1A | BF-1B | BF-1B was on line from 4 May; readings on the same page show B. | Closed | PS |

**Sheet: Monthly**

| Monthly summary 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each month runs from the last month-end reading to this one. Copy the prior month column across at close. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Units | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | YTD |
| Period start (reading date) |   | 2025-12-31 | 2026-01-30 | 2026-02-27 | 2026-03-31 | 2026-04-30 |   |   |   |   |   |   |   |   |
| Period end (reading date) |   | 2026-01-30 | 2026-02-27 | 2026-03-31 | 2026-04-30 | 2026-05-29 |   |   |   |   |   |   |   |   |
| GROUNDWATER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clock hours | hr | 718.833 | 672.083 | 767.583 | 719.833 | 695.583 |   |   |   |   |   |   |   | 3573.92 |
| RW-1 extracted | gal | 174938 | 158727 | 183759 | 188334 | 189085 |   |   |   |   |   |   |   | 894843 |
| RW-2 extracted | gal | 284374 | 256534 | 301609 | 307711 | 303260 |   |   |   |   |   |   |   | 1453488 |
| RW-3 extracted | gal | 108469 | 97238 | 113622 | 115777 | 114925 |   |   |   |   |   |   |   | 550031 |
| RW-4 extracted | gal | 213372 | 192049 | 223737 | 229512 | 227771 |   |   |   |   |   |   |   | 1086441 |
| Total extracted | gal | 781153 | 704548 | 822727 | 841334 | 835041 |   |   |   |   |   |   |   | 3984803 |
| Effluent discharged (FT-301) | gal | 774174 | 698216 | 815839 | 833541 | 827185 |   |   |   |   |   |   |   | 3948955 |
| Average extraction rate | gpm | 18.1116 | 17.4717 | 17.864 | 19.4798 | 20.0082 |   |   |   |   |   |   |   | 18.5828 |
| GWETS downtime, planned | hr | 0 | 5.5833 | 2.9167 | 0.6667 | 0 |   |   |   |   |   |   |   | 9.1667 |
| GWETS downtime, unplanned | hr | 10.55 | 6.3833 | 0 | 0 | 0 |   |   |   |   |   |   |   | 16.9333 |
| GWETS uptime | % | 98.5323 | 98.2195 | 99.62 | 99.9074 | 100 |   |   |   |   |   |   |   | 99.2697 |
| Dissolved GRO + DRO removed | lb | 49.4771 | 42.4497 | 49.2954 | 57.01 | 47.2459 |   |   |   |   |   |   |   | 245.478 |
| SOIL VAPOR EXTRACTION |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clock hours | hr | 719.417 | 672.5 | 766.333 | 719.917 | 696.5 |   |   |   |   |   |   |   | 3574.67 |
| B-201 run hours | hr | 716.5 | 664.9 | 765.7 | 679 | 683.5 |   |   |   |   |   |   |   | 3509.6 |
| SVE uptime | % | 99.5946 | 98.8699 | 99.9174 | 94.3165 | 98.1335 |   |   |   |   |   |   |   | 98.1798 |
| SVE downtime logged | hr | 2.9 | 7.5833 | 0.6667 | 40.8833 | 13.0667 |   |   |   |   |   |   |   | 65.1 |
| Check: clock - run - logged | hr | 0.0167 | 0.0167 | -0.0333 | 0.0333 | -0.0667 |   |   |   |   |   |   |   | -0.0333 |
| Vapor mass removed | lb | 268.18 | 240.596 | 254.061 | 232.518 | 198.287 |   |   |   |   |   |   |   | 1193.64 |
| RECORDS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Visits | ea | 10 | 9 | 9 | 10 | 8 |   |   |   |   |   |   |   | 46 |
| Call-outs | ea | 2 | 1 | 0 | 1 | 0 |   |   |   |   |   |   |   | 4 |
| Bag filter changes | ea | 3 | 2 | 3 | 3 | 2 |   |   |   |   |   |   |   | 13 |
| PLC revision at month-end |   | R14 | R15 | R15 | R16 | R16 |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Lists)
