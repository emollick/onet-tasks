Denise,

The setup script and the recovery runbook are ready for Carl's review. **Neither has been run on a SQL Server**, because I had none available. This is a first draft, so Carl should do a trial run on a test instance before December 20.

| Schedule C limit | Expected |
|---|---|
| Class A data loss: 15 minutes | 6 minutes |
| Class A restore: 4 hours | 3 h 01 min from declaration to open for business |
| Class B data loss: 26 hours | 24 h 30 min |
| Class B restore: 24 hours | 3 h 39 min |
| First Site space: 5,588 GB | 4,842 GB at peak |
| Second Site space: 18,432 GB | 14,794 GB at peak |

These are for the slowest moment of the week with a year's growth added. The restore rates come from the November test, which used unencrypted files. The times for sign-on, checking and switching over are my estimates.

**What you should know**
1. **The 14-day window will not be full on January 1.** The new backups begin December 20, so full cover starts January 3. On January 1, December 18 to the first full backups on December 20 is missing. OrderDesk has no log backups for that period, so this cannot be filled in afterwards. Please confirm you accept the gap.
2. **Two database settings change.** OrderDesk and DocImages move to full recovery. Without that, neither can meet the 15-minute or point-in-time terms.
3. **The late-backup check runs on WRP-SQL1, as 6.2 allows.** If that server or its job scheduler stops, the check stops too and sends nothing.

**For Josiah and Sergio**
- **December 20:** start as close to 08:00 as possible. The script starts the first integrity checks and full backups itself, which take about five hours, plus copying. The command to use is at the top of the script; it asks for two passwords, which should go into Bitwarden first.
- **December 21:** Sergio must install the certificate and restore procedure on WRP-SQLDR1 (runbook section 2). Until he does, the new backups cannot be restored there. He should also rehearse with DocImages and OrderDesk, to check the restore times with encrypted files.
- **Build folder:** I have not seen the scripts that re-create PlantStage and ReportServerTempDB. Sergio should check that they use drives R: and S:.
- **Old backups:** the four old jobs are deleted. Their files on B: go once they are five days old and the new full backups have reached Fort Wayne.
- **Test folder:** the space figure assumes the November test1114 folder is deleted. The backups fit even if it stays.

Andrew Hunt

Files are in /work/output:
- WRP-SQL1_backup_setup.sql
- WRP_recovery_runbook.docx
