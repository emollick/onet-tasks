Lisa,

The move fits the window on 21 November. YardLine is down from 22:00 and back at about 03:05 on lpdb03. Go/no-go is at 03:00, after 35 minutes of spare time. A no-go has us back on lpdb01 by 03:40.

**What does not fit in six hours:** Rocky 9 sorts text differently from CentOS 7, so 72 text indexes have to be rebuilt. 58 are done in the window, and the other 14 (152 GB) on Sunday. I propose to keep telematics and all reports off until about 12:15 on Sunday.

**For Alice:** no, the new version will not fix the lane board. An EDI batch that has been hanging since 9 August is the cause. We can fix it this Saturday, the 14th, and we have to, because the upgrade will not start while that batch hangs.

**What I need from you**

| By | What |
|---|---|
| Thu 12 Nov, 12:00 | Approve the Saturday 14 November window, 22:00, for repairs on lpdb01. YardLine stays up. It includes rolling back batch 88213, which cannot be undone, so please get Tyler's written confirmation. |
| Thu 12 Nov, 12:00 | Approve telematics and reports being off until Sunday noon. |
| Wed 18 Nov | Halyard's written answer: will they still support lpdb01 if we go back after users have been on? My way back uses logical replication, which their letter excludes. |
| Thu 19 Nov | Name your deputy for the go/no-go. The phone numbers in the runbook are blank and must be filled in by Friday the 20th. |

**What is not proven**
- **My testing:** I had no copy of `poolops` and no PostgreSQL 14. I ran the scripts with our schema and made-up rows, using versions 12 and 16 in place of 14. That included a failed upgrade with a second try, and both ways back. It tests the logic, not the times.
- **Last change:** after the last full run I changed one line each in `c06` and `e03`, which edit the crontab on lpdb02. I tested those lines only on their own.
- **Rehearsal:** Andre's rehearsal on 17 and 18 November has to confirm the times, `pg_upgrade` above all (Ruben 38 minutes, mine 44). If it is not clean by noon on Friday the 20th, I recommend we do not go. The next sensible date is 5 December.
- **First run on the night:** YardLine, the EDI loader, telematics and pgbouncer meet 17 for the first time that night, unless Halyard can lend us a test YardLine.

**Assumptions to check this week**
- The carrier holds fault events as well as pings for 24 hours.
- `billing_batch` may read the customer and bank tables. The schema file does not show that right, so it is in Andre's first check on Thursday.

Several things would have failed later without warning, including the ACH and statement files on 1 December and the first night's unit-days. The replacements are in `runbook.zip`, and the plan explains each one.

After users are on, we can still go back until Patricia signs November, in about 51 minutes by my estimate, without losing entries.

Andre should start with `RUNBOOK.docx` inside the zip.

Ingrid

Files are in /work/output:
- upgrade_plan.docx
- runbook.zip
- postgresql.conf
- index_worklist.csv
