# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Oracle\_Backup\_Schedule\_2027-01-23.xlsx

[Open the file](output/Oracle_Backup_Schedule_2027-01-23.xlsx) · Excel workbook, 85 KB

**Sheet: Summary**

| Oracle backup schedule, 22 production databases |   |   |   |   |
|---|---|---|---|---|
| In service from the night of Saturday, January 23, 2027. Written to DBA-STD-014 revision 6.0. |   |   |   |   |
| • | No application is stopped, held or made read-only for a backup. The 35.5 hours of outage a week end. |   |   |   |
| • | 14 databases are backed up at their Allen standbys. 8 have no standby and are backed up at Dallas, open and in use. |   |   |   |
| • | Level 0 runs once a week for each database. The two largest have a night to themselves: EDWPRD on Saturday and ERPFIN on Thursday. Level 1 runs on the other six nights. RMANCAT has a full backup at 05:30 every night. |   |   |   |
| • | Every datafile job has at least 30 minutes free before its next protected window, which covers the 30 minutes the driver may spend on retries. |   |   |   |
| Check against the standard |   |   |   |   |
| Clause | Requirement | This schedule | Limit | Result |
| 2 | Level 0 once, level 1 on the six other nights, 21 databases | 21 level 0, 126 level 1 | 21 and 126 | Met |
| 2.2 | RMANCAT starts after the last datafile job at both sites | Starts 05:30; latest other job ends 04:30 | After all others | Met |
| 3.1 | Backed up at the standby where there is one | 98 jobs at standbys, 56 at primaries | 98 and 56 | Met |
| 4.1 | Host channel limits | Peaks 10, 8, 4, 4 | 12, 8, 4, 4 (ALNRAC1, ALNORA11, DALORA21, 22) | Met |
| 4.2 | Datafile streams on a media server | Highest 6 | 12 | Met |
| 4.3 | Datafile rate on a media server | Highest 360 Dallas, 450 Allen, MB/s | 400 and 480 MB/s | Met |
| 4.4 | Media server at the site of the instance | 0 jobs cross sites | 0 | Met |
| 4.5 | Weekly share of each media server at its site | 43.2% / 56.8% Dallas, 54.5% / 45.5% Allen | 40% to 60% | Met |
| 4.6 | Share of the week on one night | Highest 19.0%, Saturday | 20% | Met |
| 4.7 | Protected windows crossed by a datafile job | 0 of 154 jobs | 0 | Met |
| 4.8 | Archived log starts on one media server | 5 minutes apart or more | 5 minutes | Met |
| Points to know |   |   |   |   |
| 1. | BRKPRD and FLTPRD must go to ARCHIVELOG mode in the patch window of January 17, 2027. The next window is April 18. If it is missed, these two stay on closed backups until then. |   |   |   |
| 2. | The plan takes level 0 baselines on the nights of January 17 to 22, before the official start. The reason is on the Changes before start sheet, line B5. |   |   |   |
| 3. | A missed EDWPRD level 0 cannot be made up on the next night inside the standard. See the Level 0 fallback sheet. |   |   |   |
| 4. | If a media server is down, EDWPRD and ERPFIN run past 07:00 on the alternate, into standby reporting. The standard allows this (4.9). |   |   |   |
| 5. | The spfile backed up at Allen is the one of the standby. Keep a text copy of the primary parameter files for the 14 databases. |   |   |   |
| 6. | The next patch window is in the night of Saturday, April 17 (Sunday, 04:00). All datafile jobs of that night end before 04:00; the 05:30 RMANCAT backup falls inside it and will need a decision. |   |   |   |
| 7. | Backup tags carry the date of the backup night, not the calendar date, so that a job after midnight and one the next evening do not share a tag. |   |   |   |
| Sheets |   |   |   |   |
|   | Week | All databases by night, on one page |   |   |
|   | Datafile jobs | The schedule record for datafile jobs (6.1) |   |   |
|   | Archived logs | The schedule record for archived log jobs (6.1), and deletion at the primaries |   |   |
|   | Load check | Volumes, peak rates, streams and channels against the limits (6.2) |   |   |
|   | Changes before start | Database changes with dates (6.3), and the change-over |   |   |
|   | Level 0 fallback | Alternate media server and make-up night for each level 0 |   |   |
|   | Planning figures | Volumes and rates behind the plan (section 5) |   |   |
|   | Protected windows | The windows as used in the check |   |   |

**Sheet: Week**

| Week at a glance |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Start and planned end of each job. A night is named for the evening it starts; times after midnight are the next calendar day. Read from the Datafile jobs sheet. |   |   |   |   |   |   |   |   |   |
| Database | Tier | Backed up at | Saturday<br>first: Jan 23 | Sunday<br>first: Jan 24 | Monday<br>first: Jan 25 | Tuesday<br>first: Jan 26 | Wednesday<br>first: Jan 27 | Thursday<br>first: Jan 28 | Friday<br>first: Jan 29 |
| OMSPRD | 1 | ALNRAC1 | L1  20:00 to 20:25 | L1  20:00 to 20:25 | L0  23:30 to 03:00 | L1  20:00 to 20:25 | L1  20:00 to 20:25 | L1  20:00 to 20:25 | L1  20:00 to 20:25 |
| WMSPRD | 1 | ALNRAC1 | L1  20:00 to 20:30 | L1  20:00 to 20:30 | L1  20:00 to 20:30 | L0  23:30 to 02:30 | L1  20:00 to 20:30 | L1  20:00 to 20:30 | L1  20:00 to 20:30 |
| INVPRD | 1 | ALNRAC1 | L1  20:00 to 20:35 | L1  20:00 to 20:35 | L1  20:00 to 20:35 | L1  20:00 to 20:35 | L0  23:30 to 01:55 | L1  20:00 to 20:35 | L1  20:00 to 20:35 |
| RTEPRD | 1 | ALNRAC1 | L1  20:30 to 20:55 | L1  20:30 to 20:55 | L1  20:30 to 20:55 | L0  03:15 to 04:30 | L1  20:30 to 20:55 | L1  20:30 to 20:55 | L1  20:30 to 20:55 |
| EDIPRD | 1 | ALNRAC1 | L1  20:30 to 20:50 | L1  20:30 to 20:50 | L1  20:30 to 20:50 | L1  20:30 to 20:50 | L1  20:30 to 20:50 | L1  20:30 to 20:50 | L0  01:15 to 02:20 |
| PRCPRD | 1 | ALNRAC1 | L1  20:45 to 20:55 | L0  01:15 to 02:05 | L1  20:45 to 20:55 | L1  20:45 to 20:55 | L1  20:45 to 20:55 | L1  20:45 to 20:55 | L1  20:45 to 20:55 |
| CUSPRD | 1 | ALNRAC1 | L1  20:45 to 21:00 | L1  20:45 to 21:00 | L1  20:45 to 21:00 | L1  20:45 to 21:00 | L0  02:15 to 02:50 | L1  20:45 to 21:00 | L1  20:45 to 21:00 |
| EDWPRD | 2 | ALNORA11 | L0  21:30 to 03:05 | L1  21:30 to 22:25 | L1  21:30 to 22:25 | L1  21:30 to 22:25 | L1  21:30 to 22:25 | L1  21:30 to 22:25 | L1  21:30 to 22:25 |
| ERPFIN | 2 | ALNORA11 | L1  20:30 to 21:00 | L1  20:30 to 21:00 | L1  20:30 to 21:00 | L1  20:30 to 21:00 | L1  20:30 to 21:00 | L0  00:45 to 04:30 | L1  20:30 to 21:00 |
| PURPRD | 2 | ALNORA11 | L1  21:30 to 21:50 | L1  21:30 to 21:50 | L1  21:30 to 21:50 | L1  21:30 to 21:50 | L0  23:30 to 01:35 | L1  21:30 to 21:50 | L1  21:30 to 21:50 |
| HCMPRD | 2 | ALNORA11 | L1  03:30 to 03:45 | L0  23:30 to 01:05 | L1  03:30 to 03:45 | L1  03:30 to 03:45 | L1  03:30 to 03:45 | L1  03:30 to 03:45 | L1  03:30 to 03:45 |
| FSQPRD | 2 | ALNORA11 | L1  22:00 to 22:25 | L1  22:00 to 22:25 | L1  22:00 to 22:25 | L1  22:00 to 22:25 | L1  22:00 to 22:25 | L1  22:00 to 22:25 | L0  23:30 to 00:55 |
| TMSPRD | 2 | ALNORA11 | L1  22:00 to 22:20 | L1  22:00 to 22:20 | L1  22:00 to 22:20 | L1  22:00 to 22:20 | L1  22:00 to 22:20 | L1  22:00 to 22:20 | L0  02:45 to 03:40 |
| CRMPRD | 2 | ALNORA11 | L1  22:30 to 22:40 | L1  22:30 to 22:40 | L0  23:30 to 00:15 | L1  22:30 to 22:40 | L1  22:30 to 22:40 | L1  22:30 to 22:40 | L1  22:30 to 22:40 |
| ECMPRD | 3 | DALORA21 | L1  01:15 to 01:35 | L0  20:00 to 23:40 | L1  01:15 to 01:35 | L1  01:15 to 01:35 | L1  01:15 to 01:35 | L1  01:15 to 01:35 | L1  01:15 to 01:35 |
| TMCPRD | 3 | DALORA21 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L0  00:30 to 01:00 |
| QALPRD | 3 | DALORA21 | L1  00:45 to 00:50 | L1  00:45 to 00:50 | L1  00:45 to 00:50 | L1  00:45 to 00:50 | L1  00:45 to 00:50 | L1  00:45 to 00:50 | L0  22:00 to 22:20 |
| BRKPRD | 3 | DALORA22 | L1  22:00 to 22:10 | L1  22:00 to 22:10 | L1  22:00 to 22:10 | L1  22:00 to 22:10 | L1  22:00 to 22:10 | L1  22:00 to 22:10 | L0  00:30 to 01:40 |
| MDMPRD | 3 | DALORA22 | L1  22:15 to 22:25 | L1  22:15 to 22:25 | L1  22:15 to 22:25 | L1  22:15 to 22:25 | L1  22:15 to 22:25 | L1  22:15 to 22:25 | L0  02:00 to 02:55 |
| FLTPRD | 3 | DALORA22 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L1  00:30 to 00:35 | L0  00:30 to 01:20 |
| OEMREP | 3 | DALORA22 | L1  22:30 to 22:40 | L1  22:30 to 22:40 | L1  22:30 to 22:40 | L1  22:30 to 22:40 | L1  22:30 to 22:40 | L1  22:30 to 22:40 | L0  02:00 to 02:40 |
| RMANCAT | 3 | DALORA22 | Full  05:30 to 05:50 | Full  05:30 to 05:50 | Full  05:30 to 05:50 | Full  05:30 to 05:50 | Full  05:30 to 05:50 | Full  05:30 to 05:50 | Full  05:30 to 05:50 |
| Planned volume, GB |   |   | 8905.82 | 6422.34 | 6342.73 | 6128.23 | 6220.01 | 6709.33 | 6103.9 |
| Share of week (limit 20%) |   |   | 0.1902 | 0.1371 | 0.1354 | 0.1309 | 0.1328 | 0.1433 | 0.1303 |
| Last datafile job ends |   |   | 03:45 | 02:05 | 03:45 | 04:30 | 03:45 | 04:30 | 03:45 |
| L0 = level 0, shaded. L1 = differential level 1. Full = recovery catalog, which starts after the last datafile job at both sites. |   |   |   |   |   |   |   |   |   |

**Sheet: Datafile jobs**

| Datafile jobs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 154 jobs a week. Blue figures are inputs; black figures are calculated. A change here must also be made in ora\_backup.conf (channels, media servers) or the crontab (night, start). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night | Database | Tier | Level | Instance backed up | Host | Media server | Alternate media server | Channels | Start | Planned duration, min | Planned end | Volume, GB | Planned rate, MB/s | Media server rate when job starts | Media server streams when job starts |
| Saturday | INVPRD | 1 | Level 1 | INVPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 2 | 20:00 | 35 | 20:35 | 142.34 | 90 | 270 | 6 |
| Saturday | OMSPRD | 1 | Level 1 | OMSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 4 | 20:00 | 25 | 20:25 | 204.38 | 180 | 270 | 6 |
| Saturday | WMSPRD | 1 | Level 1 | WMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 4 | 20:00 | 30 | 20:30 | 254.24 | 180 | 180 | 4 |
| Saturday | EDIPRD | 1 | Level 1 | EDIPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 2 | 20:30 | 20 | 20:50 | 86.45 | 90 | 170 | 4 |
| Saturday | ERPFIN | 2 | Level 1 | ERPFIN\_STBY | ALNORA11 | alnmed02 | alnmed01 | 2 | 20:30 | 30 | 21:00 | 115.23 | 80 | 170 | 4 |
| Saturday | RTEPRD | 1 | Level 1 | RTEPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 2 | 20:30 | 25 | 20:55 | 92.09 | 90 | 180 | 4 |
| Saturday | CUSPRD | 1 | Level 1 | CUSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 1 | 20:45 | 15 | 21:00 | 28.36 | 45 | 135 | 3 |
| Saturday | PRCPRD | 1 | Level 1 | PRCPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 1 | 20:45 | 10 | 20:55 | 21.39 | 45 | 215 | 5 |
| Saturday | EDWPRD | 2 | Level 0 | EDWPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 6 | 21:30 | 335 | 03:05 | 7600 | 450 | 450 | 6 |
| Saturday | PURPRD | 2 | Level 1 | PURPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 2 | 21:30 | 20 | 21:50 | 73.85 | 80 | 80 | 2 |
| Saturday | BRKPRD | 3 | Level 1 | BRKPRD | DALORA22 | dalmed01 | dalmed02 | 1 | 22:00 | 10 | 22:10 | 9 | 35 | 35 | 1 |
| Saturday | FSQPRD | 2 | Level 1 | FSQPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 22:00 | 25 | 22:25 | 43.37 | 40 | 80 | 2 |
| Saturday | TMSPRD | 2 | Level 1 | TMSPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 22:00 | 20 | 22:20 | 34.48 | 40 | 80 | 2 |
| Saturday | MDMPRD | 3 | Level 1 | MDMPRD | DALORA22 | dalmed01 | dalmed02 | 1 | 22:15 | 10 | 22:25 | 11.9 | 35 | 35 | 1 |
| Saturday | CRMPRD | 2 | Level 1 | CRMPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 22:30 | 10 | 22:40 | 17.45 | 40 | 40 | 1 |
| Saturday | OEMREP | 3 | Level 1 | OEMREP | DALORA22 | dalmed01 | dalmed02 | 1 | 22:30 | 10 | 22:40 | 14.52 | 35 | 35 | 1 |
| Saturday | FLTPRD | 3 | Level 1 | FLTPRD | DALORA22 | dalmed01 | dalmed02 | 1 | 00:30 | 5 | 00:35 | 6 | 35 | 70 | 2 |
| Saturday | TMCPRD | 3 | Level 1 | TMCPRD | DALORA21 | dalmed01 | dalmed02 | 1 | 00:30 | 5 | 00:35 | 8 | 35 | 70 | 2 |
| Saturday | QALPRD | 3 | Level 1 | QALPRD | DALORA21 | dalmed01 | dalmed02 | 1 | 00:45 | 5 | 00:50 | 1.94 | 35 | 35 | 1 |
| Saturday | ECMPRD | 3 | Level 1 | ECMPRD | DALORA21 | dalmed02 | dalmed01 | 2 | 01:15 | 20 | 01:35 | 57.44 | 70 | 70 | 2 |
| Saturday | HCMPRD | 2 | Level 1 | HCMPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 1 | 03:30 | 15 | 03:45 | 23.39 | 40 | 40 | 1 |
| Saturday | RMANCAT | 3 | Full | RMANCAT | DALORA22 | dalmed01 | dalmed02 | 1 | 05:30 | 20 | 05:50 | 60 | 60 | 60 | 1 |
| Sunday | ECMPRD | 3 | Level 0 | ECMPRD | DALORA21 | dalmed02 | dalmed01 | 4 | 20:00 | 220 | 23:40 | 2640 | 240 | 240 | 4 |
| Sunday | INVPRD | 1 | Level 1 | INVPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 2 | 20:00 | 35 | 20:35 | 142.34 | 90 | 270 | 6 |
| Sunday | OMSPRD | 1 | Level 1 | OMSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 4 | 20:00 | 25 | 20:25 | 204.38 | 180 | 270 | 6 |
| Sunday | WMSPRD | 1 | Level 1 | WMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 4 | 20:00 | 30 | 20:30 | 254.24 | 180 | 180 | 4 |
| Sunday | EDIPRD | 1 | Level 1 | EDIPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 2 | 20:30 | 20 | 20:50 | 86.45 | 90 | 170 | 4 |
| Sunday | ERPFIN | 2 | Level 1 | ERPFIN\_STBY | ALNORA11 | alnmed02 | alnmed01 | 2 | 20:30 | 30 | 21:00 | 115.23 | 80 | 170 | 4 |
| Sunday | RTEPRD | 1 | Level 1 | RTEPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 2 | 20:30 | 25 | 20:55 | 92.09 | 90 | 180 | 4 |
| Sunday | CUSPRD | 1 | Level 1 | CUSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 1 | 20:45 | 15 | 21:00 | 28.36 | 45 | 135 | 3 |
| Sunday | EDWPRD | 2 | Level 1 | EDWPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 4 | 21:30 | 55 | 22:25 | 418.74 | 160 | 160 | 4 |
| Sunday | PURPRD | 2 | Level 1 | PURPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 2 | 21:30 | 20 | 21:50 | 73.85 | 80 | 80 | 2 |
| Sunday | BRKPRD | 3 | Level 1 | BRKPRD | DALORA22 | dalmed01 | dalmed02 | 1 | 22:00 | 10 | 22:10 | 9 | 35 | 35 | 1 |
| Sunday | FSQPRD | 2 | Level 1 | FSQPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 22:00 | 25 | 22:25 | 43.37 | 40 | 80 | 2 |
| Sunday | TMSPRD | 2 | Level 1 | TMSPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 22:00 | 20 | 22:20 | 34.48 | 40 | 80 | 2 |
| Sunday | MDMPRD | 3 | Level 1 | MDMPRD | DALORA22 | dalmed01 | dalmed02 | 1 | 22:15 | 10 | 22:25 | 11.9 | 35 | 35 | 1 |
| Sunday | CRMPRD | 2 | Level 1 | CRMPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 22:30 | 10 | 22:40 | 17.45 | 40 | 40 | 1 |
| Sunday | OEMREP | 3 | Level 1 | OEMREP | DALORA22 | dalmed01 | dalmed02 | 1 | 22:30 | 10 | 22:40 | 14.52 | 35 | 35 | 1 |
| Sunday | HCMPRD | 2 | Level 0 | HCMPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 4 | 23:30 | 95 | 01:05 | 1400 | 300 | 300 | 4 |
| Sunday | FLTPRD | 3 | Level 1 | FLTPRD | DALORA22 | dalmed01 | dalmed02 | 1 | 00:30 | 5 | 00:35 | 6 | 35 | 70 | 2 |
| Sunday | TMCPRD | 3 | Level 1 | TMCPRD | DALORA21 | dalmed01 | dalmed02 | 1 | 00:30 | 5 | 00:35 | 8 | 35 | 70 | 2 |
| Sunday | QALPRD | 3 | Level 1 | QALPRD | DALORA21 | dalmed01 | dalmed02 | 1 | 00:45 | 5 | 00:50 | 1.94 | 35 | 35 | 1 |
| Sunday | PRCPRD | 1 | Level 0 | PRCPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 4 | 01:15 | 50 | 02:05 | 760 | 320 | 320 | 4 |
| Sunday | RMANCAT | 3 | Full | RMANCAT | DALORA22 | dalmed01 | dalmed02 | 1 | 05:30 | 20 | 05:50 | 60 | 60 | 60 | 1 |
| Monday | INVPRD | 1 | Level 1 | INVPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 2 | 20:00 | 35 | 20:35 | 142.34 | 90 | 90 | 2 |
| Monday | WMSPRD | 1 | Level 1 | WMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 4 | 20:00 | 30 | 20:30 | 254.24 | 180 | 180 | 4 |
| Monday | EDIPRD | 1 | Level 1 | EDIPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 2 | 20:30 | 20 | 20:50 | 86.45 | 90 | 170 | 4 |
| Monday | ERPFIN | 2 | Level 1 | ERPFIN\_STBY | ALNORA11 | alnmed02 | alnmed01 | 2 | 20:30 | 30 | 21:00 | 115.23 | 80 | 170 | 4 |
| Monday | RTEPRD | 1 | Level 1 | RTEPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 2 | 20:30 | 25 | 20:55 | 92.09 | 90 | 180 | 4 |
| Monday | CUSPRD | 1 | Level 1 | CUSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 1 | 20:45 | 15 | 21:00 | 28.36 | 45 | 135 | 3 |
| Monday | PRCPRD | 1 | Level 1 | PRCPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 1 | 20:45 | 10 | 20:55 | 21.39 | 45 | 215 | 5 |
| Monday | EDWPRD | 2 | Level 1 | EDWPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 4 | 21:30 | 55 | 22:25 | 418.74 | 160 | 160 | 4 |
| Monday | PURPRD | 2 | Level 1 | PURPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 2 | 21:30 | 20 | 21:50 | 73.85 | 80 | 80 | 2 |
| Monday | BRKPRD | 3 | Level 1 | BRKPRD | DALORA22 | dalmed01 | dalmed02 | 1 | 22:00 | 10 | 22:10 | 9 | 35 | 35 | 1 |
| Monday | FSQPRD | 2 | Level 1 | FSQPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 22:00 | 25 | 22:25 | 43.37 | 40 | 80 | 2 |
| Monday | TMSPRD | 2 | Level 1 | TMSPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 1 | 22:00 | 20 | 22:20 | 34.48 | 40 | 80 | 2 |
| Monday | MDMPRD | 3 | Level 1 | MDMPRD | DALORA22 | dalmed01 | dalmed02 | 1 | 22:15 | 10 | 22:25 | 11.9 | 35 | 35 | 1 |

… (97 more rows and more columns in the original file)

**Sheet: Archived logs**

| Archived log jobs |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One channel each. They run all day, every day, outside the datafile limits. Media servers are at the site of the instance. |   |   |   |   |   |   |   |   |   |   |   |
| Database | Tier | Instance backed up | Host | Media server | Alternate media server | Interval, min | Minute of start | Hours | Archived log, GB/day | GB per job, average | Runs from |
| OMSPRD | 1 | OMSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 30 | 00 and 30 | Every hour | 310 | 6.4583 | Sat Jan 23, 12:00 |
| WMSPRD | 1 | WMSPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 30 | 00 and 30 | Every hour | 395 | 8.2292 | Sat Jan 23, 12:00 |
| INVPRD | 1 | INVPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 30 | 05 and 35 | Every hour | 170 | 3.5417 | Sat Jan 23, 12:00 |
| RTEPRD | 1 | RTEPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 30 | 10 and 40 | Every hour | 120 | 2.5 | Sat Jan 23, 12:00 |
| EDIPRD | 1 | EDIPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 30 | 05 and 35 | Every hour | 104 | 2.1667 | Sat Jan 23, 12:00 |
| PRCPRD | 1 | PRCPRD\_STBY | ALNRAC1 | alnmed02 | alnmed01 | 30 | 10 and 40 | Every hour | 31 | 0.6458 | Sat Jan 23, 12:00 |
| CUSPRD | 1 | CUSPRD\_STBY | ALNRAC1 | alnmed01 | alnmed02 | 30 | 15 and 45 | Every hour | 46 | 0.9583 | Sat Jan 23, 12:00 |
| EDWPRD | 2 | EDWPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 60 | 20 | Every hour | 520 | 21.6667 | Sat Jan 23, 12:00 |
| ERPFIN | 2 | ERPFIN\_STBY | ALNORA11 | alnmed02 | alnmed01 | 60 | 15 | Every hour | 140 | 5.8333 | Sat Jan 23, 12:00 |
| PURPRD | 2 | PURPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 60 | 45 | Every hour | 82 | 3.4167 | Sat Jan 23, 12:00 |
| HCMPRD | 2 | HCMPRD\_STBY | ALNORA11 | alnmed01 | alnmed02 | 60 | 25 | Every hour | 29 | 1.2083 | Sat Jan 23, 12:00 |
| FSQPRD | 2 | FSQPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 60 | 20 | Every hour | 51 | 2.125 | Sat Jan 23, 12:00 |
| TMSPRD | 2 | TMSPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 60 | 50 | Every hour | 40 | 1.6667 | Sat Jan 23, 12:00 |
| CRMPRD | 2 | CRMPRD\_STBY | ALNORA11 | alnmed02 | alnmed01 | 60 | 25 | Every hour | 21 | 0.875 | Sat Jan 23, 12:00 |
| ECMPRD | 3 | ECMPRD | DALORA21 | dalmed02 | dalmed01 | 240 | 00 | 00, 04, 08, 12, 16, 20 | 66 | 11 | Sat Jan 23, 12:00 |
| TMCPRD | 3 | TMCPRD | DALORA21 | dalmed01 | dalmed02 | 240 | 20 | 00, 04, 08, 12, 16, 20 | 9 | 1.5 | Sat Jan 23, 12:00 |
| QALPRD | 3 | QALPRD | DALORA21 | dalmed01 | dalmed02 | 240 | 25 | 00, 04, 08, 12, 16, 20 | 3 | 0.5 | Sat Jan 23, 12:00 |
| BRKPRD | 3 | BRKPRD | DALORA22 | dalmed01 | dalmed02 | 240 | 00 | 00, 04, 08, 12, 16, 20 | 10 | 1.6667 | Sun Jan 17, 12:00 |
| MDMPRD | 3 | MDMPRD | DALORA22 | dalmed01 | dalmed02 | 240 | 10 | 00, 04, 08, 12, 16, 20 | 14 | 2.3333 | Sat Jan 23, 12:00 |
| FLTPRD | 3 | FLTPRD | DALORA22 | dalmed01 | dalmed02 | 240 | 05 | 00, 04, 08, 12, 16, 20 | 7 | 1.1667 | Sun Jan 17, 12:00 |
| OEMREP | 3 | OEMREP | DALORA22 | dalmed01 | dalmed02 | 240 | 15 | 00, 04, 08, 12, 16, 20 | 17 | 2.8333 | Sat Jan 23, 12:00 |
| RMANCAT | 3 | RMANCAT | DALORA22 | dalmed01 | dalmed02 | 240 | 30 | 00, 04, 08, 12, 16, 20 | 4 | 0.6667 | Sat Jan 23, 12:00 |
| Start times on each media server: never less than 5 minutes apart (4.8). Dallas jobs run only in the six hours listed. |   |   |   |   |   |   |   |   |   |   |   |
| Minute past the hour | dalmed01 | dalmed02 | alnmed01 | alnmed02 |   |   |   |   |   |   |   |
| 00 | BRKPRD | ECMPRD | OMSPRD | WMSPRD |   |   |   |   |   |   |   |
| 05 | FLTPRD |   | INVPRD | EDIPRD |   |   |   |   |   |   |   |
| 10 | MDMPRD |   | RTEPRD | PRCPRD |   |   |   |   |   |   |   |
| 15 | OEMREP |   | CUSPRD | ERPFIN |   |   |   |   |   |   |   |
| 20 | TMCPRD |   | EDWPRD | FSQPRD |   |   |   |   |   |   |   |
| 25 | QALPRD |   | HCMPRD | CRMPRD |   |   |   |   |   |   |   |
| 30 | RMANCAT |   | OMSPRD | WMSPRD |   |   |   |   |   |   |   |
| 35 |   |   | INVPRD | EDIPRD |   |   |   |   |   |   |   |
| 40 |   |   | RTEPRD | PRCPRD |   |   |   |   |   |   |   |
| 45 |   |   | CUSPRD | PURPRD |   |   |   |   |   |   |   |
| 50 |   |   |   | TMSPRD |   |   |   |   |   |   |   |
| 55 |   |   |   |   |   |   |   |   |   |   |   |
| Archived log deletion at the Dallas primaries |   |   |   |   |   |   |   |   |   |   |   |
| Today the backup job at the primary also deletes the logs there. When backup moves to Allen nothing would delete them, and the recovery area at the primary would fill. |   |   |   |   |   |   |   |   |   |   |   |
| The driver therefore runs a deletion job at each of the 14 primaries from DALBCTL01. It deletes only logs already on media and applied at the standby (3.5). It uses no media server. |   |   |   |   |   |   |   |   |   |   |   |
| Database | Tier | Primary | Host | Interval, min | Minute of start |   |   |   |   |   |   |
| OMSPRD | 1 | OMSPRD | DALRAC1 | 30 | 12 and 42 |   |   |   |   |   |   |
| WMSPRD | 1 | WMSPRD | DALRAC1 | 30 | 12 and 42 |   |   |   |   |   |   |
| INVPRD | 1 | INVPRD | DALRAC1 | 30 | 17 and 47 |   |   |   |   |   |   |
| RTEPRD | 1 | RTEPRD | DALRAC1 | 30 | 22 and 52 |   |   |   |   |   |   |
| EDIPRD | 1 | EDIPRD | DALRAC1 | 30 | 17 and 47 |   |   |   |   |   |   |
| PRCPRD | 1 | PRCPRD | DALRAC1 | 30 | 22 and 52 |   |   |   |   |   |   |
| CUSPRD | 1 | CUSPRD | DALRAC1 | 30 | 27 and 57 |   |   |   |   |   |   |
| EDWPRD | 2 | EDWPRD | DALRAC2 | 60 | 32 |   |   |   |   |   |   |
| ERPFIN | 2 | ERPFIN | DALRAC2 | 60 | 27 |   |   |   |   |   |   |
| PURPRD | 2 | PURPRD | DALRAC2 | 60 | 57 |   |   |   |   |   |   |
| HCMPRD | 2 | HCMPRD | DALRAC2 | 60 | 37 |   |   |   |   |   |   |
| FSQPRD | 2 | FSQPRD | DALRAC2 | 60 | 32 |   |   |   |   |   |   |
| TMSPRD | 2 | TMSPRD | DALRAC2 | 60 | 02 |   |   |   |   |   |   |
| CRMPRD | 2 | CRMPRD | DALRAC2 | 60 | 37 |   |   |   |   |   |   |

**Sheet: Load check**

| Load check against section 4 of the standard |   |   |   |   |   |
|---|---|---|---|---|---|
| Calculated from the Datafile jobs sheet. Peaks are the highest total of jobs running at the same moment. |   |   |   |   |   |
| Volume by night (4.6) and recovery catalog last (2.2) |   |   |   |   |   |
| Night | Planned volume, GB | Share of week | Limit | Last datafile job ends | RMANCAT starts |
| Saturday | 8905.82 | 0.1902 | 0.2 | 03:45 | 05:30 |
| Sunday | 6422.34 | 0.1371 | 0.2 | 02:05 | 05:30 |
| Monday | 6342.73 | 0.1354 | 0.2 | 03:45 | 05:30 |
| Tuesday | 6128.23 | 0.1309 | 0.2 | 04:30 | 05:30 |
| Wednesday | 6220.01 | 0.1328 | 0.2 | 03:45 | 05:30 |
| Thursday | 6709.33 | 0.1433 | 0.2 | 04:30 | 05:30 |
| Friday | 6103.9 | 0.1303 | 0.2 | 03:45 | 05:30 |
| Week | 46832.4 | 1 |   |   |   |
| Planned volume by media server, GB |   |   |   |   |   |
| Night | dalmed01 | dalmed02 | alnmed01 | alnmed02 |   |
| Saturday | 111.36 | 57.44 | 8090.56 | 646.46 |   |
| Sunday | 111.36 | 2640 | 2285.91 | 1385.07 |   |
| Monday | 111.36 | 57.44 | 4904.92 | 1269.01 |   |
| Tuesday | 111.36 | 57.44 | 1967.21 | 3992.22 |   |
| Wednesday | 111.36 | 57.44 | 3578.6 | 2472.61 |   |
| Thursday | 111.36 | 57.44 | 909.3 | 5631.23 |   |
| Friday | 1605 | 57.44 | 909.3 | 3532.16 |   |
| Week | 2273.16 | 2984.64 | 22645.8 | 18928.8 |   |
| Share of site (4.5, limit 40% to 60%) | 0.4323 | 0.5677 | 0.5447 | 0.4553 |   |
| Peak datafile rate on each media server, MB/s (4.3) |   |   |   |   |   |
| Night | dalmed01 | dalmed02 | alnmed01 | alnmed02 |   |
| Saturday | 70 | 70 | 450 | 215 |   |
| Sunday | 70 | 240 | 300 | 320 |   |
| Monday | 70 | 70 | 400 | 300 |   |
| Tuesday | 70 | 70 | 360 | 400 |   |
| Wednesday | 70 | 70 | 320 | 300 |   |
| Thursday | 70 | 70 | 270 | 450 |   |
| Friday | 360 | 70 | 270 | 320 |   |
| Limit | 400 | 400 | 480 | 480 |   |
| Peak datafile streams on each media server (4.2) |   |   |   |   |   |
| Night | dalmed01 | dalmed02 | alnmed01 | alnmed02 |   |
| Saturday | 2 | 2 | 6 | 5 |   |
| Sunday | 2 | 4 | 6 | 4 |   |
| Monday | 2 | 2 | 5 | 5 |   |
| Tuesday | 2 | 2 | 6 | 5 |   |
| Wednesday | 2 | 2 | 4 | 5 |   |
| Thursday | 2 | 2 | 6 | 6 |   |
| Friday | 6 | 2 | 6 | 4 |   |
| Limit | 12 | 12 | 12 | 12 |   |
| Peak datafile channels on each host (4.1) |   |   |   |   |   |
| Night | ALNRAC1 | ALNORA11 | DALORA21 | DALORA22 |   |
| Saturday | 10 | 8 | 2 | 1 |   |
| Sunday | 10 | 6 | 4 | 1 |   |
| Monday | 6 | 6 | 2 | 1 |   |
| Tuesday | 6 | 6 | 2 | 1 |   |
| Wednesday | 8 | 6 | 2 | 1 |   |
| Thursday | 10 | 7 | 2 | 1 |   |
| Friday | 10 | 6 | 2 | 4 |   |
| Limit | 12 | 8 | 4 | 4 |   |

**Sheet: Changes before start**

| Changes that must be in place before the schedule starts |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Part A is the list required by section 6.3 of the standard. Part B is the change-over of jobs. All dates are after the Change Advisory Board of December 17, 2026. |   |   |   |   |   |   |
| No. | Date | Change | Applies to | Restart | How | Why |
| A. Database changes |   |   |   |   |   |   |
| A1 | Tue, Jan 12, 2027 | Enable block change tracking at the standby | 7 Tier 1 standbys: OMSPRD\_STBY, WMSPRD\_STBY, INVPRD\_STBY, RTEPRD\_STBY, EDIPRD\_STBY, PRCPRD\_STBY, CUSPRD\_STBY | No | At each standby: ALTER DATABASE ENABLE BLOCK CHANGE TRACKING; then check V\$BLOCK\_CHANGE\_TRACKING. Do it after 20:00, when reporting ends. | 3.4. Off on every standby today. Without it each level 1 reads the whole database. Active Data Guard, which this needs, is licensed. |
| A2 | Wed, Jan 13, 2027 | Enable block change tracking at the standby | 7 Tier 2 standbys: EDWPRD\_STBY, ERPFIN\_STBY, PURPRD\_STBY, HCMPRD\_STBY, FSQPRD\_STBY, TMSPRD\_STBY, CRMPRD\_STBY | No | As above. | As above. |
| A3 | Thu, Jan 14, 2027 | Enable block change tracking at the primary | TMCPRD, QALPRD, BRKPRD, MDMPRD, FLTPRD, OEMREP | No | ALTER DATABASE ENABLE BLOCK CHANGE TRACKING; | 3.4. ECMPRD has it already. RMANCAT takes no level 1. |
| A4 | Thu, Jan 14, 2027 | Set the archived log deletion policy | 14 Dallas primaries that have a standby: OMSPRD, WMSPRD, INVPRD, RTEPRD, EDIPRD, PRCPRD, CUSPRD, EDWPRD, ERPFIN, PURPRD, HCMPRD, FSQPRD, TMSPRD, CRMPRD | No | RMAN, with the catalog: CONFIGURE ARCHIVELOG DELETION POLICY TO APPLIED ON ALL STANDBY BACKED UP 1 TIMES TO DEVICE TYPE SBT; | 3.5. |
| A5 | Thu, Jan 14, 2027 | Set the archived log deletion policy | ECMPRD, TMCPRD, QALPRD, MDMPRD, OEMREP, RMANCAT | No | RMAN: CONFIGURE ARCHIVELOG DELETION POLICY TO BACKED UP 1 TIMES TO DEVICE TYPE SBT; | 3.5. |
| A6 | Thu, Jan 14, 2027 | Recommended: set ARCHIVE\_LAG\_TARGET | 14 Dallas primaries that have a standby | No | ALTER SYSTEM SET ARCHIVE\_LAG\_TARGET=1800 (Tier 1) or 3600 (Tier 2) SCOPE=BOTH SID='\*'; or through the broker if it is in use. | A backup at the primary switches the log first. A backup at the standby cannot, so a quiet database could hold redo longer than its 30 or 60 minute interval. |
| A7 | Sun, Jan 17, 2027, in the 04:00 to 10:00 patch window | Change to ARCHIVELOG mode | BRKPRD, FLTPRD | Yes | SHUTDOWN IMMEDIATE; STARTUP MOUNT; ALTER DATABASE ARCHIVELOG; ALTER DATABASE OPEN; Then set the deletion policy as for the other Tier 3 databases, and run cold\_bkp.sh by hand before the window closes. | 3.2, 3.3. An open backup is not possible without it. The next patch window is April 18, 2027. The cold backup gives the first restore point from which archived logs can be applied. The recovery areas are already sized for the logs. |
| A8 | Sat, Jan 23, 2027, by 11:00 | Set the archived log deletion policy | 14 Allen standbys: OMSPRD\_STBY, WMSPRD\_STBY, INVPRD\_STBY, RTEPRD\_STBY, EDIPRD\_STBY, PRCPRD\_STBY, CUSPRD\_STBY, EDWPRD\_STBY, ERPFIN\_STBY, PURPRD\_STBY, HCMPRD\_STBY, FSQPRD\_STBY, TMSPRD\_STBY, CRMPRD\_STBY | No | RMAN at each standby, with the catalog: CONFIGURE ARCHIVELOG DELETION POLICY TO APPLIED ON ALL STANDBY BACKED UP 1 TIMES TO DEVICE TYPE SBT; | 3.5. Must be set before the first archived log job at Allen, which deletes logs after backup (12:00 the same day). Not earlier: the standby would keep its logs until backup starts there. |
| B. Change-over |   |   |   |   |   |   |
| B1 | Mon, Jan 11, 2027 | Prepare the control hosts | DALBCTL01, ALNBCTL01 |   | Install the scripts and the configuration file, not the crontabs. Confirm ORACLE\_HOME in ora\_backup.conf and that the client includes RMAN. Confirm the wallet: ALNBCTL01 needs the 14 standbys and RMANCAT; DALBCTL01 needs all 22 primaries, the 14 standbys and RMANCAT. | 7.1, 7.6. The inventory does not give the client home or the wallet contents. |
| B2 | Thu, Jan 14, 2027 | Prove the driver on one database | EDIPRD |   | Run ARCH at Allen, then PURGE at Dallas, with a one-off configuration file (see README). Confirm that the primary deletes only logs that Allen has backed up and applied. | The driver was tested with stand-ins for RMAN, SQL\*Plus and bkping, not against a database. |
| B3 | Sun, Jan 17, 2027 | Keep the old Sunday level 0 jobs clear of the patch window | dalora01, dalora11 |   | The 04:30 and 07:00 level 0 jobs start inside the window. OMSPRD and WMSPRD, started at midnight, usually run until about 05:45 and 04:25. For this Sunday, start the 04:30 and 07:00 jobs at 10:00 and patch DALRAC1 after the midnight jobs end. EDWPRD usually takes about 12 h 45 min, so leave out its … | The old schedule still protects all databases until January 23. |
| B4 | Sun, Jan 17, 2027, 12:00 | Install both crontabs | DALBCTL01, ALNBCTL01 |   | The "first night" in ora\_backup.conf holds back every job that is not due yet. BRKPRD and FLTPRD archived log jobs start now. | BRKPRD and FLTPRD make archived logs from this day; nothing in the old crontab backs them up. |
| B5 | Nights of Sun, Jan 17 to Fri, Jan 22, 2027 | Take a level 0 baseline in the new slot, one week early | All but EDWPRD and ECMPRD, 19 databases |   | Starts by itself from the new crontab. The old jobs at the primaries go on as before. EDWPRD has its first new level 0 on January 23. ECMPRD keeps the old level 0 of Sunday, January 17. | A level 1 uses change tracking only after a level 0 taken with tracking on. TMCPRD, BRKPRD and FLTPRD have no level 0 today; RMAN would turn their first level 1 into one. It also keeps level 0 backups within 7 days of each other. |
| B6 | Fri, Jan 22, 2027, by 18:00 | Take out the old datafile lines | dalora21 and dalora22, all except ECMPRD lvl1 and RMANCAT full |   | Comment out, including the three cold\_bkp.sh lines. Level 0 of these six databases runs that night from the new crontab. | The last closed backups are on the morning of Friday, January 22. |
| B7 | Sat, Jan 23, 2027, 07:00 to 12:00 | Take out all remaining old lines | dalora01, dalora11, dalora21, dalora22 |   | Datafile lines after 07:00, archived log lines just before 12:00. Must be done before midnight, when the old Sunday level 0 and its holds would start. Keep the old scripts in place for 30 days as the way back. | The new archived log and deletion jobs start at 12:00, the datafile jobs at 20:00. |
| B8 | Sat, Jan 23, 2027, by 19:00 | Check the level 1 starting point | One Tier 1 and one Tier 2 standby |   | With the catalog, LIST BACKUP at the standby should show the January 22 level 1 made at the primary. | If the standby cannot use it, the first level 1 covers every change since the baseline and may run past 21:30. Watch OMSPRD and WMSPRD that evening. |
| B9 | Sat, Jan 23, 2027 | Remove the backup outages from the operations calendar | OMSPRD, WMSPRD, CUSPRD, FLTPRD, BRKPRD, TMCPRD |   | Last hold: Sunday, January 17. First Sunday without one: January 24. | 35.5 hours a week end. |

**Sheet: Level 0 fallback**

| Level 0 jobs: alternate media server and make-up night |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For the on-call DBA. Left: the job if it moves to the alternate media server (standard, 7.4; load limits do not apply, 4.9). Right: where a missed level 0 fits on the next night (7.3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Database | Night | Start | Channels | Planned end | Alternate | Channels on alternate | End on alternate | Windows it would then cross | Next night | Make-up start | Make-up end | Channels | Media server | Share of week that night | On-call note |
| EDWPRD | Saturday | 21:30 | 6 | 03:05 | alnmed02 | 3 | 08:35 | Host reporting from 06:30 and past 07:00 | Sunday | None |   |   |   | 0.2905 | No legal slot. The warehouse load (01:00 to 04:30, Monday to Saturday) leaves 5 h on every night but Saturday, and the job needs 5 h 35 min. The DBA and the warehouse owner decide whether to hold the load. |
| ECMPRD | Sunday | 20:00 | 4 | 23:40 | dalmed01 | 2 | 03:15 | None | Monday | 01:00 | 04:40 | 4 | dalmed02 | 0.1906 |   |
| HCMPRD | Sunday | 23:30 | 4 | 01:05 | alnmed02 | 2 | 02:35 | None | Monday | 03:00 | 04:35 | 4 | alnmed01 | 0.1648 |   |
| PRCPRD | Sunday | 01:15 | 4 | 02:05 | alnmed01 | 2 | 02:50 | None | Monday | 01:00 | 01:50 | 4 | alnmed02 | 0.1512 |   |
| CRMPRD | Monday | 23:30 | 4 | 00:15 | alnmed01 | 2 | 00:55 | None | Tuesday | 20:00 | 20:45 | 4 | alnmed02 | 0.1441 |   |
| OMSPRD | Monday | 23:30 | 5 | 03:00 | alnmed02 | 3 | 05:15 | None | Tuesday | 23:30 | 03:00 | 5 | alnmed01 | 0.2162 | Times and rates fit; the night would be over the 20% limit (4.6). |
| WMSPRD | Tuesday | 23:30 | 5 | 02:30 | alnmed01 | 3 | 04:25 | Labor standards extract | Wednesday | None |   |   |   | 0.2043 | No slot while the PURPRD level 0 runs. Move PURPRD to its own make-up slot (Thursday 22:30), then start WMSPRD at 23:30 on alnmed02. The night is then 16.5% of the week. |
| RTEPRD | Tuesday | 03:15 | 4 | 04:30 | alnmed02 | 2 | 05:40 | None | Wednesday | 03:00 | 04:15 | 4 | alnmed01 | 0.1554 |   |
| INVPRD | Wednesday | 23:30 | 4 | 01:55 | alnmed02 | 2 | 04:15 | Cycle count reconciliation | Thursday | 23:30 | 01:55 | 4 | alnmed01 | 0.1893 |   |
| PURPRD | Wednesday | 23:30 | 4 | 01:35 | alnmed01 | 2 | 03:40 | Automatic replenishment run | Thursday | 22:30 | 00:35 | 4 | alnmed02 | 0.1823 |   |
| CUSPRD | Wednesday | 02:15 | 4 | 02:50 | alnmed02 | 2 | 03:25 | None | Thursday | 20:45 | 21:20 | 4 | alnmed01 | 0.1542 |   |
| ERPFIN | Thursday | 00:45 | 6 | 04:30 | alnmed01 | 3 | 08:10 | Host reporting from 06:30 and past 07:00 | Friday | None |   |   |   | 0.2368 | No slot: the Friday level 0 jobs use the channels of ALNORA11 and media server alnmed02. Some of them have to move first, and the night would be over 20%. |
| QALPRD | Friday | 22:00 | 2 | 22:20 | dalmed02 | 1 | 22:35 | None | Saturday | 20:00 | 20:20 | 2 | dalmed01 | 0.1922 |   |
| FSQPRD | Friday | 23:30 | 4 | 00:55 | alnmed01 | 2 | 02:15 | None | Saturday | 03:15 | 04:40 | 4 | alnmed02 | 0.2159 | Times and rates fit; the night would be over the 20% limit (4.6). |
| BRKPRD | Friday | 00:30 | 2 | 01:40 | dalmed02 | 1 | 02:45 | None | Saturday | 21:30 | 22:40 | 2 | dalmed01 | 0.1987 |   |
| FLTPRD | Friday | 00:30 | 2 | 01:20 | dalmed02 | 1 | 02:05 | None | Saturday | 00:15 | 01:05 | 2 | dalmed01 | 0.1962 |   |
| TMCPRD | Friday | 00:30 | 2 | 01:00 | dalmed02 | 1 | 01:30 | None | Saturday | 20:00 | 20:30 | 2 | dalmed01 | 0.1938 |   |
| EDIPRD | Friday | 01:15 | 4 | 02:20 | alnmed01 | 2 | 03:20 | None | Saturday | 23:30 | 00:35 | 4 | alnmed02 | 0.2092 | Times and rates fit; the night would be over the 20% limit (4.6). |
| MDMPRD | Friday | 02:00 | 2 | 02:55 | dalmed02 | 1 | 03:50 | None | Saturday | 21:00 | 21:55 | 2 | dalmed01 | 0.197 |   |
| OEMREP | Friday | 02:00 | 2 | 02:40 | dalmed02 | 1 | 03:20 | None | Saturday | 20:00 | 20:40 | 2 | dalmed01 | 0.195 |   |
| TMSPRD | Friday | 02:45 | 4 | 03:40 | alnmed01 | 2 | 04:35 | None | Saturday | 03:15 | 04:10 | 4 | alnmed02 | 0.2069 | Times and rates fit; the night would be over the 20% limit (4.6). |
| These figures were worked out when the schedule was issued and do not follow later changes to the Datafile jobs sheet. The level 1 of the same database is left out on a make-up night. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Planning figures**

| Planning figures |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Volumes by section 5.1. Rates from throughput test SBS-2026-118, November 20, 2026. |   |   |   |   |   |   |   |
| Database | Tier | Backed up at (host) | Level 0 volume, GB | Level 1 volume, GB | Level 1 jobs averaged | Source of level 1 volume | Weekly volume, GB |
| OMSPRD | 1 | ALNRAC1 | 4200 | 204.38 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 5426.28 |
| WMSPRD | 1 | ALNRAC1 | 3600 | 254.24 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 5125.44 |
| INVPRD | 1 | ALNRAC1 | 2300 | 142.34 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 3154.04 |
| RTEPRD | 1 | ALNRAC1 | 1150 | 92.09 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 1702.54 |
| EDIPRD | 1 | ALNRAC1 | 980 | 86.45 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 1498.7 |
| PRCPRD | 1 | ALNRAC1 | 760 | 21.39 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 888.34 |
| CUSPRD | 1 | ALNRAC1 | 540 | 28.36 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 710.16 |
| EDWPRD | 2 | ALNORA11 | 7600 | 418.74 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 10112.4 |
| ERPFIN | 2 | ALNORA11 | 5100 | 115.23 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 5791.38 |
| PURPRD | 2 | ALNORA11 | 1900 | 73.85 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 2343.1 |
| HCMPRD | 2 | ALNORA11 | 1400 | 23.39 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 1540.34 |
| FSQPRD | 2 | ALNORA11 | 1250 | 43.37 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 1510.22 |
| TMSPRD | 2 | ALNORA11 | 820 | 34.48 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 1026.88 |
| CRMPRD | 2 | ALNORA11 | 640 | 17.45 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 744.7 |
| ECMPRD | 3 | DALORA21 | 2640 | 57.44 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 2984.64 |
| TMCPRD | 3 | DALORA21 | 180 | 8 |   | AWR estimate, no level 1 history | 228 |
| QALPRD | 3 | DALORA21 | 95 | 1.94 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 106.64 |
| BRKPRD | 3 | DALORA22 | 410 | 9 |   | AWR estimate, no level 1 history | 464 |
| MDMPRD | 3 | DALORA22 | 330 | 11.9 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 401.4 |
| FLTPRD | 3 | DALORA22 | 290 | 6 |   | AWR estimate, no level 1 history | 326 |
| OEMREP | 3 | DALORA22 | 240 | 14.52 | 24 | RMAN history, Nov 8 to Dec 5, 2026 | 327.12 |
| RMANCAT | 3 | DALORA22 | 60 |   |   | None: full backup every night (2.2) | 420 |
| Total |   |   | 36485 |   |   |   | 46832.4 |
| Host | Level 0 MB/s per channel | Level 1 MB/s per channel | Datafile channel limit |   |   |   |   |
| ALNRAC1 | 80 | 45 | 12 |   |   |   |   |
| ALNORA11 | 75 | 40 | 8 |   |   |   |   |
| DALORA21 | 60 | 35 | 4 |   |   |   |   |
| DALORA22 | 60 | 35 | 4 |   |   |   |   |
| Media server | Sustained rate, MB/s | Datafile limit, 80%, MB/s | Datafile stream limit |   |   |   |   |
| dalmed01 | 500 | 400 | 12 |   |   |   |   |
| dalmed02 | 500 | 400 | 12 |   |   |   |   |
| alnmed01 | 600 | 480 | 12 |   |   |   |   |
| alnmed02 | 600 | 480 | 12 |   |   |   |   |
| Level 1 volume is the mean output of jobs that completed, with or without warnings. Three failed jobs are left out (MDMPRD Nov 13, EDIPRD Nov 17, PURPRD Nov 23). |   |   |   |   |   |   |   |
| The RMANCAT full backup is planned at the level 0 rate of DALORA22. |   |   |   |   |   |   |   |
| Planned duration = volume × 1,024 ÷ planned rate, plus 15 percent, rounded up to the next 5 minutes. |   |   |   |   |   |   |   |

**Sheet: Protected windows**

| Protected windows used for the check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From Operations Scheduling, reviewed December 4, 2026. Each window is repeated for every calendar day it touches. Minutes count from Saturday 00:00. |   |   |   |   |   |   |
| Applies to | Scope | Days | Start | End | Reason | Contact |
| ALNRAC1 | Host | Daily | 06:00 | 20:00 | Read-only reporting on the Active Data Guard standbys | Adam Rose |
| ALNRAC1 | Host | Daily | 21:30 | 23:30 | Order cut-off and first wave release, redo peak. Standbys must stay current | Adam Rose |
| ALNORA11 | Host | Daily | 06:30 | 20:00 | Read-only reporting on the Active Data Guard standbys | Adam Rose |
| DALORA21 | Host | Daily | 07:00 | 19:00 | Business hours, primary databases | Adam Rose |
| DALORA22 | Host | Daily | 07:00 | 19:00 | Business hours, primary databases | Adam Rose |
| WMSPRD | Database | Daily | 03:00 | 04:00 | Labor standards extract | Karen Tucker |
| INVPRD | Database | Daily | 04:00 | 05:00 | Cycle count reconciliation | Karen Tucker |
| RTEPRD | Database | Daily | 01:00 | 02:30 | Route build for same-day dispatch | Willie Lucas |
| EDIPRD | Database | Daily | 05:00 | 06:00 | Supplier ASN load | Katherine Parker |
| PRCPRD | Database | Mon-Fri | 00:00 | 01:00 | Contract price publish | Katherine Parker |
| EDWPRD | Database | Mon-Sat | 01:00 | 04:30 | Nightly warehouse load. No load on Sunday | Joan Harrison |
| ERPFIN | Database | Mon-Fri | 22:00 | 00:30 | GL posting and interface batch | Joan Harrison |
| HCMPRD | Database | Tue, Wed | 18:00 | 03:00 | Weekly payroll calculation and confirm | Joan Harrison |
| PURPRD | Database | Daily | 03:00 | 04:30 | Automatic replenishment run | Katherine Parker |
| TMSPRD | Database | Daily | 02:00 | 02:30 | Fuel card and toll import | Willie Lucas |
| ECMPRD | Database | Mon-Sat | 13:00 | 22:00 | Driver check-in, delivery scans loaded | Willie Lucas |
| ECMPRD | Database | Mon-Sat | 22:00 | 01:00 | OCR and indexing batch | Willie Lucas |
| TMCPRD | Database | Daily | 05:00 | 06:30 | Shift change | Joan Harrison |
| TMCPRD | Database | Daily | 13:00 | 14:30 | Shift change | Joan Harrison |
| TMCPRD | Database | Daily | 21:00 | 22:30 | Shift change | Joan Harrison |
| BRKPRD | Database | Daily | 20:00 | 21:30 | Rebate accrual | Joan Harrison |
| FLTPRD | Database | Mon-Sat | 05:00 | 23:00 | Shops open | Willie Lucas |
| FLTPRD | Database | Daily | 23:30 | 00:15 | Parts reorder batch | Willie Lucas |
| MDMPRD | Database | Daily | 20:00 | 21:00 | Item synchronization, outbound | Katherine Parker |
| MDMPRD | Database | Daily | 04:00 | 05:00 | Item synchronization, inbound | Katherine Parker |
| Applies to | Calendar day | Start minute | End minute |   |   |   |
| ALNRAC1 | Fri (week before) | -1080 | -240 |   |   |   |
| ALNRAC1 | Sat | 360 | 1200 |   |   |   |
| ALNRAC1 | Sun | 1800 | 2640 |   |   |   |
| ALNRAC1 | Mon | 3240 | 4080 |   |   |   |
| ALNRAC1 | Tue | 4680 | 5520 |   |   |   |
| ALNRAC1 | Wed | 6120 | 6960 |   |   |   |
| ALNRAC1 | Thu | 7560 | 8400 |   |   |   |
| ALNRAC1 | Fri | 9000 | 9840 |   |   |   |
| ALNRAC1 | Sat (next week) | 10440 | 11280 |   |   |   |
| ALNRAC1 | Sun (next week) | 11880 | 12720 |   |   |   |
| ALNRAC1 | Fri (week before) | -150 | -30 |   |   |   |
| ALNRAC1 | Sat | 1290 | 1410 |   |   |   |
| ALNRAC1 | Sun | 2730 | 2850 |   |   |   |
| ALNRAC1 | Mon | 4170 | 4290 |   |   |   |
| ALNRAC1 | Tue | 5610 | 5730 |   |   |   |
| ALNRAC1 | Wed | 7050 | 7170 |   |   |   |
| ALNRAC1 | Thu | 8490 | 8610 |   |   |   |
| ALNRAC1 | Fri | 9930 | 10050 |   |   |   |
| ALNRAC1 | Sat (next week) | 11370 | 11490 |   |   |   |
| ALNRAC1 | Sun (next week) | 12810 | 12930 |   |   |   |
| ALNORA11 | Fri (week before) | -1050 | -240 |   |   |   |
| ALNORA11 | Sat | 390 | 1200 |   |   |   |
| ALNORA11 | Sun | 1830 | 2640 |   |   |   |
| ALNORA11 | Mon | 3270 | 4080 |   |   |   |
| ALNORA11 | Tue | 4710 | 5520 |   |   |   |
| ALNORA11 | Wed | 6150 | 6960 |   |   |   |
| ALNORA11 | Thu | 7590 | 8400 |   |   |   |
| ALNORA11 | Fri | 9030 | 9840 |   |   |   |
| ALNORA11 | Sat (next week) | 10470 | 11280 |   |   |   |
| ALNORA11 | Sun (next week) | 11910 | 12720 |   |   |   |
| DALORA21 | Fri (week before) | -1020 | -300 |   |   |   |

… (195 more rows in the original file)

## oracle\_backup\_scripts\_2027-01-23.zip

[Open the file](output/oracle_backup_scripts_2027-01-23.zip) · ZIP archive, 12 KB

```
oracle_backup_2027-01-23/scripts/ora_backup.sh  (10,683 bytes)
oracle_backup_2027-01-23/scripts/lvl0.rcv  (412 bytes)
oracle_backup_2027-01-23/scripts/purge.rcv  (342 bytes)
oracle_backup_2027-01-23/scripts/full.rcv  (291 bytes)
oracle_backup_2027-01-23/scripts/lvl1.rcv  (324 bytes)
oracle_backup_2027-01-23/scripts/arch.rcv  (400 bytes)
oracle_backup_2027-01-23/crontabs/alnbctl01.crontab  (3,062 bytes)
oracle_backup_2027-01-23/crontabs/dalbctl01.crontab  (2,720 bytes)
oracle_backup_2027-01-23/README.txt  (3,793 bytes)
oracle_backup_2027-01-23/conf/ora_backup.conf  (6,262 bytes)
```
