# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBA-STD-014\_Oracle\_Backup\_and\_Recovery\_r6.docx

[Open the file](inputs/DBA-STD-014_Oracle_Backup_and_Recovery_r6.docx) · Word document, 40 KB

**Oracle Backup and Recovery Standard**

| **Document** | **Revision** | **Effective**     | **Owner**                                    |
|--------------|--------------|-------------------|----------------------------------------------|
| DBA-STD-014  | 6.0          | November 30, 2026 | Noah Kealoha, Director, Database Engineering |

#### 1. Scope

**1.1** This standard covers every production Oracle database at the Dallas and Allen data centers. Revision 6.0 applies to schedules put into service after its effective date. Schedules already running stay as they are until replaced.

**1.2** A backup night is named for the evening it starts. Saturday night runs from 20:00 on Saturday to 07:00 on Sunday. All datafile jobs, and the recovery catalog job, fall inside that period.

#### 2. What is backed up, and how often

| **Job**               | **Tier 1**        | **Tier 2**        | **Tier 3**        |
|-----------------------|-------------------|-------------------|-------------------|
| Level 0               | Once every 7 days | Once every 7 days | Once every 7 days |
| Level 1, differential | Every other night | Every other night | Every other night |
| Archived logs         | Every 30 minutes  | Every 60 minutes  | Every 4 hours     |
| Recovery window       | 35 days           | 35 days           | 21 days           |

**2.1** “Every other night” means each of the six nights on which the database has no level 0.

**2.2** The recovery catalog database, RMANCAT, has a full backup every night. It starts after the last datafile job of the night, at both sites, has ended.

**2.3** Control file and server parameter file are included with every level 0 and level 1.

#### 3. Where and how backups run

**3.1** A database with a physical standby is backed up at the standby, datafiles and archived logs alike. A database without one is backed up at its primary, open and in use.

**3.2** No database is shut down, restricted or made read-only for a backup. Every production database runs in ARCHIVELOG mode.

**3.3** Any change that needs a restart, including a change of log mode, is made in a scheduled patch window.

**3.4** Block change tracking is enabled wherever level 1 backups are taken. Tracking on a standby is enabled on the standby itself.

**3.5** Archived logs are deleted from disk only after one backup to media and, where there is a standby, after they have been applied there.

#### 4. Load limits

**4.1** Datafile jobs stay within the channel limit of the host they run on. Limits are in the database inventory.

**4.2** A media server accepts 16 streams. Four are kept for archived logs, which leaves 12 for datafile jobs. One channel uses one stream.

**4.3** The combined planned rate of the datafile jobs running on a media server at any moment does not exceed 80 percent of its measured sustained rate. Archived log traffic is covered by the remaining 20 percent.

**4.4** Each job writes to one media server, at the same site as the database instance being backed up.

**4.5** Over a week, each of the two media servers at a site takes between 40 and 60 percent of the planned datafile volume for that site.

**4.6** No backup night carries more than 20 percent of the planned weekly datafile volume for both sites together. RMANCAT counts in that volume.

**4.7** No datafile job runs inside a protected window that applies to it.

**4.8** An archived log job uses one channel. On any one media server, archived log jobs start at least 5 minutes apart.

**4.9** The limits in this section apply to normal running, and not to a job moved under 7.4.

#### 5. Planning figures

**5.1** Level 0 volume is the used size in the current inventory. Level 1 volume is the mean output of the database’s completed level 1 jobs over the latest four weeks, including jobs completed with warnings. Where there is no level 1 history, the AWR estimate in the inventory is used.

**5.2** Planned rate is the number of channels multiplied by the per-channel rate in the latest throughput test.

**5.3** Planned duration is volume (1 GB = 1,024 MB) divided by planned rate, plus 15 percent, rounded up to the next 5 minutes.

#### 6. The schedule record

**6.1** The schedule is kept as a workbook. For each datafile job it gives the night, database, level, instance backed up, media server, alternate media server, channels, start, planned duration and planned end. For each archived log job it gives the instance, media server, alternate, interval and minute of start.

**6.2** It also shows planned volume by night and by media server, and the peak rate and stream count on each media server each night, against the limits in section 4.

**6.3** The workbook lists any database changes that must be in place before the schedule starts, with the date each is to be made.

#### 7. Driver and command files

**7.1** One shell driver runs every job from the crontab of the backup control host at the site. Database, level, connection, media servers and channels come from a configuration file, so that a change of schedule does not need a change of code.

**7.2** Before starting RMAN the driver confirms that the target is open or mounted in the expected role, that no other datafile job for that database is running and, at a standby, that apply lag is 15 minutes or less. It retries for up to 30 minutes.

**7.3** If a standby still cannot be used, the driver does not turn to the primary. It ends with code 20 and the on-call DBA decides. A missed level 0 is made up the next night.

**7.4** If the assigned media server does not answer, the driver uses the alternate with half the channels, rounded up.

**7.5** Exit codes: 0 success, 10 RMAN error, 20 source not usable, 30 no media server usable. Each run writes its own log under /u01/app/oracle/backup/logs.

**7.6** Connections use the wallet. No password appears in a script, a configuration file or a crontab.

**7.7** Backup tags are DBNAME_L0_YYYYMMDD, DBNAME_L1_YYYYMMDD, DBNAME_ARCH_YYYYMMDDHH24MI and RMANCAT_FULL_YYYYMMDD.

#### 8. Revision history

| **Revision** | **Date**          | **Change**                                                                                   |
|--------------|-------------------|----------------------------------------------------------------------------------------------|
| 4.2          | March 14, 2022    | Recovery window for Tier 1 raised to 35 days.                                                |
| 5.0          | July 8, 2024      | Allen standbys added for Tier 1 and Tier 2.                                                  |
| 5.1          | February 3, 2025  | Wallet connections required.                                                                 |
| 6.0          | November 30, 2026 | Backups moved to standbys. Cold backups ended. Load limits added for the four media servers. |

## SBS-2026-118\_backup\_throughput\_test.pdf

[Open the file](inputs/SBS-2026-118_backup_throughput_test.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Backup throughput test, November 2026
Caprock Foodservice Company, Storage and Backup Services. Prepared by Tuan Rahman, November 20,
2026. Reference SBS-2026-118.
Purpose and method
The test measured how fast each backup source can feed RMAN channels, and how much each media
server can take in over a sustained period. Allen runs were made on November 17 and 18 between 20:00 and
21:30. Dallas runs were made on November 18 and 19 between 02:30 and 04:00. Block change tracking was
turned on for the level 1 runs where it was off, then returned to its earlier setting. Pieces went to a test pool
without a catalog connection and have been expired, so these runs do not appear in the RMAN job history.
RMAN compression was off, as in production.
Source runs
Run
Instance backed up
Database
Level
Channels
Media server
MB/s total
MB/s per channel
S01
ALNRAC1
WMSPRD
0
2
alnmed02
163
81.5
S02
ALNRAC1
WMSPRD
0
4
alnmed01
320
79.9
S03
ALNRAC1
WMSPRD
0
6
alnmed02
481
80.1
S04
ALNRAC1
OMSPRD
1
2
alnmed01
92
46.1
S05
ALNRAC1
WMSPRD
1
4
alnmed02
179
44.7
S06
ALNRAC1
WMSPRD
1
6
alnmed01
271
45.1
S07
ALNORA11
EDWPRD
0
2
alnmed02
153
76.5
S08
ALNORA11
ERPFIN
0
4
alnmed01
300
75.1
S09
ALNORA11
ERPFIN
0
6
alnmed02
449
74.9
S10
ALNORA11
EDWPRD
1
2
alnmed01
82
40.8
S11
ALNORA11
ERPFIN
1
4
alnmed02
159
39.7
S12
ALNORA11
ERPFIN
1
6
alnmed01
240
40.0
S13
DALORA21
ECMPRD
0
2
dalmed02
122
61.0
S14
DALORA21
ECMPRD
0
4
dalmed01
241
60.3
S15
DALORA21
ECMPRD
1
2
dalmed02
72
35.9
S16
DALORA21
ECMPRD
1
4
dalmed01
141
35.2
S17
DALORA22
OEMREP
0
2
dalmed02
122
61.2
S18
DALORA22
OEMREP
0
4
dalmed01
240
60.0
S19
DALORA22
MDMPRD
1
2
dalmed02
71
35.5
S20
DALORA22
OEMREP
1
4
dalmed01
139
34.7
The rate per channel held steady at up to 6 channels in one job. With two jobs running together it also held up
to the host channel limits in the database inventory. Level 1 figures are megabytes of changed blocks, with
tracking on. Apply lag on the standbys stayed under 2 minutes in every run.

--- page 2 of 2 ---
Media server runs
Media server
Streams
MB/s at 30 min
MB/s at 60 min
Sustained MB/s
dalmed01
8
478
466
dalmed01
12
510
502
dalmed01
16
505
500
500
dalmed02
8
473
464
dalmed02
12
506
500
dalmed02
16
509
502
500
alnmed01
8
569
558
alnmed01
12
610
601
alnmed01
16
606
599
600
alnmed02
8
566
560
alnmed02
12
612
599
alnmed02
16
604
599
600
Rates for planning
Instance backed up
Level 0, MB/s per channel
Level 1, MB/s per channel
ALNRAC1
80
45
ALNORA11
75
40
DALORA21
60
35
DALORA22
60
35
Media server
Measured sustained rate, MB/s
dalmed01
500
dalmed02
500
alnmed01
600
alnmed02
600
The level 1 rate applies to the volume of changed blocks. Sustained rate is the rate before any planning
reserve.
```

## current\_crontabs\_and\_scripts.txt

[Open the file](inputs/current_crontabs_and_scripts.txt) · text, 10 KB

```
# Collected 2026-12-07 09:12 CST by nkealoha from dalora01, dalora11, dalora21, dalora22
# Live copies: /u01/app/oracle/backup/scripts on each host


##############################################################################
# crontab -l  (oracle@dalora01)
##############################################################################
# min hr dom mon dow
# level 0 early Sunday, level 1 Sunday to Friday evenings
0 0 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh OMSPRD lvl0
0 0 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh WMSPRD lvl0
0 0 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh CUSPRD lvl0
30 4 * * 0     /u01/app/oracle/backup/scripts/run_rman.sh INVPRD lvl0
30 4 * * 0     /u01/app/oracle/backup/scripts/run_rman.sh RTEPRD lvl0
30 4 * * 0     /u01/app/oracle/backup/scripts/run_rman.sh EDIPRD lvl0
30 4 * * 0     /u01/app/oracle/backup/scripts/run_rman.sh PRCPRD lvl0
0 22 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh OMSPRD lvl1
0 22 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh WMSPRD lvl1
0 22 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh INVPRD lvl1
0 22 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh RTEPRD lvl1
0 22 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh EDIPRD lvl1
0 22 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh PRCPRD lvl1
0 22 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh CUSPRD lvl1
0,30 * * * *   /u01/app/oracle/backup/scripts/run_rman.sh OMSPRD arch
0,30 * * * *   /u01/app/oracle/backup/scripts/run_rman.sh WMSPRD arch
0,30 * * * *   /u01/app/oracle/backup/scripts/run_rman.sh INVPRD arch
0,30 * * * *   /u01/app/oracle/backup/scripts/run_rman.sh RTEPRD arch
0,30 * * * *   /u01/app/oracle/backup/scripts/run_rman.sh EDIPRD arch
0,30 * * * *   /u01/app/oracle/backup/scripts/run_rman.sh PRCPRD arch
0,30 * * * *   /u01/app/oracle/backup/scripts/run_rman.sh CUSPRD arch

##############################################################################
# crontab -l  (oracle@dalora11)
##############################################################################
0 7 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh EDWPRD lvl0
0 7 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh ERPFIN lvl0
0 7 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh PURPRD lvl0
0 7 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh HCMPRD lvl0
0 7 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh FSQPRD lvl0
0 7 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh TMSPRD lvl0
0 7 * * 0      /u01/app/oracle/backup/scripts/run_rman.sh CRMPRD lvl0
0 23 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh EDWPRD lvl1
0 23 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh ERPFIN lvl1
0 23 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh PURPRD lvl1
0 23 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh HCMPRD lvl1
0 23 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh FSQPRD lvl1
0 23 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh TMSPRD lvl1
0 23 * * 0-5   /u01/app/oracle/backup/scripts/run_rman.sh CRMPRD lvl1
0 * * * *      /u01/app/oracle/backup/scripts/run_rman.sh EDWPRD arch
0 * * * *      /u01/app/oracle/backup/scripts/run_rman.sh ERPFIN arch
0 * * * *      /u01/app/oracle/backup/scripts/run_rman.sh PURPRD arch
0 * * * *      /u01/app/oracle/backup/scripts/run_rman.sh HCMPRD arch
0 * * * *      /u01/app/oracle/backup/scripts/run_rman.sh FSQPRD arch
0 * * * *      /u01/app/oracle/backup/scripts/run_rman.sh TMSPRD arch
0 * * * *      /u01/app/oracle/backup/scripts/run_rman.sh CRMPRD arch

##############################################################################
# crontab -l  (oracle@dalora21)
##############################################################################
0 14 * * 0     /u01/app/oracle/backup/scripts/run_rman.sh ECMPRD lvl0
30 14 * * 0    /u01/app/oracle/backup/scripts/run_rman.sh QALPRD lvl0
0 1 * * 1-6    /u01/app/oracle/backup/scripts/run_rman.sh ECMPRD lvl1
0 1 * * 1-6    /u01/app/oracle/backup/scripts/run_rman.sh QALPRD lvl1
0 */4 * * *    /u01/app/oracle/backup/scripts/run_rman.sh ECMPRD arch
0 */4 * * *    /u01/app/oracle/backup/scripts/run_rman.sh QALPRD arch
0 */4 * * *    /u01/app/oracle/backup/scripts/run_rman.sh TMCPRD arch
# time clocks, closed backup per vendor guide 2014
15 3 * * *     /u01/app/oracle/backup/scripts/cold_bkp.sh TMCPRD 2

##############################################################################
# crontab -l  (oracle@dalora22)
##############################################################################
30 14 * * 0    /u01/app/oracle/backup/scripts/run_rman.sh MDMPRD lvl0
30 14 * * 0    /u01/app/oracle/backup/scripts/run_rman.sh OEMREP lvl0
0 1 * * 1-6    /u01/app/oracle/backup/scripts/run_rman.sh MDMPRD lvl1
0 1 * * 1-6    /u01/app/oracle/backup/scripts/run_rman.sh OEMREP lvl1
0 */4 * * *    /u01/app/oracle/backup/scripts/run_rman.sh MDMPRD arch
0 */4 * * *    /u01/app/oracle/backup/scripts/run_rman.sh OEMREP arch
0 */4 * * *    /u01/app/oracle/backup/scripts/run_rman.sh RMANCAT arch
# NOARCHIVELOG, must be closed
30 0 * * *     /u01/app/oracle/backup/scripts/cold_bkp.sh FLTPRD 4
0 2 * * *      /u01/app/oracle/backup/scripts/cold_bkp.sh BRKPRD 4
# catalog last
15 6 * * *     /u01/app/oracle/backup/scripts/run_rman.sh RMANCAT full

##############################################################################
# /u01/app/oracle/backup/scripts/run_rman.sh
##############################################################################
#!/bin/bash
# run_rman.sh <DB> <lvl0|lvl1|arch|full>
# 2019-08-22 nk  first version for 19c
# 2025-02-03 nk  wallet connections
DB=$1; JOB=$2
export ORAENV_ASK=NO ORACLE_SID=$DB
. /usr/local/bin/oraenv >/dev/null
export TNS_ADMIN=/u01/app/oracle/wallet
export NLS_DATE_FORMAT='YYYY-MM-DD HH24:MI:SS'
TS=$(date +%Y%m%d_%H%M)
LOG=/u01/app/oracle/backup/logs/${DB}_${JOB}_${TS}.log
CAT="catalog /@RMANCAT"
[ "$DB" = "RMANCAT" ] && CAT="nocatalog"
rman target /@${DB} $CAT cmdfile="/u01/app/oracle/backup/scripts/${JOB}.rcv" \
     using "$DB" "$(date +%Y%m%d)" "$(date +%Y%m%d%H%M)" log="$LOG"
RC=$?
[ $RC -ne 0 ] && mailx -s "RMAN $JOB failed on $DB rc=$RC" dba-oncall@caprockfoodservice.com < "$LOG"
exit $RC

##############################################################################
# /u01/app/oracle/backup/scripts/lvl0.rcv
##############################################################################
run {
  allocate channel c1 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  allocate channel c2 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  allocate channel c3 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  allocate channel c4 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  backup incremental level 0 section size 64g tag '&1._L0_&2'
    format '%d_%T_%U' database include current controlfile;
  backup spfile tag '&1._L0_&2' format '%d_%T_%U';
}

##############################################################################
# /u01/app/oracle/backup/scripts/lvl1.rcv
##############################################################################
run {
  allocate channel c1 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  allocate channel c2 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  allocate channel c3 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  allocate channel c4 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  backup incremental level 1 tag '&1._L1_&2'
    format '%d_%T_%U' database include current controlfile;
  backup spfile tag '&1._L1_&2' format '%d_%T_%U';
}

##############################################################################
# /u01/app/oracle/backup/scripts/arch.rcv
##############################################################################
run {
  allocate channel c1 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  backup archivelog all not backed up 1 times tag '&1._ARCH_&3'
    format '%d_%T_%U';
  delete noprompt archivelog all backed up 1 times to device type sbt;
}

##############################################################################
# /u01/app/oracle/backup/scripts/full.rcv
##############################################################################
run {
  allocate channel c1 device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';
  backup full tag '&1._FULL_&2' format '%d_%T_%U' database include current controlfile;
  backup spfile tag '&1._FULL_&2' format '%d_%T_%U';
}

##############################################################################
# /u01/app/oracle/backup/scripts/cold_bkp.sh
##############################################################################
#!/bin/bash
# cold_bkp.sh <DB> <channels>
# 2014-05-19 original. 2019-08-22 nk moved to RMAN
DB=$1; NCH=$2
export ORAENV_ASK=NO ORACLE_SID=$DB
. /usr/local/bin/oraenv >/dev/null
export TNS_ADMIN=/u01/app/oracle/wallet
LOG=/u01/app/oracle/backup/logs/${DB}_cold_$(date +%Y%m%d_%H%M).log
CHAN=""
for i in $(seq 1 $NCH); do
  CHAN="$CHAN allocate channel c$i device type sbt parms 'SBT_LIBRARY=/opt/bkagent/lib/libobk.so,ENV=(BK_MEDIA_SERVER=dalmed01,BK_POOL=ORA_PROD)';"
done
rman target / catalog /@RMANCAT log="$LOG" <<EOF
shutdown immediate;
startup mount;
run {
$CHAN
backup full tag '${DB}_COLD_$(date +%Y%m%d)' format '%d_%T_%U' database include current controlfile;
}
alter database open;
EOF
exit $?

##############################################################################
# media server check, bkagent 8.4 on every database and control host
##############################################################################
# /opt/bkagent/bin/bkping -s <media_server> -t 10
#   returns 0 when the media server answers and is taking jobs, 1 otherwise
```

## ora\_database\_inventory\_2026-12.xlsx

[Open the file](inputs/ora_database_inventory_2026-12.xlsx) · Excel workbook, 11 KB

**Sheet: Databases**

| Oracle production database inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Caprock Foodservice Company, Database Engineering. Figures as of December 5, 2026. All databases are Oracle Database 19c Enterprise Edition (19.25). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Database | Application | Business owner | Tier | Used GB | Largest datafile GB | Daily change GB, AWR estimate (cold-backed only) | Archived log GB/day | Log mode | Primary host | Primary alias | Standby host | Standby alias | Redo transport | BCT on primary | BCT on standby |
| OMSPRD | Order management | Karen Tucker | 1 | 4200 | 410 |   | 310 | ARCHIVELOG | DALRAC1 | OMSPRD | ALNRAC1 | OMSPRD\_STBY | SYNC | Y | N |
| WMSPRD | Warehouse management | Karen Tucker | 1 | 3600 | 380 |   | 395 | ARCHIVELOG | DALRAC1 | WMSPRD | ALNRAC1 | WMSPRD\_STBY | SYNC | Y | N |
| INVPRD | Inventory and slotting | Karen Tucker | 1 | 2300 | 256 |   | 170 | ARCHIVELOG | DALRAC1 | INVPRD | ALNRAC1 | INVPRD\_STBY | SYNC | Y | N |
| RTEPRD | Route building and dispatch | Willie Lucas | 1 | 1150 | 128 |   | 120 | ARCHIVELOG | DALRAC1 | RTEPRD | ALNRAC1 | RTEPRD\_STBY | SYNC | Y | N |
| EDIPRD | EDI and supplier gateway | Katherine Parker | 1 | 980 | 128 |   | 104 | ARCHIVELOG | DALRAC1 | EDIPRD | ALNRAC1 | EDIPRD\_STBY | SYNC | Y | N |
| PRCPRD | Contract pricing | Katherine Parker | 1 | 760 | 96 |   | 31 | ARCHIVELOG | DALRAC1 | PRCPRD | ALNRAC1 | PRCPRD\_STBY | SYNC | Y | N |
| CUSPRD | Customer ordering portal | Karen Tucker | 1 | 540 | 64 |   | 46 | ARCHIVELOG | DALRAC1 | CUSPRD | ALNRAC1 | CUSPRD\_STBY | SYNC | Y | N |
| EDWPRD | Enterprise data warehouse | Joan Harrison | 2 | 7600 | 2150 |   | 520 | ARCHIVELOG | DALRAC2 | EDWPRD | ALNORA11 | EDWPRD\_STBY | ASYNC | Y | N |
| ERPFIN | General ledger, AP, AR | Joan Harrison | 2 | 5100 | 512 |   | 140 | ARCHIVELOG | DALRAC2 | ERPFIN | ALNORA11 | ERPFIN\_STBY | ASYNC | Y | N |
| PURPRD | Purchasing and replenishment | Katherine Parker | 2 | 1900 | 256 |   | 82 | ARCHIVELOG | DALRAC2 | PURPRD | ALNORA11 | PURPRD\_STBY | ASYNC | Y | N |
| HCMPRD | HR and payroll | Joan Harrison | 2 | 1400 | 180 |   | 29 | ARCHIVELOG | DALRAC2 | HCMPRD | ALNORA11 | HCMPRD\_STBY | ASYNC | N | N |
| FSQPRD | Food safety and lot trace | Katherine Parker | 2 | 1250 | 128 |   | 51 | ARCHIVELOG | DALRAC2 | FSQPRD | ALNORA11 | FSQPRD\_STBY | ASYNC | Y | N |
| TMSPRD | Transportation and freight settlement | Willie Lucas | 2 | 820 | 128 |   | 40 | ARCHIVELOG | DALRAC2 | TMSPRD | ALNORA11 | TMSPRD\_STBY | ASYNC | Y | N |
| CRMPRD | Sales and account management | Karen Tucker | 2 | 640 | 64 |   | 21 | ARCHIVELOG | DALRAC2 | CRMPRD | ALNORA11 | CRMPRD\_STBY | ASYNC | Y | N |
| ECMPRD | Proof-of-delivery and invoice images | Willie Lucas | 3 | 2640 | 512 |   | 66 | ARCHIVELOG | DALORA21 | ECMPRD | None |   |   | Y |   |
| TMCPRD | Time clock collection | Joan Harrison | 3 | 180 | 32 | 8 | 9 | ARCHIVELOG | DALORA21 | TMCPRD | None |   |   | N |   |
| QALPRD | QA laboratory results | Katherine Parker | 3 | 95 | 32 |   | 3 | ARCHIVELOG | DALORA21 | QALPRD | None |   |   | N |   |
| BRKPRD | Broker commissions and rebates | Joan Harrison | 3 | 410 | 32 | 9 | 10 | NOARCHIVELOG | DALORA22 | BRKPRD | None |   |   | N |   |
| MDMPRD | Item and vendor master | Katherine Parker | 3 | 330 | 64 |   | 14 | ARCHIVELOG | DALORA22 | MDMPRD | None |   |   | N |   |
| FLTPRD | Fleet maintenance shops | Willie Lucas | 3 | 290 | 32 | 6 | 7 | NOARCHIVELOG | DALORA22 | FLTPRD | None |   |   | N |   |
| OEMREP | Enterprise Manager repository | Noah Kealoha | 3 | 240 | 32 |   | 17 | ARCHIVELOG | DALORA22 | OEMREP | None |   |   | N |   |
| RMANCAT | RMAN recovery catalog | Noah Kealoha | 3 | 60 | 16 |   | 4 | ARCHIVELOG | DALORA22 | RMANCAT | None |   |   | N |   |
| BRKPRD and FLTPRD: archived log figure is an estimate from redo volume. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BCT = block change tracking. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Hosts**

| Database hosts and clusters |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Channel limit is the most RMAN datafile channels that may run on the host or cluster at one time, all databases together. |   |   |   |   |   |   |
| Host | Site | Type | Role | Active Data Guard licensed | Datafile channel limit | Notes |
| DALRAC1 | Dallas | 3-node RAC (dalora01-03) | Primary, Tier 1 | n/a |   | Standby available for every database |
| DALRAC2 | Dallas | 2-node RAC (dalora11-12) | Primary, Tier 2 | n/a |   | Standby available for every database |
| DALORA21 | Dallas | Single server | Primary, Tier 3 | n/a | 4 |   |
| DALORA22 | Dallas | Single server | Primary, Tier 3 | n/a | 4 |   |
| ALNRAC1 | Allen | 2-node RAC (alnora01-02) | Physical standby, Tier 1 | Yes | 12 | The standby alias connects through a service that spreads channels over both nodes |
| ALNORA11 | Allen | Single server | Physical standby, Tier 2 | Yes | 8 |   |
| DALBCTL01 | Dallas | Linux VM | Backup control host | n/a |   | Crontab for Dallas jobs. Oracle 19c client, wallet installed |
| ALNBCTL01 | Allen | Linux VM | Backup control host | n/a |   | Crontab for Allen jobs. Oracle 19c client, wallet installed |

**Sheet: Media servers**

| Backup media servers |   |   |   |   |
|---|---|---|---|---|
| All four are dedicated to Oracle backup. Image copies between sites are made by the appliance and are not part of the job schedule. |   |   |   |   |
| Media server | Site | Stream limit | In service | Production use today |
| dalmed01 | Dallas | 16 | May 2021 | All Oracle backups |
| dalmed02 | Dallas | 16 | September 2026 | None yet |
| alnmed01 | Allen | 16 | October 2026 | None yet |
| alnmed02 | Allen | 16 | October 2026 | None yet |

## protected\_windows\_2026-12.xlsx

[Open the file](inputs/protected_windows_2026-12.xlsx) · Excel workbook, 8 KB

**Sheet: Protected windows**

| Protected windows for datafile backups |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Operations Scheduling, A. Rose. Reviewed December 4, 2026. Central time. Days are the calendar day on which the window begins. |   |   |   |   |   |   |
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
| A host window covers every database on that host. A database window covers that database at the place where it is backed up. |   |   |   |   |   |   |
| Databases not listed have no window of their own: OMSPRD, CUSPRD, FSQPRD, CRMPRD, QALPRD, OEMREP, RMANCAT. |   |   |   |   |   |   |
| Archived log backups may run at any time. |   |   |   |   |   |   |
| Next patch window, all Dallas and Allen databases: Sunday, January 17, 2027, 04:00 to 10:00. The following one is April 18, 2027. |   |   |   |   |   |   |

**Sheet: Backup outages today**

| Application outages taken for backups |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Standing entries on the operations calendar, December 2026 |   |   |   |   |   |   |
| Database | Application | Days | Start | End | Hours per week | What happens |
| OMSPRD | Order management | Sunday | 00:00 | 06:00 | 6 | Read-only hold while level 0 runs on DALRAC1 |
| WMSPRD | Warehouse management | Sunday | 00:00 | 06:00 | 6 | Wave release held while level 0 runs on DALRAC1 |
| CUSPRD | Customer ordering portal | Sunday | 00:00 | 06:00 | 6 | Maintenance page while level 0 runs on DALRAC1 |
| FLTPRD | Fleet maintenance shops | Daily | 00:30 | 01:15 | 5.25 | Database shut down, cold backup |
| BRKPRD | Broker commissions and rebates | Daily | 02:00 | 03:00 | 7 | Database shut down, cold backup |
| TMCPRD | Time clock collection | Daily | 03:15 | 04:00 | 5.25 | Database shut down, cold backup. Clocks buffer punches and upload afterward |
| Total |   |   |   |   | 35.5 |   |

## rman\_job\_history\_2026-11-08\_to\_2026-12-05.csv

[Open the file](inputs/rman_job_history_2026-11-08_to_2026-12-05.csv) · CSV table, 70 KB

| SESSION\_KEY | DB\_NAME | HOST | INPUT\_TYPE | INCR\_LEVEL | BACKUP\_MODE | CHANNELS | START\_TIME | END\_TIME | ELAPSED\_MIN | INPUT\_GB | OUTPUT\_GB | MEDIA\_SERVER | STATUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418252 | WMSPRD | dalora02 | DB INCR | 0 | HOT | 4 | 2026-11-08 00:00:12 | 2026-11-08 04:23:37 | 263.4 | 3559.6 | 3559.6 | dalmed01 | COMPLETED |
| 418266 | OMSPRD | dalora01 | DB INCR | 0 | HOT | 4 | 2026-11-08 00:00:20 | 2026-11-08 05:43:32 | 343.2 | 4152.0 | 4152.0 | dalmed01 | COMPLETED |
| 418289 | CUSPRD | dalora01 | DB INCR | 0 | HOT | 4 | 2026-11-08 00:00:39 | 2026-11-08 00:48:28 | 47.8 | 533.8 | 533.8 | dalmed01 | COMPLETED |
| 418315 | FLTPRD | dalora22 | DB FULL |   | COLD | 4 | 2026-11-08 00:33:36 | 2026-11-08 00:54:59 | 21.4 | 286.1 | 286.1 | dalmed01 | COMPLETED |
| 418330 | BRKPRD | dalora22 | DB FULL |   | COLD | 4 | 2026-11-08 02:03:29 | 2026-11-08 02:33:25 | 29.9 | 404.5 | 404.5 | dalmed01 | COMPLETED |
| 418342 | TMCPRD | dalora21 | DB FULL |   | COLD | 2 | 2026-11-08 03:18:31 | 2026-11-08 03:44:37 | 26.1 | 177.6 | 177.6 | dalmed01 | COMPLETED |
| 418356 | EDIPRD | dalora03 | DB INCR | 0 | HOT | 4 | 2026-11-08 04:30:07 | 2026-11-08 06:33:47 | 123.7 | 968.9 | 968.9 | dalmed01 | COMPLETED |
| 418377 | INVPRD | dalora02 | DB INCR | 0 | HOT | 4 | 2026-11-08 04:30:15 | 2026-11-08 10:29:10 | 358.9 | 2274.4 | 2274.4 | dalmed01 | COMPLETED |
| 418381 | RTEPRD | dalora01 | DB INCR | 0 | HOT | 4 | 2026-11-08 04:30:24 | 2026-11-08 06:46:26 | 136.0 | 1136.9 | 1136.9 | dalmed01 | COMPLETED |
| 418398 | PRCPRD | dalora01 | DB INCR | 0 | HOT | 4 | 2026-11-08 04:30:36 | 2026-11-08 06:14:53 | 104.3 | 751.2 | 751.2 | dalmed01 | COMPLETED |
| 418411 | RMANCAT | dalora22 | DB FULL |   | HOT | 1 | 2026-11-08 06:15:39 | 2026-11-08 06:26:02 | 10.4 | 59.3 | 59.3 | dalmed01 | COMPLETED |
| 418436 | EDWPRD | dalora11 | DB INCR | 0 | HOT | 4 | 2026-11-08 07:00:12 | 2026-11-08 19:47:11 | 767.0 | 7514.9 | 7514.9 | dalmed01 | COMPLETED |
| 418450 | ERPFIN | dalora11 | DB INCR | 0 | HOT | 4 | 2026-11-08 07:00:15 | 2026-11-08 16:51:12 | 591.0 | 5044.5 | 5044.5 | dalmed01 | COMPLETED |
| 418487 | FSQPRD | dalora12 | DB INCR | 0 | HOT | 4 | 2026-11-08 07:00:16 | 2026-11-08 11:15:03 | 254.8 | 1235.5 | 1235.5 | dalmed01 | COMPLETED |
| 418496 | HCMPRD | dalora11 | DB INCR | 0 | HOT | 4 | 2026-11-08 07:00:25 | 2026-11-08 11:32:33 | 272.1 | 1384.3 | 1384.3 | dalmed01 | COMPLETED |
| 418534 | TMSPRD | dalora12 | DB INCR | 0 | HOT | 4 | 2026-11-08 07:00:26 | 2026-11-08 10:08:12 | 187.8 | 811.3 | 811.3 | dalmed01 | COMPLETED |
| 418552 | PURPRD | dalora12 | DB INCR | 0 | HOT | 4 | 2026-11-08 07:00:27 | 2026-11-08 12:16:59 | 316.5 | 1879.3 | 1879.3 | dalmed01 | COMPLETED |
| 418586 | CRMPRD | dalora11 | DB INCR | 0 | HOT | 4 | 2026-11-08 07:00:38 | 2026-11-08 09:31:49 | 151.2 | 632.9 | 632.9 | dalmed01 | COMPLETED |
| 418602 | ECMPRD | dalora21 | DB INCR | 0 | HOT | 4 | 2026-11-08 14:00:26 | 2026-11-08 17:56:43 | 236.3 | 2611.2 | 2611.2 | dalmed01 | COMPLETED |
| 418606 | QALPRD | dalora21 | DB INCR | 0 | HOT | 4 | 2026-11-08 14:30:04 | 2026-11-08 14:47:54 | 17.8 | 93.9 | 93.9 | dalmed01 | COMPLETED |
| 418643 | MDMPRD | dalora22 | DB INCR | 0 | HOT | 4 | 2026-11-08 14:30:30 | 2026-11-08 15:20:01 | 49.5 | 326.4 | 326.4 | dalmed01 | COMPLETED |
| 418680 | OEMREP | dalora22 | DB INCR | 0 | HOT | 4 | 2026-11-08 14:30:40 | 2026-11-08 15:09:31 | 38.9 | 237.3 | 237.3 | dalmed01 | COMPLETED |
| 418710 | EDIPRD | dalora03 | DB INCR | 1 | HOT | 4 | 2026-11-08 22:00:11 | 2026-11-08 22:12:40 | 12.5 | 67.7 | 65.2 | dalmed01 | COMPLETED |
| 418726 | RTEPRD | dalora02 | DB INCR | 1 | HOT | 4 | 2026-11-08 22:00:19 | 2026-11-08 22:13:49 | 13.5 | 81.0 | 79.1 | dalmed01 | COMPLETED |
| 418756 | OMSPRD | dalora02 | DB INCR | 1 | HOT | 4 | 2026-11-08 22:00:20 | 2026-11-08 22:24:04 | 23.7 | 178.0 | 175.3 | dalmed01 | COMPLETED |
| 418785 | INVPRD | dalora03 | DB INCR | 1 | HOT | 4 | 2026-11-08 22:00:23 | 2026-11-08 22:18:00 | 17.6 | 116.1 | 112.7 | dalmed01 | COMPLETED |
| 418802 | WMSPRD | dalora02 | DB INCR | 1 | HOT | 4 | 2026-11-08 22:00:25 | 2026-11-08 22:24:51 | 24.4 | 186.5 | 180.7 | dalmed01 | COMPLETED |
| 418820 | CUSPRD | dalora01 | DB INCR | 1 | HOT | 4 | 2026-11-08 22:00:28 | 2026-11-08 22:05:50 | 5.4 | 24.6 | 24.2 | dalmed01 | COMPLETED |
| 418838 | PRCPRD | dalora03 | DB INCR | 1 | HOT | 4 | 2026-11-08 22:00:31 | 2026-11-08 22:04:56 | 4.4 | 18.9 | 18.5 | dalmed01 | COMPLETED |
| 418844 | FSQPRD | dalora12 | DB INCR | 1 | HOT | 4 | 2026-11-08 23:00:04 | 2026-11-08 23:07:35 | 7.5 | 34.9 | 33.7 | dalmed01 | COMPLETED |
| 418860 | EDWPRD | dalora12 | DB INCR | 1 | HOT | 4 | 2026-11-08 23:00:06 | 2026-11-08 23:41:50 | 41.7 | 354.2 | 349.4 | dalmed01 | COMPLETED |
| 418880 | HCMPRD | dalora11 | DB INCR | 1 | HOT | 4 | 2026-11-08 23:00:09 | 2026-11-09 00:45:04 | 104.9 | 1384.3 | 15.9 | dalmed01 | COMPLETED |
| 418889 | ERPFIN | dalora11 | DB INCR | 1 | HOT | 4 | 2026-11-08 23:00:12 | 2026-11-08 23:15:11 | 15.0 | 100.9 | 97.7 | dalmed01 | COMPLETED |
| 418896 | TMSPRD | dalora12 | DB INCR | 1 | HOT | 4 | 2026-11-08 23:00:28 | 2026-11-08 23:07:20 | 6.9 | 34.4 | 34.0 | dalmed01 | COMPLETED |
| 418911 | PURPRD | dalora12 | DB INCR | 1 | HOT | 4 | 2026-11-08 23:00:40 | 2026-11-08 23:10:47 | 10.1 | 62.8 | 60.4 | dalmed01 | COMPLETED |
| 418933 | CRMPRD | dalora12 | DB INCR | 1 | HOT | 4 | 2026-11-08 23:00:40 | 2026-11-08 23:04:38 | 4.0 | 14.8 | 14.4 | dalmed01 | COMPLETED |
| 418944 | FLTPRD | dalora22 | DB FULL |   | COLD | 4 | 2026-11-09 00:33:11 | 2026-11-09 00:54:53 | 21.7 | 286.2 | 286.2 | dalmed01 | COMPLETED |
| 418980 | QALPRD | dalora21 | DB INCR | 1 | HOT | 4 | 2026-11-09 01:00:12 | 2026-11-09 01:10:25 | 10.2 | 93.9 | 1.5 | dalmed01 | COMPLETED |
| 418988 | ECMPRD | dalora21 | DB INCR | 1 | HOT | 4 | 2026-11-09 01:00:25 | 2026-11-09 01:06:02 | 5.6 | 43.4 | 43.0 | dalmed01 | COMPLETED |
| 419008 | MDMPRD | dalora22 | DB INCR | 1 | HOT | 4 | 2026-11-09 01:00:29 | 2026-11-09 01:27:04 | 26.6 | 326.4 | 9.6 | dalmed01 | COMPLETED |
| 419013 | OEMREP | dalora22 | DB INCR | 1 | HOT | 4 | 2026-11-09 01:00:35 | 2026-11-09 01:20:41 | 20.1 | 237.3 | 11.5 | dalmed01 | COMPLETED |
| 419023 | BRKPRD | dalora22 | DB FULL |   | COLD | 4 | 2026-11-09 02:03:19 | 2026-11-09 02:33:30 | 30.2 | 404.7 | 404.7 | dalmed01 | COMPLETED |
| 419051 | TMCPRD | dalora21 | DB FULL |   | COLD | 2 | 2026-11-09 03:18:32 | 2026-11-09 03:44:29 | 26.0 | 177.7 | 177.7 | dalmed01 | COMPLETED |
| 419062 | RMANCAT | dalora22 | DB FULL |   | HOT | 1 | 2026-11-09 06:15:06 | 2026-11-09 06:25:47 | 10.7 | 59.3 | 59.3 | dalmed01 | COMPLETED |
| 419091 | PRCPRD | dalora01 | DB INCR | 1 | HOT | 4 | 2026-11-09 22:00:05 | 2026-11-09 22:05:31 | 5.4 | 22.1 | 21.4 | dalmed01 | COMPLETED |
| 419127 | CUSPRD | dalora01 | DB INCR | 1 | HOT | 4 | 2026-11-09 22:00:10 | 2026-11-09 22:07:15 | 7.1 | 31.5 | 30.8 | dalmed01 | COMPLETED |
| 419159 | RTEPRD | dalora02 | DB INCR | 1 | HOT | 4 | 2026-11-09 22:00:15 | 2026-11-09 22:16:52 | 16.6 | 97.3 | 95.5 | dalmed01 | COMPLETED |
| 419189 | EDIPRD | dalora03 | DB INCR | 1 | HOT | 4 | 2026-11-09 22:00:16 | 2026-11-09 22:16:26 | 16.2 | 94.8 | 93.2 | dalmed01 | COMPLETED |
| 419212 | OMSPRD | dalora01 | DB INCR | 1 | HOT | 4 | 2026-11-09 22:00:20 | 2026-11-09 22:30:36 | 30.3 | 220.7 | 212.8 | dalmed01 | COMPLETED |
| 419244 | INVPRD | dalora03 | DB INCR | 1 | HOT | 4 | 2026-11-09 22:00:31 | 2026-11-09 22:23:05 | 22.6 | 155.1 | 152.1 | dalmed01 | COMPLETED |
| 419275 | WMSPRD | dalora03 | DB INCR | 1 | HOT | 4 | 2026-11-09 22:00:33 | 2026-11-09 22:38:08 | 37.6 | 295.0 | 286.9 | dalmed01 | COMPLETED |
| 419306 | HCMPRD | dalora11 | DB INCR | 1 | HOT | 4 | 2026-11-09 23:00:04 | 2026-11-10 00:45:54 | 105.8 | 1384.3 | 28.1 | dalmed01 | COMPLETED |
| 419343 | PURPRD | dalora11 | DB INCR | 1 | HOT | 4 | 2026-11-09 23:00:17 | 2026-11-09 23:13:27 | 13.2 | 74.8 | 73.1 | dalmed01 | COMPLETED |
| 419352 | EDWPRD | dalora11 | DB INCR | 1 | HOT | 4 | 2026-11-09 23:00:27 | 2026-11-09 23:55:36 | 55.2 | 470.7 | 465.3 | dalmed01 | COMPLETED |
| 419376 | ERPFIN | dalora11 | DB INCR | 1 | HOT | 4 | 2026-11-09 23:00:33 | 2026-11-09 23:17:35 | 17.0 | 115.4 | 114.2 | dalmed01 | COMPLETED |
| 419411 | CRMPRD | dalora12 | DB INCR | 1 | HOT | 4 | 2026-11-09 23:00:36 | 2026-11-09 23:05:24 | 4.8 | 19.3 | 18.6 | dalmed01 | COMPLETED |
| 419421 | FSQPRD | dalora12 | DB INCR | 1 | HOT | 4 | 2026-11-09 23:00:37 | 2026-11-09 23:09:27 | 8.8 | 46.3 | 45.4 | dalmed01 | COMPLETED |
| 419458 | TMSPRD | dalora11 | DB INCR | 1 | HOT | 4 | 2026-11-09 23:00:37 | 2026-11-09 23:08:45 | 8.1 | 38.1 | 36.7 | dalmed01 | COMPLETED |
| 419467 | FLTPRD | dalora22 | DB FULL |   | COLD | 4 | 2026-11-10 00:33:15 | 2026-11-10 00:54:36 | 21.4 | 286.4 | 286.4 | dalmed01 | COMPLETED |

… (560 more rows in the original file)
