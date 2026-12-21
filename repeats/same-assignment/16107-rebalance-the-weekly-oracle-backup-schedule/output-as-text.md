# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Oracle\_Backup\_Scripts\_2027-01-23.zip

[Open the file](output/Oracle_Backup_Scripts_2027-01-23.zip) · ZIP archive, 10 KB

```
run_backup.sh  (10,320 bytes)
backup.conf  (5,193 bytes)
arch_primary.rcv  (429 bytes)
arch_standby.rcv  (671 bytes)
full.rcv  (374 bytes)
level0.rcv  (478 bytes)
level1.rcv  (543 bytes)
purge_primary.rcv  (465 bytes)
crontab.alnbctl01  (4,218 bytes)
crontab.dalbctl01  (2,673 bytes)
```

## Oracle\_Weekly\_Backup\_Schedule\_2027-01-23.xlsx

[Open the file](output/Oracle_Weekly_Backup_Schedule_2027-01-23.xlsx) · Excel workbook, 80 KB

**Sheet: Summary**

| Oracle weekly backup schedule |   |   |   |   |   |
|---|---|---|---|---|---|
| 22 production databases. DBA-STD-014 revision 6.0. First night Saturday, January 23, 2027. For the Change Advisory Board, December 17, 2026. |   |   |   |   |   |
| Application outage for backups |   |   |   |   |   |
| Hours a week |   | Today | From Jan 23, 2027 |   |   |
| Order, warehouse, customer portal: held 6 hours on Sunday |   | 18 | 0 |   |   |
| Time clocks, fleet shops, broker commissions: shut nightly |   | 17.5 | 0 |   |   |
| Total |   | 35.5 | 0 |   |   |
| Check against the standard |   |   |   |   |   |
| Clause | Requirement | Limit | Highest or worst | Result | Where |
| 1.2 | Every datafile job and RMANCAT inside 20:00 to 07:00 | 0 | 0 | Met | Datafile jobs |
| 2 | One level 0 and six level 1 a week for 21 databases; RMANCAT full every night | 22 | 22 | Met | Planning figures, last two columns |
| 2.2 | RMANCAT starts after the last datafile job at both sites has ended | 0 | 115 | Met | Load, first table |
| 4.1 | Datafile channels on a host, share of its limit | 1 | 1 | Met | Load, third table |
| 4.2 | Datafile streams on a media server | 12 | 10 | Met | Load, second table |
| 4.3 | Datafile rate on a media server, share of its measured rate | 0.8 | 0.8 | Met | Load, second table |
| 4.4 | Media server at the same site as the instance | 0 | 0 | Met | Datafile jobs |
| 4.5 | Share of site volume on one media server, highest | 0.6 | 0.5361 | Met | Load, first table |
| 4.5 | Share of site volume on one media server, lowest | 0.4 | 0.4639 | Met | Load, first table |
| 4.6 | Share of the week in one night | 0.2 | 0.1902 | Met | Load, first table (Saturday) |
| 4.7 | Datafile jobs inside a protected window | 0 | 0 | Met | Datafile jobs, last column |
| 4.8 | Archived log jobs starting within 5 minutes on one media server | 0 | 0 | Met | Archived log jobs |
| How it is built, and what to know |   |   |   |   |   |
| • | Level 1 jobs run early, in fixed slots. Level 0 jobs follow, one to four a night at Allen. RMANCAT stays at 06:15. |   |   |   |   |
| • | Any single datafile job can start up to 30 minutes late (the driver's retry time, 7.2) and still stay out of every window and under every limit in section 4. Every job ends at least 35 minutes before the next window. |   |   |   |   |
| • | Saturday is the fullest night. EDWPRD needs 335 minutes, and only Saturday night has no warehouse load. A missed EDWPRD level 0 has no make-up slot until the next Saturday (sheet L0 exceptions). |   |   |   |   |
| • | If EDWPRD, ERPFIN, WMSPRD, INVPRD or RTEPRD level 0 moves to the alternate media server at half the channels, it runs into a protected window. Section 4 allows that (4.9), but the on-call DBA should know (sheet L0 exceptions). |   |   |   |   |
| • | Archived logs on the Dallas primaries would pile up once nothing is backed up there. After each archived log job at a standby, the driver deletes from the primary the logs that are on media and applied. |   |   |   |   |
| • | The parameter file in an Allen backup is the standby's own. Keep a copy of each primary's parameter file by other means. |   |   |   |   |
| • | Backup tags use the date of the night (1.2), so a job at 00:35 on Wednesday carries Tuesday's date. Archived log tags use the clock. |   |   |   |   |
| • | The driver was tested against stand-ins for RMAN, SQL\*Plus and bkping. It has not run against a live database or media server. |   |   |   |   |

**Sheet: Week view**

| Week view |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Start time of each datafile job. Level 0 in blue. Times after midnight belong to the night of the evening before. |   |   |   |   |   |   |   |   |   |   |   |
| Database | Application | Tier | Backed up on | Sat Jan 23 | Sun Jan 24 | Mon Jan 25 | Tue Jan 26 | Wed Jan 27 | Thu Jan 28 | Fri Jan 29 | Archived logs |
| OMSPRD | Order management | 1 | ALNRAC1 | L1 20:05 | L1 20:05 | L0 23:35 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | Every 30 min |
| WMSPRD | Warehouse management | 1 | ALNRAC1 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L0 23:35 | L1 20:05 | Every 30 min |
| INVPRD | Inventory and slotting | 1 | ALNRAC1 | L1 20:05 | L0 23:35 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | Every 30 min |
| RTEPRD | Route building and dispatch | 1 | ALNRAC1 | L1 20:40 | L1 20:40 | L1 20:40 | L1 20:40 | L1 20:40 | L1 20:40 | L0 23:35 | Every 30 min |
| EDIPRD | EDI and supplier gateway | 1 | ALNRAC1 | L1 20:40 | L1 20:40 | L1 20:40 | L1 20:40 | L0 23:35 | L1 20:40 | L1 20:40 | Every 30 min |
| PRCPRD | Contract pricing | 1 | ALNRAC1 | L1 20:40 | L1 20:40 | L1 20:40 | L1 20:40 | L0 01:15 | L1 20:40 | L1 20:40 | Every 30 min |
| CUSPRD | Customer ordering portal | 1 | ALNRAC1 | L1 20:40 | L1 20:40 | L0 23:35 | L1 20:40 | L1 20:40 | L1 20:40 | L1 20:40 | Every 30 min |
| EDWPRD | Enterprise data warehouse | 2 | ALNORA11 | L0 22:30 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | Every 60 min |
| ERPFIN | General ledger, AP, AR | 2 | ALNORA11 | L1 20:05 | L1 20:05 | L1 20:05 | L0 00:35 | L1 20:05 | L1 20:05 | L1 20:05 | Every 60 min |
| PURPRD | Purchasing and replenishment | 2 | ALNORA11 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L0 22:00 | L1 21:35 | L1 21:35 | Every 60 min |
| HCMPRD | HR and payroll | 2 | ALNORA11 | L1 21:35 | L1 21:35 | L1 21:35 | L1 03:05 | L1 03:05 | L0 22:00 | L1 21:35 | Every 60 min |
| FSQPRD | Food safety and lot trace | 2 | ALNORA11 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L0 00:40 | L1 21:35 | L1 21:35 | Every 60 min |
| TMSPRD | Transportation and freight settlement | 2 | ALNORA11 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L0 22:00 | Every 60 min |
| CRMPRD | Sales and account management | 2 | ALNORA11 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L0 23:30 | Every 60 min |
| ECMPRD | Proof-of-delivery and invoice images | 3 | DALORA21 | L1 01:05 | L0 20:45 | L1 01:05 | L1 01:05 | L1 01:05 | L1 01:05 | L1 01:05 | Every 4 h |
| TMCPRD | Time clock collection | 3 | DALORA21 | L1 20:05 | L1 20:05 | L0 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | Every 4 h |
| QALPRD | QA laboratory results | 3 | DALORA21 | L1 20:05 | L1 20:05 | L0 20:55 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | Every 4 h |
| BRKPRD | Broker commissions and rebates | 3 | DALORA22 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L0 21:35 | Every 4 h |
| MDMPRD | Item and vendor master | 3 | DALORA22 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L1 21:35 | L0 22:45 | Every 4 h |
| FLTPRD | Fleet maintenance shops | 3 | DALORA22 | L1 00:20 | L1 00:20 | L1 00:20 | L1 00:20 | L1 00:20 | L1 00:20 | L0 00:20 | Every 4 h |
| OEMREP | Enterprise Manager repository | 3 | DALORA22 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L1 20:05 | L0 20:05 | Every 4 h |
| RMANCAT | RMAN recovery catalog | 3 | DALORA22 | Full 06:15 | Full 06:15 | Full 06:15 | Full 06:15 | Full 06:15 | Full 06:15 | Full 06:15 | Every 4 h |

**Sheet: Datafile jobs**

| Datafile jobs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per job per week. Dates are those of the first week; the pattern repeats every seven days. Start, channels and media server may be changed here and the rest recalculates; the crontab and backup.conf must then be changed to match. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night | Night of | Database | Level | Instance backed up | Host | Media server | Alternate media server | Channels | Start | Planned minutes | Planned end | Volume GB | Rate MB/s | Media server MB/s at start | Media server streams at start |
| Sat | 2027-01-23 | WMSPRD | L1 | WMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 4 | 2027-01-23 20:05 | 30 | 2027-01-23 20:35 | 254.238 | 180 | 435 | 10 |
| Sat | 2027-01-23 | OMSPRD | L1 | OMSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 4 | 2027-01-23 20:05 | 25 | 2027-01-23 20:30 | 204.383 | 180 | 180 | 4 |
| Sat | 2027-01-23 | INVPRD | L1 | INVPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 3 | 2027-01-23 20:05 | 25 | 2027-01-23 20:30 | 142.338 | 135 | 435 | 10 |
| Sat | 2027-01-23 | ERPFIN | L1 | ERPFIN\_STBY | ALNORA11 | alnmed02 | alnmed01 | 3 | 2027-01-23 20:05 | 20 | 2027-01-23 20:25 | 115.229 | 120 | 435 | 10 |
| Sat | 2027-01-23 | OEMREP | L1 | OEMREP | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-23 20:05 | 5 | 2027-01-23 20:10 | 14.5167 | 70 | 70 | 2 |
| Sat | 2027-01-23 | TMCPRD | L1 | TMCPRD | DALORA21 | dalmed02 | dalmed01 | 2 | 2027-01-23 20:05 | 5 | 2027-01-23 20:10 | 8 | 70 | 105 | 3 |
| Sat | 2027-01-23 | QALPRD | L1 | QALPRD | DALORA21 | dalmed02 | dalmed01 | 1 | 2027-01-23 20:05 | 5 | 2027-01-23 20:10 | 1.9417 | 35 | 105 | 3 |
| Sat | 2027-01-23 | RTEPRD | L1 | RTEPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 3 | 2027-01-23 20:40 | 15 | 2027-01-23 20:55 | 92.0875 | 135 | 135 | 3 |
| Sat | 2027-01-23 | EDIPRD | L1 | EDIPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 3 | 2027-01-23 20:40 | 15 | 2027-01-23 20:55 | 86.4458 | 135 | 225 | 5 |
| Sat | 2027-01-23 | CUSPRD | L1 | CUSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 1 | 2027-01-23 20:40 | 15 | 2027-01-23 20:55 | 28.3625 | 45 | 225 | 5 |
| Sat | 2027-01-23 | PRCPRD | L1 | PRCPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 1 | 2027-01-23 20:40 | 10 | 2027-01-23 20:50 | 21.3875 | 45 | 225 | 5 |
| Sat | 2027-01-23 | PURPRD | L1 | PURPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 3 | 2027-01-23 21:35 | 15 | 2027-01-23 21:50 | 73.85 | 120 | 200 | 5 |
| Sat | 2027-01-23 | FSQPRD | L1 | FSQPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 2 | 2027-01-23 21:35 | 15 | 2027-01-23 21:50 | 43.3708 | 80 | 120 | 3 |
| Sat | 2027-01-23 | TMSPRD | L1 | TMSPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 1 | 2027-01-23 21:35 | 20 | 2027-01-23 21:55 | 34.4792 | 40 | 120 | 3 |
| Sat | 2027-01-23 | HCMPRD | L1 | HCMPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 2027-01-23 21:35 | 15 | 2027-01-23 21:50 | 23.3875 | 40 | 200 | 5 |
| Sat | 2027-01-23 | CRMPRD | L1 | CRMPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 2027-01-23 21:35 | 10 | 2027-01-23 21:45 | 17.45 | 40 | 200 | 5 |
| Sat | 2027-01-23 | MDMPRD | L1 | MDMPRD | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-23 21:35 | 5 | 2027-01-23 21:40 | 11.9 | 70 | 140 | 4 |
| Sat | 2027-01-23 | BRKPRD | L1 | BRKPRD | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-23 21:35 | 5 | 2027-01-23 21:40 | 9 | 70 | 140 | 4 |
| Sat | 2027-01-23 | EDWPRD | L0 | EDWPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 6 | 2027-01-23 22:30 | 335 | 2027-01-24 04:05 | 7600 | 450 | 450 | 6 |
| Sat | 2027-01-23 | FLTPRD | L1 | FLTPRD | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-24 00:20 | 5 | 2027-01-24 00:25 | 6 | 70 | 70 | 2 |
| Sat | 2027-01-23 | ECMPRD | L1 | ECMPRD | DALORA21 | dalmed01 | dalmed02 | 4 | 2027-01-24 01:05 | 10 | 2027-01-24 01:15 | 57.4375 | 140 | 140 | 4 |
| Sat | 2027-01-23 | RMANCAT | Full | RMANCAT | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-24 06:15 | 10 | 2027-01-24 06:25 | 60 | 120 | 120 | 2 |
| Sun | 2027-01-24 | EDWPRD | L1 | EDWPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 4 | 2027-01-24 20:05 | 55 | 2027-01-24 21:00 | 418.738 | 160 | 340 | 8 |
| Sun | 2027-01-24 | WMSPRD | L1 | WMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 4 | 2027-01-24 20:05 | 30 | 2027-01-24 20:35 | 254.238 | 180 | 300 | 7 |
| Sun | 2027-01-24 | OMSPRD | L1 | OMSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 4 | 2027-01-24 20:05 | 25 | 2027-01-24 20:30 | 204.383 | 180 | 340 | 8 |
| Sun | 2027-01-24 | ERPFIN | L1 | ERPFIN\_STBY | ALNORA11 | alnmed02 | alnmed01 | 3 | 2027-01-24 20:05 | 20 | 2027-01-24 20:25 | 115.229 | 120 | 300 | 7 |
| Sun | 2027-01-24 | OEMREP | L1 | OEMREP | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-24 20:05 | 5 | 2027-01-24 20:10 | 14.5167 | 70 | 70 | 2 |
| Sun | 2027-01-24 | TMCPRD | L1 | TMCPRD | DALORA21 | dalmed02 | dalmed01 | 2 | 2027-01-24 20:05 | 5 | 2027-01-24 20:10 | 8 | 70 | 105 | 3 |
| Sun | 2027-01-24 | QALPRD | L1 | QALPRD | DALORA21 | dalmed02 | dalmed01 | 1 | 2027-01-24 20:05 | 5 | 2027-01-24 20:10 | 1.9417 | 35 | 105 | 3 |
| Sun | 2027-01-24 | RTEPRD | L1 | RTEPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 3 | 2027-01-24 20:40 | 15 | 2027-01-24 20:55 | 92.0875 | 135 | 295 | 7 |
| Sun | 2027-01-24 | EDIPRD | L1 | EDIPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 3 | 2027-01-24 20:40 | 15 | 2027-01-24 20:55 | 86.4458 | 135 | 225 | 5 |
| Sun | 2027-01-24 | CUSPRD | L1 | CUSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 1 | 2027-01-24 20:40 | 15 | 2027-01-24 20:55 | 28.3625 | 45 | 225 | 5 |
| Sun | 2027-01-24 | PRCPRD | L1 | PRCPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 1 | 2027-01-24 20:40 | 10 | 2027-01-24 20:50 | 21.3875 | 45 | 225 | 5 |
| Sun | 2027-01-24 | ECMPRD | L0 | ECMPRD | DALORA21 | dalmed02 | dalmed01 | 4 | 2027-01-24 20:45 | 220 | 2027-01-25 00:25 | 2640 | 240 | 240 | 4 |
| Sun | 2027-01-24 | PURPRD | L1 | PURPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 3 | 2027-01-24 21:35 | 15 | 2027-01-24 21:50 | 73.85 | 120 | 200 | 5 |
| Sun | 2027-01-24 | FSQPRD | L1 | FSQPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 2 | 2027-01-24 21:35 | 15 | 2027-01-24 21:50 | 43.3708 | 80 | 120 | 3 |
| Sun | 2027-01-24 | TMSPRD | L1 | TMSPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 1 | 2027-01-24 21:35 | 20 | 2027-01-24 21:55 | 34.4792 | 40 | 120 | 3 |
| Sun | 2027-01-24 | HCMPRD | L1 | HCMPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 2027-01-24 21:35 | 15 | 2027-01-24 21:50 | 23.3875 | 40 | 200 | 5 |
| Sun | 2027-01-24 | CRMPRD | L1 | CRMPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 2027-01-24 21:35 | 10 | 2027-01-24 21:45 | 17.45 | 40 | 200 | 5 |
| Sun | 2027-01-24 | MDMPRD | L1 | MDMPRD | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-24 21:35 | 5 | 2027-01-24 21:40 | 11.9 | 70 | 140 | 4 |
| Sun | 2027-01-24 | BRKPRD | L1 | BRKPRD | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-24 21:35 | 5 | 2027-01-24 21:40 | 9 | 70 | 140 | 4 |
| Sun | 2027-01-24 | INVPRD | L0 | INVPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 4 | 2027-01-24 23:35 | 145 | 2027-01-25 02:00 | 2300 | 320 | 320 | 4 |
| Sun | 2027-01-24 | FLTPRD | L1 | FLTPRD | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-25 00:20 | 5 | 2027-01-25 00:25 | 6 | 70 | 70 | 2 |
| Sun | 2027-01-24 | RMANCAT | Full | RMANCAT | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-25 06:15 | 10 | 2027-01-25 06:25 | 60 | 120 | 120 | 2 |
| Mon | 2027-01-25 | EDWPRD | L1 | EDWPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 4 | 2027-01-25 20:05 | 55 | 2027-01-25 21:00 | 418.738 | 160 | 160 | 4 |
| Mon | 2027-01-25 | WMSPRD | L1 | WMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 4 | 2027-01-25 20:05 | 30 | 2027-01-25 20:35 | 254.238 | 180 | 435 | 10 |
| Mon | 2027-01-25 | TMCPRD | L0 | TMCPRD | DALORA21 | dalmed01 | dalmed02 | 4 | 2027-01-25 20:05 | 15 | 2027-01-25 20:20 | 180 | 240 | 310 | 6 |
| Mon | 2027-01-25 | INVPRD | L1 | INVPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 3 | 2027-01-25 20:05 | 25 | 2027-01-25 20:30 | 142.338 | 135 | 435 | 10 |
| Mon | 2027-01-25 | ERPFIN | L1 | ERPFIN\_STBY | ALNORA11 | alnmed02 | alnmed01 | 3 | 2027-01-25 20:05 | 20 | 2027-01-25 20:25 | 115.229 | 120 | 435 | 10 |
| Mon | 2027-01-25 | OEMREP | L1 | OEMREP | DALORA22 | dalmed01 | dalmed02 | 2 | 2027-01-25 20:05 | 5 | 2027-01-25 20:10 | 14.5167 | 70 | 310 | 6 |
| Mon | 2027-01-25 | RTEPRD | L1 | RTEPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 3 | 2027-01-25 20:40 | 15 | 2027-01-25 20:55 | 92.0875 | 135 | 295 | 7 |
| Mon | 2027-01-25 | EDIPRD | L1 | EDIPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 3 | 2027-01-25 20:40 | 15 | 2027-01-25 20:55 | 86.4458 | 135 | 180 | 4 |
| Mon | 2027-01-25 | PRCPRD | L1 | PRCPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 1 | 2027-01-25 20:40 | 10 | 2027-01-25 20:50 | 21.3875 | 45 | 180 | 4 |
| Mon | 2027-01-25 | QALPRD | L0 | QALPRD | DALORA21 | dalmed01 | dalmed02 | 2 | 2027-01-25 20:55 | 20 | 2027-01-25 21:15 | 95 | 120 | 120 | 2 |
| Mon | 2027-01-25 | PURPRD | L1 | PURPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 3 | 2027-01-25 21:35 | 15 | 2027-01-25 21:50 | 73.85 | 120 | 200 | 5 |
| Mon | 2027-01-25 | FSQPRD | L1 | FSQPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 2 | 2027-01-25 21:35 | 15 | 2027-01-25 21:50 | 43.3708 | 80 | 120 | 3 |
| Mon | 2027-01-25 | TMSPRD | L1 | TMSPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 1 | 2027-01-25 21:35 | 20 | 2027-01-25 21:55 | 34.4792 | 40 | 120 | 3 |

… (97 more rows and more columns in the original file)

**Sheet: Archived log jobs**

| Archived log jobs |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One channel each, every day, at any hour (windows do not apply to them). Run lengths are not limited by the standard; mean GB per run is for information. |   |   |   |   |   |   |   |   |   |   |   |
| Database | Tier | Instance backed up | Host | Media server | Alternate media server | Interval | Minute of start | Starts | Interval minutes | Mean GB per run | Starts within 5 min on same server |
| INVPRD | 1 | INVPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | Every 30 minutes | 0 | Every hour at :00 and :30 | 30 | 3.54 | 0 |
| RTEPRD | 1 | RTEPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | Every 30 minutes | 5 | Every hour at :05 and :35 | 30 | 2.5 | 0 |
| EDIPRD | 1 | EDIPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | Every 30 minutes | 10 | Every hour at :10 and :40 | 30 | 2.17 | 0 |
| CUSPRD | 1 | CUSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | Every 30 minutes | 15 | Every hour at :15 and :45 | 30 | 0.96 | 0 |
| EDWPRD | 2 | EDWPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | Every 60 minutes | 20 | Every hour at :20 | 60 | 21.67 | 0 |
| HCMPRD | 2 | HCMPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | Every 60 minutes | 50 | Every hour at :50 | 60 | 1.21 | 0 |
| CRMPRD | 2 | CRMPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | Every 60 minutes | 55 | Every hour at :55 | 60 | 0.88 | 0 |
| OMSPRD | 1 | OMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | Every 30 minutes | 0 | Every hour at :00 and :30 | 30 | 6.46 | 0 |
| ERPFIN | 2 | ERPFIN\_STBY | ALNORA11 | alnmed02 | alnmed01 | Every 60 minutes | 5 | Every hour at :05 | 60 | 5.83 | 0 |
| WMSPRD | 1 | WMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | Every 30 minutes | 10 | Every hour at :10 and :40 | 30 | 8.23 | 0 |
| PURPRD | 2 | PURPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | Every 60 minutes | 15 | Every hour at :15 | 60 | 3.42 | 0 |
| PRCPRD | 1 | PRCPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | Every 30 minutes | 20 | Every hour at :20 and :50 | 30 | 0.65 | 0 |
| FSQPRD | 2 | FSQPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | Every 60 minutes | 25 | Every hour at :25 | 60 | 2.12 | 0 |
| TMSPRD | 2 | TMSPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | Every 60 minutes | 35 | Every hour at :35 | 60 | 1.67 | 0 |
| OEMREP | 3 | OEMREP | DALORA22 | dalmed01 | dalmed02 | Every 4 hours | 0 | 00:00, 04:00, 08:00, 12:00, 16:00, 20:00 | 240 | 2.83 | 0 |
| MDMPRD | 3 | MDMPRD | DALORA22 | dalmed01 | dalmed02 | Every 4 hours | 10 | 00:10, 04:10, 08:10, 12:10, 16:10, 20:10 | 240 | 2.33 | 0 |
| BRKPRD | 3 | BRKPRD | DALORA22 | dalmed01 | dalmed02 | Every 4 hours | 20 | 00:20, 04:20, 08:20, 12:20, 16:20, 20:20 | 240 | 1.67 | 0 |
| RMANCAT | 3 | RMANCAT | DALORA22 | dalmed01 | dalmed02 | Every 4 hours | 30 | 00:30, 04:30, 08:30, 12:30, 16:30, 20:30 | 240 | 0.67 | 0 |
| ECMPRD | 3 | ECMPRD | DALORA21 | dalmed02 | dalmed01 | Every 4 hours | 0 | 00:00, 04:00, 08:00, 12:00, 16:00, 20:00 | 240 | 11 | 0 |
| TMCPRD | 3 | TMCPRD | DALORA21 | dalmed02 | dalmed01 | Every 4 hours | 10 | 00:10, 04:10, 08:10, 12:10, 16:10, 20:10 | 240 | 1.5 | 0 |
| QALPRD | 3 | QALPRD | DALORA21 | dalmed02 | dalmed01 | Every 4 hours | 20 | 00:20, 04:20, 08:20, 12:20, 16:20, 20:20 | 240 | 0.5 | 0 |
| FLTPRD | 3 | FLTPRD | DALORA22 | dalmed02 | dalmed01 | Every 4 hours | 30 | 00:30, 04:30, 08:30, 12:30, 16:30, 20:30 | 240 | 1.17 | 0 |

**Sheet: Load**

| Planned load against the limits in section 4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Volumes in GB, rates in MB/s. Peaks are the highest sum of jobs running together at any moment of the night. |   |   |   |   |   |   |   |   |   |   |
| Volume by night and media server, GB |   |   |   |   |   |   |   |   |   |   |
| Night | dalmed01 | dalmed02 | alnmed01 | alnmed02 | Total | Share of week | Limit | Last datafile job ends | RMANCAT starts | Minutes between |
| Saturday | 158.854 | 9.9417 | 7974.32 | 762.688 | 8905.8 | 0.1902 | 0.2 | 2027-01-24 04:05 | 2027-01-24 06:15 | 130 |
| Sunday | 101.417 | 2649.94 | 793.058 | 2920.35 | 6464.77 | 0.138 | 0.2 | 2027-01-25 02:00 | 2027-01-25 06:15 | 255 |
| Monday | 433.854 | 0 | 1128.67 | 4934.32 | 6496.85 | 0.1387 | 0.2 | 2027-01-26 03:05 | 2027-01-26 06:15 | 190 |
| Tuesday | 158.854 | 9.9417 | 5893.06 | 647.458 | 6709.31 | 0.1433 | 0.2 | 2027-01-27 04:20 | 2027-01-27 06:15 | 115 |
| Wednesday | 158.854 | 9.9417 | 2489.69 | 3731 | 6389.49 | 0.1364 | 0.2 | 2027-01-28 03:20 | 2027-01-28 06:15 | 175 |
| Thursday | 158.854 | 9.9417 | 2193.06 | 4085.06 | 6446.92 | 0.1377 | 0.2 | 2027-01-29 02:05 | 2027-01-29 06:15 | 250 |
| Friday | 1387.44 | 9.9417 | 1816.49 | 2205.24 | 5419.11 | 0.1157 | 0.2 | 2027-01-30 01:15 | 2027-01-30 06:15 | 300 |
| Week | 2558.12 | 2699.65 | 22288.3 | 19286.1 | 46832.2 |   |   |   |   |   |
| Share of site | 0.4865 | 0.5135 | 0.5361 | 0.4639 |   |   |   |   |   |   |
| Limit | 40% to 60% | 40% to 60% | 40% to 60% | 40% to 60% |   |   |   |   |   |   |
| Peak rate and stream count of datafile jobs on each media server |   |   |   |   |   |   |   |   |   |   |
| Night | dalmed01 MB/s | dalmed01 streams | dalmed02 MB/s | dalmed02 streams | alnmed01 MB/s | alnmed01 streams | alnmed02 MB/s | alnmed02 streams |   |   |
| Limit | 400 | 12 | 400 | 12 | 480 | 12 | 480 | 12 |   |   |
| Saturday | 140 | 4 | 105 | 3 | 450 | 6 | 435 | 10 |   |   |
| Sunday | 140 | 4 | 240 | 4 | 340 | 8 | 320 | 7 |   |   |
| Monday | 310 | 6 | 0 | 0 | 320 | 7 | 435 | 10 |   |   |
| Tuesday | 140 | 4 | 105 | 3 | 450 | 8 | 315 | 7 |   |   |
| Wednesday | 140 | 4 | 105 | 3 | 340 | 8 | 435 | 10 |   |   |
| Thursday | 140 | 4 | 105 | 3 | 340 | 8 | 480 | 6 |   |   |
| Friday | 240 | 4 | 105 | 3 | 480 | 8 | 435 | 10 |   |   |
| Archived log jobs use the other four streams of each server's 16, and the remaining 20 percent of its rate. |   |   |   |   |   |   |   |   |   |   |
| Peak datafile channels on each host |   |   |   |   |   |   |   |   |   |   |
| Night | ALNRAC1 | ALNORA11 | DALORA21 | DALORA22 |   |   |   |   |   |   |
| Limit | 12 | 8 | 4 | 4 |   |   |   |   |   |   |
| Saturday | 11 | 8 | 4 | 4 |   |   |   |   |   |   |
| Sunday | 8 | 8 | 4 | 4 |   |   |   |   |   |   |
| Monday | 9 | 8 | 4 | 4 |   |   |   |   |   |   |
| Tuesday | 11 | 7 | 4 | 4 |   |   |   |   |   |   |
| Wednesday | 11 | 7 | 4 | 4 |   |   |   |   |   |   |
| Thursday | 8 | 7 | 4 | 4 |   |   |   |   |   |   |
| Friday | 11 | 7 | 4 | 4 |   |   |   |   |   |   |

**Sheet: Changes before start**

| Database changes to be in place before the schedule starts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Standard 6.3. Only the log mode change needs a restart, so only it is tied to the patch window of Sunday, January 17, 2027. |   |   |   |   |   |   |   |
| No. | Database | Instance | Change | Date | Restart? | Command | Check, and why |
| 1 | BRKPRD | BRKPRD on DALORA22 | NOARCHIVELOG to ARCHIVELOG | 2027-01-17 | Yes | shutdown immediate<br>startup mount<br>alter database archivelog;<br>alter database open; | select log\_mode from v\$database returns ARCHIVELOG. Patch window, 04:00 to 10:00. Must be done before any online backup (3.2, 3.3). |
| 2 | FLTPRD | FLTPRD on DALORA22 | NOARCHIVELOG to ARCHIVELOG | 2027-01-17 | Yes | shutdown immediate<br>startup mount<br>alter database archivelog;<br>alter database open; | select log\_mode from v\$database returns ARCHIVELOG. Patch window, 04:00 to 10:00. Must be done before any online backup (3.2, 3.3). |
| 3 | BRKPRD | BRKPRD on DALORA22 | Enable block change tracking | 2027-01-17 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking shows ENABLED. Right after the log mode change, before the first level 0 (3.4). |
| 4 | FLTPRD | FLTPRD on DALORA22 | Enable block change tracking | 2027-01-17 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking shows ENABLED. Right after the log mode change, before the first level 0 (3.4). |
| 5 | TMCPRD | TMCPRD on DALORA21 | Enable block change tracking | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking shows ENABLED (3.4). |
| 6 | QALPRD | QALPRD on DALORA21 | Enable block change tracking | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking shows ENABLED (3.4). |
| 7 | MDMPRD | MDMPRD on DALORA22 | Enable block change tracking | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking shows ENABLED (3.4). |
| 8 | OEMREP | OEMREP on DALORA22 | Enable block change tracking | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking shows ENABLED (3.4). |
| 9 | OMSPRD | OMSPRD\_STBY on ALNRAC1 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). On shared storage, both nodes must reach it. |
| 10 | WMSPRD | WMSPRD\_STBY on ALNRAC1 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). On shared storage, both nodes must reach it. |
| 11 | INVPRD | INVPRD\_STBY on ALNRAC1 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). On shared storage, both nodes must reach it. |
| 12 | RTEPRD | RTEPRD\_STBY on ALNRAC1 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). On shared storage, both nodes must reach it. |
| 13 | EDIPRD | EDIPRD\_STBY on ALNRAC1 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). On shared storage, both nodes must reach it. |
| 14 | PRCPRD | PRCPRD\_STBY on ALNRAC1 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). On shared storage, both nodes must reach it. |
| 15 | CUSPRD | CUSPRD\_STBY on ALNRAC1 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). On shared storage, both nodes must reach it. |
| 16 | EDWPRD | EDWPRD\_STBY on ALNORA11 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). |
| 17 | ERPFIN | ERPFIN\_STBY on ALNORA11 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). |
| 18 | PURPRD | PURPRD\_STBY on ALNORA11 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). |
| 19 | HCMPRD | HCMPRD\_STBY on ALNORA11 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). |
| 20 | FSQPRD | FSQPRD\_STBY on ALNORA11 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). |
| 21 | TMSPRD | TMSPRD\_STBY on ALNORA11 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). |
| 22 | CRMPRD | CRMPRD\_STBY on ALNORA11 | Enable block change tracking on the standby | 2027-01-12 | No | alter database enable block change tracking using file '&lt;path&gt;'; | v\$block\_change\_tracking on the standby shows ENABLED (3.4). |
| 23 | All with a standby (14) | Primary and standby | Archived log deletion policy | 2027-01-12 | No | configure archivelog deletion policy to applied on all standby backed up 1 times to device type sbt; | show archivelog deletion policy. Needed for 3.5. The command files set it again on every run. |
| 24 | All without (8) | Primary | Archived log deletion policy | 2027-01-12 | No | configure archivelog deletion policy to backed up 1 times to device type sbt; | As above. |
| 25 | All with a standby (14) | Standby | Make the standby known to the recovery catalog | 2027-01-12 | No | rman target /@&lt;DB&gt;\_STBY catalog /@RMANCAT<br>resync catalog; | list db\_unique\_name of database shows both sites. Without it the primary cannot tell which logs the standby has backed up. |
| 26 | All (22) | Primary | Confirm the recovery window | 2027-01-12 | No | configure retention policy to recovery window of 35 days;<br>(21 days for Tier 3) | show retention policy. The attachments do not show the present setting (section 2). |
| 27 | RMANCAT | RMANCAT on DALORA22 | Confirm control file record keep time | 2027-01-12 | No | alter system set control\_file\_record\_keep\_time=28 scope=both; | Only if it is lower today. RMANCAT is backed up with NOCATALOG, so its control file alone holds the 21-day history. |
| No change needed: ECMPRD already has tracking on. RMANCAT has no level 1. HCMPRD needs tracking at its standby only. TMCPRD is already in ARCHIVELOG mode. |   |   |   |   |   |   |   |
| &lt;path&gt;: the inventory does not give file locations. Use each database's usual location. |   |   |   |   |   |   |   |

**Sheet: Cutover**

| Cutover steps |   |   |   |
|---|---|---|---|
| Work around the database changes, from approval to the end of the first week. |   |   |   |
| No. | When | Step | Why |
| 1 | Thu Dec 17, 2026 | Approve the schedule, the January 12 and 17 changes and the first-run week (steps 5 to 9). | If BRKPRD and FLTPRD miss the January 17 patch window, the next is April 18, and they stay on closed backups until then (12.25 hours a week). |
| 2 | By Fri Jan 8 | Unpack the zip to /u01/app/oracle/backup/scripts on DALBCTL01 and ALNBCTL01. Correct ORACLE\_HOME in backup.conf. Confirm rman, sqlplus and mailx run there. | The inventory says a 19c client is installed but not where. |
| 3 | By Fri Jan 8 | Confirm the wallets. ALNBCTL01 needs the 14 standby and 14 primary aliases and RMANCAT. DALBCTL01 needs its 8 databases and the 14 standby aliases. Run every job once with run\_backup.sh -n. | The RMANCAT job checks both sites for running datafile jobs. The Allen archived log jobs also sign on to the primary, to switch logs and clear its disks. |
| 4 | By Fri Jan 8 | Confirm that pool ORA\_PROD exists on dalmed02, alnmed01 and alnmed02. Back up, list and restore one small datafile through each. | They have carried no production backup. The throughput test used a separate test pool. |
| 5 | Tue Jan 12, after 20:00 | Make the January 12 changes on the sheet Changes before start. | No restart, no outage. |
| 6 | Sat Jan 16, 20:30 | Run the first EDWPRD level 0 at the standby: run\_backup.sh EDWPRD L0, planned to end at 02:05. | Its normal 22:30 slot would end at 04:05, inside the January 17 patch window. |
| 7 | Sun Jan 17, 04:00 | Decide with the patch lead on the old Sunday level 0 jobs. OMSPRD and WMSPRD run past 04:00 today, INVPRD, RTEPRD, EDIPRD and PRCPRD start at 04:30, and the seven Tier 2 jobs at 07:00. | They meet the patch window. Steps 6 and 9 give all of these a level 0 by January 22 if they are held. |
| 8 | Sun Jan 17, 04:00 | BRKPRD, then FLTPRD: change log mode, enable tracking, run run\_backup.sh &lt;DB&gt; L0 (35 and 25 minutes). Add their two archived log lines to the crontab on DALBCTL01. | The cold backups taken before the change cannot be rolled forward past it. End both by 06:55, before business hours on DALORA22. |
| 9 | Sun Jan 17 to Fri Jan 22, nights | Install only the level 0 block of both crontabs on Sunday after 10:00. Each of the other 20 level 0 jobs then runs once in its new slot, beside the old schedule. | First full read for block change tracking. Without it the first level 1 at a standby may read the whole database: OMSPRD would need more than four hours in an 85-minute slot. It also keeps level 0 backups seven days apart across the change. |
| 10 | Fri Jan 22, after 04:30 | Remove the three cold\_bkp.sh lines on dalora21 and dalora22. | Last closed backup. FLTPRD has its first-run level 0 at 00:20 on Saturday and the cold job would shut it down at 00:30. |
| 11 | Sat Jan 23, 07:00 to 20:00 | Install both full crontabs. At the same time comment out all backup lines on dalora01, dalora11, dalora21 and dalora22. | First night of the new schedule. Old and new archived log jobs must not both run. |
| 12 | Sat Jan 23 | Ask Operations Scheduling to take the six standing backup outages off the calendar from this date. | 35.5 hours a week end. |
| 13 | Sun Jan 24, morning | Check 22 datafile jobs with exit code 0, archived logs falling on the primaries' disks, and actual against planned minutes. | First night. |
| 14 | Sat Jan 30 | Restore and recover one standby-made backup at its primary's site, then retire the old scripts. | Proves the new backups. Until then the commented lines are the way back for the online jobs. |

**Sheet: L0 exceptions**

| Level 0 exceptions |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For the on-call DBA: where each level 0 goes if it is missed (7.3), and how long it runs if it is moved to the alternate media server at half the channels (7.4). Fixed values for the schedule as issued. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Database | Night | Normal start | Normal end | Alternate media server | Channels on alternate | Minutes | End on alternate | Alternate run: what it meets | If missed: start next night | Media server | Channels | Planned end | Minutes clear |
| EDWPRD | Sat | 2027-01-23 22:30 | 2027-01-24 04:05 | alnmed02 | 3 | 665 | 2027-01-24 09:35 | ALNORA11 window at 06:30, end of night, RMANCAT | No slot until the next Saturday |   |   |   |   |
| ECMPRD | Sun | 2027-01-24 20:45 | 2027-01-25 00:25 | dalmed01 | 2 | 435 | 2027-01-25 04:00 | Clear | 2027-01-26 01:20 | dalmed02 | 4 | 2027-01-26 05:00 | 75 |
| INVPRD | Sun | 2027-01-24 23:35 | 2027-01-25 02:00 | alnmed01 | 2 | 285 | 2027-01-25 04:20 | INVPRD window at 04:00 | 2027-01-26 00:10 | alnmed01 | 4 | 2027-01-26 02:35 | 85 |
| TMCPRD | Mon | 2027-01-25 20:05 | 2027-01-25 20:20 | dalmed02 | 2 | 30 | 2027-01-25 20:35 | Clear | 2027-01-26 20:15 | dalmed01 | 4 | 2027-01-26 20:30 | 30 |
| QALPRD | Mon | 2027-01-25 20:55 | 2027-01-25 21:15 | dalmed02 | 1 | 35 | 2027-01-25 21:30 | Clear | 2027-01-26 20:15 | dalmed01 | 2 | 2027-01-26 20:35 | 580 |
| OMSPRD | Mon | 2027-01-25 23:35 | 2027-01-26 03:05 | alnmed01 | 3 | 345 | 2027-01-26 05:20 | Clear | 2027-01-26 23:35 | alnmed02 | 5 | 2027-01-27 03:05 | 175 |
| CUSPRD | Mon | 2027-01-25 23:35 | 2027-01-26 00:10 | alnmed02 | 2 | 70 | 2027-01-26 00:45 | Clear | 2027-01-26 23:35 | alnmed01 | 4 | 2027-01-27 00:10 | 350 |
| ERPFIN | Tue | 2027-01-27 00:35 | 2027-01-27 04:20 | alnmed02 | 3 | 445 | 2027-01-27 08:00 | ALNORA11 window at 06:30, end of night, RMANCAT | 2027-01-28 02:05 | alnmed01 | 6 | 2027-01-28 05:50 | 25 |
| PURPRD | Wed | 2027-01-27 22:00 | 2027-01-28 00:05 | alnmed01 | 2 | 250 | 2027-01-28 02:10 | Clear | 2027-01-28 23:35 | alnmed01 | 4 | 2027-01-29 01:40 | 80 |
| EDIPRD | Wed | 2027-01-27 23:35 | 2027-01-28 00:40 | alnmed02 | 2 | 125 | 2027-01-28 01:40 | Clear | 2027-01-28 23:35 | alnmed01 | 4 | 2027-01-29 00:40 | 260 |
| FSQPRD | Wed | 2027-01-28 00:40 | 2027-01-28 02:05 | alnmed01 | 2 | 165 | 2027-01-28 03:25 | Clear | 2027-01-28 21:55 | alnmed02 | 4 | 2027-01-28 23:20 | 415 |
| PRCPRD | Wed | 2027-01-28 01:15 | 2027-01-28 02:05 | alnmed02 | 2 | 95 | 2027-01-28 02:50 | Clear | 2027-01-29 01:05 | alnmed01 | 4 | 2027-01-29 01:55 | 245 |
| HCMPRD | Thu | 2027-01-28 22:00 | 2027-01-28 23:35 | alnmed02 | 2 | 185 | 2027-01-29 01:05 | Clear | 2027-01-29 21:55 | alnmed01 | 4 | 2027-01-29 23:30 | 405 |
| WMSPRD | Thu | 2027-01-28 23:35 | 2027-01-29 02:05 | alnmed01 | 3 | 295 | 2027-01-29 04:30 | WMSPRD window at 03:00 | 2027-01-30 00:15 | alnmed02 | 6 | 2027-01-30 02:45 | 15 |
| OEMREP | Fri | 2027-01-29 20:05 | 2027-01-29 20:25 | dalmed02 | 2 | 40 | 2027-01-29 20:45 | Clear | 2027-01-23 20:15 | dalmed01 | 4 | 2027-01-23 20:35 | 580 |
| BRKPRD | Fri | 2027-01-29 21:35 | 2027-01-29 22:10 | dalmed02 | 2 | 70 | 2027-01-29 22:45 | Clear | 2027-01-23 21:45 | dalmed01 | 4 | 2027-01-23 22:20 | 475 |
| TMSPRD | Fri | 2027-01-29 22:00 | 2027-01-29 22:55 | alnmed01 | 2 | 110 | 2027-01-29 23:50 | Clear | 2027-01-24 04:05 | alnmed02 | 4 | 2027-01-24 05:00 | 75 |
| MDMPRD | Fri | 2027-01-29 22:45 | 2027-01-29 23:15 | dalmed02 | 2 | 55 | 2027-01-29 23:40 | Clear | 2027-01-23 21:45 | dalmed01 | 4 | 2027-01-23 22:15 | 345 |
| CRMPRD | Fri | 2027-01-29 23:30 | 2027-01-30 00:15 | alnmed01 | 2 | 85 | 2027-01-30 00:55 | Clear | 2027-01-24 04:05 | alnmed02 | 4 | 2027-01-24 04:50 | 85 |
| RTEPRD | Fri | 2027-01-29 23:35 | 2027-01-30 00:25 | alnmed02 | 3 | 95 | 2027-01-30 01:10 | RTEPRD window at 01:00 | 2027-01-24 04:05 | alnmed01 | 6 | 2027-01-24 04:55 | 65 |
| FLTPRD | Fri | 2027-01-30 00:20 | 2027-01-30 00:45 | dalmed02 | 2 | 50 | 2027-01-30 01:10 | Clear | 2027-01-24 00:30 | dalmed01 | 4 | 2027-01-24 00:55 | 320 |
| Make-up slots fit beside that night's normal jobs and stay inside windows, host channels and media server limits. The level 1 of that night still runs. Share of the week per night (4.6) is not applied to them. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EDWPRD: 335 minutes at 6 channels, the most that stays under 480 MB/s. From Monday to Saturday its load window starts at 01:00, which leaves at most 295 minutes from 20:05. If its Saturday level 0 is missed, level 1 jobs go on from the last good level 0 and the on-call DBA decides. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A make-up on the media server shown may differ from backup.conf. Where it does (INVPRD, PURPRD), change the media server in the level 0 line for that run only. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Planning figures**

| Planning figures |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard section 5. Blue figures are inputs from the inventory of December 5, the job history of November 8 to December 5 and throughput test SBS-2026-118. |   |   |   |   |   |   |   |   |   |   |   |   |
| Database | Tier | Site | Host | Instance backed up | Level 0 volume GB | Level 1 volume GB | Level 1 source | Level 1 jobs counted | Level 0 MB/s per channel | Level 1 MB/s per channel | Level 0 jobs in week | Level 1 jobs in week |
| OMSPRD | 1 | Allen | ALNRAC1 | OMSPRD\_STBY | 4200 | 204.383 | Job history | 24 | 80 | 45 | 1 | 6 |
| WMSPRD | 1 | Allen | ALNRAC1 | WMSPRD\_STBY | 3600 | 254.238 | Job history | 24 | 80 | 45 | 1 | 6 |
| INVPRD | 1 | Allen | ALNRAC1 | INVPRD\_STBY | 2300 | 142.338 | Job history | 24 | 80 | 45 | 1 | 6 |
| RTEPRD | 1 | Allen | ALNRAC1 | RTEPRD\_STBY | 1150 | 92.0875 | Job history | 24 | 80 | 45 | 1 | 6 |
| EDIPRD | 1 | Allen | ALNRAC1 | EDIPRD\_STBY | 980 | 86.4458 | Job history | 24 | 80 | 45 | 1 | 6 |
| PRCPRD | 1 | Allen | ALNRAC1 | PRCPRD\_STBY | 760 | 21.3875 | Job history | 24 | 80 | 45 | 1 | 6 |
| CUSPRD | 1 | Allen | ALNRAC1 | CUSPRD\_STBY | 540 | 28.3625 | Job history | 24 | 80 | 45 | 1 | 6 |
| EDWPRD | 2 | Allen | ALNORA11 | EDWPRD\_STBY | 7600 | 418.738 | Job history | 24 | 75 | 40 | 1 | 6 |
| ERPFIN | 2 | Allen | ALNORA11 | ERPFIN\_STBY | 5100 | 115.229 | Job history | 24 | 75 | 40 | 1 | 6 |
| PURPRD | 2 | Allen | ALNORA11 | PURPRD\_STBY | 1900 | 73.85 | Job history | 24 | 75 | 40 | 1 | 6 |
| HCMPRD | 2 | Allen | ALNORA11 | HCMPRD\_STBY | 1400 | 23.3875 | Job history | 24 | 75 | 40 | 1 | 6 |
| FSQPRD | 2 | Allen | ALNORA11 | FSQPRD\_STBY | 1250 | 43.3708 | Job history | 24 | 75 | 40 | 1 | 6 |
| TMSPRD | 2 | Allen | ALNORA11 | TMSPRD\_STBY | 820 | 34.4792 | Job history | 24 | 75 | 40 | 1 | 6 |
| CRMPRD | 2 | Allen | ALNORA11 | CRMPRD\_STBY | 640 | 17.45 | Job history | 24 | 75 | 40 | 1 | 6 |
| ECMPRD | 3 | Dallas | DALORA21 | ECMPRD | 2640 | 57.4375 | Job history | 24 | 60 | 35 | 1 | 6 |
| TMCPRD | 3 | Dallas | DALORA21 | TMCPRD | 180 | 8 | AWR estimate |   | 60 | 35 | 1 | 6 |
| QALPRD | 3 | Dallas | DALORA21 | QALPRD | 95 | 1.9417 | Job history | 24 | 60 | 35 | 1 | 6 |
| BRKPRD | 3 | Dallas | DALORA22 | BRKPRD | 410 | 9 | AWR estimate |   | 60 | 35 | 1 | 6 |
| MDMPRD | 3 | Dallas | DALORA22 | MDMPRD | 330 | 11.9 | Job history | 24 | 60 | 35 | 1 | 6 |
| FLTPRD | 3 | Dallas | DALORA22 | FLTPRD | 290 | 6 | AWR estimate |   | 60 | 35 | 1 | 6 |
| OEMREP | 3 | Dallas | DALORA22 | OEMREP | 240 | 14.5167 | Job history | 24 | 60 | 35 | 1 | 6 |
| RMANCAT | 3 | Dallas | DALORA22 | RMANCAT | 60 |   | Full every night |   | 60 | 35 | 7 | 0 |
| RMANCAT has a full backup every night, counted in the level 0 column. Level 1 volumes leave out three failed jobs (MDMPRD, EDIPRD, PURPRD) and include four that ended with warnings. |   |   |   |   |   |   |   |   |   |   |   |   |
| Limits and constants |   |   |   |   |   |   |   |   |   |   |   |   |
| MB in a GB |   |   |   | 1024 |   |   |   |   |   |   |   |   |
| Duration allowance |   |   |   | 0.15 |   |   |   |   |   |   |   |   |
| Round duration up to, minutes |   |   |   | 5 |   |   |   |   |   |   |   |   |
| Share of media server rate for datafile jobs |   |   |   | 0.8 |   |   |   |   |   |   |   |   |
| Streams per media server for datafile jobs |   |   |   | 12 |   |   |   |   |   |   |   |   |
| Highest share of the week in one night |   |   |   | 0.2 |   |   |   |   |   |   |   |   |
| Lowest share of one media server at its site |   |   |   | 0.4 |   |   |   |   |   |   |   |   |
| Highest share of one media server at its site |   |   |   | 0.6 |   |   |   |   |   |   |   |   |
| Minutes between archived log starts |   |   |   | 5 |   |   |   |   |   |   |   |   |
| Media server |   | Site | Rate MB/s | 80% limit |   |   |   |   |   |   |   |   |
| dalmed01 |   | Dallas | 500 | 400 |   |   |   |   |   |   |   |   |
| dalmed02 |   | Dallas | 500 | 400 |   |   |   |   |   |   |   |   |
| alnmed01 |   | Allen | 600 | 480 |   |   |   |   |   |   |   |   |
| alnmed02 |   | Allen | 600 | 480 |   |   |   |   |   |   |   |   |
| Host |   | Site | Channel limit |   |   |   |   |   |   |   |   |   |
| ALNRAC1 |   | Allen | 12 |   |   |   |   |   |   |   |   |   |
| ALNORA11 |   | Allen | 8 |   |   |   |   |   |   |   |   |   |
| DALORA21 |   | Dallas | 4 |   |   |   |   |   |   |   |   |   |
| DALORA22 |   | Dallas | 4 |   |   |   |   |   |   |   |   |   |

**Sheet: Protected windows**

| Protected windows in the first week |   |   |   |
|---|---|---|---|
| The 25 standing windows of December 4, 2026, laid out by date. The Datafile jobs sheet tests every job against this list. |   |   |   |
| Applies to | From | To | Reason |
| ALNORA11 | 2027-01-24 06:30 | 2027-01-24 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNORA11 | 2027-01-25 06:30 | 2027-01-25 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNORA11 | 2027-01-26 06:30 | 2027-01-26 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNORA11 | 2027-01-27 06:30 | 2027-01-27 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNORA11 | 2027-01-28 06:30 | 2027-01-28 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNORA11 | 2027-01-29 06:30 | 2027-01-29 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNORA11 | 2027-01-30 06:30 | 2027-01-30 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNORA11 | 2027-01-31 06:30 | 2027-01-31 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNRAC1 | 2027-01-23 21:30 | 2027-01-23 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current |
| ALNRAC1 | 2027-01-24 06:00 | 2027-01-24 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNRAC1 | 2027-01-24 21:30 | 2027-01-24 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current |
| ALNRAC1 | 2027-01-25 06:00 | 2027-01-25 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNRAC1 | 2027-01-25 21:30 | 2027-01-25 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current |
| ALNRAC1 | 2027-01-26 06:00 | 2027-01-26 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNRAC1 | 2027-01-26 21:30 | 2027-01-26 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current |
| ALNRAC1 | 2027-01-27 06:00 | 2027-01-27 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNRAC1 | 2027-01-27 21:30 | 2027-01-27 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current |
| ALNRAC1 | 2027-01-28 06:00 | 2027-01-28 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNRAC1 | 2027-01-28 21:30 | 2027-01-28 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current |
| ALNRAC1 | 2027-01-29 06:00 | 2027-01-29 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNRAC1 | 2027-01-29 21:30 | 2027-01-29 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current |
| ALNRAC1 | 2027-01-30 06:00 | 2027-01-30 20:00 | Read-only reporting on the Active Data Guard standbys |
| ALNRAC1 | 2027-01-30 21:30 | 2027-01-30 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current |
| ALNRAC1 | 2027-01-31 06:00 | 2027-01-31 20:00 | Read-only reporting on the Active Data Guard standbys |
| BRKPRD | 2027-01-23 20:00 | 2027-01-23 21:30 | Rebate accrual |
| BRKPRD | 2027-01-24 20:00 | 2027-01-24 21:30 | Rebate accrual |
| BRKPRD | 2027-01-25 20:00 | 2027-01-25 21:30 | Rebate accrual |
| BRKPRD | 2027-01-26 20:00 | 2027-01-26 21:30 | Rebate accrual |
| BRKPRD | 2027-01-27 20:00 | 2027-01-27 21:30 | Rebate accrual |
| BRKPRD | 2027-01-28 20:00 | 2027-01-28 21:30 | Rebate accrual |
| BRKPRD | 2027-01-29 20:00 | 2027-01-29 21:30 | Rebate accrual |
| BRKPRD | 2027-01-30 20:00 | 2027-01-30 21:30 | Rebate accrual |
| DALORA21 | 2027-01-24 07:00 | 2027-01-24 19:00 | Business hours, primary databases |
| DALORA21 | 2027-01-25 07:00 | 2027-01-25 19:00 | Business hours, primary databases |
| DALORA21 | 2027-01-26 07:00 | 2027-01-26 19:00 | Business hours, primary databases |
| DALORA21 | 2027-01-27 07:00 | 2027-01-27 19:00 | Business hours, primary databases |
| DALORA21 | 2027-01-28 07:00 | 2027-01-28 19:00 | Business hours, primary databases |
| DALORA21 | 2027-01-29 07:00 | 2027-01-29 19:00 | Business hours, primary databases |
| DALORA21 | 2027-01-30 07:00 | 2027-01-30 19:00 | Business hours, primary databases |
| DALORA21 | 2027-01-31 07:00 | 2027-01-31 19:00 | Business hours, primary databases |
| DALORA22 | 2027-01-24 07:00 | 2027-01-24 19:00 | Business hours, primary databases |
| DALORA22 | 2027-01-25 07:00 | 2027-01-25 19:00 | Business hours, primary databases |
| DALORA22 | 2027-01-26 07:00 | 2027-01-26 19:00 | Business hours, primary databases |
| DALORA22 | 2027-01-27 07:00 | 2027-01-27 19:00 | Business hours, primary databases |
| DALORA22 | 2027-01-28 07:00 | 2027-01-28 19:00 | Business hours, primary databases |
| DALORA22 | 2027-01-29 07:00 | 2027-01-29 19:00 | Business hours, primary databases |
| DALORA22 | 2027-01-30 07:00 | 2027-01-30 19:00 | Business hours, primary databases |
| DALORA22 | 2027-01-31 07:00 | 2027-01-31 19:00 | Business hours, primary databases |
| ECMPRD | 2027-01-23 13:00 | 2027-01-23 22:00 | Driver check-in, delivery scans loaded |
| ECMPRD | 2027-01-23 22:00 | 2027-01-24 01:00 | OCR and indexing batch |
| ECMPRD | 2027-01-25 13:00 | 2027-01-25 22:00 | Driver check-in, delivery scans loaded |
| ECMPRD | 2027-01-25 22:00 | 2027-01-26 01:00 | OCR and indexing batch |
| ECMPRD | 2027-01-26 13:00 | 2027-01-26 22:00 | Driver check-in, delivery scans loaded |
| ECMPRD | 2027-01-26 22:00 | 2027-01-27 01:00 | OCR and indexing batch |
| ECMPRD | 2027-01-27 13:00 | 2027-01-27 22:00 | Driver check-in, delivery scans loaded |
| ECMPRD | 2027-01-27 22:00 | 2027-01-28 01:00 | OCR and indexing batch |
| ECMPRD | 2027-01-28 13:00 | 2027-01-28 22:00 | Driver check-in, delivery scans loaded |

… (125 more rows in the original file)
