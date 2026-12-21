# Specify CertOps database roles and access levels

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › everyday assignment for O\*NET task 1305

> **O\*NET task:** Specify users and user access levels for each segment of database.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn segment owners' requests into an access specification for a new certification database, and write the SQL script that creates the logins, roles and grants. |
|:---|:---|
| Employer (invented) | National Board of Sterile Processing Examiners, Washington, DC |
| To hand over | Excel access specification workbook and PostgreSQL grant script (.sql) |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **40 minutes**, so 97% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 40 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#certops-cutover** · National Board of Sterile Processing Examiners · Tuesday, January 20, 2026
>
> **Tamika Webb** 9:06 AM  
> CertOps goes live Monday, February 2. The `certops` database is on pgprod02 (PostgreSQL 16) with all its tables in place and nobody granted anything yet. I need you to set out who gets in, to which segments, and at what level, and write the script that does it.
>
> **Tamika Webb** 9:08 AM  
> All the segment owners have sent in what they want. Files:
> - `certops_access_requests.xlsx`: owner requests, restricted sets, service accounts
> - `hr_position_feed_2026-01-16.csv`: everyone in the departments that use CertOps
> - `certops_schema.sql`: schema dump from production
> - `pgprod02_roles_2026-01-20.csv`: roles on the cluster today. Some of our people are already there for other databases.
> - `DS-07_database_access_standard.docx`: our standard
>
> **Ashley Perez** 9:15 AM  
> One from me that isn't on my form. My accommodations coordinator is on leave until March 9, and e1187 is covering for her. Please give e1187 both jobs until then. She's still taking calls as a rep.
>
> **Tamika Webb** 9:21 AM  
> Good, do that.
>
> Two things back, please:
> 1. The access specification as an Excel workbook, with everything DS-07 section 9 lists. The owners will each check their own segment in it, so they need to be able to find it easily.
> 2. The grant script as one `.sql` file. I'll run it in psql as a superuser, on staging first and then production. Staging is a copy of pgprod02. It has to be safe to run twice, and I'd like some queries at the end that show me the access came out right.
>
> End of day Thursday works. I'll run it on staging Friday morning.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-07\_database\_access\_standard.docx](inputs/DS-07_database_access_standard.docx) · Word document, 40 KB
- [certops\_access\_requests.xlsx](inputs/certops_access_requests.xlsx) · Excel workbook, 13 KB
- [certops\_schema.sql](inputs/certops_schema.sql) · SQL code, 87 KB
- [hr\_position\_feed\_2026-01-16.csv](inputs/hr_position_feed_2026-01-16.csv) · CSV table, 5 KB
- [pgprod02\_roles\_2026-01-20.csv](inputs/pgprod02_roles_2026-01-20.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [certops\_access.sql](output/certops_access.sql) · SQL code, 104 KB
- [certops\_access\_specification.xlsx](output/certops_access_specification.xlsx) · Excel workbook, 75 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tamika, the access specification and the grant script are ready for staging on Friday. I tested the script on a PostgreSQL 16 copy built from your schema dump and role list. All 11 of its checks passed, and a second run changed nothing. I had no access to the real staging server.
>
> Of the 62 people on the feed, 52 get access, one starts later and nine get none, each with the reason shown. There are also six service accounts. No one holds both sides of a section 8 pair, including e1187 with both jobs.
>
> In the workbook, "Start here" links each owner to a tab named for their segment. It shows who gets in, what to confirm, and yellow cells for their answer.
>
> **Before you run it**
> - **e1203 can still sign on.** They separated January 9, but the login is still active and can write to AMS. I left it to HR offboarding, as DS-07 says, but it shouldn't wait for go-live.
> - **Production changes eight existing logins right away, including for AMS and LMS.** e1118 can't sign on anywhere on the cluster until she returns, e1149 loses CREATEDB, and c0207's expired login reopens. Six logins, e1149 among them, get the standard limit of five connections.
> - **Try the desktop client on staging.** On `person`, `item`, `item_option` and `payment`, `SELECT *` is refused for anyone without the restricted set.
> - **39 logins need a password from the help desk.** The script's last table lists them.
>
> **Run it again on two dates**
> - **February 17:** add `-v as_of=2026-02-17` to create e1291.
> - **March 9:** use `-v as_of=2026-03-09` to end e1187's cover and turn e1118 back on. This doesn't happen by itself.
>
> **Questions for owners**
> 1. **Dmitri:** should only you be able to release scores? Both psychometricians can also do it by editing the release date, because you asked for them to correct the whole segment. I granted that as asked; the fix is on his tab.
> 2. **Each owner:** is the Compliance Analyst's read access all right? Lars asked for it across ten segments, most of them not his. I granted it.
> 3. **Curtis and Christina:** does the portal account need everything on the January 16 list? It can delete in all of eligibility and create certificates directly.
>
> The remaining points are on the "Points and dates" tab.
>
> Files are in output/:
> - certops_access_specification.xlsx
> - certops_access.sql

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 0 |
| Without it | 45 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. Access at go-live is right: I ran the script twice on a test copy and every check passed. But its own scheduled reruns would cut staff off from newly added tables and recreate a departed employee's login.
  - Change the script so its planned February 17 and March 9 reruns keep staff access to tables, views and sequences added since go-live, then test a rerun. (30 minutes)
  - Make reruns after February 13 leave out departing employee e1160, so her login and exam-key role are not recreated, and update the checks and workbook note. (15 minutes)
- **45 minutes** (counts). The go-live run works, repeats safely and matches every request, and the workbook is clear. But the later runs it calls for would cut staff off from newly added tables and recreate a departed employee's login.
  - Change the script so that running it again in February and March keeps staff access to any tables, views or number sequences added since the first run, then test that. (30 minutes)
  - Make runs dated after February 13 leave out the departing employee e1160, so the login and exam-key access are not brought back, and adjust the script's own checks to match. (15 minutes)
- **45 minutes**. The access granted matches every request, and the first run passes all its checks. But the scheduled reruns would recreate a departed employee's login and cut staff off from any newly added tables. Both are short fixes.
  - Change the script so that running it again keeps staff access to tables, views and numbering sequences added since the first run, then test that on a copy. (30 minutes)
  - Make the February 17 and March 9 runs leave out e1160, who departs February 13, in the script, its checks and the dated-changes list. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Rerunning the script, as it instructs for February 17 and March 9, strips staff access from any table, view or sequence added since the first run and never restores it. The standard says new objects keep their access automatically, and nothing warns of this. *(does not work)*
2. The February 17 and March 9 reruns bring back the login of e1160, who leaves February 13, and restore the exam-key job role. The checks still pass. The expired date blocks password sign-on, but a departed employee should have no access. *(does not work)*

The verdict: The first run gives every person and service account the access requested, and the workbook is clear and complete. The scheduled reruns are unsafe: they cut staff off from newly added tables and restore a departed employee's login and job role.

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
| What it does best | The script runs cleanly twice, matches every owner request, and proves the result with eleven live checks and a readable who-can-do-what table. | The script ran cleanly twice on a rebuilt copy, matched every owner request, and proved it with eleven live checks and readable access tables. | The script runs cleanly twice, grants exactly what owners asked for, and proves it with eleven checks against the live database. |
| What holds it back | The scheduled February and March reruns drop access to any newly added tables and recreate a departed employee's login and job role. | Its instructed February and March reruns strip access from tables added since go-live and recreate the login and job role of a departed employee. | Later dated reruns strip access from newly added tables and bring back a departed employee's login and exam-key job role. |
| Why this grade | Go-live access came out right when I ran it, and owners get clear tabs with real risks flagged. The rerun faults come later: its own checks flag lost table access, and the leaver's password stays expired. | Go-live access comes out right, each owner gets a clear tab to sign, and real risks are flagged. The later-rerun faults matter but are fixable before February 17, and most professionals would deliver less. | I ran it on a rebuilt copy: access came out right both times. Each owner gets a clear tab with real risks flagged. The rerun faults come after go-live, and its own checks report the lost table access. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I ran the script twice on a test copy: access matched the requests and the second run changed nothing. Later runs restore one leaver's login, but it stays expired, so nobody can sign in with it.
- **Nothing** (the middle answer). I ran the script on a rebuilt copy: access matched the requests, and a repeat run changed nothing. The workbook covers the standard. Later re-runs bring back one leaver's login, but it has expired and can't sign on.
- **Nothing**. I ran the script on a rebuilt copy: access matched every request, all checks passed, and repeat runs were safe. Later runs bring back one leaver's account, but it is expired and has no password, so nobody can use it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**. Make the script skip anyone whose end date has passed when creating logins, assigning roles and checking results, then test all three run dates and update the workbook's date notes.
- **40 minutes** (counts). Make the script skip anyone whose end date has passed when creating logins, switching them on, granting roles and checking results, then test all three run dates and update the workbook's date notes.
- **45 minutes**. Make the script skip anyone whose end date has passed when creating logins, assigning roles and checking results; note this in the workbook and test both later run dates.

### Confirmed mistakes

Mistakes that matter:

1. The scheduled February 17 and March 9 re-runs recreate or switch back on the login of e1160, who leaves February 13, and restore their exam-question and answer-key role. Expiry still blocks password sign-on, but nobody is warned. Leavers should be skipped. *(does not work)*

The verdict: The access script and workbook give every person and service account what was requested, and the script runs cleanly twice. One fault: the planned later re-runs bring back a departed employee's account, with its answer-key role, without warning.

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
| What it does best | The script runs cleanly twice, proves the access with thorough pass/fail checks, and matches a workbook where each owner finds their own tab. | The script runs cleanly twice and checks every privilege, login and duty conflict against the live database, with plain pass or fail results. | The script runs cleanly and repeatably on a rebuilt copy, matches the owners' requests and proves the resulting access with eleven clear checks. |
| What holds it back | The scheduled February and March re-runs restore a departed employee's login and answer-key role, and nobody is warned. | The February and March re-runs restore a departed employee's login and exam-key role, and nobody is warned about it. | Its planned February 17 and March 9 re-runs would restore a departed employee's login and answer-key role, with no warning to anyone. |
| Why this grade | Go-live access follows every request line I compared, and the script passed its checks on my test copy. It flags real risks most would miss. The leaver slip affects later re-runs only, and expiry still blocks password sign-on. | I ran the script on a rebuilt copy: access came out as requested and a second run changed nothing. Owners get clear tabs and real risks are flagged. The leaver slip is real, but the expired login limits the harm. | I ran the script four times and every check passed. Owners get their own tabs, and real risks are raised plainly. The re-run flaw with one leaver is real, but expiry still blocks password sign-on. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the cluster (PostgreSQL 16) from the role list and schema dump and ran the script: exit code 0, all 11 checks PASS
- Ran it a second time and compared dumps of roles and schema: identical, so it is safe to run twice
- Ran as\_of=2026-02-17 and 2026-03-09: e1291 is created, e1187's cover ends and e1118 is turned back on, as documented
- Read all 80 request lines and the service account list against the grants and the live access table: all match, with restricted sets left out where they should be
- Checked the feed against the Logins tab: 62 people, 52 with access, 1 later, 9 with none; limits, expiry dates and reasons are right
- Checked the message's counts: 8 changed logins, 6 limits set to 5, 39 logins needing passwords: all correct
- Section 8 pairs recomputed, including e1187 with both jobs: no conflicts
- Planted a stray table grant, a direct owner-role membership, a CONNECT grant and a new table: the checks reported FAIL for each
- Created a table and a function as certops\_owner: the whole-segment levels were picked up and the function stayed closed to PUBLIC
- Tried real work as a representative, the supervisor and the portal account, and pg\_dump as svc\_backup: allowed and refused as specified
- Counted people per segment on Start here: all 11 match. Workbook links and the page images I opened are fine
- Dropped or disabled e1160 as HR offboarding would, then ran the scheduled later runs: the login came back (see mistake)

Inspector 2:

- Built a PostgreSQL 16 cluster from the role list and schema dump, then ran the script: no errors, all 11 checks PASS.
- Ran it a second time and compared schema and role dumps: identical, so a repeat run on the same date changes nothing.
- Compared all 80 request lines, the service account list and the January 20 chat with the grants: all carried at the right level and scope.
- Signed on as representative, supervisor, AR, accountant, controller, investigator, copy editor, item bank, portal, registry and others. Inserts, updates and functions worked where requested, and the forbidden actions I tried were refused.
- Checked the restricted sets: columns and tables are reachable only by the jobs that were named. SELECT \* on person is refused, as the message says.
- Ran pg\_dump as svc\_backup: it completed.
- Created a table and a function as e1114 after SET ROLE certops\_owner: whole-segment roles picked up the table, and PUBLIC got no EXECUTE.
- Recounted feed figures (62 people, 52 with access, 1 later, 9 none), people per segment, the eight changed logins and the 39 without passwords: all correct.
- Checked the section 8 pairs, including e1187 with both jobs: no conflicts, and the people counts are right.
- Ran as\_of=2026-03-09: e1118 can sign on again and e1187 loses the accommodations job, as described.
- Planted a manual grant: the script's checks 3 and 7 flagged it as FAIL.
- Dropped e1160, as HR offboarding would after February 13, then ran as\_of=2026-02-17: the script recreated the login. See the mistake below.
- Read every workbook tab against the script and the inputs, and checked links, page layout and the yellow answer cells: no errors found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Of 62 logins on the HR feed, 52 get access at go-live (34 new to the cluster, 18 already there), 1 is listed but not created, and 9 get none. Positions are matched to the owner requests and DS-07 section 5.
   - The work **agrees**
2. The pending login is e1291 (starts 2026-02-17, after go-live). e1288 starts 2026-01-26 and is created. No access: e1203 (separated); e1243, e1236, e1089, e1206 and e1283 (no owner asked for these positions); e1163, e1212 and c0219 (developers, DS-07 section 6).
   - The work **agrees**
3. Login settings: e1118 is NOLOGIN (leave) but keeps the accommodations job role. VALID UNTIL runs through the end of the day, Eastern, for e1160 (2026-02-13), c0207 (2026-06-30, was 2025-12-31) and c0231 (2026-09-30). Limits are 5 for staff and 3 for contractors. Existing logins to bring into line: e1038, e1052, e1064, e1101 and e1149 from unlimited to 5, e1139 from 10 to 5, and e1149 loses CREATEDB. Memberships for other databases stay.
   - The work **agrees**
4. Restricted sets. Accommodation: e1118 and e1187 at maint, Test Administration Coordinators and Manager at read, the portal at contrib. Identity: Candidate Services Supervisor and the portal at contrib; all three eligibility positions, Test Security Analyst and Conduct Investigators at read. Keys: Test Development Specialists and Item Bank Administrator at contrib, Director of Exam Development and all psychometricians at read, not the Copy Editor. Payment tokens: Accounts Receivable Specialists at read, the portal at contrib. Counsel notes: General Counsel and Conduct Paralegal at contrib.
   - The work **agrees**
5. person, item, item\_option and payment need column-level grants in every role other than the restricted set's own. A table-level SELECT, INSERT or UPDATE exposes the restricted columns, and a later column REVOKE does not undo it.
   - The work **agrees**
6. EXECUTE: release\_scores to the Lead Psychometrician only; issue\_certificate to Credentialing Specialists and Manager; post\_gl\_batch to Staff Accountants and Controller; refresh\_marts to Reporting Analysts. EXECUTE is revoked from PUBLIC now and, for functions certops\_owner creates later, by a database-wide ALTER DEFAULT PRIVILEGES (an IN SCHEMA revoke has no effect). Contrib and maint roles also need USAGE on the numbering sequences.
   - The work **agrees**
7. The separation check is clean for all 52 people, e1187 included. Accounts Receivable Specialists write invoices and payments but not refunds, accountants the reverse, and psychometricians hold keys at read only.
   - The work **agrees**
8. The Compliance Analyst reads ten segments (all but itembank) with no restricted sets. Six service accounts each have a job role; svc\_backup needs only CONNECT. The DBA job role is granted certops\_owner WITH INHERIT FALSE, SET TRUE. One sound build has 58 access roles and 29 staff job roles, with Eligibility Manager and Lead sharing one. It was run twice on PostgreSQL 16 and every login's column privileges matched the requests. Role counts may differ with the grouping chosen.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
