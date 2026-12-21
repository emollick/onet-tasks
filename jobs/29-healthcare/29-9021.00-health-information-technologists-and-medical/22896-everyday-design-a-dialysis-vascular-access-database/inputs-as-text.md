# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AccessTrack\_requirements\_v1.2.docx

[Open the file](inputs/AccessTrack_requirements_v1.2.docx) · Word document, 45 KB

**AccessTrack  
Database requirements**

| **Document** | **REQ-2026-041, version 1.2, 2 July 2026**                                                                                                                                                    |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Written by   | Benjamin Rice, Health Data Architecture                                                                                                                                                       |
| Agreed with  | Evelyn Soto (Vascular Access Program), Astrid Powell (Application Development), Dwight Martin (Information Security), Stephen Dixon (Quality), Pamela Stewart (Health Information Management) |
| Database     | PostgreSQL 16, schema prefix vat                                                                                                                                                              |

#### 1. What this is for

Each of our 212 dialysis clinics keeps its own spreadsheet of patients’ vascular accesses. The access manager in a clinic knows her patients well, but nobody can see a patient’s history after a transfer, catheter days are counted by hand, and the quality department retypes the numbers every month. AccessTrack replaces the spreadsheets with one application and one database.

Application Development builds the screens. This document says what the database has to hold, who may see it, how fast it has to answer and how long it has to keep things. Pilot: ten South Bay clinics on 5 October 2026. All clinics by 1 March 2027.

#### 2. Who uses it

| **Role**                      | **Who**                                                | **Users** | **May see**                                                                                                                                                         | **May change**                                                                                                    |
|-------------------------------|--------------------------------------------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Clinic access nurse**       | Charge nurses, access coordinators                     | 640       | Patients whose home clinic is one of the nurse’s assigned clinics, and patients visiting one of those clinics while the visit lasts. After a transfer out, see OI-3 | Accesses, access in use, procedures, flow results, infection events, referrals and access plans of those patients |
| **Clinic viewer**             | Technicians, dietitians, social workers, nephrologists | 590       | Same patients as the access nurse                                                                                                                                   | Nothing                                                                                                           |
| **Regional access manager**   | Vascular Access Program                                | 16        | All patients whose home clinic is in the manager’s region or regions                                                                                                | Same as the access nurse                                                                                          |
| **Access center coordinator** | Staff of our nine outpatient access centers            | 38        | Patients with a referral to the coordinator’s own center, from the day it is made until 90 days after it is closed                                                  | Procedures done at that center. Status, appointment date and outcome of referrals to that center                  |
| **Quality analyst**           | Quality department                                     | 9         | All clinics, through reporting views that carry no name, MRN or date of birth                                                                                       | Nothing                                                                                                           |
| **HIM correction specialist** | Health Information Management                          | 6         | All patients                                                                                                                                                        | Voids entries made in error, handles merged charts, sets legal hold. Enters no new clinical data                  |
| **Application administrator** | Application Support                                    | 5         | Users, clinic assignments, code lists. No patient data                                                                                                              | The same                                                                                                          |

Nurses float. A user can be assigned to any number of clinics, each assignment with a start date and, once it ends, an end date. A regional manager can have more than one region. An access center coordinator has one center. Each user has one role.

#### 3. What the database holds

##### 3.1 Patients

Everything in the nightly census feed (see the interface layout). The application never edits these fields. When two charts are merged in the chart system, the retired MRN must still find the patient. HIM can put a legal hold on a patient.

##### 3.2 Home clinic and visits

The patient’s home clinic over time, with from and to dates, and visits to other clinics with from and through dates.

##### 3.3 Facilities and outside providers

Our clinics and access centers, with region and time zone (facility_list.csv, loaded by the DBAs). Outside surgical practices and hospitals that place or repair accesses. Application administrators keep that list, and it starts empty.

##### 3.4 Users

Network login, name, e-mail, role, active or not, and the clinics, regions or center the user is assigned to.

##### 3.5 Accesses

One record for each fistula, graft or catheter a patient has or has had: type, site, side, date placed, who placed it, date first used, status, date ended and reason, the catheter it replaced if any, and a note of up to 1,000 characters.

##### 3.6 Access in use

Which access the patient is dialyzed through, from which date to which date. A patient who goes from catheter to fistula and back to a catheter has three periods.

##### 3.7 Procedures

Date, type, the access it was done on, where it was done (one of our centers or an outside provider), the referral that led to it if there was one, result, note.

##### 3.8 Flow and pressure results

Date, access, method, and the result: flow in mL/min or a venous pressure ratio to two decimals.

##### 3.9 Treatments

One record per in-center treatment from the hourly feed, with the findings of the pre-treatment access check, tied to the access record it was given through.

##### 3.10 Infection events

Date, access, clinic where it was found, kind of event, organisms, whether the patient was hospitalized, whether it counts as a new event and, if not, which earlier event it belongs to.

##### 3.11 Referrals

Date made, clinic, reason, urgency, referred to (one of our centers or an outside provider), status, appointment date, date closed, outcome.

##### 3.12 Access plan

The patient’s current plan: next access intended, next step, target date, date last discussed, whether the patient declines. Earlier plans are kept.

#### 4. Rules

| **No.**   | **Rule**                                                                                                                                                                                                                                                                                                                        |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **BR-01** | A patient can have several accesses at the same time, for example a fistula that is maturing while a catheter is in use. Only one of them is the access in use on any one date.                                                                                                                                                 |
| **BR-02** | A catheter exchanged over a wire gets a new access record that points to the one it replaced. Catheter days are counted across the whole run. See OI-1.                                                                                                                                                                         |
| **BR-03** | Date placed, date first used and date ended come in that order when they are known. The date of something done or found is never in the future.                                                                                                                                                                                 |
| **BR-04** | An ended access has a reason and an end date, and for old records the end date can be unknown (OI-2). An access that has not ended has neither.                                                                                                                                                                                 |
| **BR-05** | Site has to suit the type of access (Appendix A2). Side is left or right for every access.                                                                                                                                                                                                                                      |
| **BR-06** | A procedure is done at one of our access centers or at an outside provider, never both. The same goes for where a patient is referred.                                                                                                                                                                                          |
| **BR-07** | A flow result is low when it is under the limit for that type of access, or when it has dropped by more than 25 percent since the previous result and is under 1,000 mL/min. Limits today: graft 600 mL/min, fistula 500 mL/min. The limits are reviewed every year, and old results keep the limit that applied on their date. |
| **BR-08** | Nothing clinical is ever deleted. An entry made in error is voided, with who, when and why, and stays in the history. Voided entries do not count in BR-01.                                                                                                                                                                     |
| **BR-09** | Two nurses can have the same patient open. The second one to save must not silently overwrite the first.                                                                                                                                                                                                                        |
| **BR-10** | A treatment record can be sent again with corrections, or cancelled. The latest version replaces the earlier one.                                                                                                                                                                                                               |
| **BR-11** | A patient has one current access plan.                                                                                                                                                                                                                                                                                          |

#### 5. Screens, lists and how fast they have to be

Times are for the database’s part at peak load, 95 percent of requests.

| **No.** | **Screen or list**                                                                                                                                                                                                       | **Looks up by**         | **Target** |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|------------|
| **S1**  | Clinic roster: every active patient of a clinic with access in use, type, site, side, catheter days if a catheter, latest flow result and date                                                                           | Clinic                  | 2 s        |
| **S2**  | Patient history: all accesses, periods in use, procedures, flow results, infections, referrals and plans, newest first                                                                                                   | Patient                 | 2 s        |
| **S3**  | Catheter list: catheters in use, longest catheter days first, marked at 60 days and at 90 days or more                                                                                                                   | Clinic or region        | 3 s        |
| **S4**  | Flow list: fistulas and grafts in use with a low last result, or none in the past 35 days                                                                                                                                | Clinic or region        | 3 s        |
| **S5**  | Infection log                                                                                                                                                                                                            | Clinic and month        | 3 s        |
| **S6**  | Find a patient by MRN, current or retired, or by the first letters of the last name with or without date of birth                                                                                                        | MRN or name             | 1 s        |
| **S7**  | Open referrals, oldest first                                                                                                                                                                                             | Clinic or access center | 2 s        |
| **S8**  | Treatments with no matching access: type and side in the feed do not match the access in use that day                                                                                                                    | Clinic and date         | 3 s        |
| **R1**  | Reporting views for Quality: patients, periods of access in use with catheter days, procedures, flow results, infection events. Stephen Dixon writes his own queries on them, on the standby, on the third of each month | All clinics             | 15 min     |

#### 6. Interfaces

Two pipe-delimited files come from the chart system, RenalPath. Field by field they are in RenalPath_interface_layout.xlsx, and an excerpt of each is in the folder. The census file arrives nightly at 02:15 and holds every current patient. The treatment file arrives hourly at five past the hour, 06:05 to 23:05. Both land in staging tables first and are then loaded by a job that Application Development writes. The database needs the staging tables, a record of each load (file, start and end, rows read, loaded and rejected) and a place for rejected rows with the reason.

The clinics’ old spreadsheets will be brought over once, clinic by clinic. HD_access_log_0147.xlsx is a typical one.

#### 7. Volumes

| **What**                                         | **Figure**                                                                              |
|--------------------------------------------------|-----------------------------------------------------------------------------------------|
| **Active patients**                              | 16,800: 14,900 in-center hemodialysis, 700 home hemodialysis, 1,200 peritoneal dialysis |
| **In-center treatments**                         | 3 scheduled a week per in-center patient, 94 percent attended, 52 weeks                 |
| **Patients dialyzed through a fistula or graft** | 12,100, one flow result each a month                                                    |
| **Procedures**                                   | about 19,000 a year                                                                     |
| **Infection events**                             | about 2,600 a year                                                                      |
| **Referrals**                                    | about 14,500 a year                                                                     |
| **Entries and changes made by users**            | about 6,500 a working day                                                               |
| **Patient records opened by users**              | about 28,000 a working day                                                              |
| **Working days**                                 | 6 a week, 312 a year                                                                    |
| **Access records from the old spreadsheets**     | about 26,000. No old treatments are loaded                                              |
| **Users signed on at once**                      | up to 320, at shift change (05:30 to 07:00, 10:30 to 11:30, 15:30 to 16:30)             |
| **Growth**                                       | 4 percent a year, in patients and everything that follows from them                     |

#### 8. Keeping, losing and getting back

- Clinical records are kept for ten years after the patient’s discharge or death, then removed patient by patient on a list approved by HIM. Patients on legal hold are never on that list.

- A clinic can work from its printed roster for part of a shift. AccessTrack has to be back within 4 hours.

- No more than 15 minutes of entries may be lost.

- Maintenance window: Sunday 00:00 to 04:00 Pacific.

#### 9. Not part of this

Peritoneal dialysis catheters, images and scanned reports, billing, messages to outside surgeons, and the programs that load the feeds and the old spreadsheets.

#### 10. Open items on 2 July

Sent to Evelyn Soto. Her answers will be filed with this document and are part of the requirements.

| **No.**  | **Question**                                                                                                      |
|----------|-------------------------------------------------------------------------------------------------------------------|
| **OI-1** | When a catheter is taken out and a new one goes in a few days later, does the count of catheter days start again? |
| **OI-2** | Many old accesses are dated by year or month only. How do we keep that?                                           |
| **OI-3** | What may the old clinic see after a patient transfers?                                                            |
| **OI-4** | How many organisms can one infection event have, and when is an event new?                                        |
| **OI-5** | What is the access in use while a new fistula is being tried with one needle?                                     |

#### Appendix A. Code lists for the first release

##### A1 Access type

| **Code** | **Meaning**                    |
|----------|--------------------------------|
| **AVF**  | Arteriovenous fistula          |
| **AVG**  | Arteriovenous graft            |

… (the rest is in the original file)

## DPS-014\_database\_design\_standard\_rev6.pdf

[Open the file](inputs/DPS-014_database_design_standard_rev6.pdf) · PDF, 86 KB

```
--- page 1 of 3 ---
Pacheco Renal Care   |   Data Platform
Relational database design standard
Number
DPS-014, revision 6
In force
5 January 2026. Replaces revision 5 of 12 August 2024
Owner
Kathleen Elliott, Manager, Data Platform
Security review
Dwight Martin, Information Security
Applies to
Every new PostgreSQL 16 database or schema that goes into production
1. Names

Lower case with underscores. Table names in the singular.

One application, one database, named after the application’s prefix. Four schemas: <prefix> for the 
application’s tables, <prefix>_stage for incoming files, <prefix>_audit for audit tables, <prefix>_report for 
reporting views.

Primary key of a table: <table>_id. A foreign key column has the same name as the key it points to, with a word 
in front where a table points to the same parent twice.

Constraints and indexes are named: pk_, fk_, uq_, ck_, ex_, ix_, followed by the table and the column or 
subject.
2. Data types

Points in time: timestamptz. Calendar dates: date.

Numbers given out by another system (MRN, facility number, provider number) are text, at their full length. 
Leading zeros are part of the number.

Measured values: integer or numeric with a stated scale. No real or double precision.

Yes or no: boolean.

Coded values point to a code table. A code table has the code as its key, a description, a sort order and an 
active flag. Enum types are not used. A short status list that belongs to the platform itself, such as a load status, 
may be a check constraint.

Free text has a stated maximum length.
3. Keys and integrity

Tables have a surrogate key, bigint generated always as identity. Code tables use the code. Partitioned tables 
and link tables may use a natural or combined key.

Every business key has a unique constraint. Every reference between tables is a declared foreign key.

On delete: restrict. Cascades are not used on tables with patient data.

A rule that can be stated in the database is enforced in the database, with a check, unique or exclusion 
constraint, or a trigger where those will not do. Rules left to the application are listed in the design document.
4. Standard columns
Tables that users write to carry created_at, created_by, updated_at, updated_by and row_version. row_version 
starts at 1 and goes up by one with each update. The application sends the version it read and updates nothing if it 
has changed. Tables with clinical entries also carry voided_at, voided_by and void_reason. Tables filled only by a 
feed carry load_id, the load that last wrote the row, in place of created_by and updated_by.
5. Data classes
Class
What
Rules
C3
Direct identifiers: name, MRN, full date of birth, and 
free text that may hold them
Only in the application, staging and audit schemas. Never in 
<prefix>_report. Column comment starts with [C3]
C2
Other data about a patient: clinical values, dates of 
service, home clinic, internal patient key
Row rules of section 6 apply
C1
Data about staff and how we operate
Only to roles that need it
C0
Code lists and reference data
Open to every role of the application
DPS-014   Relational database design standard   Rev. 6   Effective 5 January 2026   Page 1

--- page 2 of 3 ---
Pacheco Renal Care   |   Data Platform
Every column in the data dictionary has a class. Every table and every C3 column has a comment in the database. 
Social Security numbers are not stored. Disks, backups and archived logs are encrypted by the platform, and 
connections use TLS 1.2 or later, so columns are not encrypted one by one.
6. Access

Objects are owned by <prefix>_owner, which cannot log in. No person and no application connects as the 
owner.

Rights are granted to group roles without login, one for each user role in the requirements, plus <prefix>_feed 
for the loading job. Nothing is granted to public. A role gets the least it needs, by column where a role may 
change only part of a row.

The application connects through a pool as one login, svc_<prefix>_app, which has no rights of its own and 
may switch to the group roles. In each transaction it runs SET LOCAL ROLE for the signed-in user’s role and 
SET LOCAL app.user_id to the user’s key in the user table. The loading job logs in as svc_<prefix>_feed. 
Quality analysts use their own network logins, which the DBAs add to the reporting role.

Row-level security is enabled and forced on every table that holds patient rows. A transaction without 
app.user_id sees no patient rows. No role has BYPASSRLS. The feed role has its own policy.

Build scripts create logins without passwords. The DBAs set those.
7. Audit

Each insert, update and void a person makes in a table with patient data writes one row to <prefix>_audit: 
when, who, role, table, key of the row, patient, action, and the old and new values as jsonb. A trigger does this, 
not the application.

Rows written by a feed are not audited one by one. The load record and load_id trace them.

Each time a user opens a patient’s record the application writes one row to the view log in <prefix>_audit: 
when, who, which patient, which screen.

Application roles can add to the audit tables but not read, change or delete. Reading is for <prefix>_auditor, 
held by Information Security.

Audit tables are kept six years and then dropped by partition.
8. Performance

Every foreign key is indexed, or the design document says why not. Every screen and list with a target in the 
requirements is listed with the index or indexes that serve it.

A table expected to pass 5 million rows within five years of go-live is partitioned by range on its clinical or event 
date. No partition should pass 1 million rows. The script creates partitions for the first 24 months and a default 
partition. The platform’s monthly job adds later ones, 12 months ahead.

Staging rows are removed 30 days after they are loaded.

Extensions open to designers: btree_gist, citext, pg_trgm, pgcrypto.
9. Service tiers
Tier 1
Tier 2
Tier 3
May lose
up to 1 minute
up to 15 minutes
up to 24 hours
Back within
30 minutes
4 hours
2 business days
Standby
Synchronous, second data 
center, automatic failover
Asynchronous streaming, second 
data center, failover by the DBA 
on call
None
Log archiving
Every minute
Every 5 minutes
None
Backups 
(pgBackRest)
Full nightly
Full weekly, differential nightly
Full nightly
Restore to any 
moment in
35 days
35 days
Not offered. 14 nightly 
copies
Restore test
Monthly
Quarterly
Yearly
Failover test
Twice a year
Yearly
None
DPS-014   Relational database design standard   Rev. 6   Effective 5 January 2026   Page 2

--- page 3 of 3 ---
Pacheco Renal Care   |   Data Platform
The owner of the application chooses the lowest tier that meets the requirement. A monthly full backup is kept 12 
months in every tier. Primary data center Santa Clara, second data center Reno. Reporting runs on the standby 
where there is one.
10. What comes to design review
Three files, sent to the Data Platform manager two working days before the Wednesday review.
File
Contents
Build script (.sql)
Creates everything from an empty PostgreSQL 16 database in one run: extensions, roles, 
schemas, tables, constraints, indexes, partitions, functions and triggers, row-level security, 
views, grants, comments, contents of the code tables. Runs under psql with 
ON_ERROR_STOP and ends without an error
Design document (.docx)
Scope. Entity relationship diagram. Main design decisions and why. Rules left to the 
application. Row counts and disk size after five years, with the arithmetic, and the partitioning 
that follows from them. Indexes by screen. Table of rights by role, with the row rules. Service 
tier, backup, recovery and tests. Retention and removal
Data dictionary (.xlsx)
One sheet of tables. One sheet of columns: table, column, type, required or not, key, code 
table, class, meaning. One sheet of codes. One sheet of sources: every column of each 
incoming file or old spreadsheet, the table and column it goes to, and how it is converted, or 
why it is not carried over
DPS-014   Relational database design standard   Rev. 6   Effective 5 January 2026   Page 3
```

## HD\_access\_log\_0147.xlsx

[Open the file](inputs/HD_access_log_0147.xlsx) · Excel workbook, 19 KB

**Sheet: HD Access Log**

| HD ACCESS LOG   Clinic 0147 San Jose - Blossom Hill |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Updated 7/6/26 G. Richards RN. Names, MRNs and DOBs scrambled before sending (test names only). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Patient | MRN | DOB | Shift | Access | Side | AV placed | 1st used | Placed by | CVC placed | CVC days (as of 7/6) | Last flow mL/min | Flow date | Interventions | Infection 2026 | Plan / notes |
| ZZTEST025, PTF | 00773511 | 1944-12-20 | MWF1 | CVC RIJ tunneled | R |   |   | PRC San Jose | 2025-07-15 | 356 |   |   |   |   | see AVF row |
| ZZTEST025, PTF | 00773511 | 1944-12-20 | MWF1 | BC AVF | L | 2026-05-05 |   | Valley Vascular |   |   |   |   |   |   | maturing - start 1 needle per MD 7/8 |
| ZZTEST027, PTH | 00487616 | 1972-10-15 | MWF1 | BC AVF | L | 9/2017 | 1/2018 | PRC Fremont |   |   | 430 | 2026-06-24 |   |   | low flow, refer PRC SJ |
| ZZTEST028, PTR | 01004236 | 1959-10-10 | MWF1 | UA AVG | R | 2026-01-05 | 2026-01-30 | Los Alamitos Creek Surg Ctr |   |   | 510 | 2026-06-04 |   |   | low flow, refer Valley Vasc |
| ZZTEST029, PTD | 00695832 | 1951-10-18 | MWF1 | BC AVF | L | 2024-08-28 | 2025-01-11 | OSH - unk |   |   | 470 | 2026-07-02 |   |   | low flow, refer PRC SJ 6/30 |
| ZZTEST032, PTJ | 00569384 | 1961-03-02 | MWF1 | BC AVF | L | 8/2018 | 12/2018 | hosp |   |   | 1230 | 2026-06-26 | PTA 5/5/24 Valley Vasc; PTA 4/23/24 PRC SJ; PTA/stent 3/10/24 Valley Vasc |   |   |
| ZZTEST041, PTN | 00463528 | 1968-12-30 | MWF1 | BC AVF | L | 2016-05-02 | 2016-08-08 | Valley Vascular |   |   | 760 | 2026-05-17 | PTA 6/21/24 Valley Vasc |   |   |
| ZZTEST045, PTK | 00683783 | 1951-09-08 | MWF1 | BB AVF (transp) | L | 9/2018 | 1/2019 | Valley Vascular |   |   | 470 | 2026-06-01 |   |   | low flow, refer PRC SJ |
| ZZTEST049, PTC | 00440257 | 1949-12-15 | MWF1 | BB AVF (transp) | R | 2021-04-10 | 2021-07-17 | PRC San Jose |   |   | 1320 | 2026-05-18 |   |   |   |
| ZZTEST052, PTN | 00901471 | 1963-11-17 | MWF1 | BC AVF | L | 2025-11-06 | 2026-04-04 | Valley Vascular |   |   | 1540 | 2026-06-09 | PTA 5/8/26 PRC Fremont; PTA 4/23/26 PRC SJ; PTA 3/24/26 PRC SJ |   |   |
| ZZTEST057, PTS | 00414182 | 1945-06-04 | MWF1 | RC AVF | R | 2025-11-05 | 2026-03-16 | OSH - unk |   |   | 1040 | 2026-07-01 |   |   |   |
| ZZTEST068, PTA | 00717008 | 1961-06-11 | MWF1 | CVC RIJ tunneled | R |   |   | PRC San Jose | 2025-11-17 | 231 |   |   |   | Y 2/18 | see AVF row |
| ZZTEST068, PTA | 00717008 | 1961-06-11 | MWF1 | BC AVF | R | 2026-03-26 |   | PRC San Jose |   |   |   |   |   |   | maturing |
| ZZTEST009, PTN | 00983875 | 1966-06-04 | MWF2 | BC AVF | R | 2023-06-15 | 2023-11-01 | OSH - unk |   |   | 560 | 2026-04-02 |   |   |   |
| ZZTEST015, PTG | 00526720 | 1972-03-31 | MWF2 | BB AVF (transp) | L | 2024-05-05 | 2024-07-22 | hosp |   |   | 520 | 2026-06-05 |   |   |   |
| ZZTEST022, PTL | 00366352 | 1958-09-14 | MWF2 | BC AVF | L | 2015-06-26 | 2015-10-14 | PRC Fremont |   |   | 990 | 2026-06-28 | PTA 10/20/25 PRC Fremont; PTA 2/27/25 PRC Fremont |   | prolonged bleeding post tx x2 wks |
| ZZTEST023, PTC | 00427478 | 1954-08-02 | MWF2 | thigh AVG | R | 2019-12-23 | 2020-01-09 | Valley Vascular |   |   | 1000 | 2026-06-01 | declot + PTA 6/23/26 PRC Fremont |   | hold time 10 min |
| ZZTEST024, PTT | 00313426 | 1980-01-21 | MWF2 | BC AVF | L | 2025-06-25 | 2025-10-27 | Valley Vascular |   |   | 470 | 2026-05-15 | declot + PTA 11/24/25 PRC Fremont |   | low flow, refer PRC SJ 6/30 |
| ZZTEST036, PTH | 00509597 | 1996-06-13 | MWF2 | BC AVF | L | 2018-11-12 | 2019-01-25 | Los Alamitos Creek Surg Ctr |   |   | 1160 | 2026-06-17 |   |   |   |
| ZZTEST044, PTT | 01057502 | 1955-03-29 | MWF2 | BC AVF | L | 2018 |   | Los Alamitos Creek Surg Ctr |   |   | 790 | 2026-06-30 |   |   | self-cannulates |
| ZZTEST050, PTT | 00385988 | 1949-06-27 | MWF2 | BC AVF | L | 2024-06-30 | 2024-10-03 | PRC Fremont |   |   | 1270 | 2026-07-02 | PTA/stent 7/1/25 Valley Vasc |   |   |
| ZZTEST051, PTM | 00428595 | 1959-02-28 | MWF2 | CVC LIJ tunneled | L |   |   | PRC San Jose | 2026-01-03 | 266 |   |   | exch 1/3/26 CRBSI (orig 10/13/25) |   | see AVF row |
| ZZTEST051, PTM | 00428595 | 1959-02-28 | MWF2 | BC AVF | L | 2026-05-31 |   | PRC San Jose |   |   |   |   |   |   | maturing - start 1 needle per MD 7/8 |
| ZZTEST053, PTC | 00544664 | 1990-05-03 | MWF2 | BB AVF (transp) | L | 2025-03-06 | 2025-07-12 | Valley Vascular |   |   | 860 | 2026-06-03 |   |   |   |
| ZZTEST054, PTL | 00614937 | 1952-06-09 | MWF2 | FA loop AVG | R | 2020 | 2020 | hosp |   |   | 1040 | 2026-06-03 | PTA/stent 5/24/26 PRC Fremont; fgram, no tx 10/21/25 PRC SJ |   |   |
| ZZTEST064, PTW | 00699507 | 1958-07-13 | MWF2 | RC AVF | L | 2020 |   | Los Alamitos Creek Surg Ctr |   |   | 1540 | 2026-06-27 | PTA 12/9/25 PRC SJ; PTA 2/1/25 Valley Vasc |   |   |
| ZZTEST004, PTB | 00425592 | 1971-09-20 | MWF3 | BC AVF | L | 2025-01-23 | 2025-04-29 | Valley Vascular |   |   | 980 | 2026-06-04 | PTA 2/15/26 PRC Fremont |   | hold time 10 min |
| ZZTEST007, PTE | 00315336 | 1971-03-20 | MWF3 | BB AVF (transp) | L | 2023-05-03 | 2023-07-06 | OSH - unk |   |   | 990 | 2026-06-06 |   |   |   |
| ZZTEST010, PTB | 00647024 | 1976-03-05 | MWF3 | BC AVF | R | 2024-09-03 | 2025-01-25 | OSH - unk |   |   | 860 | 2026-06-23 |   |   |   |
| ZZTEST016, PTR | 00590040 | 1940-11-11 | MWF3 | FA loop AVG | R | 2021-10-24 | 2021-11-17 | Los Alamitos Creek Surg Ctr |   |   | 980 | 2026-06-16 | PTA 10/14/25 PRC Fremont; PTA 9/17/25 Valley Vasc |   | self-cannulates |
| ZZTEST020, PTF | 00978879 | 1968-02-24 | MWF3 | BC AVF | L | 2020-08-18 | 2020-12-15 | PRC San Jose |   |   | 1140 | 2026-06-25 |   |   |   |
| ZZTEST030, PTK | 00570200 | 1964-07-17 | MWF3 | BC AVF | L | 2018 | 2019 | PRC San Jose |   |   | 1190 | 2026-06-04 | PTA 4/20/24 PRC SJ |   |   |
| ZZTEST031, PTT | 00979441 | 1979-03-29 | MWF3 | CVC RIJ tunneled | R |   |   | PRC San Jose | 2026-05-09 | 58 |   |   |   |   | refuses AVF - discussed 5/20, 6/17 |
| ZZTEST042, PTD | 00765416 | 1990-05-13 | MWF3 | BC AVF | L | 2018-02-14 | 2018-05-07 | PRC Fremont |   |   | 1070 | 2026-06-21 |   |   |   |
| ZZTEST046, PTD | 00590211 | 1963-05-17 | MWF3 | CVC RIJ tunneled | R |   |   | PRC Fremont | 2025-08-29 | 311 |   |   |   | Y 6/8 | ref PRC SJ for mapping 6/29 |
| ZZTEST056, PTF | 00408268 | 1964-04-15 | MWF3 | BC AVF | L | 2023-07-20 | 2023-10-22 | hosp |   |   | 570 | 2026-06-14 | PTA 11/11/25 PRC Fremont; PTA 1/14/25 Valley Vasc; PTA 12/29/23 PRC Fremont |   |   |
| ZZTEST060, PTE | 00484526 | 1971-11-23 | MWF3 | BC AVF | R | 2019-12-04 | 2020-04-25 | PRC San Jose |   |   | 810 | 2026-06-15 | PTA 7/26/24 PRC SJ |   | hold time 10 min |
| ZZTEST061, PTP | 00494802 | 1985-10-30 | MWF3 | CVC RIJ tunneled | R |   |   | PRC San Jose | 2025-07-27 | 344 |   |   |   | Y 4/25, 5/10, 6/12 | ref PRC SJ for mapping 6/29 |
| ZZTEST006, PTR | 00939701 | 1961-03-01 | TTS1 | BB AVF (transp) | L | 2022-08-09 | 2022-10-17 | PRC San Jose |   |   | 560 | 2026-06-16 | PTA 5/6/25 PRC SJ; PTA 8/13/24 Valley Vasc; PTA 7/21/24 Valley Vasc |   |   |
| ZZTEST008, PTB | 00782487 | 1973-07-19 | TTS1 | BC AVF | L | 1/2017 | 4/2017 | OSH - unk |   |   | 1330 | 2026-06-20 |   |   |   |
| ZZTEST012, PTN | 00490095 | 1960-09-26 | TTS1 | BC AVF | L | 10/2020 | 12/2020 | Valley Vascular |   |   | 880 | 2026-07-01 | fgram, no tx 11/22/25 PRC Fremont |   |   |
| ZZTEST013, PTT | 01073178 | 1949-04-28 | TTS1 | thigh AVG | L | 2019 | 2019 | PRC San Jose |   |   | 670 | 2026-06-06 | PTA/stent 3/11/26 PRC SJ; fgram, no tx 2/6/25 PRC Fremont |   |   |
| ZZTEST017, PTC | 00928969 | 1955-09-18 | TTS1 | CVC RIJ tunneled | R |   |   | PRC Fremont | 2026-03-11 | 235 |   |   | exch 3/11/26 cuff out (orig 11/13/25) |   | see AVF row |
| ZZTEST017, PTC | 00928969 | 1955-09-18 | TTS1 | RC AVF | L | 2026-06-17 |   | Valley Vascular |   |   |   |   |   |   | maturing - start 1 needle per MD 7/8 |
| ZZTEST018, PTB | 00513363 | 1963-10-17 | TTS1 | BC AVF | L | 8/2015 | 12/2015 | Los Alamitos Creek Surg Ctr |   |   | 1760 | 2026-06-28 | PTA 6/16/25 PRC SJ; PTA 12/1/24 PRC SJ |   |   |
| ZZTEST033, PTH | 00817132 | 1973-06-06 | TTS1 | BC AVF | L | 2/2018 | 7/2018 | Los Alamitos Creek Surg Ctr |   |   | 430 | 2026-06-27 | fgram, no tx 5/18/26 Valley Vasc; PTA 1/1/25 Valley Vasc |   | low flow, refer PRC SJ |
| ZZTEST039, PTJ | 00390270 | 1958-10-16 | TTS1 | CVC RIJ tunneled | R |   |   | PRC San Jose | 2025-12-23 | 195 |   |   |   |   | see AVF row |
| ZZTEST039, PTJ | 00390270 | 1958-10-16 | TTS1 | RC AVF | L | 2026-06-02 |   | Valley Vascular |   |   |   |   |   |   | maturing, 6 wk check due |
| ZZTEST043, PTA | 00815839 | 1945-04-30 | TTS1 | UA AVG | L | 2020 | 2020 | PRC San Jose |   |   | 680 | 2026-05-08 |   |   |   |
| ZZTEST048, PTB | 00643617 | 1989-08-24 | TTS1 | UA AVG | R | 2020 | 2020 | PRC San Jose |   |   | 1140 | 2026-06-07 | fgram, no tx 4/6/26 PRC SJ; PTA 10/3/24 PRC SJ |   |   |
| ZZTEST055, PTD | 00725183 | 1982-01-23 | TTS1 | CVC R fem tunneled | R |   |   | PRC Fremont | 2025-11-24 | 310 |   |   | exch 11/24/25 CRBSI (orig 8/30/25) |   | hospice discussion |
| ZZTEST059, PTK | 00446196 | 1958-12-01 | TTS1 | RC AVF | L | 11/2019 | 2/2020 | Valley Vascular |   |   | 920 | 2026-06-14 | fgram, no tx 6/19/26 PRC SJ |   |   |
| ZZTEST067, PTS | 00757953 | 1959-09-08 | TTS1 | CVC R fem tunneled | R |   |   | PRC Fremont | 2026-03-19 | 214 |   |   | exch 3/19/26 cuff out (orig 12/4/25) | Y 3/30 | see AVF row |
| ZZTEST067, PTS | 00757953 | 1959-09-08 | TTS1 | RC AVF | L | 2026-05-22 |   | Valley Vascular |   |   |   |   |   |   | maturing |
| ZZTEST003, PTH | 01134727 | 1963-02-16 | TTS2 | BC AVF | L | 2023-07-08 | 2023-11-22 | OSH - unk |   |   | 1300 | 2026-07-02 |   |   | self-cannulates |
| ZZTEST011, PTF | 00860947 | 1954-10-19 | TTS2 | BC AVF | L | 11/2017 | 4/2018 | PRC San Jose |   |   | 1070 | 2026-06-25 | fgram, no tx 10/16/24 Valley Vasc; PTA 5/18/24 PRC SJ |   |   |
| ZZTEST034, PTR | 00791072 | 1950-05-22 | TTS2 | UA AVG | R | 2023-03-13 | 2023-04-06 | hosp |   |   | 540 | 2026-06-27 | PTA 4/9/25 PRC SJ; fgram, no tx 7/29/24 Valley Vasc |   | low flow, refer Valley Vasc |

… (22 more rows in the original file)

**Sheet: Removed-Abandoned**

| REMOVED / ABANDONED   Clinic 0147 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Patient | MRN | Access | Side / site | Placed | Out / stopped | Why | Notes |
| ZZTEST062, PTP | 00387115 | CVC | RIJ tunneled | 2026-03-03 | 2026-05-20 | exchanged over wire - CRBSI | new CVC same day, see log |
| ZZTEST052, PTN | 00901471 | CVC | RIJ tunneled | 2025-10-04 | 2026-04-19 | fistula working |   |
| ZZTEST067, PTS | 00757953 | CVC | R fem tunneled | 2025-12-04 | 2026-03-19 | exchanged over wire - cuff out | new CVC same day, see log |
| ZZTEST017, PTC | 00928969 | CVC | RIJ tunneled | 2025-11-13 | 2026-03-11 | exchanged over wire - cuff out | new CVC same day, see log |
| ZZTEST028, PTR | 01004236 | CVC | RIJ tunneled | 2025-08-04 | 2026-02-26 | graft working |   |
| ZZTEST051, PTM | 00428595 | CVC | LIJ tunneled | 2025-10-13 | 2026-01-03 | exchanged over wire - CRBSI | new CVC same day, see log |
| ZZTEST026, PTJ | 01123471 | CVC | RIJ tunneled | 2025-03-16 | 2025-12-10 | fistula working |   |
| ZZTEST055, PTD | 00725183 | CVC | R fem tunneled | 2025-08-30 | 2025-11-24 | exchanged over wire - CRBSI | new CVC same day, see log |
| ZZTEST001, PTB | 00922492 | CVC | RIJ tunneled | 2025-04-13 | 2025-10-05 | graft working |   |
| ZZTEST035, PTF | 01083327 | CVC | LIJ tunneled | 2024-12-02 | 2025-09-19 | fistula working |   |
| ZZTEST053, PTC | 00544664 | CVC | RIJ tunneled | 2024-09-27 | 2025-08-06 | fistula working |   |
| ZZTEST005, PTD | 00922571 | CVC | LIJ tunneled | 2024-10-09 | 2025-07-25 | fistula working |   |
| ZZTEST058, PTW | 00804717 | CVC | RIJ tunneled | 2024-06-17 | 2025-03-04 | fistula working |   |
| ZZTEST010, PTB | 00647024 | CVC | LIJ tunneled | 2024-07-13 | 2025-02-08 | fistula working |   |
| ZZTEST029, PTD | 00695832 | CVC | LIJ tunneled | 2024-06-27 | 2025-01-31 | fistula working |   |
| ZZTEST050, PTT | 00385988 | CVC | LIJ tunneled | 2024-03-27 | 2024-10-18 | fistula working |   |
| ZZTEST015, PTG | 00526720 | CVC | RIJ tunneled | 2024-01-09 | 2024-08-15 | fistula working |   |
| ZZTEST009, PTN | 00983875 | CVC | LIJ tunneled | 2023-05-18 | 2023-11-21 | fistula working |   |
| ZZTEST056, PTF | 00408268 | CVC | RIJ tunneled | 2023-03-07 | 2023-11-20 | fistula working |   |
| ZZTEST007, PTE | 00315336 | CVC | RIJ tunneled | 2023-03-15 | 2023-07-29 | fistula working |   |
| ZZTEST054, PTL | 00614937 | UA AVG | L | 3/2020 | 2023 | outgrew / aneurysm, ligated |   |
| ZZTEST064, PTW | 00699507 | UA AVG | R | 2020 | 2023 | clotted, abandoned | abandoned in place |
| ZZTEST034, PTR | 00791072 | CVC | LIJ tunneled | 2022-12-01 | 2023-05-03 | graft working |   |
| ZZTEST002, PTN | 00786296 | CVC | RIJ tunneled | 2022-11-24 | 2023-05-01 | graft working |   |
| ZZTEST066, PTD | 00514758 | CVC | RIJ tunneled | 2022-03-17 | 2023-01-13 | fistula working |   |
| ZZTEST006, PTR | 00939701 | CVC | RIJ tunneled | 2022-06-30 | 2022-11-12 | fistula working |   |
| ZZTEST014, PTE | 00670435 | FA loop AVG | R | 2/2020 | 2022 | never matured | per pt |
| ZZTEST031, PTT | 00979441 | FA loop AVG | R | 2016-11-18 | 2020-11-04 | steal - ligated |   |
| ZZTEST022, PTL | 00366352 | BC AVF | R | 2019 | 2020 | outgrew / aneurysm, ligated |   |
| ZZTEST023, PTC | 00427478 | UA AVG | R | 2018 | 2020 | unk | old records |
| ZZTEST020, PTF | 00978879 | RC AVF | R | 2019 | 2020 | never matured |   |
| ZZTEST046, PTD | 00590211 | RC AVF | R | 2015-09-03 | 2019-11-29 | clotted x3 | old records |
| ZZTEST011, PTF | 00860947 | FA loop AVG | R | 11/2016 | 2019 | never matured | old records |
| ZZTEST021, PTE | 00983471 | FA loop AVG | L | 8/2016 | 2019 | clotted x3 | per pt |
| ZZTEST051, PTM | 00428595 | UA AVG | L | 2014 | 2016 | unk | per pt |
| ZZTEST044, PTT | 01057502 | BC AVF | L | 2013 | 2016 | infected, removed |   |
| ZZTEST058, PTW | 00804717 | UA AVG | R | 2012 | 2015 | never matured | abandoned in place |
| ZZTEST067, PTS | 00757953 | RC AVF | L | 2012 | 2015 | outgrew / aneurysm, ligated |   |
| ZZTEST066, PTD | 00514758 | BC AVF | R | 2013-11-27 | 2014-12-02 | unk |   |
| ZZTEST007, PTE | 00315336 | RC AVF | R | 6/2011 | 2014 | never matured |   |
| ZZTEST035, PTF | 01083327 | BC AVF | L | 8/2013 | 2014 | never matured | abandoned in place |
| ZZTEST018, PTB | 00513363 | BC AVF | R | 2011 | 2013 | clotted, abandoned | per pt |
| ZZTEST030, PTK | 00570200 | RC AVF | R | 2008 | 2012 | clotted, abandoned | old records |
| ZZTEST050, PTT | 00385988 | RC AVF | R | 2008-01-09 | 2012-04-16 | steal - ligated |   |
| ZZTEST024, PTT | 00313426 | BC AVF | L | 2009 | 2011 | never matured | per pt |
| ZZTEST059, PTK | 00446196 | UA AVG | L | 2010 | 2010 | steal - ligated | old records |

**Sheet: Infections 2026**

| ACCESS INFECTIONS 2026   Clinic 0147 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Patient | MRN | Event date | Access | What | Organism | Comments |
| ZZTEST068, PTA | 00717008 | 2026-02-18 | CVC | redness / drainage | MSSA | exit site |
| ZZTEST067, PTS | 00757953 | 2026-03-30 | CVC | pos BC | MSSA | temp 101.4 during tx, vanc/ceftaz started, hosp 4 d |
| ZZTEST061, PTP | 00494802 | 2026-04-25 | CVC | pos BC | E coli, Enterococcus | bottles grew both. TEE neg |
| ZZTEST061, PTP | 00494802 | 2026-05-10 | CVC | IV abx | neg cx | ceftaz 1 dose, stopped |
| ZZTEST062, PTP | 00387115 | 2026-05-15 | CVC | pos BC | MSSA | CRBSI, exch over wire 5/20/26 |
| ZZTEST002, PTN | 00786296 | 2026-05-17 | FA loop AVG | swelling | no cx | AVG, US no fluid |
| ZZTEST046, PTD | 00590211 | 2026-06-08 | CVC | IV abx | no cx | vanc x1 given by on-call, cx not drawn |
| ZZTEST061, PTP | 00494802 | 2026-06-12 | CVC | redness / drainage | MRSA | exit site, vanc 2 wks |
| ZZTEST062, PTP | 00387115 | 2026-06-16 | CVC | pos BC | Staph epi | 2 of 2 bottles, vanc 3 wks |

**Sheet: Key**

| AVF | arteriovenous fistula |
|---|---|
| AVG | arteriovenous graft |
| CVC | central venous catheter |
| RC | radiocephalic |
| BC (with AVF) | brachiocephalic |
| BC (infections sheet) | blood culture |
| BB (transp) | brachiobasilic, transposed |
| FA | forearm |
| UA | upper arm |
| RIJ / LIJ | right / left internal jugular |
| fem | femoral |
| PTA | balloon angioplasty |
| fgram | fistulogram |
| declot | thrombectomy |
| exch | catheter exchanged over a wire. CVC days keep counting from the orig date |
| OSH | outside hospital |
| cx | culture |
| MWF1 etc. | treatment days and shift |
| PRC SJ | our access center, San Jose (0901) |
| orange cell | CVC 90 days or more |
| yellow cell | flow under 500 AVF / 600 AVG |

## PATCEN\_20260708\_excerpt.txt

[Open the file](inputs/PATCEN_20260708_excerpt.txt) · text, 9 KB

```
MRN|PRIOR_MRN|LAST_NAME|FIRST_NAME|MIDDLE_INIT|DOB|SEX|HOME_FACILITY_NO|HOME_FACILITY_EFF_DATE|VISIT_FACILITY_NO|VISIT_FROM_DATE|VISIT_THRU_DATE|PT_STATUS|STATUS_DATE|MODALITY|FIRST_DIALYSIS_DATE|PROVIDER_NO|LAST_UPD_TS
00313426||ZZTEST024|PTT|A|19800121|M|0147|20120104||||A|20090729|ICHD|20090729|047657|20260502114438
00315336||ZZTEST007|PTE|T|19710320|F|0147|20120102||||A|20110605|ICHD|20110605|020823|20260613092723
00366352||ZZTEST022|PTL||19580914|M|0147|20150804||||A|20150801|ICHD|20150801|037202|20260506151721
00369748||ZZTEST091|PTG||19550521|F|0169|20170708|0147|20260701|20260710|A|20170708|ICHD|20170708|043912|20260630095049
00375463||ZZTEST080|PTE||19670322|M|0152|20190303||||D|20260702|ICHD|20190303|033374|20260702153749
00385742||ZZTEST071|PTS|A|19490822|F|0152|20260629||||A|20251019|ICHD|20251019|037202|20260629144206
00385988||ZZTEST050|PTT|A|19490627|M|0147|20120102||||A|20071027|ICHD|20071027|038368|20260618064950
00387115||ZZTEST062|PTP|T|19610426|M|0147|20251002||||A|20250930|ICHD|20250930|047657|20260612093432
00390270||ZZTEST039|PTJ|R|19581016|F|0147|20251002||||A|20251002|ICHD|20251002|047657|20260503154612
00408268||ZZTEST056|PTF|A|19640415|M|0147|20230308||||A|20230304|ICHD|20230304|037202|20260614155423
00414182||ZZTEST057|PTS|T|19450604|F|0147|20251023||||A|20251018|ICHD|20251018|043912|20260511112410
00425592||ZZTEST004|PTB|T|19710920|M|0147|20250102||||A|20241231|ICHD|20241231|033374|20260516070146
00426694||ZZTEST084|PTL||19671119|F|0152|20160313||||A|20160313|ICHD|20160313|033374|20260515090904
00427478||ZZTEST023|PTC||19540802|M|0147|20180819||||A|20180817|ICHD|20180817|038368|20260605160519
00428595||ZZTEST051|PTM||19590228|F|0147|20140804||||A|20140803|ICHD|20140803|033374|20260626145749
00440257||ZZTEST049|PTC|M|19491215|F|0147|20210205||||A|20210203|ICHD|20210203|043912|20260506093324
00446196||ZZTEST059|PTK|M|19581201|M|0147|20120102||||A|20100111|ICHD|20100111|038368|20260701141145
00459887||ZZTEST065|PTF|T|19561015|M|0147|20230404||||A|20230401|ICHD|20230401|033374|20260505162139
00463528||ZZTEST041|PTN||19681230|M|0147|20151124||||A|20151124|ICHD|20151124|033374|20260621112016
00484526||ZZTEST060|PTE|T|19711123|F|0147|20191010||||A|20191006|ICHD|20191006|033374|20260502091502
00487616||ZZTEST027|PTH||19721015|M|0147|20170321||||A|20170318|ICHD|20170318|037202|20260604152415
00490095|01135288|ZZTEST012|PTN|T|19600926|M|0147|20201119||||A|20201115|ICHD|20201115|020823|20260706080041
00492225||ZZTEST089|PTE|J|19640129|M|0152|20200318||||A|20200318|PD|20200318|033374|20260615131430
00494802||ZZTEST061|PTP|T|19851030|F|0147|20250122||||A|20250120|ICHD|20250120|020823|20260620161212
00499056||ZZTEST040|PTL|A|19560225|F|0147|20260408||||A|20260404|ICHD|20260404|038368|20260618131058
00500954||ZZTEST087|PTR|A|19790323|F|0152|20211021||||A|20211021|ICHD|20211021|037202|20260510113552
00509597||ZZTEST036|PTH|A|19960613|M|0147|20180507||||A|20180502|ICHD|20180502|043912|20260621144853
00511125||ZZTEST038|PTE||19690125|F|0147|20251231||||A|20251226|ICHD|20251226|020823|20260508141118
00513363||ZZTEST018|PTB||19631017|F|0147|20120103||||A|20110330|ICHD|20110330|033374|20260509063652
00514758||ZZTEST066|PTD||19581021|M|0147|20131203||||A|20131129|ICHD|20131129|037202|20260507065254
00526645||ZZTEST092|PTT||19760408|F|0152|20190927||||A|20190927|ICHD|20190927|037202|20260516141519
00526720||ZZTEST015|PTG||19720331|F|0147|20230710||||A|20230708|ICHD|20230708|047657|20260606094805
00528500||ZZTEST076|PTM|J|19520228|M|0152|20190121||||A|20190121|ICHD|20190121|020823|20260630142039
00531183||ZZTEST078|PTR||19630930|M|0152|20251012||||A|20251012|ICHD|20251012|033374|20260613152422
00544664||ZZTEST053|PTC||19900503|F|0147|20240518||||A|20240516|ICHD|20240516|038368|20260522182458
00566680||ZZTEST072|PTP|A|19551111|M|0152|20190508||||A|20190508|ICHD|20190508|038368|20260705152823
00568919||ZZTEST069|PTT||19521112|F|0152|20160204||||A|20160204|ICHD|20160204|020823|20260626122052
00569384||ZZTEST032|PTJ|R|19610302|M|0147|20180424||||A|20180420|ICHD|20180420|037202|20260601114913
00570200||ZZTEST030|PTK|M|19640717|F|0147|20120105||||A|20080419|ICHD|20080419|020823|20260518060604
00590037||ZZTEST088|PTN|J|19631024|M|0152|20180723||||A|20180723|ICHD|20180723|047657|20260508100031
00590040||ZZTEST016|PTR|J|19401111|F|0147|20211212||||A|20211210|ICHD|20211210|033374|20260617070704
00590211||ZZTEST046|PTD||19630517|M|0147|20150507||||A|20150505|ICHD|20150505|043912|20260517145609
00614937||ZZTEST054|PTL|R|19520609|F|0147|20191012||||A|20191009|ICHD|20191009|020823|20260707065434
00626781||ZZTEST063|PTD|M|19481203|F|0147|20181021||||A|20181017|ICHD|20181017|047657|20260509072952
00643617||ZZTEST048|PTB||19890824|F|0147|20191225||||A|20191220|ICHD|20191220|020823|20260622073043
00647024||ZZTEST010|PTB|M|19760305|F|0147|20240317||||A|20240316|ICHD|20240316|047657|20260623111210
00660371||ZZTEST085|PTB||19531123|F|0152|20200418||||A|20200418|ICHD|20200418|038368|20260506065359
00669564||ZZTEST077|PTN||19361201|F|0152|20171204||||A|20171204|ICHD|20171204|038368|20260620163414
00670435||ZZTEST014|PTE||19510323|M|0147|20200128||||A|20200124|ICHD|20200124|037202|20260704174340
00683783||ZZTEST045|PTK||19510908|M|0147|20180527||||A|20180522|ICHD|20180522|033374|20260524175701
00695832||ZZTEST029|PTD|M|19511018|M|0147|20240129||||A|20240129|ICHD|20240129|037202|20260625073059
00699507||ZZTEST064|PTW||19580713|F|0147|20200809||||A|20200805|ICHD|20200805|033374|20260523111200
00717008||ZZTEST068|PTA|A|19610611|M|0147|20250509||||A|20250509|ICHD|20250509|047657|20260614185006
00725183||ZZTEST055|PTD|J|19820123|M|0147|20250415||||A|20250411|ICHD|20250411|038368|20260505091027
00725956||ZZTEST019|PTT||19721126|M|0147|20200205||||A|20200201|ICHD|20200201|038368|20260525154447
00757028||ZZTEST079|PTW||19510815|M|0152|20191012||||A|20191012|ICHD|20191012|043912|20260701082716
00757953||ZZTEST067|PTS|T|19590908|M|0147|20120528||||A|20120523|ICHD|20120523|033374|20260625161750
00765416||ZZTEST042|PTD|R|19900513|M|0147|20171017||||A|20171016|ICHD|20171016|037202|20260512111055
00773511||ZZTEST025|PTF|T|19441220|F|0147|20250530||||A|20250530|ICHD|20250530|033374|20260701084031
00782487||ZZTEST008|PTB|A|19730719|M|0147|20161130||||A|20161129|ICHD|20161129|033374|20260530071852
00786296||ZZTEST002|PTN|J|19611219|M|0147|20220511||||A|20220508|ICHD|20220508|047657|20260603175301
00787613||ZZTEST090|PTD|R|19481209|F|0152|20240229||||A|20240229|ICHD|20240229|037202|20260511092815
00789842||ZZTEST070|PTM||19740306|M|0152|20171225||||A|20171225|ICHD|20171225|043912|20260621114749
00791072||ZZTEST034|PTR|A|19500522|M|0147|20221212||||A|20221210|ICHD|20221210|043912|20260519173228
00804717||ZZTEST058|PTW|R|19621009|F|0147|20120804||||A|20120802|ICHD|20120802|020823|20260503095543
00815839||ZZTEST043|PTA|R|19450430|M|0147|20200206||||A|20200205|ICHD|20200205|043912|20260628114336
00817132||ZZTEST033|PTH|A|19730606|F|0147|20170915||||A|20170911|ICHD|20170911|020823|20260508153701
00840158||ZZTEST082|PTG|A|19380519|M|0152|20240622||||A|20240622|ICHD|20240622|038368|20260629111119
00847328||ZZTEST074|PTK|A|19460326|F|0152|20170913||||A|20170913|ICHD|20170913|043912|20260527164930
00851121||ZZTEST047|PTM|T|19751124|M|0147|20260309||||A|20260306|ICHD|20260306|043912|20260524162838
00860947||ZZTEST011|PTF|R|19541019|M|0147|20160916||||A|20160912|ICHD|20160912|037202|20260704184521
00901471||ZZTEST052|PTN|R|19631117|M|0147|20251103||||A|20251101|ICHD|20251101|020823|20260606075435
00922492||ZZTEST001|PTB|M|19530602|M|0147|20250326||||A|20250321|ICHD|20250321|038368|20260607164207
00922571||ZZTEST005|PTD||20011118|M|0147|20241102||||A|20241101|ICHD|20241101|033374|20260501134357
00928969||ZZTEST017|PTC||19550918|M|0147|20251229||||A|20251229|ICHD|20251229|033374|20260508165916
00939701||ZZTEST006|PTR|J|19610301|F|0147|20220802||||A|20220731|ICHD|20220731|043912|20260522081843
00947128||ZZTEST075|PTF|J|19640821|M|0152|20220319||||X|20260704|ICHD|20220319|037202|20260706060711
00953095||ZZTEST086|PTF|A|19440424|M|0152|20211123||||A|20211123|HHD|20211123|047657|20260520103158
00954710||ZZTEST037|PTE|J|19910315|M|0147|20250131||||A|20250126|ICHD|20250126|043912|20260704185234
00978879||ZZTEST020|PTF||19680224|F|0147|20190506||||A|20190502|ICHD|20190502|037202|20260502150924
00979441||ZZTEST031|PTT|M|19790329|F|0147|20160726|0152|20260706|20260719|A|20160725|ICHD|20160725|033374|20260703150433
00983471||ZZTEST021|PTE||19460219|F|0147|20160327||||A|20160325|ICHD|20160325|020823|20260520184105
00983875||ZZTEST009|PTN||19660604|F|0147|20230328||||A|20230327|ICHD|20230327|043912|20260517162151
01004236||ZZTEST028|PTR|R|19591010|F|0147|20250223||||A|20250223|ICHD|20250223|043912|20260628114739
01057502||ZZTEST044|PTT|A|19550329|F|0147|20130708||||A|20130708|ICHD|20130708|020823|20260603081139
01073178||ZZTEST013|PTT|M|19490428|F|0147|20190418||||A|20190413|ICHD|20190413|047657|20260529172018
01083327||ZZTEST035|PTF|R|19671026|M|0147|20130516||||A|20130511|ICHD|20130511|020823|20260609185721
01099308||ZZTEST083|PTS|M|19850427|F|0152|20221228||||A|20221228|PD|20221228|037202|20260511164321
01123471||ZZTEST026|PTJ|J|19660518|F|0147|20241216||||A|20241212|ICHD|20241212|043912|20260608070303
01125840||ZZTEST081|PTH|R|19980530|F|0152|20210505||||A|20210505|ICHD|20210505|043912|20260707152533
01134727||ZZTEST003|PTH|R|19630216|F|0147|20230524||||A|20230523|ICHD|20230523|047657|20260604175453
01176532||ZZTEST073|PTM|A|19490202|F|0152|20230918||||A|20230918|ICHD|20230918|037202|20260526081259
```

## RE\_AccessTrack\_five\_questions.eml

[Open the file](inputs/RE_AccessTrack_five_questions.eml) · email, 3 KB

```
From: Evelyn Soto <evelyn.soto@pachecorenal.org>
To: Benjamin Rice <benjamin.rice@pachecorenal.org>
Cc: Astrid Powell <astrid.powell@pachecorenal.org>, Dwight Martin <dwight.martin@pachecorenal.org>
Date: Tue, 07 Jul 2026 15:42:18 -0700
Subject: RE: AccessTrack: five questions before the database gets built

Hi Benjamin,

Good questions. Here is how we want them.

OI-1, catheter days. If the new catheter goes in within 7 days of the old one coming out, it is the same run and the count goes on from the first catheter's placement date. That covers exchanges over a wire and the line holidays we do for infection. If there are 8 days or more without a catheter, the count starts again at the new one. Catheter days on a given date are that date minus the placement date of the first catheter in the run. 90 or more is long-term.

OI-2, old dates. Please keep what we know and show it as we know it: "2019", "March 2021", or the full date. For sorting and arithmetic use July 1 when we have only the year and the 1st when we have only the month. This goes for placed, first used and ended. It must be possible for a date to be plain unknown as well, some patients come with no records at all.

OI-3, transfers. The new clinic sees everything, right back to the first access, from the first day. The old clinic can still look for 60 days after the patient leaves, to answer questions, but not change anything. After that, nothing.

OI-4, infections. Any number of organisms. Most have one, some have none (no culture, or it was negative), and now and then a bottle grows three. If the same kind of event comes back in the same patient less than 21 days after the last one, it belongs to the earlier event and is not a new one. The application can work that out and show the nurse. The database just needs to keep the answer.

OI-5, trying out a new fistula. The catheter stays the access in use until the fistula has run three treatments in a row with two needles. Then the nurse changes it over. Until then the fistula is maturing, or ready.

Thank you for taking such care with this. The clinics have waited a long time for it.

Evelyn

Evelyn Soto, RN, CNN
Director, Vascular Access Program
Pacheco Renal Care, San Jose


> On Thu, Jul 2, 2026 at 4:26 PM Benjamin Rice wrote:
>
> Hi Evelyn,
>
> Version 1.2 of the requirements is attached. Five things are still open and
> I would like your answer before anyone builds tables around a guess. They
> are OI-1 to OI-5 in section 10: catheter days after a gap, old dates, what
> the old clinic sees after a transfer, organisms and what counts as a new
> infection, and the access in use while a fistula is being tried.
>
> Thanks,
> Benjamin
```

## RenalPath\_interface\_layout.xlsx

[Open the file](inputs/RenalPath_interface_layout.xlsx) · Excel workbook, 8 KB

**Sheet: PATCEN nightly census**

| RenalPath to AccessTrack: PATCEN\_yyyymmdd.txt |   |   |   |   |   |
|---|---|---|---|---|---|
| Interface 317-A, version 1.0, 18 June 2026. Owner: Astrid Powell, Application Development |   |   |   |   |   |
| Nightly 02:15. Pipe-delimited, UTF-8, one header row, no quotes. Every active patient, plus patients discharged or died in the past 30 days. One row per patient. Dates YYYYMMDD. |   |   |   |   |   |
| No. | Field | Type | Max length | Always filled | Contents |
| 1 | MRN | char | 8 | Y | Medical record number, leading zeros kept |
| 2 | PRIOR\_MRN | char | 8 | N | Retired MRN after a chart merge. MRN is the chart that stays. Sent for 7 nights after the merge |
| 3 | LAST\_NAME | char | 40 | Y |   |
| 4 | FIRST\_NAME | char | 30 | Y |   |
| 5 | MIDDLE\_INIT | char | 1 | N |   |
| 6 | DOB | date | 8 | Y | YYYYMMDD |
| 7 | SEX | char | 1 | Y | F, M, U |
| 8 | HOME\_FACILITY\_NO | char | 4 | Y | As in the facility list |
| 9 | HOME\_FACILITY\_EFF\_DATE | date | 8 | Y | First day at this home clinic |
| 10 | VISIT\_FACILITY\_NO | char | 4 | N | Clinic the patient is visiting or is booked to visit. One at a time |
| 11 | VISIT\_FROM\_DATE | date | 8 | N | Filled when VISIT\_FACILITY\_NO is |
| 12 | VISIT\_THRU\_DATE | date | 8 | N | Last day of the visit. Filled when VISIT\_FACILITY\_NO is |
| 13 | PT\_STATUS | char | 1 | Y | A active, D discharged, X died |
| 14 | STATUS\_DATE | date | 8 | Y | Date of the present status |
| 15 | MODALITY | char | 4 | Y | ICHD in-center hemodialysis, HHD home hemodialysis, PD peritoneal dialysis |
| 16 | FIRST\_DIALYSIS\_DATE | date | 8 | Y | First dialysis anywhere, can be before the first day with us |
| 17 | PROVIDER\_NO | char | 6 | Y | Attending nephrologist, our provider number |
| 18 | LAST\_UPD\_TS | datetime | 14 | Y | YYYYMMDDHHMMSS, Pacific time |

**Sheet: TXFEED hourly treatments**

| RenalPath to AccessTrack: TXFEED\_yyyymmdd\_hhmm.txt |   |   |   |   |   |
|---|---|---|---|---|---|
| Interface 317-B, version 1.0, 18 June 2026. Owner: Astrid Powell, Application Development |   |   |   |   |   |
| Hourly, 06:05 to 23:05. Pipe-delimited, UTF-8, one header row, no quotes. In-center treatments finished, corrected or cancelled since the last file. |   |   |   |   |   |
| No. | Field | Type | Max length | Always filled | Contents |
| 1 | TREATMENT\_ID | number | 12 | Y | Unique in RenalPath. Never reused |
| 2 | MRN | char | 8 | Y |   |
| 3 | FACILITY\_NO | char | 4 | Y | Clinic where the treatment was given |
| 4 | TREATMENT\_DATE | date | 8 | Y | YYYYMMDD. Does not change when a record is sent again |
| 5 | START\_TS | datetime | 14 | Y | YYYYMMDDHHMMSS, local time of the clinic |
| 6 | END\_TS | datetime | 14 | Y | Same |
| 7 | ACCESS\_USED | char | 3 | Y | AVF, AVG, CVC. CVC covers tunneled and non-tunneled |
| 8 | ACCESS\_SIDE | char | 1 | Y | L, R |
| 9 | PRE\_CHECK | char | 1 | Y | N normal, A abnormal |
| 10 | PRE\_CHECK\_FINDINGS | char | 80 | N | Finding codes, separated by \~. Filled when PRE\_CHECK is A |
| 11 | NEEDLE\_GA\_ART | number | 2 | N | Needle gauge, 14 to 17. Empty for CVC |
| 12 | NEEDLE\_GA\_VEN | number | 2 | N | Same |
| 13 | CANN\_ATTEMPTS | number | 2 | N | Cannulation attempts. Empty for CVC |
| 14 | BFR\_AVG | number | 3 | Y | Average blood flow of the treatment, mL/min |
| 15 | ART\_PRESS | number | 4 | Y | Average arterial pressure, mmHg, negative |
| 16 | VEN\_PRESS | number | 3 | Y | Average venous pressure, mmHg |
| 17 | INFILTRATION | char | 1 | N | Y, N. Empty for CVC |
| 18 | REC\_STATUS | char | 1 | Y | N new, C corrected, X cancelled. C and X carry the whole record again |
| 19 | LAST\_UPD\_TS | datetime | 14 | Y | YYYYMMDDHHMMSS, Pacific time |

## TXFEED\_20260708\_1105\_excerpt.txt

[Open the file](inputs/TXFEED_20260708_1105_excerpt.txt) · text, 2 KB

```
TREATMENT_ID|MRN|FACILITY_NO|TREATMENT_DATE|START_TS|END_TS|ACCESS_USED|ACCESS_SIDE|PRE_CHECK|PRE_CHECK_FINDINGS|NEEDLE_GA_ART|NEEDLE_GA_VEN|CANN_ATTEMPTS|BFR_AVG|ART_PRESS|VEN_PRESS|INFILTRATION|REC_STATUS|LAST_UPD_TS
418207373|00568919|0152|20260708|20260708062600|20260708095800|AVF|R|N||14|14|2|475|-158|133|N|N|20260708100500
418207417|00426694|0152|20260708|20260708062100|20260708100400|AVF|L|N||16|16|1|350|-168|197|N|N|20260708100700
418193066|00427478|0147|20260706|20260706104200|20260706141500|AVG|R|N||15|15|1|420|-136|110|N|C|20260708101412
418207394|00757028|0152|20260708|20260708061600|20260708100200|AVF|R|A|BRUIT_DIM|15|15|1|420|-204|195|N|N|20260708101500
418207375|00789842|0152|20260708|20260708062500|20260708100000|AVF|R|N||14|14|1|450|-174|208|N|N|20260708101800
418207330|00569384|0147|20260708|20260708064200|20260708101700|AVF|L|N||17|17|1|250|-187|165|N|N|20260708102000
418207387|00528500|0152|20260708|20260708063300|20260708101800|AVF|L|A|SWELLING|14|14|1|450|-201|174|Y|N|20260708102100
418207364|00369748|0147|20260708|20260708063800|20260708100600|AVF|L|N||15|15|1|450|-169|184|N|N|20260708102200
418207410|00840158|0152|20260708|20260708063200|20260708101800|AVF|R|N||15|15|1|450|-164|165|N|N|20260708102400
418207388|00669564|0152|20260708|20260708063000|20260708101200|AVF|R|N||17|17|1|250|-180|179|N|N|20260708102600
418207350|00414182|0147|20260708|20260708064700|20260708101800|AVF|R|N||15|15|1|400|-181|136|N|N|20260708102700
418207383|01176532|0152|20260708|20260708064200|20260708101400|AVF|R|N||15|15|1|400|-122|166|N|N|20260708102800
418207386|00847328|0152|20260708|20260708064300|20260708102500|AVF|L|N||16|16|1|325|-199|124|N|N|20260708103000
418195840|00315336|0147|20260706|20260706155000|20260706192200|AVF|L|N||17|17|1|250|-213|111|N|X|20260708103255
418207376|00385742|0152|20260708|20260708065600|20260708102500|AVF|R|A|PAIN|16|16|1|350|-228|131|N|N|20260708103500
418207337|00463528|0147|20260708|20260708064300|20260708102800|AVF|L|N||17|17|1|250|-172|134|N|N|20260708103800
418207328|00695832|0147|20260708|20260708064800|20260708103600|AVF|L|N||15|15|1|450|-226|115|N|N|20260708103900
418207339|00683783|0147|20260708|20260708062400|20260708102900|AVF|L|A|BRUIT_DIM|17|17|1|250|-196|186|N|N|20260708103900
418207380|00566680|0152|20260708|20260708062400|20260708102800|AVG|L|N||17|17|1|250|-227|131|N|N|20260708104000
418207315|00487616|0147|20260708|20260708063500|20260708103300|AVF|L|N||15|15|1|450|-224|181|N|N|20260708105000
```

## facility\_list.csv

[Open the file](inputs/facility_list.csv) · CSV table, 20 KB

| FACILITY\_NO | FACILITY\_NAME | FAC\_TYPE | REGION\_CODE | REGION\_NAME | CITY | STATE | STATIONS | OPEN\_DATE | TIME\_ZONE |
|---|---|---|---|---|---|---|---|---|---|
| 0102 | Hanford | CLINIC | R06 | San Joaquin Valley | Hanford | CA | 20 | 1994-07-13 | America/Los\_Angeles |
| 0103 | Bakersfield - South | CLINIC | R06 | San Joaquin Valley | Bakersfield | CA | 24 | 1994-06-25 | America/Los\_Angeles |
| 0105 | Milpitas - Calaveras | CLINIC | R01 | South Bay | Milpitas | CA | 14 | 1994-09-08 | America/Los\_Angeles |
| 0106 | Milpitas - Central | CLINIC | R01 | South Bay | Milpitas | CA | 20 | 1994-11-14 | America/Los\_Angeles |
| 0107 | Concord - Central | CLINIC | R02 | East Bay | Concord | CA | 20 | 1994-12-27 | America/Los\_Angeles |
| 0108 | Yuma | CLINIC | R08 | Arizona | Yuma | AZ | 16 | 1994-12-20 | America/Phoenix |
| 0109 | Phoenix - Encanto | CLINIC | R08 | Arizona | Phoenix | AZ | 24 | 1995-01-24 | America/Phoenix |
| 0110 | Sparks | CLINIC | R07 | Nevada | Sparks | NV | 24 | 1995-03-29 | America/Los\_Angeles |
| 0111 | San Francisco - Sunset | CLINIC | R03 | Peninsula and North Bay | San Francisco | CA | 28 | 1995-06-10 | America/Los\_Angeles |
| 0113 | Las Vegas - Desert Inn | CLINIC | R07 | Nevada | Las Vegas | NV | 18 | 1995-06-10 | America/Los\_Angeles |
| 0114 | Yuba City | CLINIC | R05 | Sacramento Valley | Yuba City | CA | 24 | 1995-08-03 | America/Los\_Angeles |
| 0115 | Los Banos | CLINIC | R06 | San Joaquin Valley | Los Banos | CA | 24 | 1995-10-18 | America/Los\_Angeles |
| 0118 | Manteca | CLINIC | R06 | San Joaquin Valley | Manteca | CA | 18 | 1996-01-15 | America/Los\_Angeles |
| 0119 | Santa Maria - North | CLINIC | R04 | Central Coast | Santa Maria | CA | 20 | 1996-01-06 | America/Los\_Angeles |
| 0121 | Dixon | CLINIC | R05 | Sacramento Valley | Dixon | CA | 16 | 1996-04-03 | America/Los\_Angeles |
| 0122 | Auburn | CLINIC | R05 | Sacramento Valley | Auburn | CA | 24 | 1996-07-24 | America/Los\_Angeles |
| 0123 | Castro Valley | CLINIC | R02 | East Bay | Castro Valley | CA | 24 | 1996-05-23 | America/Los\_Angeles |
| 0124 | Soledad | CLINIC | R04 | Central Coast | Soledad | CA | 14 | 1996-09-14 | America/Los\_Angeles |
| 0125 | Newark | CLINIC | R02 | East Bay | Newark | CA | 24 | 1996-09-02 | America/Los\_Angeles |
| 0126 | Phoenix - Camelback | CLINIC | R08 | Arizona | Phoenix | AZ | 20 | 1997-01-04 | America/Phoenix |
| 0127 | Phoenix - Deer Valley | CLINIC | R08 | Arizona | Phoenix | AZ | 28 | 1997-01-27 | America/Phoenix |
| 0128 | Lompoc | CLINIC | R04 | Central Coast | Lompoc | CA | 20 | 1996-12-22 | America/Los\_Angeles |
| 0129 | Livermore | CLINIC | R02 | East Bay | Livermore | CA | 16 | 1997-01-11 | America/Los\_Angeles |
| 0130 | Santa Clara - Central | CLINIC | R01 | South Bay | Santa Clara | CA | 16 | 1997-03-31 | America/Los\_Angeles |
| 0131 | Concord - Clayton Road | CLINIC | R02 | East Bay | Concord | CA | 18 | 1997-04-28 | America/Los\_Angeles |
| 0132 | Richmond - Central | CLINIC | R02 | East Bay | Richmond | CA | 24 | 1997-07-26 | America/Los\_Angeles |
| 0133 | Stockton - Airport Way | CLINIC | R06 | San Joaquin Valley | Stockton | CA | 20 | 1997-09-01 | America/Los\_Angeles |
| 0134 | Stockton - March Lane | CLINIC | R06 | San Joaquin Valley | Stockton | CA | 16 | 1997-10-29 | America/Los\_Angeles |
| 0135 | Lodi | CLINIC | R05 | Sacramento Valley | Lodi | CA | 24 | 1997-10-20 | America/Los\_Angeles |
| 0136 | Pahrump | CLINIC | R07 | Nevada | Pahrump | NV | 12 | 1997-10-06 | America/Los\_Angeles |
| 0137 | Santa Cruz | CLINIC | R04 | Central Coast | Santa Cruz | CA | 24 | 1998-02-16 | America/Los\_Angeles |
| 0138 | Chandler | CLINIC | R08 | Arizona | Chandler | AZ | 16 | 1998-01-24 | America/Phoenix |
| 0139 | Burlingame | CLINIC | R03 | Peninsula and North Bay | Burlingame | CA | 16 | 1998-02-17 | America/Los\_Angeles |
| 0140 | San Jose - Santa Teresa | CLINIC | R01 | South Bay | San Jose | CA | 20 | 1998-02-27 | America/Los\_Angeles |
| 0141 | Surprise | CLINIC | R08 | Arizona | Surprise | AZ | 24 | 1998-05-03 | America/Phoenix |
| 0142 | Las Vegas - Centennial | CLINIC | R07 | Nevada | Las Vegas | NV | 24 | 1998-08-01 | America/Los\_Angeles |
| 0144 | Pittsburg | CLINIC | R02 | East Bay | Pittsburg | CA | 24 | 1998-09-21 | America/Los\_Angeles |
| 0145 | Mesquite | CLINIC | R07 | Nevada | Mesquite | NV | 12 | 1998-10-24 | America/Los\_Angeles |
| 0147 | San Jose - Blossom Hill | CLINIC | R01 | South Bay | San Jose | CA | 14 | 1998-11-23 | America/Los\_Angeles |
| 0148 | Placerville | CLINIC | R05 | Sacramento Valley | Placerville | CA | 20 | 1999-02-14 | America/Los\_Angeles |
| 0150 | Antioch - East | CLINIC | R02 | East Bay | Antioch | CA | 16 | 1999-06-25 | America/Los\_Angeles |
| 0152 | San Jose - Edenvale | CLINIC | R01 | South Bay | San Jose | CA | 24 | 1999-07-03 | America/Los\_Angeles |
| 0155 | Daly City - Westlake | CLINIC | R03 | Peninsula and North Bay | Daly City | CA | 12 | 1999-11-22 | America/Los\_Angeles |
| 0157 | Morgan Hill | CLINIC | R01 | South Bay | Morgan Hill | CA | 24 | 2000-02-16 | America/Los\_Angeles |
| 0160 | Oakland - Lakeshore | CLINIC | R02 | East Bay | Oakland | CA | 24 | 2000-05-30 | America/Los\_Angeles |
| 0162 | Flagstaff | CLINIC | R08 | Arizona | Flagstaff | AZ | 16 | 2000-08-08 | America/Phoenix |
| 0163 | San Francisco - Richmond District | CLINIC | R03 | Peninsula and North Bay | San Francisco | CA | 12 | 2000-07-13 | America/Los\_Angeles |
| 0165 | Bakersfield - Oildale | CLINIC | R06 | San Joaquin Valley | Bakersfield | CA | 20 | 2000-12-15 | America/Los\_Angeles |
| 0166 | Roseville - Central | CLINIC | R05 | Sacramento Valley | Roseville | CA | 20 | 2001-01-09 | America/Los\_Angeles |
| 0168 | Chico - South | CLINIC | R05 | Sacramento Valley | Chico | CA | 14 | 2001-03-13 | America/Los\_Angeles |
| 0169 | Tucson - Midtown | CLINIC | R08 | Arizona | Tucson | AZ | 18 | 2001-06-06 | America/Phoenix |
| 0170 | Atascadero | CLINIC | R04 | Central Coast | Atascadero | CA | 24 | 2001-04-16 | America/Los\_Angeles |
| 0171 | Marina | CLINIC | R04 | Central Coast | Marina | CA | 14 | 2001-06-26 | America/Los\_Angeles |
| 0172 | Berkeley | CLINIC | R02 | East Bay | Berkeley | CA | 28 | 2001-07-05 | America/Los\_Angeles |
| 0173 | Carson City | CLINIC | R07 | Nevada | Carson City | NV | 16 | 2001-07-12 | America/Los\_Angeles |
| 0175 | Peoria | CLINIC | R08 | Arizona | Peoria | AZ | 14 | 2001-11-28 | America/Phoenix |
| 0176 | Las Vegas - Spring Valley | CLINIC | R07 | Nevada | Las Vegas | NV | 16 | 2002-02-28 | America/Los\_Angeles |
| 0177 | Visalia - Mooney | CLINIC | R06 | San Joaquin Valley | Visalia | CA | 18 | 2002-02-01 | America/Los\_Angeles |
| 0179 | Tucson - South | CLINIC | R08 | Arizona | Tucson | AZ | 14 | 2002-04-05 | America/Phoenix |

… (162 more rows in the original file)
