Mr. Kealoha,

The backup schedule workbook and the script package are ready for Thursday's Change Advisory Board. From January 23, no application is stopped or held for a backup, so the 35.5 hours a week end.

The schedule meets every schedule limit in revision 6.0. I also checked the finished crontabs and configuration file minute by minute against the host, media server and protected-window limits. The driver has been tested only against stand-ins for RMAN, SQL*Plus and the media server check, not on a live database or media server.

- **Fullest night:** Saturday carries 19.0% of the week's volume, against the 20% limit.
- **Late starts:** Any one datafile job can start up to 30 minutes late, the driver's retry time, without breaking a limit.

**Decisions for you and the Board**

1. **Will the Board approve the January 17 patch-window work?** BRKPRD (broker commissions) and FLTPRD (fleet shops) must change to ARCHIVELOG mode, which needs a restart. If they miss that window, the next is April 18. Until then they keep their nightly shutdowns, 12.25 hours a week.
2. **May each new level 0 run once between January 16 and 22, beside the old schedule?** I recommend it. Without it, the first level 1 at a standby may read the whole database. OMSPRD (order management) would need more than four hours in an 85-minute slot.
3. **What should happen to the old Sunday level 0 jobs on January 17?** Thirteen of them run into the 04:00 patch window. If you hold them, the early runs in item 2 cover those databases by January 22.
4. **What should the on-call DBA do if the EDWPRD (data warehouse) level 0 is missed?** Only Saturday night is long enough for it, so the next-night make-up in clause 7.3 is not possible within the limits. Level 1 backups would continue until the next Saturday.

**To confirm before use**

- **Oracle path:** The `ORACLE_HOME` in `backup.conf` is my assumption. The inventory does not give the path on the control hosts.
- **Media pool:** Confirm that `ORA_PROD` exists on dalmed02, alnmed01 and alnmed02. None of the three has carried a production backup.
- **Primary parameter files:** Backups at Allen contain the standby's parameter file, so each primary's file needs a separate copy.

**Addition to the driver:** After each archived log backup at Allen, it deletes from the Dallas primary the logs that are already backed up and applied. Nothing else would clear them once backups leave Dallas.

The workbook also has the dated database changes, the cutover steps and a level 0 exceptions sheet for the on-call DBA.

Respectfully,
Layla Howard

Files are in /work/output:
- Oracle_Weekly_Backup_Schedule_2027-01-23.xlsx
- Oracle_Backup_Scripts_2027-01-23.zip
