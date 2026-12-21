Carmen,

The runbook (16 pages, Word) and the zip of 38 T-SQL scripts are ready for CAB. Arjun's method is unchanged.

**The scripts have not been run.** I had no SQL Server here, so I could only check their text. In Task 2 Arjun checks the syntax of every script on SQL11, where nothing is executed. Task 7 is a small restore test. Please don't let either be skipped.

**The night**

| | Time |
|---|---|
| Applications stop | Sat 19:00 |
| Planned go / no-go | Sun 02:25 |
| Latest go / no-go | Sun 03:45 |
| Planned reopening | Sun 03:05 to 03:15 |
| Rollback, if needed | 1 h 45 min, possible until we reopen |

The times come from the second rehearsal, without its two faults. Both are now fixed during setup. The ten minutes for reopening are my allowance.

**What I added to the rehearsed method**
- **EDI:** No real partner traffic goes through SQL11 before your "go". Otherwise a rollback could send invoices or acknowledgements twice, or lose orders. Joe needs a holding folder for incoming files.
- **ReportStage:** It will be read-only when its last backup is taken, as Arjun planned but did not rehearse. The test in Task 7 covers it.
- **Application logins:** Three of them, including the order desk's, get in today because they own their database. The standard makes sa the owner, so the script gives each its own access.
- **Rollback:** The script also restores a setting EDIHub needs on SQL04, which the rollback test didn't check.

**From you**
1. Who steps in if Arjun can't go on? He is the only DBA listed, and his work starts with the 1:00 AM restore on Saturday. That restore can start as late as 8:00 AM.
2. Can Tammy take a call at 2:25 AM, and as late as 3:45?
3. Are you happy to send Debra the three status emails? I put your name on them.

Item search was the only transaction slower in rehearsal, by 9% against a 20% limit. Appendix C lists my assumptions for Arjun to confirm by Thursday, July 9. If it's a no-go, SQL04 runs on past the end of Microsoft support on July 14.

The generated logins file holds password hashes, so it should not be attached to the change.

Files are in output/:
- CHG-20418_Runbook.docx
- CHG-20418_Scripts.zip
