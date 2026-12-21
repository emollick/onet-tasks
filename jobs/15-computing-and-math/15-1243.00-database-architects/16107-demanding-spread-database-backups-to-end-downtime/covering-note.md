Russell, I've done the schedule workbook, the job code and the memo to Debra. On paper the plan ends manual mode, the 1:00 slow spell and the freezes from November 2, and it meets DBSTD-014. **I had no SQL Server here, so the job code has never been run.** I checked its rules by simulation. It installs switched off, and the tests are in the workbook.

**This week, please**
- **Our recovery has been broken since August 19.** Andre's image jobs 31 and 32 take a log backup every morning and throw it away, so we can't restore past that point. If data were damaged today, we could lose up to a day.
- The same two jobs cause the 3:40 and 4:15 freezes, and the 3:40 one caused the September 24 swap.
- Ask Andre to set them back to C: only, like job 33. Tell Judith too, because the change was made for an audit request.
- Then run one fresh full on Wednesday night; the steps are in the workbook.

**Who does what**

| Server | Backup work |
|---|---|
| RKF-SQL01 (boards) | Log and system backups only |
| RKF-SQL02 | Rockford's full backups, 8:00 p.m. to midnight and weekend days |
| BEL-SQL03 | Belvidere's full backups, from 9:20 p.m. and on Saturdays |

If roles swap, the Rockford server without the boards takes over the Rockford fulls. If a server is out, the other site covers, except for the three largest databases, which wait.

**People to ask**
- **Andre, beyond the image jobs:**
  - Leave the new full backup folder out of the copy job between sites. The plan doesn't work without this.
  - Keep files longer before they are purged.
  - Start patching after 10:00 p.m. at Rockford and 11:00 p.m. at Belvidere.
  - The inventory doesn't say who owns the copy job or the purge; I assumed Andre.
- **Your own team:** index maintenance moves to Saturday 7:00 a.m. and Sunday 8:00 a.m., starting October 31.

**Where it is tight**
- **SignalCore restore:** 3 h 52 min at worst against the 4 h limit, based on one drill. Growth uses up that margin in about a year.
- **First night after a Rockford server fails without warning:** a restore could take nearly 4 h 30 min. Debra is asked for an exception.
- **Rockford backup storage:** peaks at 84% around December 5, against the 85% limit.

**Hector's trials:** RKF-SQL02 isn't a coin flip. His bad September 22 run hit index maintenance. Sending everything to Belvidere at 2:00 a.m. wouldn't work: that is the busiest hour, and Belvidere is already 10 to 12 minutes behind then.

The memo is written as coming from you. It asks Debra for three approvals, including an exception for being below standard until the changes are in. Please read it before you send it.

Files are in /work/output:
- backup_schedule.xlsx
- backup_jobs_new.sql
- memo_debra_willis.docx
