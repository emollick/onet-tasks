# Design and script the ShiftCheck production database

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16109

> **O\*NET task:** Design databases to support business applications, ensuring system scalability, security, performance, and reliability.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a 12-site pilot database for equipment inspections into a secure company-wide PostgreSQL design, with a runnable build script and a storage sizing workbook. |
|:---|:---|
| Employer (invented) | Jones Valley Materials Company, Birmingham, AL |
| To hand over | PostgreSQL 16 build script (.sql) and storage sizing workbook (.xlsx) |
| Time a person needs from scratch | **25 hours** (three estimates: 24, 25, 25) |
| Left for a person after the AI | **60 minutes**, so 96% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 58 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Vega  
> **To:** Olga Dunn  
> **Cc:** Igor Hart, Walter Hussain, Alexander Price  
> **Date:** Tuesday, August 11, 2026, 8:14 AM  
> **Subject:** ShiftCheck production database, CHG0048812
>
> Olga,
>
> ShiftCheck is going from 12 pilot sites to all 372, starting October 19. Igor's team built the pilot database for speed and it won't carry that. I need you to design the production database and give us the build.
>
> Two files, by end of day Thursday:
>
> 1. **shiftcheck_build_v1.0.sql**. The full build script for PostgreSQL 16: schemas, tables, keys, constraints, indexes, roles, grants, row-level security, defect history and the retention rows. It has to run clean on an empty database. Walter builds TEST from it on Monday. Put a list of what changed from the pilot in a comment block at the top, table by table, so Igor can rework his data layer from it.
> 2. **ShiftCheck_sizing.xlsx**. Rows and storage by table at month 12 and month 36, the disk size to order, and the DocStore volume for photos. Show the working. Alexander places the order from it.
>
> Attached:
>
> - the production requirements, approved by Anita and Igor
> - our PostgreSQL standard, rev 3
> - the pilot schema, dumped last Friday
> - the query workload with call rates and targets
> - Jessica's access matrix
> - the volumes workbook
>
> The requirements are signed off, so build to them. Stay inside the standard. If you have to depart from it somewhere, say so in the script where it happens.
>
> Moving the pilot data is Igor's job. The replica, backups and server settings are Walter's. Leave both out.
>
> Kathleen
>
> Kathleen Vega  
> Director, Data Platforms & Architecture  
> Jones Valley Materials Company, Birmingham, AL  
> kathleen.vega@jonesvalleymaterials.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [JVM-DBS-014\_PostgreSQL\_design\_standard.pdf](inputs/JVM-DBS-014_PostgreSQL_design_standard.pdf) · PDF, 56 KB
- [ShiftCheck\_access\_matrix.xlsx](inputs/ShiftCheck_access_matrix.xlsx) · Excel workbook, 9 KB
- [ShiftCheck\_production\_requirements.docx](inputs/ShiftCheck_production_requirements.docx) · Word document, 40 KB
- [ShiftCheck\_volumes.xlsx](inputs/ShiftCheck_volumes.xlsx) · Excel workbook, 11 KB
- [shiftcheck\_pilot\_queries.sql](inputs/shiftcheck_pilot_queries.sql) · SQL code, 4 KB
- [shiftcheck\_pilot\_schema.sql](inputs/shiftcheck_pilot_schema.sql) · SQL code, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [shiftcheck\_build\_v1.0.sql](output/shiftcheck_build_v1.0.sql) · SQL code, 65 KB
- [ShiftCheck\_sizing.xlsx](output/ShiftCheck_sizing.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The build script and the sizing workbook are ready. Walter can build TEST from the script on Monday, and Alexander can order from the first sheet of the workbook.
>
> **To order**
>
> | | Month 12 | Month 36 |
> |---|---|---|
> | Tables and indexes | 4.7 GB | 14.4 GB |
> | Database disk | | **32 GB** (23.4 GB needed) |
> | DocStore photos | 170,212 files, 233 GB | 526,107 files, 719 GB |
>
> The 32 GB is for each server that holds a copy, so the standby, the read replica and TEST each need their own. Alexander needs the server count from Walter. Volumes could run 36% over plan before 32 GB is too small.
>
> **What I tested**
> - The script runs clean on an empty PostgreSQL 16 database. When I forced an error, it stopped and left nothing behind. Walter must run it as a superuser.
> - I tried the main allowed and refused actions for each account, and all behaved as the access matrix says.
> - I filled a test copy with made-up records at month 36 volume. All ten workload queries ran well inside their targets, one user at a time. I did not test the 06:00 load of 650 users.
> - The measured size was within 1% of the calculated size.
>
> **Departure from the standard**  
> There is one, marked in the script. The inspection number kept in defect history has no foreign key, because it has to survive the inspection being purged.
>
> **Needs an owner**
> 1. **Photo files (Alexander, Oscar):** the purge removes the photo reference but not the file in DocStore. Without a DocStore deletion rule, the files stay past their retention date.
> 2. **New sites and equipment classes (Jessica):** the access matrix lets no account add or change them after go-live. Until that changes, DBA Operations has to do it.
> 3. **Units that change site (Igor, Anita):**
>    - The unit's open defects move with it automatically. A defect sent late from an offline tablet at the old site does not. The script gives the SAP interface a short update to catch those.
>    - Because inspections are limited by site, operators at the new site won't see the unit's last inspection until it is inspected there.
>
> **Please confirm (Anita)**  
> Can someone who isn't a ShiftCheck user, such as a contractor's mechanic, correct a defect? I assumed yes, so the name is required and the link to a user is optional.
>
> The notes for Igor at the top of the script cover resends, the pilot load and the other assumptions. His pilot load must first remove the doubled answers, because the new keys refuse them.
>
> Files are in /work/output:
> - shiftcheck_build_v1.0.sql
> - ShiftCheck_sizing.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 1 | 0 |
| Without it | 45 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script builds cleanly, and the security, history, transfer and purge rules I tried worked. The disk order is well supported. The database doesn't check for missing answers, but the notes tell the app team to.
- **45 minutes** (counts). The script builds cleanly, and transfers, history and purging worked when tried. The disk order is sound. But incomplete safety inspections are accepted and cannot be repaired, against a signed-off rule and the company standard.
  - Make the database refuse an inspection that arrives without an answer to every checklist line, test it, and correct the script's notes that leave this to the app. (45 minutes)
- **45 minutes**. The build runs cleanly, its main rules work when tried, and the disk order is sound. But it can permanently store a safety inspection with answers missing, which the approved rules and company standard do not allow.
  - Make the database refuse an inspection unless every checklist line has an answer when it is saved, then correct the notes to the app team and test it. (45 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The database stores an inspection with missing answers, or none, and the app cannot repair it afterwards. The rules require all answers to arrive together. The check is left to the app, and this is not listed among the departures from the company standard. *(missing)*

The verdict: The build script runs clean, its access, history and purge rules worked when tested, and the 32 GB disk order is well supported. Its one real gap is that the database accepts a safety inspection with missing answers, which the app cannot then fix.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The build runs clean, and site security, defect history, unit transfers and the purge all behaved as the requirements ask when I tested them. | The build runs clean, and security, defect history, site transfers and purge all worked when tested, with pilot changes explained table by table. | The script builds cleanly on an empty database, and site security, defect transfers, history and purge all worked when I ran them. |
| What holds it back | The database accepts an inspection with missing answers; that check is left to the app and is not listed as a departure from the standard. | The database accepts an inspection with missing answers that cannot be repaired later, and this is not listed as a departure from the standard. | The database accepts an inspection with missing answers; the script tells the app to check but does not list this as a departure. |
| Why this grade | Walter can build from the script and Alexander can order from the sizing as they stand. The unenforced complete-answers rule is a real gap, but the developer notes disclose it and it can be added later. | Both files can be used as delivered: the script builds and behaves correctly, and the disk order is fully worked and checked. One completeness rule is left to the app, though the script's notes tell the developer so. | Both files can be used as delivered: the build ran without errors, and the disk figure is fully worked and checked against a test load. The one real gap, incomplete inspections, is mentioned in the notes and fixable. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script builds cleanly, and site limits, history, transfers and purging worked when tried. The disk figures follow the company's rules with room to spare. The missing cross-check on defects is a small gap that wouldn't stop testing or ordering.
- **Nothing** (the middle answer). The script built cleanly and my trials of access, transfers, history and purging worked. The sizing follows the company rules. The missing cross-check on defects matters only if the app sends mismatched data, and can be added during testing.
- **Nothing**. The script builds cleanly, and access limits, transfers, history and purging worked when tried. The sizing follows the standard and supports the order. One missing cross-check on defects is minor and stops nobody building or ordering.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Add database rules making a defect's machine and checklist match its cited inspection, still letting old inspections be purged; test this, then update the script's notes and sizing workbook.
- **60 minutes** (counts). Add linked-key rules so a defect's machine and checklist must match its cited inspection, keep purging working, retest, and update the script notes and sizing for the extra index.
- **60 minutes**. Add database rules forcing a defect's machine and checklist to match its cited inspection, keep old-inspection purging working, retest, and update the script notes and sizing figures.

### Confirmed mistakes

Mistakes that matter:

1. The database accepts a defect that cites one machine's inspection but names a different machine and another checklist's line. The company standard requires such rules to be enforced in the database; the script does this for answers but not defects, and never says so. *(missing)*

The verdict: The script builds cleanly, its access limits, history and purge worked when tried, and the 32 GB disk order is soundly worked out. One gap needs fixing: a defect can be recorded against a different machine from the inspection it cites.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The script builds cleanly and enforces nearly every business, security and retention rule, with clear table-by-table notes for the developer and traceable sizing. | The script builds cleanly on PostgreSQL 16, and its site security, defect history, unit transfers and purge behaved as required when I ran them. | The build runs clean, and transfers, purging, site limits and defect history all behaved correctly when I tried them on PostgreSQL 16. |
| What holds it back | The database accepts a defect whose machine and checklist line do not match the inspection it cites, and the script never discloses this gap. | The database accepts a defect that cites one machine's inspection but names another machine and checklist line, and the script never says so. | The database accepts a defect whose machine and checklist line do not match the inspection it cites, and the script never says so. |
| Why this grade | I ran the script and it built without errors; the access, transfer and purge steps I tried worked. The disk order is fully worked and sound. One missing cross-check on defects is fixable and smaller than typical slips. | Both files can be used as delivered: the build runs, the disk order is traceable and checked against measured data, and open issues have owners. One missing cross-check on defects is a modest, easily added fix. | Both files can be used as they stand: the script builds and behaves as required, and the disk order is fully worked. One missing cross-check on defects is real but easily added, and most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the build on empty PostgreSQL 16 databases: it completes clean. With a forced error it stops and leaves no schemas behind.
- Ran app, SAP, identity, Power BI and purge logins through allowed and refused actions. All matched the access matrix, including the confidential columns and no rows when app.user\_id is not set. Support was checked by reading its grants.
- Inspection resend, defect close rules, site limits and published checklist protection all behaved as the requirements say. The one-exam rule was checked by reading its unique constraint.
- Unit transfer by the SAP login moved the open defect, and history rows recorded the login and the old values.
- Purge of inspection, exam and defect: answers, conditions, photos and history cascade correctly, and the defect outlives its inspection with its checklist line kept.
- Loaded 1.5M inspections, 12M answers, 125k defects and 1.2M exams. Q2 to Q10, run under the app, SAP and Power BI roles with row-level security, used the intended indexes and finished far inside target.
- Recalculated rows from the volumes workbook (1,835,811 inspections, 46.4M answers and 1.11M exams in year 1, with 3% growth): all match.
- Traced row size, index size, the 14.43 to 23.44 to 32 GB chain and the DocStore 233 / 719 GB figures against section 8 of the standard: all correct.
- Compared the retention table and rows, the 14 equipment classes, code lists, index limits and header against the standard and requirements: all match.
- Tried to save a defect that names one unit's inspection but a different unit and another checklist's line: the database accepted it.

Inspector 2:

- Ran the build on an empty PostgreSQL 16 database, and a second time on a server that already had the group roles: clean both times, and every table has a comment
- Recalculated rows, row sizes, index sizes, disk and DocStore from the volumes workbook and standard section 8: 4.67 GB, 14.43 GB, 23.4 GB rounded up to 32 GB, and 233 GB and 719 GB all agree
- Compared the grants with the access matrix, then logged in under each of the six group roles and tried allowed and refused actions: they behave as the matrix says, and confidential columns are refused to Power BI and Support
- Row-level security: no rows come back without app.user\_id, users see only their own sites, and an all-sites user sees a site they are not assigned to
- Resends of an inspection, exam and defect with ON CONFLICT: each was stored once
- Moved units through the SAP role: open defects followed, the closed defect stayed, and history recorded the old values and the login
- Purge role deletes: answers, conditions and photo references cascade, the defect survives with inspection\_id emptied, and 2,000-row batches took under 50 ms
- Ran the production form of Q2, Q3, Q4, Q5 and Q8 as the app role on about 1.9M inspections and 3.4M exams: all used the intended indexes and were well inside target
- Checked the retention rows, equipment classes, code lists and Appendix A table against the inputs: they match
- Tried to store a defect that contradicts the inspection it cites: accepted, see mistake

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Row volumes: month 12 has about 1,835,800 inspections (sum of units x days x shifts), 46,365,000 answers (x checklist lines), 1,110,800 exams, 156,000 defects, 499,300 defect history rows, 67,800 conditions and 170,200 photo references. Month 36 is that x 3.0909 (3% growth in years 2 and 3): 5,674,300, 143,309,600, 3,433,300, 482,300, 1,543,400, 209,400 and 526,100.
   - The work **agrees**
2. Disk to order is 32 GB. A lean design comes to about 13 GB of tables and indexes at month 36 (answers about 10 GB), x 1.30 x 1.25 = about 21 GB. Any design whose month 36 total is under 19.7 GB gives the same disk. Month 12 is about 4 GB.
   - The work **agrees**
3. DocStore photos: about 170,200 files and 233 GB at month 12, about 526,100 files and 719 GB at month 36 (1.4 MB each, GB of 1,024 MB; 238 and 737 GB in decimal units).
   - The work **agrees**
4. No table is partitioned. The largest, inspection answers, reaches about 143 million rows and 10 GB in retention, under the 500 million row and 100 GB limits in standard 5.1.
   - The work **agrees**
5. Retention has exactly three rows: inspection on shift date, 36 months, SAF-210; workplace exam on shift date, 36 months, SAF-215; defect on corrected date, 60 months, MNT-140. Answers, conditions, history and photo references cascade. The defect's link to its inspection is nullable with ON DELETE SET NULL, and the defect itself holds unit, reporter, time and checklist line.
   - The work **agrees**
6. Row-level security is enabled and forced on seven tables: inspection, answer, defect, defect history, exam, condition, photo reference. The app role sees only the user's sites through app.user\_id, or all sites if flagged, and nothing if it is unset. SAP, Power BI, purge and support have their own all-row policies. No BYPASSRLS.
   - The work **agrees**
7. Grants follow the matrix: app has no UPDATE or DELETE on inspections, answers or exams; SAP may update only site and SAP order number (plus control columns) on defects; Power BI and Support cannot read employee number, email or mobile phone; no account can write defect history, so a SECURITY DEFINER trigger with a set search\_path does it.
   - The work **agrees**
8. Key constraints: client uuid unique on inspection, exam, defect and condition with bigint identity keys; one answer per inspection and checklist line; one exam per work area, shift date and shift; one checklist version in force per class; corrected date and person present only when a defect is CLOSED; a photo belongs to exactly one defect or condition; mine ID required and unique for QRY and SND sites. Needed indexes include inspection (site, shift date, shift) and (unit, submitted time descending), partial indexes for open defects, and an index led by each purge date.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
