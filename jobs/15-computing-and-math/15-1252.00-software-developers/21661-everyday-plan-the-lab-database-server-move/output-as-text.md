# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2026-07\_lims\_database\_move.docx

[Open the file](output/CHG-2026-07_lims_database_move.docx) · Word document, 54 KB

LIMS database move to lims-db2

| **Prepared by**        | Tyler Armstrong, 11 December 2026                                           |
|------------------------|-----------------------------------------------------------------------------|
| **Approved by**        | Waiting for Carlos Lawrence, Tuesday 15 December 2026                       |
| **Day of change**      | Sunday 17 January 2027, 14:00                                               |
| **LIMS down for**      | 7 h planned (back at 21:00), 8 h at most (22:00)                            |
| **Backup date**        | Sunday 14 February 2027, 14:00                                              |
| **Working on the day** | Tyler Armstrong, Jamal Ivanova, Cheyenne Larson (lab check, 19:30 to 20:30) |

#### 1. What we are doing and why

The LIMS database moves from lims-db1 (PostgreSQL 12) to a new server, lims-db2 (PostgreSQL 17). Version 12 no longer gets security fixes, and the insurer will not cover an unsupported database. The renewal form goes back on Friday 26 February. The screens stay the same and all the data comes across. App changes, the Django upgrade and more hardware are not part of this.

What to know before approving:

- **The lab.** LIMS goes off once the Sunday micro reads are in. The next day is MLK Day and the lab is closed, so the first full working day on the new server is Tuesday 19 January.

- **If it goes wrong.** We switch the old server back on that evening. It takes about 30 minutes and nothing is lost. We can do that until about 20:50, just before staff are let back in. After that we fix problems on the new server.

- **Temperature record.** No gap. The gateway stores 12 hours of readings while the database is off and sends them when it is back. It will be off for about 6½ hours.

- **Insurance form.** One password has to stay in the old md5 format, the temperature gateway’s, because its sealed box cannot do the newer kind until the vendor’s update in mid 2027. If the form asks about md5 passwords, the answer is “yes, one”.

- **Only one backup date.** Every other Sunday before 26 February is blocked by the lab calendar or by someone being away.

- **Approval is needed on Tuesday.** Work starts on Wednesday 16 December, because Jamal is away from 19 December to 3 January.

#### 2. How, and what we ruled out

We copy the old instrument results (2015 to 2024) to lims-db2 in the first week of January, while the lab works as normal. They are 148 GB of the 221 GB and nobody has changed them this year. On the Sunday we stop the LIMS, copy the remaining 73 GB, join the two parts and switch over. Everything that can be pointed at the alias lims-db is moved to it beforehand, so most of the switch is one DNS change.

Jamal timed three ways on lims-db2. The outage column adds the 2 h 20 min that any of them needs for stopping, checking, switching over and Cheyenne’s hour.

| **Way**                                     | **Copy work on the day** | **Whole outage** | **Result**                                                                                                                                                                                                               |
|---------------------------------------------|--------------------------|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **C. Old years ahead, the rest on the day** | 4:12                     | 6:32             | **Chosen.** Fits in 8 hours with time left to go back. We book 7:00, because the part we copy on the day will be about 5% bigger by then.                                                                                |
| A. Dump and restore everything on the day   | 11:04                    | 13:24            | Ruled out. The restore alone takes 7:38, and more parallel jobs did not speed it up.                                                                                                                                     |
| B. Copy the data files and run pg_upgrade   | 6:36                     | 8:56             | Ruled out. Over 8 hours even with the files copied ahead. Text sorts differently on the new Ubuntu, so 111 indexes must be rebuilt on the day (5:46). It also means running without the disk checksums lims-db2 now has. |
| Logical replication                         | Not tried                | \-               | Ruled out. It does not carry the 93,871 certificate PDFs or the number sequences, and it needs a restart of the live server. label_queue has no primary key, so label printing would start failing on the live system.   |

**The date.** 17 January is the first Sunday when LIMS changes are allowed and Jamal and Cheyenne are both here. Jamal is away on 20 and 27 December. Changes are not allowed on 3 and 10 January, or from 20 January to 10 February (audit and month end). Cheyenne is away on 21 February, and 28 February is after the form is due. That leaves 14 February as the backup.

**If we use the backup date.** Tasks 13 to 16 are done again from 11 to 13 February. Any PC or live-server work still open has to be finished by 19 January or wait until 11 February. If lims-db2 already has Sunday’s data on it, task 8 is repeated, which can be done on any day. The 30 days for lims-db1 would then run to 16 March, past the 1 March renewal, with the old server switched off but still kept.

#### 3. Before the day

##### 3.1 Tasks

Commands are in fixed-width type. Lines that start with \# say which server and which user. An indented line is the rest of the line above it. No changes to the live system or the PCs fall between 31 December and 10 January, when they are not allowed. Work on lims-db2 and reading from lims-db1 are fine on any day.

[TABLE]

From 9 January until the move, nobody adds or changes tables, roles or passwords on lims-db1. If it cannot wait, tell Jamal so that it is done on lims-db2 as well.

##### 3.2 Every machine that connects

This comes from Jamal’s connection list of 8 December. lims-db1 keeps its name and address after the move, so anything that uses those directly has to be changed. “SCRAM” says whether the driver can use the new password format. That is from the driver versions, and task 12 proves it.

[TABLE]

##### 3.3 lims-db2 settings and access

These are the settings that differ from lims-db1. Everything else in lims.conf carries over unchanged, including jit = off, which keeps the batch screen fast.

| **Setting**                       | **lims-db1** | **lims-db2**        | **Why**                                                                                      |
|-----------------------------------|--------------|---------------------|----------------------------------------------------------------------------------------------|
| shared_buffers                    | 4GB          | 8GB                 | 32 GB of memory instead of 16                                                                |
| effective_cache_size              | 11GB         | 22GB                | Same                                                                                         |
| maintenance_work_mem              | 1GB          | 2GB                 | Same                                                                                         |
| wal_keep_segments                 | 64           | wal_keep_size = 1GB | Renamed in version 13. Same amount. **The server will not start with the old name.**         |
| vacuum_cleanup_index_scale_factor | 0.05         | Leave out           | Removed in version 14. The server will not start with it.                                    |
| stats_temp_directory              | set          | Leave out           | Removed in version 15. The server will not start with it.                                    |
| Server clock                      | US Eastern   | UTC to US Eastern   | The jobs run on this clock. On UTC the 01:30 backup would start at 20:30 the evening before. |
| Passwords stored as               | md5          | SCRAM, temp_gw md5  | Insurer’s form                                                                               |

**lims-db2: /etc/postgresql/17/main/conf.d/lims.conf**

[TABLE]

There are three access files. Switching the active pg_hba.conf between them controls who can get in at each stage of the day.

**lims-db2: /etc/postgresql/17/main/pg_hba.open (normal running, from go onwards)**

[TABLE]

**lims-db2: /etc/postgresql/17/main/pg_hba.before_go (the app, RCV-01, QC-01 and the gateway only)**

[TABLE]

This keeps the importers out until go. If they got in early they would send their waiting files to lims-db2, and those results would be missing from lims-db1 if we went back.

**lims-db1: /etc/postgresql/12/main/pg_hba.copyonly (from 14:15 on the day)**

[TABLE]

##### 3.4 Scheduled jobs

All six run from the postgres user’s crontab, at the same times as now. They are switched on at 21:00 on the day, except the PDF clean-up.

| **When**           | **Job**              | **Change for lims-db2**                                                                                                                                                                  |
|--------------------|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Daily 01:30        | backup_lims.sh       | Version 17 pg_dump. Writes the same file name on the NAS as lims-db1 does, so the lims-db1 job must be off first.                                                                        |
| Every 5 min        | check_pg.sh          | mean_time and total_time are now mean_exec_time and total_exec_time. Without the change, the slow-query list just disappears from the office screen with no alert. Needs a mail command. |
| Daily 05:15        | purge_orphan_pdfs.sh | Version 17 vacuumlo. It deletes certificate PDFs, so it stays off until a dry run on 19 January.                                                                                         |
| Sunday 05:45       | vacuumdb --analyze   | Version 17 path, in the crontab itself.                                                                                                                                                  |
| 1st of month 06:00 | month_summary.sql    | None. First run is 1 February.                                                                                                                                                           |
| 1 December 04:00   | add_raw_partition.sh | None. The 2027 table already exists and comes across on the day. First run is 1 December 2027.                                                                                           |

**Commands for task 9**

[TABLE]

**New file, lims-db2: /opt/lims/counts.sql (rows, PDFs and sequences; leaves out the ten old tables)**

[TABLE]

**New file, lims-db2: /opt/lims/old_years.sql (has anyone changed 2015 to 2024?)**

[TABLE]

#### 4. On the day

Sunday 17 January 2027. Copy times are Jamal’s trial C times plus about 10%. Run everything on lims-db2 as postgres inside tmux, so that a dropped laptop does not stop the copy. Set the path first in each window:

export PATH=/usr/lib/postgresql/17/bin:\$PATH

Keep a note of the actual times. The latest time allowed for each stage is in section 5.

[TABLE]

#### 5. Go or no-go, and going back

**Before we start.** Tyler, Jamal and Sven decide on Friday 15 January (task 16). The 13:30 checks are the last chance to stop without any outage.

**On the day.** Tyler makes the call at 20:30, from Cheyenne’s signed sheet. It is a go only if all nine checks are clean, the counts match and the restore had no errors. There are 40 minutes to spare. If a stage is not done by the latest time below, we go back.

| **Stage**                                 | **Planned** | **Latest**                             |
|-------------------------------------------|-------------|----------------------------------------|
| Live part copied                          | 15:30       | 16:10                                  |
| Loaded into lims-db2                      | 18:10       | 18:50                                  |
| Old years joined                          | 18:50       | 19:30                                  |
| Counts match                              | 19:20       | 20:00                                  |
| Lab check starts (it keeps its full hour) | 19:30       | 20:10                                  |
| Go or no-go                               | 20:30       | 21:10                                  |
| Gateway is logging in to lims-db2         | 20:50       | 21:30, then 30 min to go back by 22:00 |

**Going back** takes about 30 minutes. That is an estimate, not a timed run. lims-db1 has not changed since 14:15, the importers still have their files and the gateway still has its readings, so nothing is lost except Cheyenne’s test entries. The new drivers and the changes to lims-db can stay as they are.

[TABLE]

**After go.** Once the gateway has sent its readings to lims-db2 and staff are in, we do not go back. New work would exist only on lims-db2, and everything since 14:15 on Sunday would have to be copied or typed in again. We fix problems on lims-db2. Only Carlos or Sven can decide otherwise.

#### 6. After

[TABLE]

#### 7. Phone numbers for the day

Numbers are from CHG-2025-03. Tyler checks them and adds Joshua’s by 14 January.

| **Who**                     | **Mobile**   |
|-----------------------------|--------------|
| Tyler Armstrong             | 828-555-0142 |
| Jamal Ivanova               | 828-555-0117 |
| Cheyenne Larson             | 828-555-0171 |
| Sven Collins                | 828-555-0128 |
| Carlos Lawrence             | 828-555-0105 |
| Joshua (temperature record) |              |

#### 8. Approval

| **Approved** | Carlos Lawrence |
|--------------|-----------------|
| **Date**     |                 |
| **Result**   |                 |
