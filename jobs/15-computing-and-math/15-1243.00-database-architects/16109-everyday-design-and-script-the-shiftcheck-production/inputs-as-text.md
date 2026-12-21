# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JVM-DBS-014\_PostgreSQL\_design\_standard.pdf

[Open the file](inputs/JVM-DBS-014_PostgreSQL_design_standard.pdf) · PDF, 56 KB

```
--- page 1 of 3 ---
JVM-DBS-014 rev 3    Internal
Page 1
PostgreSQL Design and Build Standard
Jones Valley Materials Company, Data Platforms & Architecture
Document
Revision
Effective
Owner
Applies to
JVM-DBS-014
3
2 March 2026
Kathleen Vega
New and rebuilt PostgreSQL 16 databases
1  Schemas and names
1.1
Nothing goes in public. Use ref for reference and master data, sec for users and their access, ops for run
control, and one short schema name for the application's own records.
1.2
Names are lower case with underscores. Table names are singular. No quoted identifiers.
1.3
Primary keys are named <table>_id. Suffixes: _cd code, _no business number, _date date, _at date and
time, is_ flag.
1.4
Name every constraint and index: pk_, fk_, ux_, ck_, ix_, then the table, then the columns or purpose.
1.5
Put a COMMENT on every table, and on any column whose use is not plain from its name.
2  Keys and types
2.1
Primary keys are identity columns, int for reference data and bigint for records. A code list may use its
code as the key. A child that is only ever read with its parent may use the parent's key plus a line key.
2.2
Random uuids are not used as primary or foreign keys. If a client makes a uuid, keep it once on the
record as a unique column.
2.3
Date and time is timestamptz. A calendar date is date. Measures are numeric with a stated scale. Float
and character dates are not allowed.
2.4
varchar has the length the business uses. Free text is text. Do not use varchar(255) as a default.
2.5
Short fixed code lists are CHECK constraints. Lists that the business adds to are tables.
2.6
Files over 100 KB go to DocStore. The database holds the reference.
2.7
Text that already exists in a reference table is not copied to records, unless the reference row can change
and the record must not.
3  Integrity
3.1
Every relationship has a foreign key. A column is NOT NULL unless the business rule allows it to be empty.
3.2
A rule that can be stated as a constraint is a constraint. Do not leave it to the application.
3.3
Tables that are updated carry created_at and updated_at. Tables that more than one channel updates
also carry a row_version number for optimistic locking.
4  Indexes
4.1
An index exists for a reason: a query in the workload, a foreign key whose parent rows get deleted, a
unique rule, or the purge. Say which in a comment beside it.
4.2
Besides the primary key and unique constraints, a record table has no more than five indexes.
4.3
Where a query always reads a small, fixed part of a table, use a partial index.
4.4
Do not index a foreign key just because it is one. Parents that are never deleted do not need it.

--- page 2 of 3 ---
JVM-DBS-014 rev 3    Internal
Page 2
5  Partitioning
5.1
Partition a table by month if it will pass 500 million rows or 100 GB, with indexes, inside its retention
period. Below that use a plain table and an index on the purge date.
6  Security
6.1
Each application has a group role that owns its objects (<app>_owner, NOLOGIN) and a group role for
each kind of account. No account connects as the owner. Grants go to group roles only and follow the
approved access matrix.
6.2
PUBLIC has no rights on the database, the schemas or the functions.
6.3
Confidential columns are kept from a role by column grants.
6.4
Limits on which rows a user may see are made with row-level security, enabled and forced. The
application runs SET LOCAL app.user_id at the start of each transaction. If it is not set, no rows come
back.
6.5
Accounts that may see all rows get a policy of their own. BYPASSRLS is not given to anyone.
6.6
SECURITY DEFINER functions set search_path.
7  Retention and purge
7.1
DBA Operations runs one purge job for all databases. It reads ops.retention_policy (Appendix A) and
deletes expired rows from each table listed, in batches, oldest first. A row whose date is null is not
deleted.
7.2
List parent tables only. Dependent rows go with the parent through ON DELETE CASCADE. Where the
dependent record is kept longer than the parent, the foreign key is ON DELETE SET NULL.
7.3
The purge date column leads an index.
8  Sizing
8.1
Give rows and size for each table and its indexes at month 12 and month 36. Tables under 10,000 rows
may be shown as one line.
8.2
Row size = 28 bytes + the columns, with the columns rounded up to a multiple of 8. A variable column
takes its average length + 1. Multiply by the share of rows filled for optional columns.
8.3
Index entry = 12 bytes + the key and included columns, rounded up to a multiple of 8, then divided by
0.9. For a partial index count only the rows in it.
8.4
Disk to order = month 36 tables and indexes x 1.30 for bloat and free space, x 1.25 for WAL and
temporary files, then up to the next disk size: 32, 64, 128, 256, 512 or 1,024 GB. Work in GB of 1,0243
bytes.
8.5
If files go to DocStore, give Storage the file count and volume at month 12 and month 36 as well.
9  Build script
9.1
One plain SQL file, run with psql by DBA Operations against an empty database that they have already
made. The database name differs by environment, so do not write it into the script.
9.2
It stops at the first error and leaves nothing behind. No DROP statements.
9.3
The header gives the application, version, date, author and change number.
9.4
It makes the group roles if they are not there. It does not make logins or set passwords.

--- page 3 of 3 ---
JVM-DBS-014 rev 3    Internal
Page 3
9.5
It loads code lists that are part of the design and the rows for ops.retention_policy. It loads no other
data.
9.6
Server settings, replication, backup and monitoring belong to DBA Operations and stay out of the script.
Appendix A  ops.retention_policy
Use this definition as it stands. The purge job depends on it.
CREATE TABLE ops.retention_policy (
    schema_name   varchar(63)  NOT NULL,
    table_name    varchar(63)  NOT NULL,
    date_column   varchar(63)  NOT NULL,
    keep_months   int          NOT NULL,
    records_code  varchar(12)  NOT NULL,   -- records schedule number
    batch_rows    int          NOT NULL DEFAULT 2000,
    is_enabled    boolean      NOT NULL DEFAULT true,
    CONSTRAINT pk_retention_policy PRIMARY KEY (schema_name, table_name),
    CONSTRAINT ck_retention_policy_months CHECK (keep_months > 0)
);
```

## ShiftCheck\_access\_matrix.xlsx

[Open the file](inputs/ShiftCheck_access_matrix.xlsx) · Excel workbook, 9 KB

**Sheet: Table access**

| ShiftCheck database access matrix   SEC-REQ-2291 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| J. Olson, Information Security, 5 Aug 2026. Approved for TEST and PROD. |   |   |   |   |   |   |
| S select, I insert, U update, D delete. Blank means no access. |   |   |   |   |   |   |
| Defect history is written by the database, never by an account. Rows that fall with a parent at purge need no right of their own. |   |   |   |   |   |   |
| Where an update is limited to named columns, updated\_at and row\_version come with it. |   |   |   |   |   |   |
| Table (business name) | App | SAP interface | Identity feed | Power BI | Purge job | Support |
| Site | S | S | S | S |   | S |
| Equipment class | S | S |   | S |   | S |
| Equipment | S | S, I, U |   | S |   | S |
| Work area | S, I, U |   |   | S |   | S |
| Checklist | S, I, U (retire only) |   |   | S |   | S |
| Checklist line | S, I |   |   | S |   | S |
| User | S |   | S, I, U | S (not confidential) |   | S (not confidential) |
| User and site | S |   | S, I, D | S |   | S |
| Inspection | S, I |   |   | S | S, D | S |
| Inspection answer | S, I |   |   | S |   | S |
| Defect | S, I, U | S, U (site, SAP order no.) |   | S | S, D | S |
| Defect history | S |   |   | S |   | S |
| Workplace exam | S, I |   |   | S | S, D | S |
| Exam condition | S, I, U |   |   | S |   | S |
| Photo reference | S, I |   |   | S |   | S |
| Retention policy |   |   |   |   | S | S |

**Sheet: Accounts**

| Accounts and group roles |   |   |   |   |
|---|---|---|---|---|
| DBA Operations creates the logins and puts them in the group roles. The build makes the group roles. |   |   |   |   |
| Column in matrix | Login | Group role | Rows it may see | Use |
| App | svc\_shiftcheck\_app | shiftcheck\_app | Only the sites the signed-in user is assigned to | Tablets and web, through PgBouncer |
| SAP interface | svc\_sap\_pm | shiftcheck\_sap | All sites | Equipment changes, transfers, order numbers |
| Identity feed | svc\_hr\_feed | shiftcheck\_identity | Does not touch site-scoped tables | Nightly from Workday, 01:30 Central |
| Power BI | svc\_powerbi | shiftcheck\_report | All sites | Connects to the read replica only |
| Purge job | svc\_pgpurge | shiftcheck\_purge | All sites | Nightly, DBA Operations |
| Support | Named admins | shiftcheck\_support | All sites | Read only |

**Sheet: Site scope**

| Tables limited by site |   |
|---|---|
| Enforced in the database, not only in the app. |   |
| A user flagged All Sites sees every site. The flag comes in the identity feed (Corporate Safety, Internal Audit). |   |
| Table | Limited by site |
| Inspection | Yes |
| Inspection answer | Yes, by its inspection |
| Defect | Yes |
| Defect history | Yes, by the site on the history row or its defect |
| Workplace exam | Yes |
| Exam condition | Yes, by its exam |
| Photo reference | Yes, by its defect or condition |
| All other tables | No |

**Sheet: Data classes**

| Data classification |   |   |
|---|---|---|
| Confidential columns are not readable by Power BI or Support. |   |   |
| Table | Column | Class |
| User | Employee number | Confidential |
| User | Email | Confidential |
| User | Mobile phone | Confidential |
| User | Display name | Internal |
| All other columns |   | Internal |

## ShiftCheck\_production\_requirements.docx

[Open the file](inputs/ShiftCheck_production_requirements.docx) · Word document, 40 KB

Jones Valley Materials Company, Birmingham, AL

[TABLE]

#### 1 Background

ShiftCheck records the inspection an operator makes of a machine before using it, and the workplace exam a competent person makes of each work area every shift. It replaces paper books. Twelve sites in Alabama and Georgia have used the pilot since 16 February 2026. All 372 sites go live between 19 October and 11 December 2026.

At quarries and sand and gravel plants these are records that a federal mine inspector can ask to see. The wording, the names and the times on a record have to hold up.

#### 2 What we keep and what goes away

The pilot's scope of data carries over, less the following.

| **Pilot item**        | **Production**                                                                                |
|-----------------------|-----------------------------------------------------------------------------------------------|
| PIN sign-in, pin_hash | Gone. Sign-in is company single sign-on.                                                      |
| users.role            | Gone. Business roles come in the sign-in token and the app applies them.                      |
| Drawn signatures      | Gone. The signed-in user and the submit time stand as the signature. Legal agreed on 22 July. |
| device_info           | Keep only the tablet's asset tag, such as TAB-00417.                                          |
| Photo images          | Move to DocStore. See rule 16.                                                                |
| app_log               | Goes to Splunk.                                                                               |

#### 3 Business rules

1\. Each equipment class has a checklist. Only one version of a class's checklist is in force at a time. A published version is never edited. A change means a new version, and the old one is retired.

2\. A completed inspection has to reprint with the wording the operator saw, even years later.

3\. A unit can be inspected more than once in a shift, for instance when the operator changes. Keep them all.

4\. Each checklist line gets one answer in an inspection, with an optional comment.

5\. An inspection reaches the database when it is submitted, with all of its answers, in one transaction. It is never changed after that. The same goes for a workplace exam.

6\. Tablets work offline. The tablet makes a uuid for each inspection, exam, defect and condition and keeps sending until it gets an answer. A record that arrives twice must be stored once. In the pilot about 2% of inspections ended up with a doubled set of answers.

7\. A defect comes from an inspection or is reported on its own by someone walking past. Either way we need the unit, who reported it, when, and the checklist line if there was one. That has to survive the inspection being purged (section 5).

8\. A closed defect has the date it was corrected and who corrected it. A defect that is not closed has neither.

9\. Keep a history of every change to a defect: the values before the change, when, and which user or interface made it. It stays as long as the defect does.

10\. About 900 units a year move between sites. Open defects move with the unit, so the receiving site sees them. The SAP interface makes that change. Inspections and closed defects stay with the site where they were.

11\. SAP order numbers have 12 digits. One order may cover several defects.

12\. There is one workplace exam per work area per shift date and shift. A second one is refused. Most exams find nothing. Anything found later in the shift is added to the same exam as a condition.

13\. A condition says what was found and whether the miners affected were told. The date corrected and the person who corrected it are filled in together.

14\. The shift date is the local date on which the shift began, so a night shift keeps one shift date past midnight. Sites are in the Eastern, Central and Mountain time zones. Screens show site local time.

15\. Every quarry and sand and gravel plant has a seven-digit MSHA mine ID, and no two sites share one. Asphalt plants and yards normally have none.

16\. A photo belongs to one defect or to one condition. The app puts the image in DocStore. The database keeps the object key, content type, size in bytes, SHA-256 and time taken.

17\. Users, sites, units and work areas are made inactive, never deleted.

18\. Unit numbers are unique across the company, up to 10 characters. Site numbers have four digits. A meter reads hours or miles to one decimal, and it can go down when a meter is replaced.

#### 4 Codes

| **Field**         | **Values**                                                                            |
|-------------------|---------------------------------------------------------------------------------------|
| Site type         | QRY quarry, SND sand and gravel, ASP asphalt plant, YRD rail or sales yard            |
| Shift             | D day, E evening, N night                                                             |
| Inspection result | PASS, REPAIR (may run, needs repair), HOLD (do not operate)                           |
| Answer            | OK, DEF (defect), NA                                                                  |
| Defect severity   | A (tag out), B (repair within 7 days), C (repair at next service)                     |
| Defect status     | OPEN, DEFERRED, CLOSED                                                                |
| Unit status       | ACTIVE, DOWN, RETIRED                                                                 |
| Meter unit        | H hours, M miles                                                                      |
| Equipment class   | The 14 classes on the Fleet sheet of the volumes workbook. Load these with the build. |

Igor's team loads sites, units, work areas, users, checklists and any pilot records we keep. None of that is part of the build.

#### 5 Records retention

Set by Oscar Hall, Records Management, 29 July 2026.

| **Record**                                                | **Schedule** | **Keep**  | **Counted from**                                     |
|-----------------------------------------------------------|--------------|-----------|------------------------------------------------------|
| Inspection and its answers                                | SAF-210      | 36 months | Shift date                                           |
| Workplace exam, its conditions and their photo references | SAF-215      | 36 months | Shift date                                           |
| Defect, its history and its photo references              | MNT-140      | 60 months | Date corrected. A defect that is not closed is kept. |

A defect therefore outlives the inspection that raised it.

#### 6 Use and service level

About 4,300 people will use ShiftCheck, on 1,900 tablets and in the browser. Expect up to 650 at once around the 06:00 shift start. The app connects through PgBouncer in transaction mode with one service account and passes the signed-in user on each transaction.

Each user is assigned to one or more sites. The nightly identity feed sends one row per person per site, with area and region managers already expanded to their sites. A few people are flagged for all sites.

ShiftCheck is a Tier 2 system: 99.9% availability, 5 minutes of data loss at most, back in service within 1 hour. DBA Operations provides this with the standard PostgreSQL 16 pair, read replica and backups.

## ShiftCheck\_volumes.xlsx

[Open the file](inputs/ShiftCheck_volumes.xlsx) · Excel workbook, 11 KB

**Sheet: Fleet**

| ShiftCheck fleet in scope, all 372 sites |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: SAP PM equipment master, 31 Jul 2026. V. Bradley, Maintenance Systems. |   |   |   |   |   |
| Operating days and shifts are averages per unit in service. One inspection per unit per shift worked. |   |   |   |   |   |
| Checklist lines are for the version that goes live. |   |   |   |   |   |
| Class | Description | Units in service | Operating days a year | Shifts per operating day | Checklist lines |
| HT | Haul truck, rigid frame | 742 | 248 | 1.45 | 34 |
| WL | Wheel loader | 1186 | 251 | 1.4 | 31 |
| EX | Excavator | 318 | 236 | 1.3 | 29 |
| DZ | Dozer | 274 | 205 | 1.15 | 28 |
| MG | Motor grader | 88 | 190 | 1.05 | 27 |
| WT | Water truck | 361 | 228 | 1.2 | 30 |
| DR | Blasthole drill | 69 | 214 | 1.2 | 36 |
| PC | Portable crusher or screen | 156 | 196 | 1.25 | 33 |
| SS | Skid steer | 402 | 187 | 1.1 | 22 |
| FL | Forklift or telehandler | 447 | 221 | 1.1 | 20 |
| CR | Mobile crane | 64 | 118 | 1 | 38 |
| ST | Service or lube truck | 392 | 232 | 1.15 | 26 |
| RM | Railcar mover or locomotive | 41 | 226 | 1.2 | 32 |
| LV | Light vehicle | 1914 | 239 | 1.1 | 14 |
|   | Total units | 6454 |   |   |   |

**Sheet: Sites and areas**

| Sites and workplace exam areas |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: Safety &amp; Health site register, 31 Jul 2026. |   |   |   |   |   |
| One exam per area per shift worked. |   |   |   |   |   |
| Site type | Description | Sites | Work areas per site | Operating days a year | Shifts per operating day |
| QRY | Quarry, large (over 1.5M tons a year) | 61 | 17 | 271 | 1.6 |
| QRY | Quarry, standard | 148 | 10 | 252 | 1.15 |
| SND | Sand and gravel plant | 57 | 7 | 246 | 1.1 |
| ASP | Asphalt plant | 64 | 5 | 212 | 1.2 |
| YRD | Rail or sales yard | 42 | 4 | 255 | 1 |
|   | Total sites | 372 |   |   |   |

**Sheet: Planning rates**

| Planning rates agreed with Safety and Maintenance |   |   |
|---|---|---|
| I. Hart, A. Jordan, V. Bradley, 4 Aug 2026. Set from the pilot and rounded. |   |   |
| Size the database as if all 372 sites are live from the first day. |   |   |
| Rate | Value | Note |
| Defects per 100 inspections | 8.5 | Walk-up defects are counted in this figure |
| Changes per defect over its life | 3.2 | Each one is a history row |
| Photos per defect | 0.7 |   |
| Conditions per 100 workplace exams | 6.1 |   |
| Photos per condition | 0.9 |   |
| Average photo size, MB | 1.4 | DocStore, not the database |
| Average defect life, days from report to closed | 19 |   |
| Growth in units and work areas a year | 0.03 | Acquisitions. First applies in the second year |
| Users | 4300 |   |
| User and site pairs in the identity feed | 6100 |   |

**Sheet: Pilot table sizes**

| Pilot database, tables at 7 Aug 2026 |   |   |   |
|---|---|---|---|
| 12 sites, live since 16 Feb 2026. From pg\_stat\_user\_tables and pg\_table\_size / pg\_indexes\_size. |   |   |   |
| Table size includes TOAST. |   |   |   |
| Table | Rows | Table MB | Index MB |
| users | 441 | 0.2 | 0.1 |
| sites | 12 | 0.1 | 0.1 |
| equipment | 214 | 0.1 | 0.1 |
| checklists | 14 | 0.1 | 0.1 |
| checklist\_items | 383 | 0.2 | 0.1 |
| inspections | 28914 | 208.6 | 3.9 |
| inspection\_answers | 741655 | 129.4 | 82.6 |
| defects | 2471 | 1.1 | 0.3 |
| work\_areas | 118 | 0.1 | 0.1 |
| exams | 17326 | 121.9 | 1 |
| exam\_conditions | 1049 | 0.4 | 0.1 |
| photos | 2663 | 3742 | 0.3 |
| app\_log | 9318442 | 2874.5 | 200.1 |

**Sheet: Pilot column widths**

| Average stored width of the variable columns |   |   |   |
|---|---|---|---|
| Filled = share of rows that are not null. Width = average bytes in the rows that are filled. |   |   |   |
| DocStore object keys run to 74 characters. |   |   |   |
| Table | Column | Filled % | Average bytes |
| inspections | notes | 22 | 61 |
| inspections | signature | 100 | 5890 |
| inspections | device\_info | 100 | 164 |
| inspection\_answers | item\_text | 100 | 66 |
| inspection\_answers | comment | 2.1 | 43 |
| defects | description | 100 | 72 |
| defects | correction | 91 | 58 |
| exams | notes | 17 | 54 |
| exams | signature | 100 | 5710 |
| exam\_conditions | description | 100 | 88 |
| exam\_conditions | correction | 87 | 61 |
| photos | filename | 100 | 31 |
| equipment | unit\_no | 100 | 7 |
| users | full\_name | 100 | 16 |
| checklist\_items | item\_text | 100 | 66 |

## shiftcheck\_pilot\_queries.sql

[Open the file](inputs/shiftcheck_pilot_queries.sql) · SQL code, 4 KB

```
-- ShiftCheck query workload
-- Igor Hart, Application Development     7 Aug 2026
--
-- Pulled from pg_stat_statements on the pilot (12 sites, 16 Feb - 7 Aug 2026)
-- and tidied by hand. Table and column names are the pilot's. We will move the
-- data layer to the production names once the build script is out.
--
-- calls/day = expected with all 372 sites live. Roughly 45% of the day's
-- inspections arrive between 05:00 and 07:30 Central.
-- target    = 95th percentile at the database, agreed with Safety.
-- pilot     = mean on the pilot server last week.


-- Q1  Tablet sync: has this inspection already been received?
--     :client_id is the uuid the tablet made when the operator tapped Start.
--     calls/day 9,500    target 20 ms    pilot 1 ms
SELECT id, submitted_at
FROM   inspections
WHERE  id = :client_id;


-- Q2  Shift board: every inspection at one site for a shift. Refreshes each
--     minute on the supervisor's screen. Joined in the app to the site's units
--     to show which have not been inspected yet.
--     calls/day 142,000    target 100 ms    pilot 310 ms
SELECT i.id, i.equipment_id, i.result, i.submitted_at
FROM   inspections i
WHERE  i.site_id = :site_id
AND    i.shift_date = :shift_date
AND    i.shift = :shift;


-- Q3  Last inspection on a unit, shown when the operator scans the unit tag.
--     calls/day 8,800    target 50 ms    pilot 240 ms
SELECT i.id, i.submitted_at, i.result, i.meter
FROM   inspections i
WHERE  i.equipment_id = :equipment_id
ORDER  BY i.submitted_at DESC
LIMIT  1;


-- Q4  Open one inspection with all of its answers.
--     calls/day 3,200    target 100 ms    pilot 12 ms
SELECT i.*, a.item_text, a.answer, a.comment
FROM   inspections i
JOIN   inspection_answers a ON a.inspection_id = i.id
JOIN   checklist_items c    ON c.id = a.item_id
WHERE  i.id = :inspection_id
ORDER  BY c.seq;


-- Q5  Open defects at a site, worst first, oldest first within severity.
--     calls/day 21,000    target 100 ms    pilot 35 ms
SELECT d.id, d.equipment_id, d.severity, d.status, d.description,
       d.reported_at, d.sap_order_no
FROM   defects d
WHERE  d.site_id = :site_id
AND    d.status <> 'Closed'
ORDER  BY d.severity, d.reported_at;


-- Q6  Open defects on one unit. The operator has to see these before starting
--     a new inspection.
--     calls/day 8,800    target 50 ms    pilot 33 ms
SELECT d.id, d.severity, d.description, d.reported_at
FROM   defects d
WHERE  d.equipment_id = :equipment_id
AND    d.status <> 'Closed';


-- Q7  Workplace exam board: which areas at the site are done for this shift.
--     calls/day 96,000    target 100 ms    pilot 190 ms
SELECT e.work_area_id, e.submitted_at, e.user_name
FROM   exams e
WHERE  e.site_id = :site_id
AND    e.shift_date = :shift_date
AND    e.shift = :shift;


-- Q8  Inspector's records request: all exams at one site for a date range, with
--     any conditions found. Range is nearly always the last 12 months. The same
--     request is also run for inspections.
--     calls/month 60    target 10 s    pilot 2.4 s
SELECT e.shift_date, e.shift, w.name AS work_area, e.user_name,
       c.description, c.corrected_at
FROM   exams e
JOIN   work_areas w           ON w.id = e.work_area_id
LEFT   JOIN exam_conditions c ON c.exam_id = e.id
WHERE  e.site_id = :site_id
AND    e.shift_date BETWEEN :from_date AND :to_date
ORDER  BY e.shift_date, e.shift, w.name;


-- Q9  SAP interface: open defects of severity A or B with no order yet, all
--     sites. Runs every 5 minutes.
--     calls/day 288    target 500 ms    pilot 28 ms
SELECT d.id, d.equipment_id, d.severity, d.description, d.reported_at
FROM   defects d
WHERE  d.status <> 'Closed'
AND    d.severity IN ('A', 'B')
AND    d.sap_order_no IS NULL
ORDER  BY d.reported_at;


-- Q10 Monthly defect rate by checklist item, all sites, one calendar month.
--     Power BI, against the read replica.
--     calls/month 40    target 2 min    pilot 6 s
SELECT a.item_id, count(*) AS defects_found
FROM   inspection_answers a
JOIN   inspections i ON i.id = a.inspection_id
WHERE  a.answer = 'DEF'
AND    i.shift_date BETWEEN :from_date AND :to_date
GROUP  BY a.item_id;
```

## shiftcheck\_pilot\_schema.sql

[Open the file](inputs/shiftcheck_pilot_schema.sql) · SQL code, 14 KB

```
--
-- PostgreSQL database dump
--

\restrict rRHUON2Ld5PzdOmSKfsqxI1SxlxcIiLYGPcr4mHNhMMj0ctkwp9VQN6SWvOCoMt

-- Dumped from database version 16.14 (Debian 16.14-1.pgdg12+1)
-- Dumped by pg_dump version 16.14 (Debian 16.14-1.pgdg12+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: app_log; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.app_log (
    id bigint NOT NULL,
    level character varying(255),
    message text,
    context jsonb,
    created_at timestamp without time zone DEFAULT now()
);


--
-- Name: app_log_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.app_log_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: app_log_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.app_log_id_seq OWNED BY public.app_log.id;


--
-- Name: checklist_items; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.checklist_items (
    id integer NOT NULL,
    checklist_id integer,
    seq integer,
    item_text text,
    critical boolean DEFAULT false,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: checklist_items_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.checklist_items_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: checklist_items_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.checklist_items_id_seq OWNED BY public.checklist_items.id;


--
-- Name: checklists; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.checklists (
    id integer NOT NULL,
    equipment_class character varying(255),
    title character varying(255),
    version integer DEFAULT 1,
    active boolean DEFAULT true,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: checklists_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.checklists_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: checklists_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.checklists_id_seq OWNED BY public.checklists.id;


--
-- Name: defects; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.defects (
    id uuid DEFAULT gen_random_uuid() NOT NULL,
    inspection_id uuid,
    equipment_id integer,
    site_id integer,
    item_id integer,
    description text,
    severity character varying(255),
    status character varying(255) DEFAULT 'Open'::character varying,
    reported_by character varying(255),
    reported_at timestamp without time zone,
    corrected_by character varying(255),
    corrected_at timestamp without time zone,
    correction text,
    sap_order_no character varying(255),
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: equipment; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.equipment (
    id integer NOT NULL,
    unit_no character varying(255),
    class character varying(255),
    make character varying(255),
    model character varying(255),
    serial_no character varying(255),
    site_id integer,
    status character varying(255),
    meter double precision,
    meter_unit character varying(255),
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: equipment_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.equipment_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: equipment_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.equipment_id_seq OWNED BY public.equipment.id;


--
-- Name: exam_conditions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.exam_conditions (
    id uuid DEFAULT gen_random_uuid() NOT NULL,
    exam_id uuid,
    description text,
    miners_notified boolean,
    corrected_at timestamp without time zone,
    corrected_by character varying(255),
    correction text,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: exams; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.exams (
    id uuid DEFAULT gen_random_uuid() NOT NULL,
    site_id integer,
    work_area_id integer,
    user_id uuid,
    user_name character varying(255),
    shift_date character varying(255),
    shift character varying(255),
    started_at timestamp without time zone,
    submitted_at timestamp without time zone,
    notes text,
    signature bytea,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: inspection_answers; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.inspection_answers (
    id uuid DEFAULT gen_random_uuid() NOT NULL,
    inspection_id uuid,
    item_id integer,
    item_text text,
    answer character varying(255),
    comment text,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: inspections; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.inspections (
    id uuid DEFAULT gen_random_uuid() NOT NULL,
    equipment_id integer,
    unit_no character varying(255),
    site_id integer,
    user_id uuid,
    user_name character varying(255),
    checklist_id integer,
    shift_date character varying(255),
    shift character varying(255),
    started_at timestamp without time zone,
    submitted_at timestamp without time zone,
    meter double precision,
    result character varying(255),
    notes text,
    signature bytea,
    device_info jsonb,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: photos; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.photos (
    id uuid DEFAULT gen_random_uuid() NOT NULL,
    parent_type character varying(255),
    parent_id uuid,
    filename character varying(255),
    content_type character varying(255),
    image bytea,
    taken_at timestamp without time zone,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: sites; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.sites (
    id integer NOT NULL,
    code character varying(255),
    name character varying(255),
    site_type character varying(255),
    region character varying(255),
    state character varying(255),
    msha_id character varying(255),
    timezone character varying(255),
    active boolean DEFAULT true,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: sites_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.sites_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: sites_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.sites_id_seq OWNED BY public.sites.id;


--
-- Name: users; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.users (
    id uuid DEFAULT gen_random_uuid() NOT NULL,
    username character varying(255) NOT NULL,
    full_name character varying(255),
    employee_no character varying(255),
    email character varying(255),
    phone character varying(255),
    pin_hash character varying(255),
    role character varying(255),
    site_id integer,
    active boolean DEFAULT true,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: work_areas; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.work_areas (
    id integer NOT NULL,
    site_id integer,
    name character varying(255),
    active boolean DEFAULT true,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone
);


--
-- Name: work_areas_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.work_areas_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: work_areas_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.work_areas_id_seq OWNED BY public.work_areas.id;


--
-- Name: app_log id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.app_log ALTER COLUMN id SET DEFAULT nextval('public.app_log_id_seq'::regclass);


--
-- Name: checklist_items id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.checklist_items ALTER COLUMN id SET DEFAULT nextval('public.checklist_items_id_seq'::regclass);


--
-- Name: checklists id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.checklists ALTER COLUMN id SET DEFAULT nextval('public.checklists_id_seq'::regclass);


--
-- Name: equipment id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.equipment ALTER COLUMN id SET DEFAULT nextval('public.equipment_id_seq'::regclass);


--
-- Name: sites id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sites ALTER COLUMN id SET DEFAULT nextval('public.sites_id_seq'::regclass);


--
-- Name: work_areas id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.work_areas ALTER COLUMN id SET DEFAULT nextval('public.work_areas_id_seq'::regclass);


--
-- Name: app_log app_log_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.app_log
    ADD CONSTRAINT app_log_pkey PRIMARY KEY (id);


--
-- Name: checklist_items checklist_items_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.checklist_items
    ADD CONSTRAINT checklist_items_pkey PRIMARY KEY (id);


--
-- Name: checklists checklists_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.checklists
    ADD CONSTRAINT checklists_pkey PRIMARY KEY (id);


--
-- Name: defects defects_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.defects
    ADD CONSTRAINT defects_pkey PRIMARY KEY (id);


--
-- Name: equipment equipment_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.equipment
    ADD CONSTRAINT equipment_pkey PRIMARY KEY (id);


--
-- Name: exam_conditions exam_conditions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.exam_conditions
    ADD CONSTRAINT exam_conditions_pkey PRIMARY KEY (id);


--
-- Name: exams exams_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.exams
    ADD CONSTRAINT exams_pkey PRIMARY KEY (id);


--
-- Name: inspection_answers inspection_answers_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.inspection_answers
    ADD CONSTRAINT inspection_answers_pkey PRIMARY KEY (id);


--
-- Name: inspections inspections_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.inspections
    ADD CONSTRAINT inspections_pkey PRIMARY KEY (id);


--
-- Name: photos photos_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.photos
    ADD CONSTRAINT photos_pkey PRIMARY KEY (id);


--
-- Name: sites sites_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sites
    ADD CONSTRAINT sites_pkey PRIMARY KEY (id);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- Name: work_areas work_areas_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.work_areas
    ADD CONSTRAINT work_areas_pkey PRIMARY KEY (id);


--
-- Name: idx_answers_answer; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_answers_answer ON public.inspection_answers USING btree (answer);


--
-- Name: idx_answers_inspection; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_answers_inspection ON public.inspection_answers USING btree (inspection_id);


--
-- Name: idx_defects_status; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_defects_status ON public.defects USING btree (status);


--
-- Name: idx_inspections_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_inspections_created_at ON public.inspections USING btree (created_at);


--
-- Name: idx_inspections_status; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_inspections_status ON public.inspections USING btree (result);


--
-- Name: idx_photos_parent_type; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_photos_parent_type ON public.photos USING btree (parent_type);


--
-- Name: users_username_key; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX users_username_key ON public.users USING btree (username);


--
-- Name: checklist_items checklist_items_checklist_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.checklist_items
    ADD CONSTRAINT checklist_items_checklist_id_fkey FOREIGN KEY (checklist_id) REFERENCES public.checklists(id);


--
-- Name: work_areas work_areas_site_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.work_areas
    ADD CONSTRAINT work_areas_site_id_fkey FOREIGN KEY (site_id) REFERENCES public.sites(id);


--
-- PostgreSQL database dump complete
--

\unrestrict rRHUON2Ld5PzdOmSKfsqxI1SxlxcIiLYGPcr4mHNhMMj0ctkwp9VQN6SWvOCoMt
```
