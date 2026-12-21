The schedule workbook and the script package are ready for Thursday's Change Advisory Board. The new schedule ends all 35.5 hours of weekly backup outage. The last Sunday hold is January 17, and the last closed backups are on the morning of Friday, January 22.

**The schedule**
- It meets every limit in section 4 of revision 6.0.
- 14 databases are backed up at their Allen standbys. The 8 without a standby are backed up at Dallas while open and in use.
- The heaviest night is Saturday, with 19.0% of the week's volume against the 20% limit. The busiest media server peaks at 450 MB/s against its 480 limit.
- No datafile job crosses a protected window, and each has at least 30 minutes to spare.

**Testing**
I ran the driver only against stand-ins for RMAN, SQL*Plus and the media servers, never against an Oracle database. The workbook includes a live test on EDIPRD for January 14.

**Approvals needed on Thursday**
1. **Log mode change on January 17.** BRKPRD and FLTPRD need a restart to enter ARCHIVELOG mode. The next patch window is April 18, so missing this one keeps their nightly outages until then.
2. **Level 0 backups before the official start.** The new jobs would take a first level 0 of 19 databases on the nights of January 17 to 22. Without these, most first level 1 jobs would read the whole database and overrun. If you do not agree, one date in the configuration file turns them off.
3. **Archived log deletion at the 14 Dallas primaries.** Today's backup job also deletes those logs. Once backups move to Allen, nothing would, and the disks would fill. I added a deletion job that removes only logs already backed up and applied.

**Other points**
- Block change tracking is off on all 14 standbys and on 6 Dallas databases. The workbook dates this change January 12 to 14.
- On January 17, the old Sunday level 0 jobs overlap the 04:00 to 10:00 patch window. The workbook gives a way around it.
- A missed EDWPRD level 0 has no permitted slot the next night, because of the warehouse load. Make-ups for OMSPRD, ERPFIN and some others would exceed the 20% limit. The workbook lists each case for the on-call DBA.

**To confirm before installation**
- The Oracle client path on the two control hosts; the one in the configuration file is my assumption.
- That the wallets on both hosts hold all the needed connections.

Files are in output/:
- Oracle_Backup_Schedule_2027-01-23.xlsx
- oracle_backup_scripts_2027-01-23.zip
