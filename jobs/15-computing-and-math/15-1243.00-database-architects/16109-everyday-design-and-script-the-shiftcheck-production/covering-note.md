Kathleen,

The build script and the sizing workbook are ready. Walter can build TEST from the script on Monday, and Alexander can order from the first sheet of the workbook.

**To order**

| | Month 12 | Month 36 |
|---|---|---|
| Tables and indexes | 4.7 GB | 14.4 GB |
| Database disk | | **32 GB** (23.4 GB needed) |
| DocStore photos | 170,212 files, 233 GB | 526,107 files, 719 GB |

The 32 GB is for each server that holds a copy, so the standby, the read replica and TEST each need their own. Alexander needs the server count from Walter. Volumes could run 36% over plan before 32 GB is too small.

**What I tested**
- The script runs clean on an empty PostgreSQL 16 database. When I forced an error, it stopped and left nothing behind. Walter must run it as a superuser.
- I tried the main allowed and refused actions for each account, and all behaved as the access matrix says.
- I filled a test copy with made-up records at month 36 volume. All ten workload queries ran well inside their targets, one user at a time. I did not test the 06:00 load of 650 users.
- The measured size was within 1% of the calculated size.

**Departure from the standard**
There is one, marked in the script. The inspection number kept in defect history has no foreign key, because it has to survive the inspection being purged.

**Needs an owner**
1. **Photo files (Alexander, Oscar):** the purge removes the photo reference but not the file in DocStore. Without a DocStore deletion rule, the files stay past their retention date.
2. **New sites and equipment classes (Jessica):** the access matrix lets no account add or change them after go-live. Until that changes, DBA Operations has to do it.
3. **Units that change site (Igor, Anita):**
   - The unit's open defects move with it automatically. A defect sent late from an offline tablet at the old site does not. The script gives the SAP interface a short update to catch those.
   - Because inspections are limited by site, operators at the new site won't see the unit's last inspection until it is inspected there.

**Please confirm (Anita)**
Can someone who isn't a ShiftCheck user, such as a contractor's mechanic, correct a defect? I assumed yes, so the name is required and the link to a user is optional.

The notes for Igor at the top of the script cover resends, the pilot load and the other assumptions. His pilot load must first remove the doubled answers, because the new keys refuse them.

Files are in /work/output:
- shiftcheck_build_v1.0.sql
- ShiftCheck_sizing.xlsx
