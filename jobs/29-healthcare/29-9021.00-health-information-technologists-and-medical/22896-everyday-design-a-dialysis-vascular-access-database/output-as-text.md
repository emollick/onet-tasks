# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AccessTrack\_data\_dictionary.xlsx

[Open the file](output/AccessTrack_data_dictionary.xlsx) · Excel workbook, 75 KB

**Sheet: Tables**

| Tables |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| AccessTrack data dictionary. 60 tables and 16 views of the database built by vat\_build.sql. Partitions are not listed one by one. Highest class: the strictest data class of any column (DPS-014, section 5). |   |   |   |   |   |   |   |
| Schema | Table or view | Kind | Meaning | Filled by | Row-level security | Highest class | Columns |
| vat | facility | Table | Our dialysis clinics and access centers, loaded by the DBAs from facility\_list.csv. | DBAs, from facility\_list.csv | No | C1 | 12 |
| vat | outside\_provider | Table | Outside surgical practices and hospitals that place or repair accesses. Kept by application administrators. Starts empty. | Administrators | No | C1 | 11 |
| vat | app\_user | Table | People who use AccessTrack. Users are switched off, never deleted. | Administrators | No | C1 | 13 |
| vat | app\_user\_clinic | Table | Clinics a nurse or viewer is assigned to, with dates. A user can have any number. | Administrators | No | C1 | 10 |
| vat | app\_user\_region | Table | Regions a regional access manager is responsible for, with dates. | Administrators | No | C1 | 10 |
| vat | flow\_limit | Table | Limits for a low flow result by access type and the date they start (BR-07). A yearly review adds rows; rows already in force cannot be changed. | Administrators | No | C1 | 11 |
| vat | patient | Table | One row per patient, filled from the nightly census. The application never edits it. | Loading job | Yes | C3 | 15 |
| vat | patient\_mrn | Table | Every MRN that finds a patient: the current one, and those retired by chart merges. | Loading job | Yes | C3 | 5 |
| vat | patient\_home\_clinic | Table | The patient's home clinic over time. Decides who may see and change the patient. | Loading job | Yes | C2 | 6 |
| vat | patient\_visit | Table | Visits to a clinic other than the home clinic. The visited clinic may see and change the patient while the visit lasts. | Loading job | Yes | C2 | 7 |
| vat | patient\_legal\_hold | Table | Legal holds set by HIM. A patient with an open hold is never removed. | HIM | Yes | C3 | 10 |
| vat | chart\_merge | Table | Chart merges where both charts were already patients here. The census load adds the row, HIM completes it with vat.merge\_chart(). | Loading job, completed by HIM | Yes | C2 | 6 |
| vat | access | Table | One row for each fistula, graft or catheter a patient has or has had. | Users; loading job once, for the old spreadsheets | Yes | C3 | 26 |
| vat | access\_use | Table | Periods in which an access is the patient's access in use. One access on any one date (BR-01). | Users; loading job once, for the old spreadsheets | Yes | C3 | 15 |
| vat | referral | Table | Referrals to one of our access centers or an outside provider. | Users; loading job once, for the old spreadsheets | Yes | C3 | 21 |
| vat | access\_procedure | Table | Procedures on an access, and vein mapping before there is one. | Users; loading job once, for the old spreadsheets | Yes | C3 | 19 |
| vat | flow\_result | Table | Flow and venous pressure results. Whether a flow is low is worked out in vat.v\_flow\_status, never stored. | Users; loading job once, for the old spreadsheets | Yes | C3 | 16 |
| vat | infection\_event | Table | Access infection events. | Users; loading job once, for the old spreadsheets | Yes | C3 | 20 |
| vat | infection\_event\_organism | Table | Organisms grown in an infection event. None, one or several. | Users; loading job once, for the old spreadsheets | Yes | C3 | 13 |
| vat | access\_plan | Table | Access plans. One is current, earlier ones are kept (BR-11). | Users; loading job once, for the old spreadsheets | Yes | C3 | 17 |
| vat | treatment | Table, partitioned by month | In-center treatments from the hourly feed, latest version only. Partitioned by month of treatment\_date. | Loading job | Yes | C2 | 21 |
| vat | treatment\_finding | Table, partitioned by month | Findings of the pre-treatment access check, one row per finding. Partitioned like treatment. | Loading job | Yes | C2 | 4 |
| vat | removal\_list | Table | Lists of patients whose records are to be removed. HIM approves a list before anything is removed. | HIM | No | C1 | 9 |
| vat | removal\_list\_patient | Table | Patients on a removal list. | HIM | Yes | C2 | 9 |
| vat | region | Code table | Code table. Regions, as in facility\_list.csv. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | facility\_type | Code table | Code table. Kinds of facility. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | outside\_provider\_type | Code table | Code table. Kinds of outside provider. Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat | user\_role | Code table | Code table. User roles of the requirements, section 2, with the database role of each. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 10 |
| vat | sex | Code table | Code table. Sex as sent in the census. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | patient\_status | Code table | Code table. Patient status as sent in the census. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | modality | Code table | Code table. Dialysis modality as sent in the census. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | side | Code table | Code table. Side of the body. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | date\_precision | Code table | Code table. How much of a date is known (OI-2). New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | feed\_access | Code table | Code table. Access used as sent in the treatment feed. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | treatment\_status | Code table | Code table. Record status as sent in the treatment feed. New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | access\_type | Code table | Code table. Access types (A1). Application administrators add codes. | Build script; administrators | No | C1 | 11 |
| vat | access\_site | Code table | Code table. Access sites (A2). The types each one goes with are in access\_type\_site. Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat | access\_type\_site | Link table | Link table. Which sites go with which access type (A2). An access can only have a pair listed here (BR-05). | Build script; administrators | No | C1 | 8 |
| vat | access\_status | Code table | Code table. Access status (A3). New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | end\_reason | Code table | Code table. Reasons an access ended (A4). Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat | procedure\_type | Code table | Code table. Procedure types (A5). Application administrators add codes. | Build script; administrators | No | C1 | 10 |
| vat | procedure\_result | Code table | Code table. Procedure results (A6). Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat | infection\_kind | Code table | Code table. Kinds of infection event (A7). Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat | culture\_result | Code table | Code table. Whether a culture was taken and what it showed. Not in appendix A; added to tell no culture from a negative one (OI-4). New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | organism | Code table | Code table. Organisms (A8). Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat | measurement\_method | Code table | Code table. Measurement methods (A9). Application administrators add codes. | Build script; administrators | No | C1 | 10 |
| vat | referral\_reason | Code table | Code table. Referral reasons (A10). Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat | referral\_urgency | Code table | Code table. Referral urgency (A11). Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat | referral\_status | Code table | Code table. Referral status (A11). New codes come with a new release, because the database or a feed depends on them. | Build script; administrators change wording, order and active only | No | C1 | 9 |
| vat | check\_finding | Code table | Code table. Findings of the pre-treatment access check (A12), as sent in the treatment feed. Application administrators add codes. | Build script; administrators | No | C1 | 9 |
| vat\_stage | load | Table | One row for each file loaded. Kept as long as any row carries its load\_id. | Loading job | No | C1 | 9 |
| vat\_stage | load\_reject | Staging table | Rows that could not be loaded, with the reason. | Loading job | Yes | C3 | 8 |
| vat\_stage | patcen | Staging table | Nightly census as received, one column per field. Removed 30 days after the load. | Loading job | Yes | C3 | 21 |
| vat\_stage | txfeed | Staging table | Hourly treatment file as received, one column per field. Removed 30 days after the load. | Loading job | Yes | C3 | 22 |
| vat\_stage | access\_log | Staging table | Sheet "HD Access Log" of a clinic's old spreadsheet as received. Used once per clinic. | Loading job | Yes | C3 | 19 |
| vat\_stage | access\_log\_removed | Staging table | Sheet "Removed-Abandoned" of a clinic's old spreadsheet as received. Used once per clinic. | Loading job | Yes | C3 | 11 |
| vat\_stage | access\_log\_infection | Staging table | Sheet "Infections 2026" of a clinic's old spreadsheet as received. Used once per clinic. | Loading job | Yes | C3 | 10 |

… (19 more rows in the original file)

**Sheet: Columns**

| Columns |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every column, in table order. Key: PK primary key, FK foreign key (with the columns of a combined key in brackets), UQ unique. Class: C3 direct identifiers and free text, C2 other patient data, C1 staff and operations, C0 reference. Free text in C2 and C1 columns is not expected. |   |   |   |   |   |   |   |
| Table | Column | Type | Required | Key | Code table | Class | Meaning |
| vat.facility | facility\_id | bigint, identity | Yes | PK |   | C0 | Surrogate key. |
| vat.facility | facility\_no | varchar(4) | Yes | UQ |   | C0 | Facility number, four digits with leading zeros, as in RenalPath. |
| vat.facility | facility\_name | varchar(60) | Yes |   |   | C0 | Name of the clinic or access center. |
| vat.facility | facility\_type\_code | varchar(20) | Yes | FK | facility\_type | C0 | Clinic or access center. |
| vat.facility | region\_code | varchar(20) | Yes | FK | region | C0 | Region the facility belongs to. |
| vat.facility | city | varchar(40) | Yes |   |   | C0 | City. |
| vat.facility | state | varchar(2) | Yes |   |   | C0 | Two-letter state. |
| vat.facility | station\_count | smallint | No |   |   | C0 | Number of dialysis stations. Empty for access centers. |
| vat.facility | opened\_date | date | No |   |   | C0 | Date the facility opened. |
| vat.facility | time\_zone | varchar(40) | Yes |   |   | C0 | Time zone name, for example America/Phoenix. Converts local feed times and decides what "today" is at the facility. |
| vat.facility | is\_active | boolean | Yes, default true |   |   | C0 | False once the facility no longer appears in the list. |
| vat.facility | load\_id | bigint | Yes | FK vat\_stage.load |   | C1 | Load that last wrote the row. |
| vat.outside\_provider | outside\_provider\_id | bigint, identity | Yes | PK |   | C0 | Surrogate key. |
| vat.outside\_provider | provider\_name | varchar(80) | Yes | UQ (provider\_name, city, state) |   | C0 | Name of the practice or hospital. |
| vat.outside\_provider | outside\_provider\_type\_code | varchar(20) | Yes | FK | outside\_provider\_type | C0 | Surgical practice or hospital. |
| vat.outside\_provider | city | varchar(40) | No | UQ (provider\_name, city, state) |   | C0 | City. |
| vat.outside\_provider | state | varchar(2) | No | UQ (provider\_name, city, state) |   | C0 | Two-letter state. |
| vat.outside\_provider | is\_active | boolean | Yes, default true |   |   | C0 | False when no longer offered for new entries. |
| vat.outside\_provider | created\_at | timestamptz | Yes, default now() |   |   | C1 | When the row was entered. |
| vat.outside\_provider | created\_by | bigint | No | FK vat.app\_user |   | C1 | Who entered it. |
| vat.outside\_provider | updated\_at | timestamptz | Yes, default now() |   |   | C1 | When the row was last changed. |
| vat.outside\_provider | updated\_by | bigint | No | FK vat.app\_user |   | C1 | Who last changed it. |
| vat.outside\_provider | row\_version | integer | Yes, default 1 |   |   | C1 | Starts at 1, goes up by one with each change. The application updates only the version it read (BR-09). |
| vat.app\_user | app\_user\_id | bigint, identity | Yes | PK |   | C1 | Surrogate key. The application puts it in app.user\_id in every transaction. |
| vat.app\_user | network\_login | varchar(60) | Yes | UQ |   | C1 | Network login, lower case. |
| vat.app\_user | first\_name | varchar(30) | Yes |   |   | C1 | First name. |
| vat.app\_user | last\_name | varchar(40) | Yes |   |   | C1 | Last name. |
| vat.app\_user | email | varchar(254) | Yes |   |   | C1 | E-mail address. |
| vat.app\_user | user\_role\_code | varchar(20) | Yes | FK | user\_role | C1 | The user's one role. |
| vat.app\_user | facility\_id | bigint | No | FK vat.facility |   | C1 | The access center of an access center coordinator. Empty for every other role. |
| vat.app\_user | is\_active | boolean | Yes, default true |   |   | C1 | False stops all access to patient rows at once. |
| vat.app\_user | created\_at | timestamptz | Yes, default now() |   |   | C1 | When the row was entered. |
| vat.app\_user | created\_by | bigint | No | FK vat.app\_user |   | C1 | Who entered it. |
| vat.app\_user | updated\_at | timestamptz | Yes, default now() |   |   | C1 | When the row was last changed. |
| vat.app\_user | updated\_by | bigint | No | FK vat.app\_user |   | C1 | Who last changed it. |
| vat.app\_user | row\_version | integer | Yes, default 1 |   |   | C1 | Starts at 1, goes up by one with each change. The application updates only the version it read (BR-09). |
| vat.app\_user\_clinic | app\_user\_clinic\_id | bigint, identity | Yes | PK |   | C1 | Surrogate key. |
| vat.app\_user\_clinic | app\_user\_id | bigint | Yes | FK vat.app\_user |   | C1 | The user. |
| vat.app\_user\_clinic | facility\_id | bigint | Yes | FK vat.facility |   | C1 | The clinic. |
| vat.app\_user\_clinic | from\_date | date | Yes |   |   | C1 | First day of the assignment. |
| vat.app\_user\_clinic | to\_date | date | No |   |   | C1 | Last day of the assignment. Empty while it runs. |
| vat.app\_user\_clinic | created\_at | timestamptz | Yes, default now() |   |   | C1 | When the row was entered. |
| vat.app\_user\_clinic | created\_by | bigint | No | FK vat.app\_user |   | C1 | Who entered it. |
| vat.app\_user\_clinic | updated\_at | timestamptz | Yes, default now() |   |   | C1 | When the row was last changed. |
| vat.app\_user\_clinic | updated\_by | bigint | No | FK vat.app\_user |   | C1 | Who last changed it. |
| vat.app\_user\_clinic | row\_version | integer | Yes, default 1 |   |   | C1 | Starts at 1, goes up by one with each change. The application updates only the version it read (BR-09). |
| vat.app\_user\_region | app\_user\_region\_id | bigint, identity | Yes | PK |   | C1 | Surrogate key. |
| vat.app\_user\_region | app\_user\_id | bigint | Yes | FK vat.app\_user |   | C1 | The user. |
| vat.app\_user\_region | region\_code | varchar(20) | Yes | FK | region | C1 | The region. |
| vat.app\_user\_region | from\_date | date | Yes |   |   | C1 | First day of the assignment. |
| vat.app\_user\_region | to\_date | date | No |   |   | C1 | Last day of the assignment. Empty while it runs. |
| vat.app\_user\_region | created\_at | timestamptz | Yes, default now() |   |   | C1 | When the row was entered. |
| vat.app\_user\_region | created\_by | bigint | No | FK vat.app\_user |   | C1 | Who entered it. |
| vat.app\_user\_region | updated\_at | timestamptz | Yes, default now() |   |   | C1 | When the row was last changed. |
| vat.app\_user\_region | updated\_by | bigint | No | FK vat.app\_user |   | C1 | Who last changed it. |
| vat.app\_user\_region | row\_version | integer | Yes, default 1 |   |   | C1 | Starts at 1, goes up by one with each change. The application updates only the version it read (BR-09). |
| vat.flow\_limit | flow\_limit\_id | bigint, identity | Yes | PK |   | C0 | Surrogate key. |

… (844 more rows in the original file)

**Sheet: Codes**

| Codes |   |   |   |   |   |
|---|---|---|---|---|---|
| Contents of the code tables as filled by the build script. All codes are active. Last column: who can add a code. |   |   |   |   |   |
| Code table | Code | Description | Sort order | Further attributes | New codes by |
| region | R01 | South Bay | 10 |   | New release |
| region | R02 | East Bay | 20 |   | New release |
| region | R03 | Peninsula and North Bay | 30 |   | New release |
| region | R04 | Central Coast | 40 |   | New release |
| region | R05 | Sacramento Valley | 50 |   | New release |
| region | R06 | San Joaquin Valley | 60 |   | New release |
| region | R07 | Nevada | 70 |   | New release |
| region | R08 | Arizona | 80 |   | New release |
| facility\_type | CLINIC | Dialysis clinic | 10 |   | New release |
| facility\_type | ACCESS\_CTR | Outpatient access center | 20 |   | New release |
| outside\_provider\_type | PRACTICE | Surgical practice | 10 |   | Administrators |
| outside\_provider\_type | HOSPITAL | Hospital | 20 |   | Administrators |
| user\_role | ACCESS\_NURSE | Clinic access nurse | 10 | db\_role = vat\_access\_nurse | New release |
| user\_role | CLINIC\_VIEWER | Clinic viewer | 20 | db\_role = vat\_clinic\_viewer | New release |
| user\_role | REGION\_MANAGER | Regional access manager | 30 | db\_role = vat\_region\_manager | New release |
| user\_role | CENTER\_COORD | Access center coordinator | 40 | db\_role = vat\_center\_coord | New release |
| user\_role | QUALITY\_ANALYST | Quality analyst | 50 | db\_role = vat\_quality\_analyst | New release |
| user\_role | HIM\_SPECIALIST | HIM correction specialist | 60 | db\_role = vat\_him\_specialist | New release |
| user\_role | APP\_ADMIN | Application administrator | 70 | db\_role = vat\_app\_admin | New release |
| sex | F | Female | 10 |   | New release |
| sex | M | Male | 20 |   | New release |
| sex | U | Unknown | 30 |   | New release |
| patient\_status | A | Active | 10 |   | New release |
| patient\_status | D | Discharged | 20 |   | New release |
| patient\_status | X | Died | 30 |   | New release |
| modality | ICHD | In-center hemodialysis | 10 |   | New release |
| modality | HHD | Home hemodialysis | 20 |   | New release |
| modality | PD | Peritoneal dialysis | 30 |   | New release |
| side | L | Left | 10 |   | New release |
| side | R | Right | 20 |   | New release |
| date\_precision | DAY | Full date known | 10 |   | New release |
| date\_precision | MONTH | Month and year known, stored as the 1st | 20 |   | New release |
| date\_precision | YEAR | Year known, stored as July 1 | 30 |   | New release |
| date\_precision | UNKNOWN | Date not known, stored empty | 40 |   | New release |
| feed\_access | AVF | Fistula | 10 |   | New release |
| feed\_access | AVG | Graft | 20 |   | New release |
| feed\_access | CVC | Catheter, tunneled or not | 30 |   | New release |
| treatment\_status | N | New | 10 |   | New release |
| treatment\_status | C | Corrected | 20 |   | New release |
| treatment\_status | X | Cancelled | 30 |   | New release |
| access\_type | AVF | Arteriovenous fistula | 10 | is\_catheter = false, feed\_access\_code = AVF | Administrators |
| access\_type | AVG | Arteriovenous graft | 20 | is\_catheter = false, feed\_access\_code = AVG | Administrators |
| access\_type | TDC | Tunneled dialysis catheter | 30 | is\_catheter = true, feed\_access\_code = CVC | Administrators |
| access\_type | NTC | Non-tunneled dialysis catheter | 40 | is\_catheter = true, feed\_access\_code = CVC | Administrators |
| access\_site | RC | Radiocephalic, wrist or forearm | 10 |   | Administrators |
| access\_site | BC | Brachiocephalic, upper arm | 20 |   | Administrators |
| access\_site | BBT | Brachiobasilic, transposed | 30 |   | Administrators |
| access\_site | FA\_LOOP | Forearm loop | 40 |   | Administrators |
| access\_site | UA | Upper arm | 50 |   | Administrators |
| access\_site | THIGH | Thigh | 60 |   | Administrators |
| access\_site | IJ | Internal jugular vein | 70 |   | Administrators |
| access\_site | EJ | External jugular vein | 80 |   | Administrators |
| access\_site | SC | Subclavian vein | 90 |   | Administrators |
| access\_site | FEM | Femoral vein | 100 |   | Administrators |
| access\_type\_site | AVF + RC | Arteriovenous fistula: Radiocephalic, wrist or forearm |   |   | Administrators |
| access\_type\_site | AVF + BC | Arteriovenous fistula: Brachiocephalic, upper arm |   |   | Administrators |
| access\_type\_site | AVF + BBT | Arteriovenous fistula: Brachiobasilic, transposed |   |   | Administrators |

… (98 more rows in the original file)

**Sheet: Sources**

| Sources |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every column of each incoming file and of the old spreadsheets. All fields land as text in the staging column first. Empty fields become NULL unless stated. A value that cannot be converted sends the row to vat\_stage.load\_reject with the reason. |   |   |   |   |   |   |   |
| File | Part | No. or column | Field | What it contains | Staging column | Goes to (table.column) | How it is converted, or why it is not carried over |
| RenalPath census, PATCEN\_yyyymmdd.txt | Whole file |   |   | Nightly 02:15, every active patient plus those discharged or died in the past 30 days | vat\_stage.patcen | vat\_stage.load: one row per file | CRLF line ends, header row skipped. Find the patient by MRN in patient\_mrn; if not found, insert patient, patient\_mrn (is\_current = true) and patient\_home\_clinic. Write a row only when something differs, so that load\_id shows the load that last changed it. Start with all 212 clinics at the pilot, … |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 1 | MRN | Medical record number, leading zeros kept | vat\_stage.patcen.mrn | vat.patient\_mrn.mrn | As text, 8 digits. is\_current = true. Finds the patient. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 2 | PRIOR\_MRN | Retired MRN after a chart merge, sent for 7 nights | vat\_stage.patcen.prior\_mrn | vat.patient\_mrn.mrn (is\_current = false)<br>vat.chart\_merge | Handle before the other fields. (a) Retired MRN not known here: add it to the patient as a retired MRN. (b) Only the retired MRN is known: make it retired and add MRN as current on the same patient. (c) Both are patients here: insert chart\_merge; HIM completes it with vat.merge\_chart(). Repeats on … |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 3 | LAST\_NAME |   | vat\_stage.patcen.last\_name | vat.patient.last\_name | As is. last\_name\_key follows by itself. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 4 | FIRST\_NAME |   | vat\_stage.patcen.first\_name | vat.patient.first\_name | As is. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 5 | MIDDLE\_INIT | Can be empty | vat\_stage.patcen.middle\_init | vat.patient.middle\_initial | Empty to NULL. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 6 | DOB | YYYYMMDD | vat\_stage.patcen.dob | vat.patient.birth\_date | YYYYMMDD to date. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 7 | SEX | F, M, U | vat\_stage.patcen.sex | vat.patient.sex\_code | As is. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 8 | HOME\_FACILITY\_NO | As in the facility list | vat\_stage.patcen.home\_facility\_no | vat.patient\_home\_clinic.facility\_id | Look up facility\_no. When it differs from the open row: set that row's to\_date to HOME\_FACILITY\_EFF\_DATE minus 1 and insert a new open row. Discharged and died patients keep their open row. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 9 | HOME\_FACILITY\_EFF\_DATE | First day at this home clinic | vat\_stage.patcen.home\_facility\_eff\_date | vat.patient\_home\_clinic.from\_date | YYYYMMDD to date. Same clinic with a different date is a correction: change from\_date of the open row. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 10 | VISIT\_FACILITY\_NO | Clinic being or to be visited, one at a time | vat\_stage.patcen.visit\_facility\_no | vat.patient\_visit.facility\_id | Look up facility\_no. Key: patient, clinic, from date. When a visit disappears before its last day: if it has not begun set is\_cancelled, otherwise set thru\_date to yesterday. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 11 | VISIT\_FROM\_DATE | Filled with VISIT\_FACILITY\_NO | vat\_stage.patcen.visit\_from\_date | vat.patient\_visit.from\_date | YYYYMMDD to date. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 12 | VISIT\_THRU\_DATE | Last day of the visit | vat\_stage.patcen.visit\_thru\_date | vat.patient\_visit.thru\_date | YYYYMMDD to date. Update when it changes. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 13 | PT\_STATUS | A, D, X | vat\_stage.patcen.pt\_status | vat.patient.patient\_status\_code | As is. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 14 | STATUS\_DATE | Date of the present status | vat\_stage.patcen.status\_date | vat.patient.status\_date | YYYYMMDD to date. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 15 | MODALITY | ICHD, HHD, PD | vat\_stage.patcen.modality | vat.patient.modality\_code | As is. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 16 | FIRST\_DIALYSIS\_DATE | First dialysis anywhere | vat\_stage.patcen.first\_dialysis\_date | vat.patient.first\_dialysis\_date | YYYYMMDD to date. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 17 | PROVIDER\_NO | Attending nephrologist | vat\_stage.patcen.provider\_no | vat.patient.attending\_provider\_no | As text, 6 digits with leading zeros. |
| RenalPath census, PATCEN\_yyyymmdd.txt |   | 18 | LAST\_UPD\_TS | Pacific time | vat\_stage.patcen.last\_upd\_ts | vat.patient.source\_updated\_at | YYYYMMDDHHMMSS in America/Los\_Angeles to timestamptz. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt | Whole file |   |   | Hourly 06:05 to 23:05, treatments finished, corrected or cancelled since the last file | vat\_stage.txfeed | vat\_stage.load: one row per file | CRLF line ends, header row skipped. Load files in order of their name. INSERT ... ON CONFLICT (treatment\_id, treatment\_date) DO UPDATE ... WHERE excluded.source\_updated\_at &gt;= treatment.source\_updated\_at; the database refuses an older version (BR-10). Set access\_id and matches\_access\_in\_use to … |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 1 | TREATMENT\_ID | Unique, never reused | vat\_stage.txfeed.treatment\_id | vat.treatment.treatment\_id<br>vat.treatment\_finding.treatment\_id | As text. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 2 | MRN |   | vat\_stage.txfeed.mrn | vat.treatment.patient\_id | Look up patient\_mrn, current or retired. Not found, for example a patient who started today: write to load\_reject and try again after the next census. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 3 | FACILITY\_NO | Clinic of the treatment | vat\_stage.txfeed.facility\_no | vat.treatment.facility\_id | Look up facility\_no. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 4 | TREATMENT\_DATE | YYYYMMDD, never changes | vat\_stage.txfeed.treatment\_date | vat.treatment.treatment\_date<br>vat.treatment\_finding.treatment\_date | YYYYMMDD to date. Partition key. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 5 | START\_TS | Local time of the clinic | vat\_stage.txfeed.start\_ts | vat.treatment.started\_at | YYYYMMDDHHMMSS in facility.time\_zone of FACILITY\_NO to timestamptz. Arizona has no daylight saving time. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 6 | END\_TS | Local time of the clinic | vat\_stage.txfeed.end\_ts | vat.treatment.ended\_at | Same as START\_TS. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 7 | ACCESS\_USED | AVF, AVG, CVC | vat\_stage.txfeed.access\_used | vat.treatment.feed\_access\_code<br>vat.treatment.access\_id, matches\_access\_in\_use | As is. A trigger finds the access record: CVC stands for TDC and NTC (access\_type.feed\_access\_code). |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 8 | ACCESS\_SIDE | L, R | vat\_stage.txfeed.access\_side | vat.treatment.side\_code | As is. Used with ACCESS\_USED to find the access. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 9 | PRE\_CHECK | N normal, A abnormal | vat\_stage.txfeed.pre\_check | vat.treatment.is\_check\_abnormal | A = true, N = false. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 10 | PRE\_CHECK\_FINDINGS | Codes separated by \~ | vat\_stage.txfeed.pre\_check\_findings | vat.treatment\_finding.check\_finding\_code | Split at \~, one row per code. For C and X records delete the old rows of the treatment first. Only together with an accepted version of the treatment. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 11 | NEEDLE\_GA\_ART | 14 to 17, empty for CVC | vat\_stage.txfeed.needle\_ga\_art | vat.treatment.needle\_gauge\_arterial | To smallint, empty to NULL. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 12 | NEEDLE\_GA\_VEN | Same | vat\_stage.txfeed.needle\_ga\_ven | vat.treatment.needle\_gauge\_venous | To smallint, empty to NULL. Both needles filled counts as two needles (OI-5). |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 13 | CANN\_ATTEMPTS | Empty for CVC | vat\_stage.txfeed.cann\_attempts | vat.treatment.cannulation\_attempts | To smallint, empty to NULL. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 14 | BFR\_AVG | mL/min | vat\_stage.txfeed.bfr\_avg | vat.treatment.blood\_flow\_avg\_ml\_min | To smallint. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 15 | ART\_PRESS | mmHg, negative | vat\_stage.txfeed.art\_press | vat.treatment.arterial\_pressure\_avg\_mmhg | To smallint, sign kept. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 16 | VEN\_PRESS | mmHg | vat\_stage.txfeed.ven\_press | vat.treatment.venous\_pressure\_avg\_mmhg | To smallint. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 17 | INFILTRATION | Y, N, empty for CVC | vat\_stage.txfeed.infiltration | vat.treatment.had\_infiltration | Y = true, N = false, empty to NULL. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 18 | REC\_STATUS | N, C, X | vat\_stage.txfeed.rec\_status | vat.treatment.treatment\_status\_code | As is. C and X replace the whole row. A cancelled treatment stays with X. |
| RenalPath treatments, TXFEED\_yyyymmdd\_hhmm.txt |   | 19 | LAST\_UPD\_TS | Pacific time | vat\_stage.txfeed.last\_upd\_ts | vat.treatment.source\_updated\_at | YYYYMMDDHHMMSS in America/Los\_Angeles to timestamptz. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | Whole file |   |   | One workbook per clinic, brought over once. 0147 is the example | vat\_stage.access\_log, access\_log\_removed, access\_log\_infection | vat\_stage.load: one row per workbook, file\_kind ACCESS\_LOG | Order: sheet Removed-Abandoned first, then HD Access Log, then Infections. Load the census first; a row whose MRN is not found is rejected. Title rows, the "Updated" line and the sheet Key are not data. Cell texts not listed on the sheet Source values are rejected with the text, and the list is … |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | A | Patient | Last name, first name | vat\_stage.access\_log.patient | Not carried over | Names come from the census. Compared with it: a different name sends the row to load\_reject. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | B | MRN | Text, 8 digits | vat\_stage.access\_log.mrn | patient\_id of access, access\_use, flow\_result, access\_procedure, access\_plan | Look up patient\_mrn. A number of fewer than 8 digits has lost its zeros in Excel: pad on the left, then compare name and DOB. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | C | DOB | Date | vat\_stage.access\_log.dob | Not carried over | Comes from the census. Compared with it, as a check on the MRN. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | D | Shift | Days and shift, such as MWF1 | vat\_stage.access\_log.shift | Not carried over | The requirements have no place for it. The schedule is kept in RenalPath. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | E | Access | Type and site in words | vat\_stage.access\_log.access | vat.access.access\_type\_code, access\_site\_code<br>vat.access.access\_status\_code<br>vat.access\_use | See Source values. Status: MATURING when Plan / notes starts with "maturing", otherwise IN\_USE. An access in use also gets one open row in access\_use. Periods before that are not on the sheet and are not made up. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | F | Side | L, R | vat\_stage.access\_log.side | vat.access.side\_code | As is. For a catheter compare with the site (RIJ, LIJ, R fem). |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | G | AV placed | Date, m/yyyy or yyyy. Fistula and graft rows | vat\_stage.access\_log.av\_placed | vat.access.placed\_date, placed\_date\_precision\_code | Excel date = DAY. "9/2017" = 2017-09-01, MONTH. "2018" = 2018-07-01, YEAR. Empty = NULL, UNKNOWN (OI-2). |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | H | 1st used | Date, m/yyyy, yyyy or empty | vat\_stage.access\_log.first\_used | vat.access.first\_used\_date, first\_used\_date\_precision\_code<br>vat.access\_use.from\_date, from\_date\_precision\_code | Same conversion. Empty on a maturing row: not used yet, both columns NULL. Empty on a row in use: NULL, UNKNOWN. For catheters, where the column is always empty: access.first\_used UNKNOWN, access\_use.from\_date = CVC placed. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | I | Placed by | Center or outside surgeon in words | vat\_stage.access\_log.placed\_by | vat.access.facility\_id or outside\_provider\_id | See Source values. Outside providers have to be on the administrators' list first. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | J | CVC placed | Date. Catheter rows | vat\_stage.access\_log.cvc\_placed | vat.access.placed\_date, placed\_date\_precision\_code | Same conversion as AV placed. After an exchange this is the date of the exchange, not the first catheter. Set replaced\_access\_id to the ended catheter of the same patient that came out that day (sheet Removed-Abandoned). If that sheet lacks it, create it from "(orig ...)" in Interventions. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | K | CVC days (as of 7/6) | Counted by the clinic | vat\_stage.access\_log.cvc\_days | Not carried over | Counted by the database (vat.v\_catheter\_run). Use as a check: date in the heading minus run\_start\_date has to give this number. It does for all 16 catheters of 0147. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | L | Last flow mL/min | Whole number | vat\_stage.access\_log.last\_flow | vat.flow\_result.flow\_ml\_min | To integer. Only the last flow is on the sheet, so the 25 percent rule works from the next result on. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | M | Flow date | Date | vat\_stage.access\_log.flow\_date | vat.flow\_result.measured\_date<br>vat.flow\_result.measurement\_method\_code | Excel date. The sheet gives no method: UDT, the method used during treatment (assumed, to be confirmed per clinic). |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | N | Interventions | Several, separated by ; | vat\_stage.access\_log.interventions | vat.access\_procedure: procedure\_type\_code, procedure\_date, facility\_id or outside\_provider\_id, note | Split at ";". Each part is type, m/d/yy, place; see Source values. Tied to the access of the row. Full text kept in note. Result left empty: the sheet does not give it. "exch ..." has no place: use Placed by of the row. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | O | Infection 2026 | Y and dates | vat\_stage.access\_log.infection | Not carried over | Repeats the sheet Infections 2026, which has more. Compare the dates and reject on a difference. None for 0147. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | HD Access Log | P | Plan / notes | Free text | vat\_stage.access\_log.plan\_notes | vat.access\_plan.next\_step, access\_type\_code, patient\_declines, last\_discussed\_date<br>vat.access.note<br>vat.access.access\_status\_code | See Source values. Not turned into referrals: urgency and status are not on the sheet. The clinic enters its open referrals when it goes live. |
| Old clinic spreadsheet, HD\_access\_log\_nnnn.xlsx | Removed-Abandoned | A | Patient | Last name, first name | vat\_stage.access\_log\_removed.patient | Not carried over | Comes from the census. Compared with it. |

… (25 more rows in the original file)

**Sheet: Source values**

| Source values |   |   |   |   |
|---|---|---|---|---|
| How the words in the old spreadsheets become codes. Covers every value in HD\_access\_log\_0147.xlsx. Other clinics use the same columns but may use other words; those are rejected with the text and added here. |   |   |   |   |
| Sheet | Column | Text in the spreadsheet | Becomes | Remark |
| All three | Access | BC AVF | access\_type\_code, access\_site\_code = AVF, BC |   |
| All three | Access | RC AVF | access\_type\_code, access\_site\_code = AVF, RC |   |
| All three | Access | BB AVF (transp) | access\_type\_code, access\_site\_code = AVF, BBT |   |
| All three | Access | FA loop AVG | access\_type\_code, access\_site\_code = AVG, FA\_LOOP |   |
| All three | Access | UA AVG | access\_type\_code, access\_site\_code = AVG, UA |   |
| All three | Access | thigh AVG | access\_type\_code, access\_site\_code = AVG, THIGH |   |
| HD Access Log, Removed-Abandoned | Access; Side / site | CVC RIJ tunneled | access\_type\_code, access\_site\_code, side\_code = TDC, IJ, R | "CVC" alone on the infections sheet: any TDC or NTC that was in on the event date. |
| HD Access Log, Removed-Abandoned | Access; Side / site | CVC LIJ tunneled | access\_type\_code, access\_site\_code, side\_code = TDC, IJ, L | "CVC" alone on the infections sheet: any TDC or NTC that was in on the event date. |
| HD Access Log, Removed-Abandoned | Access; Side / site | CVC R fem tunneled | access\_type\_code, access\_site\_code, side\_code = TDC, FEM, R | "CVC" alone on the infections sheet: any TDC or NTC that was in on the event date. |
| HD Access Log | Placed by; Interventions | PRC San Jose, PRC SJ | facility\_id of 0901 |   |
| HD Access Log | Placed by; Interventions | PRC Fremont | facility\_id of 0902 |   |
| HD Access Log | Placed by; Interventions | Valley Vascular, Valley Vasc | outside\_provider\_id of Valley Vascular | Has to be on the outside provider list first. |
| HD Access Log | Placed by; Interventions | Los Alamitos Creek Surg Ctr | outside\_provider\_id of that surgery center | Same. |
| HD Access Log | Placed by; Interventions | OSH - unk, hosp | outside\_provider\_id of an entry "Outside hospital, name not known" | An administrator adds this entry once before the first clinic is brought over. |
| HD Access Log | Interventions | PTA | procedure\_type\_code = PTA |   |
| HD Access Log | Interventions | PTA/stent | procedure\_type\_code = STENT |   |
| HD Access Log | Interventions | declot + PTA | procedure\_type\_code = DECLOT | One procedure: DECLOT covers angioplasty. |
| HD Access Log | Interventions | fgram, no tx | procedure\_type\_code = FGRAM |   |
| HD Access Log | Interventions | exch m/d/yy ... (orig m/d/yy) | procedure\_type\_code = CATH\_EXCH | Date is the first one. "orig" has to equal Placed of the catheter it replaced. |
| HD Access Log | Plan / notes | see AVF row | Dropped. It only points to the next row. |   |
| HD Access Log | Plan / notes | maturing ... | access\_status\_code = MATURING. Text to access\_plan.next\_step. | One plan row per patient; join the texts of both rows if a patient has two. |
| HD Access Log | Plan / notes | refuses AVF - discussed 5/20, 6/17 | access\_plan: access\_type\_code = AVF, patient\_declines = true, last\_discussed\_date = last date named (year of the workbook). Text to next\_step. | One plan row per patient; join the texts of both rows if a patient has two. |
| HD Access Log | Plan / notes | contains refer, ref, appt, mapping or check due | Text to access\_plan.next\_step. | One plan row per patient; join the texts of both rows if a patient has two. |
| HD Access Log | Plan / notes | anything else (hold time 10 min, self-cannulates, prolonged bleeding ..., hospice discussion) | Text to access.note. |   |
| Removed-Abandoned | Why | fistula working, graft working | end\_reason\_code = NOT\_NEEDED |   |
| Removed-Abandoned | Why | exchanged over wire - ... | end\_reason\_code = EXCHANGED |   |
| Removed-Abandoned | Why | infected, removed | end\_reason\_code = INFECTION |   |
| Removed-Abandoned | Why | clotted, abandoned; clotted x3 | end\_reason\_code = THROMBOSIS |   |
| Removed-Abandoned | Why | never matured | end\_reason\_code = NOT\_MATURED |   |
| Removed-Abandoned | Why | steal - ligated | end\_reason\_code = STEAL |   |
| Removed-Abandoned | Why | outgrew / aneurysm, ligated | end\_reason\_code = ANEURYSM |   |
| Removed-Abandoned | Why | unk | end\_reason\_code = UNKNOWN |   |
| Infections 2026 | What | pos BC | infection\_kind\_code = POS\_BC |   |
| Infections 2026 | What | IV abx | infection\_kind\_code = IV\_ABX |   |
| Infections 2026 | What | redness / drainage; swelling | infection\_kind\_code = LOCAL |   |
| Infections 2026 | Organism | MSSA | organism\_code = MSSA, culture\_result\_code = POSITIVE |   |
| Infections 2026 | Organism | MRSA | organism\_code = MRSA, POSITIVE |   |
| Infections 2026 | Organism | E coli | organism\_code = ECOLI, POSITIVE |   |
| Infections 2026 | Organism | Enterococcus | organism\_code = ENTCOC, POSITIVE |   |
| Infections 2026 | Organism | Staph epi | organism\_code = CONS, POSITIVE |   |
| Infections 2026 | Organism | neg cx | No organism row, culture\_result\_code = NEGATIVE |   |
| Infections 2026 | Organism | no cx | No organism row, culture\_result\_code = NOT\_DONE |   |

## AccessTrack\_database\_design.docx

[Open the file](output/AccessTrack_database_design.docx) · Word document, 1.8 MB

**AccessTrack**

Database design

| **For**          | Database review, Wednesday 22 July 2026 (Data Platform and Information Security)                    |
|------------------|-----------------------------------------------------------------------------------------------------|
| **Requirements** | REQ-2026-041 version 1.2, with the answers to OI-1 to OI-5 of 7 July 2026                           |
| **Standard**     | DPS-014 revision 6                                                                                  |
| **Database**     | PostgreSQL 16, database vat, schemas vat, vat_stage, vat_audit, vat_report                          |
| **Goes with**    | vat_build.sql (build script) and AccessTrack_data_dictionary.xlsx (tables, columns, codes, sources) |

#### 1. Scope

AccessTrack replaces the vascular access spreadsheets of our 212 dialysis clinics. This document explains the database behind it: what it holds, why it is built this way, who may see what, how large it gets, and how it is kept safe. The pilot starts on 5 October 2026 in ten South Bay clinics, and all clinics follow by 1 March 2027.

**In scope:** patients from the nightly census, accesses and periods in use, procedures, flow and pressure results, treatments from the hourly feed, infection events, referrals, access plans, users and their assignments, staging for the two feeds and the old spreadsheets, audit, and reporting views for Quality.

**Not in scope** (requirements, section 9): peritoneal dialysis catheters, images, billing, messages to outside surgeons, and the programs that load the feeds and spreadsheets. Application Development writes those from the sheets Sources and Source values in the data dictionary.

**Checked so far.** The build script ran on an empty PostgreSQL 16.15 database without an error. Both feed excerpts, the facility list and the Blossom Hill workbook were loaded following the source sheet: catheter days agree with the clinic's own count for all 16 catheters, and the low-flow flags agree with its yellow cells for all 52 flows. Tests of the rules and of each role's rights passed. The screens were timed on made-up data at five-year size (section 7).

**For the review:** section 11 lists the points that need a yes or no, and where the design departs from the letter of DPS-014.

#### 2. Entity relationship diagram

Figure 1 shows how the tables hang together, and figures 2 to 5 show the main columns. Code tables and the standard columns (created, updated, voided, load) are left out; the data dictionary has every column. Two bars mean exactly one, a circle and bar none or one, a circle and crow's foot none or many.

(picture: Overview diagram of the tables and their relationships)

Figure 1. All tables of schema vat except code tables and flow limits. Blue: patients and removal. Green: clinical entries. Brown: treatments. Purple: places and people. Every clinical entry and treatment also points to its patient.

(picture: Patient table with MRNs, home clinics, visits, legal holds and chart merges)

Figure 2. Patients. Filled from the census, except legal holds.

(picture: Access and the entries that belong to it)

Figure 3. Clinical entries and treatments. Grey lines: the direct link to the patient that the row rules use.

(picture: Facilities, outside providers and users)

Figure 4. Places and people.

(picture: Remaining tables)

Figure 5. Sites, flow limits, audit, removal lists and loads.

#### 3. Main design decisions

##### One patient, many MRNs

The patient has an internal key, and all MRNs sit in patient_mrn: one current, any number retired. A search by either kind is the same look-up. When the census reports a merge of two charts that are both patients here, it adds a row to chart_merge, and HIM completes it with vat.merge_chart(). That moves every entry and all treatments to the chart that stays. If the two charts have accesses in use on the same date, the merge stops and HIM first voids the period that is wrong.

##### Periods in use are their own table

access describes the access, and access_use says from when to when it was the access in use. A patient who goes from catheter to fistula and back has three rows there. An exclusion constraint makes two on the same date impossible. The status In use and an open period always go together, which is checked at commit, so statuses and periods can be saved one after the other within one transaction.

##### Old dates keep what is known

Date placed, first used and ended each have a second column that says how much is known: day, month, year or unknown. The date column holds the sorting date Evelyn Soto asked for (July 1, or the 1st). The order of the dates is checked against what the date could be, not against the sorting date. Otherwise "placed 2019, first used March 2019" would be refused, because July 1 comes after March.

##### Catheter days are counted, not stored

v_catheter_run joins a patient's catheters into runs: a catheter that went in within 7 days of the last one coming out, or was exchanged over a wire, continues the count. Nothing has to be recalculated when a nurse corrects an old date. All screens and the reporting views use this one definition.

##### Low flows are worked out with the limits of their date

flow_limit has one row for each type and start date. The yearly review adds rows, and a row in force cannot be changed, so old results keep their limit. The same table holds the 25 percent and 1,000 mL/min of the drop rule.

##### Treatments find their access by themselves

The feed sends only AVF, AVG or CVC and a side. A trigger looks for the access in use that day. If it does not fit, it looks for another access of that type and side the patient had that day, which is how treatments through a fistula being tried are tied to the fistula. matches_access_in_use is kept separately and feeds list S8. When a nurse enters or corrects an access later, the treatments already loaded are tied again. Clinics can therefore go live one by one while the feed already runs for all of them.

##### The row rules look at the patient, not at the clinic of an entry

Every clinical row carries patient_id, and each policy asks one question: is this patient on the user's list today? The list comes from home clinics, visits, regions or referrals. After a transfer the new clinic sees the whole history on the first day, and the old clinic keeps reading for 60 days, without anything being copied or moved. Combined foreign keys (access and patient) make it impossible to attach an entry to another patient's access.

##### Voiding and changes

Nobody can delete a clinical entry. HIM voids one by filling void_reason; the database adds who and when and freezes the row. Constraints that say "only one" leave voided rows out. The standard columns are filled by a trigger whatever the application sends, so they cannot be forged, and row_version always goes up.

#### 4. How each rule is kept

| **Rule**                                        | **Kept by**                                                                                                                           |
|-------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| BR-01 One access in use on any date             | Exclusion constraint ex_access_use_period, without voided rows                                                                        |
| BR-02, OI-1 Catheter runs, 7 and 8 days         | access.replaced_access_id, view v_catheter_run. A trigger lets only a catheter replace a catheter                                     |
| BR-03 Order of dates, nothing in the future     | Check constraints ck_access_placed_first_used and two more; trigger trg_not_future. Appointment and target dates may be in the future |
| BR-04 Ended access has reason and end date      | Check constraint ck_access_ended. The end date can be recorded as unknown                                                             |
| BR-05 Site suits the type; left or right        | Foreign key to access_type_site; side is required                                                                                     |
| BR-06 One of our centers or an outside provider | Check constraints on access_procedure and referral; trigger checks that the facility is an access center                              |
| BR-07 Low flow                                  | flow_limit, view v_flow_status, trigger that freezes limits in force                                                                  |
| BR-08 Void, never delete                        | No role has the right to delete; trigger trg_void                                                                                     |
| BR-09 No silent overwrite                       | Trigger raises row_version. The application has to compare it (section 5)                                                             |
| BR-10 Latest treatment version counts           | Key on treatment number and date; trigger refuses an older version; cancelled ones stay, marked X                                     |
| BR-11 One current plan                          | Unique index uq_access_plan_current. A new plan closes the one before                                                                 |
| OI-2 Partly known dates                         | Precision columns and check constraints ck_access_placed_date and similar; date_as_known() gives the text to show                     |
| OI-3 After a transfer                           | readable_patient_id() and writable_patient_id() in the policies                                                                       |
| OI-4 Organisms, new or not                      | Own table for organisms; is_new_event and the earlier event, which must be the first of the series, same patient, same kind           |
| OI-5 Trying a fistula                           | The catheter stays in access_use. two_needle_run() counts the latest treatments in a row with two needles                             |

#### 5. Rules left to the application

These cannot be stated in the database, or are a person's judgment.

- **In every transaction**, set role and user. Without them no patient row is visible:

> BEGIN;  
> SET LOCAL ROLE vat_access_nurse; -- db_role from vat.sign_in()  
> SET LOCAL app.user_id = '1234'; -- app_user_id from the same call  
> ...  
> COMMIT;

- At sign-in, switch to any application role, for example vat_clinic_viewer, and call vat.sign_in() once. vat.my_facility() gives the clinics for the picker.

- Every update ends with AND row_version = the version that was read. Zero rows updated means someone else saved first, or the user may no longer change the patient: read again and tell the nurse (BR-09).

- Write one row to vat_audit.view_log (patient and screen only) each time a patient's record is opened. Do not use RETURNING there: the role may not read the log.

- Work out whether an infection event is new: less than 21 days after the last event of the same kind in the same patient means it belongs to that series (OI-4). Show it to the nurse and save her answer.

- Propose the changeover to a new fistula after three treatments in a row with two needles. The nurse decides (OI-5).

- Save a changeover in one transaction, in this order: close the old period the day before, open the new one, set both statuses.

- Offer an unknown end date only for old records (BR-04). The database cannot tell which records are old.

- Offer only active codes, providers and facilities for new entries.

- Search names with last_name_key ^@ upper(...), not with LIKE. Under row-level security only the first form can use the index.

- Show 60 and 90 days on S3 from day_mark, and an unknown start as unknown.

#### 6. Size after five years

Volumes are those of section 7 of the requirements. Growth of 4 percent a year makes five years equal to 1 + 1.04 + 1.0816 + 1.1249 + 1.1699 = **5.416** times the first year. Bytes per row include indexes and were measured on a filled test database. The first year is counted in full although clinics start in steps, so the figures are slightly high.

[TABLE]

\(a\) Our assumption; the requirements give no figure. The rate of findings comes from 4 of the 20 treatments in the excerpt. None of these changes the partitioning.

**Disk:** 40 GB for data on each server, which leaves room for bloat, WAL and index rebuilds. The two audit tables are 86 percent of the volume.

##### Partitioning that follows

Over 5 million rows within five years: treatment, view_log and change_log. All three are partitioned by month. treatment_finding stays under the limit by our estimate, but the estimate rests on 20 rows, so it follows treatment month by month. No other table comes near.

| **Table**  | **Partition key** | **Largest month in year 5**       | **Passes 1 million a month**                                |
|------------|-------------------|-----------------------------------|-------------------------------------------------------------|
| treatment  | treatment_date    | about 217,000                     | not within 10 years (264,000 in year 10)                    |
| view_log   | viewed_at         | 884,000 (28,000 x 27 days x 1.17) | **in year 9** (2034 to 2035), in a month of 27 working days |
| change_log | changed_at        | 205,000                           | not within 10 years                                         |

A quarter would be too long for view_log from the start. By mid-2034 its partitions should go to half months.

The script creates October 2026 to September 2028, the first 24 months, plus August and September 2026 so that set-up work does not end up in the default partition, which is never dropped. New partitions made by the platform's monthly job need ENABLE and FORCE ROW LEVEL SECURITY like the others. They need no policies and no grants.

#### 7. Indexes by screen

Times are the slowest of five runs, as the real role with row-level security on, against 11.9 million treatments, 767,000 flow results and 46,700 patients. They are single-user times on a small test machine. A load test with 320 users belongs to the pilot preparation.

[TABLE]

The row rules themselves use ix_patient_home_clinic_facility, ix_patient_visit_facility, ix_referral_center and ix_app_user_clinic_user.

**Foreign keys without an index,** and why:

- To code tables: codes are switched off, never deleted, and no screen starts from a code.

- To app_user in created_by, updated_by, voided_by, merged_by and approved_by: users are switched off, never deleted.

- To vat_stage.load (load_id): load records are kept as long as rows point to them. On treatment the index would slow every hourly load, for a question asked rarely.

#### 8. Rights by role

R read, A add, C change, V void, D delete. Rights are by column: the standard columns, load_id and patient_id of an existing row are in no grant. "Own" means only for the coordinator's center.

| **Tables**                                                    | **Nurse** | **Viewer** | **Region** | **Center**  | **HIM**     | **Admin** | **Quality** | **Feed**  | **Auditor** |
|---------------------------------------------------------------|-----------|------------|------------|-------------|-------------|-----------|-------------|-----------|-------------|
| Code tables, facility, outside_provider, flow_limit           | R         | R          | R          | R           | R           | R A C (b) | R           | R         | R           |
| patient, patient_mrn, patient_home_clinic, patient_visit      | R         | R          | R          | R           | R           |           |             | R A C     |             |
| access, access_use, flow_result, infection_event, access_plan | R A C     | R          | R A C      | R           | R V         |           |             | R A (c)   |             |
| infection_event_organism                                      | R A C V   | R          | R A C V    | R           | R V         |           |             | R A (c)   |             |
| access_procedure                                              | R A C     | R          | R A C      | R A C own   | R V         |           |             | R A (c)   |             |
| referral                                                      | R A C     | R          | R A C      | R C own (d) | R V         |           |             | R A (c)   |             |
| treatment, treatment_finding                                  | R         | R          | R          | R           | R           |           |             | R A C (e) |             |
| patient_legal_hold                                            |           |            |            |             | R A C       |           |             |           |             |
| chart_merge                                                   |           |            |            |             | R, merge    |           |             | R A       |             |
| removal_list, removal_list_patient                            |           |            |            |             | R A C D (f) |           |             |           |             |
| app_user and assignments                                      | names     | names      | names      | names       | names       | R A C     |             |           | names       |
| vat_stage.load                                                |           |            |            |             |             | R         |             | R A C     |             |
| vat_stage, other tables                                       |           |            |            |             |             |           |             | R A D (g) |             |
| vat_audit.view_log                                            | A         | A          | A          | A           | A           |           |             |           | R           |
| vat_audit.change_log                                          |           |            |            |             |             |           |             |           | R           |
| vat_report views                                              |           |            |            |             |             |           | R           |           |             |

\(b\) facility is read-only; new codes only in lists nothing else depends on (see the sheet Codes). (c) For the old spreadsheets. Taken back when the last clinic is over; the statement is in the script. (d) Status, appointment date and outcome. (e) Findings: read, add, delete, because a correction brings them again. (f) Delete only from a list not yet approved. (g) Rejected rows can also be changed.

Every change by a person is written to change_log by a trigger, so no role needs, or has, the right to write there. vat_owner owns everything and cannot log in. svc_vat_app has no rights until it switches role, and svc_vat_feed is a member of vat_feed only.

##### Row rules

| **Role**            | **Sees**                                                                                                                                  | **May change**                                                        |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| vat_access_nurse    | Patients whose home clinic is one of the user's clinics today, or was until no more than 60 days ago; patients visiting one of them today | The same, without the 60 days                                         |
| vat_clinic_viewer   | Same as the nurse                                                                                                                         | Nothing                                                               |
| vat_region_manager  | Patients whose home clinic is in one of the user's regions today                                                                          | The same                                                              |
| vat_center_coord    | Patients with a referral to the user's center that is open or was closed no more than 90 days ago                                         | Procedures done at, and referrals to, that center, for these patients |
| vat_him_specialist  | All patients                                                                                                                              | Voids, holds, merges, removal lists                                   |
| vat_app_admin       | No patient row                                                                                                                            | None                                                                  |
| vat_quality_analyst | No table with patient rows; all clinics through vat_report                                                                                | Nothing                                                               |
| vat_feed            | All rows, through its own policies                                                                                                        | As granted above                                                      |
| vat_auditor         | All rows of the two audit tables                                                                                                          | Nothing                                                               |

All policies also ask that the user is active and that the user's role belongs to the database role in use. A nurse's key under the manager's role shows nothing. "Today" is the date at the clinic concerned, which matters in Arizona for part of the year. A voided referral opens nothing.

Row-level security is enabled and forced on all 25 tables with patient rows or C3 data, partitions included. The owner has policies too, which its functions and the reporting views need.

#### 9. Service tier, backup and recovery

**Tier 2.** It is the lowest tier that meets the requirements: no more than 15 minutes of entries lost, and back within 4 hours. Tier 3 could lose a day, and tier 1 would give more than was asked for.

|           | **Tier 2**                                                     | **What it means for AccessTrack**                                                                                                                         |
|-----------|----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Standby   | Asynchronous, Reno. Failover by the DBA on call                | The pool has to follow the new primary without a new release. Clinics bridge with the printed roster                                                      |
| Loss      | Up to 15 minutes                                               | Log archived every 5 minutes. Please alert at 10 minutes of standby lag                                                                                   |
| Backups   | Full weekly, differential nightly; monthly full kept 12 months | Any moment in the past 35 days can be restored                                                                                                            |
| Reporting | On the standby                                                 | Analysts run long queries on the third of the month. hot_standby_feedback on keeps them from being cancelled. Plain views, so nothing has to be refreshed |
| Tests     | Restore quarterly, failover yearly                             | First restore and first failover before the pilot on 5 October 2026                                                                                       |

**After a restore or failover** the last feed files are loaded again. This is harmless: treatments are matched by number and version, and the census is a full picture. Patients removed under section 10 after the restore point are removed again from the approved list.

**Sundays:** the census arrives at 02:15, inside the maintenance window of 00:00 to 04:00. When there is maintenance, the load runs after it.

#### 10. Keeping and removing

| **Data**                   | **Kept**                                                   | **Removed by**                                                            |
|----------------------------|------------------------------------------------------------|---------------------------------------------------------------------------|
| Clinical records           | Ten years after discharge or death                         | vat.remove_patient(), patient by patient, from a list approved by HIM     |
| Patients on legal hold     | As long as the hold is open                                | Never. The database refuses them on the list, and checks again at removal |
| Audit                      | Six years                                                  | Platform job drops monthly partitions                                     |
| Staging rows               | 30 days after the load                                     | vat_stage.purge_staging(), daily by the loading job                       |
| Rejected rows              | Census: 30 days. Others: 30 days after they are dealt with | Same                                                                      |
| Load records, users, codes | As long as rows point to them                              | Not removed                                                               |

HIM makes a list in removal_list, adds patients the database accepts (vat.is_removable()), and approves it. An approved list is frozen. A DBA then runs the function for each patient. It deletes everything about the patient and any chart merged into it, and leaves one audit row with the internal key only. The first patients can be due in autumn 2036.

Two traces remain for a while: monthly backups for up to 12 months, and audit rows for up to six years.

#### 11. Points for the review

##### To confirm

The design works as described if nobody objects. Each is easy to change before August.

| **Point**                                 | **Built as**                                                                                                                                                                                       | **Who**                     |
|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| Who voids                                 | Only HIM, as the requirements say. A nurse who enters something twice has to ask HIM. The one exception is an organism, which a nurse can take off an infection event                              | Evelyn Soto, Pamela Stewart |
| Trying a fistula and S8                   | Treatments through the new fistula appear on S8 until the changeover, because the catheter is still the access in use. The list shows the fistula and its status, so the screen can set them apart | Evelyn Soto                 |
| Old clinic's infection log                | 60 days after a transfer the patient's past events also leave the old clinic's list S5. Totals by clinic and month come from the reporting views                                                   | Evelyn Soto, Stephen Dixon  |
| Regional managers after a transfer        | No 60 days when a patient leaves the region. OI-3 speaks of clinics only                                                                                                                           | Evelyn Soto                 |
| S4 and pressure ratios                    | Only flows in mL/min count for "none in the past 35 days"                                                                                                                                          | Evelyn Soto                 |
| Method of old flows                       | The spreadsheets do not name it. Brought over as ultrasound dilution (UDT)                                                                                                                         | Evelyn Soto                 |
| Limits for old flows                      | Today's limits also apply to results from before go-live                                                                                                                                           | Evelyn Soto                 |
| Two columns added                         | Infection events: culture_result_code (tells "no culture" from "negative", both without organisms) and note (the spreadsheets have comments worth keeping)                                         | Evelyn Soto                 |
| Census for all clinics from the first day | Home clinics before the first census are unknown, so the 60 days and the full transfer history only work from then on                                                                              | Astrid Powell               |

##### Where the design departs from DPS-014

- **Section 6, no rows without app.user_id.** Two roles do not set it: quality analysts, who use their own logins and see only vat_report, and auditors, who see only the audit tables. The standard provides for both; we note that the general rule does not hold for them.

- **Section 4, created_by.** Rows brought over from the old spreadsheets have a load_id and no created_by, because no person entered them. A check constraint asks for one of the two.

- **Section 2, length of text.** Staging columns and rejected lines are text without a maximum, so that a value that is too long can be received and rejected with a reason.

- **Section 3, declared foreign keys.** patient_id in the audit tables has none. Audit rows have to outlive a patient who is removed.

- **Section 7, more than asked.** Changes to users and their assignments are also written to change_log, so that it can be shown who had access at what time.

## vat\_build.sql

[Open the file](output/vat_build.sql) · SQL code, 261 KB

```
-- vat_build.sql
-- AccessTrack database, first release. Requirements REQ-2026-041 version 1.2 with the answers to OI-1 to OI-5.
-- Built to DPS-014 revision 6. Explained in AccessTrack_database_design.docx and AccessTrack_data_dictionary.xlsx.
--
-- Run once, as a superuser, in an empty PostgreSQL 16 database named vat:
--     createdb vat
--     psql -X -v ON_ERROR_STOP=1 -d vat -f vat_build.sql
-- Everything is one transaction: after an error nothing is left behind. Roles that already exist on the
-- server, for example from a second test database, are kept.
--
-- Afterwards the DBAs
--   1. set passwords for svc_vat_app and svc_vat_feed (this script sets none),
--   2. load the facility list:
--        \copy vat_stage.facility_list (facility_no, facility_name, fac_type, region_code, region_name, city, state, stations, open_date, time_zone) from 'facility_list.csv' csv header
--        select vat_stage.load_facility_list('facility_list.csv');
--   3. enter the first application administrator, who enters everyone else in the application:
--        insert into vat.app_user (network_login, first_name, last_name, email, user_role_code) values (..., 'APP_ADMIN');
--   4. add the network logins of the quality analysts to vat_quality_analyst, and those of Information Security to vat_auditor.

\set ON_ERROR_STOP on
SET client_min_messages = warning;

BEGIN;

DO $$
BEGIN
  IF current_setting('server_version_num')::int / 10000 <> 16 THEN
    RAISE EXCEPTION 'This script is for PostgreSQL 16, the server is %', current_setting('server_version');
  END IF;
END
$$;

-- ================================================================================================
-- 1. Roles
-- ================================================================================================
DO $$
DECLARE
  v_role text;
BEGIN
  -- Group roles, without login.
  FOREACH v_role IN ARRAY ARRAY[
    'vat_owner',
    'vat_access_nurse',
    'vat_clinic_viewer',
    'vat_region_manager',
    'vat_center_coord',
    'vat_quality_analyst',
    'vat_him_specialist',
    'vat_app_admin',
    'vat_feed',
    'vat_auditor'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = v_role) THEN
      EXECUTE format('CREATE ROLE %I NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS', v_role);
    END IF;
  END LOOP;
  -- Logins, without password.
  FOREACH v_role IN ARRAY ARRAY['svc_vat_app', 'svc_vat_feed'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = v_role) THEN
      EXECUTE format('CREATE ROLE %I LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS', v_role);
    END IF;
  END LOOP;
END
$$;
COMMENT ON ROLE vat_owner IS 'AccessTrack. Owns every object. Nobody connects as it.';
COMMENT ON ROLE vat_access_nurse IS 'AccessTrack. Clinic access nurse.';
COMMENT ON ROLE vat_clinic_viewer IS 'AccessTrack. Clinic viewer.';
COMMENT ON ROLE vat_region_manager IS 'AccessTrack. Regional access manager.';
COMMENT ON ROLE vat_center_coord IS 'AccessTrack. Access center coordinator.';
COMMENT ON ROLE vat_quality_analyst IS 'AccessTrack. Quality analyst, reporting views only.';
COMMENT ON ROLE vat_him_specialist IS 'AccessTrack. HIM correction specialist.';
COMMENT ON ROLE vat_app_admin IS 'AccessTrack. Application administrator.';
COMMENT ON ROLE vat_feed IS 'AccessTrack. Loading job.';
COMMENT ON ROLE vat_auditor IS 'AccessTrack. Reads the audit tables, held by Information Security.';
COMMENT ON ROLE svc_vat_app IS 'AccessTrack. Login of the application pool. No rights of its own.';
COMMENT ON ROLE svc_vat_feed IS 'AccessTrack. Login of the loading job.';

-- The application login inherits nothing. It has to SET LOCAL ROLE in every transaction.
GRANT vat_access_nurse, vat_clinic_viewer, vat_region_manager, vat_center_coord, vat_him_specialist, vat_app_admin
  TO svc_vat_app WITH INHERIT FALSE, SET TRUE;
GRANT vat_feed TO svc_vat_feed WITH INHERIT TRUE, SET TRUE;

-- ================================================================================================
-- 2. Extension and schemas
-- ================================================================================================
CREATE EXTENSION btree_gist SCHEMA public;      -- "one at a time" exclusion constraints on a key and a period

REVOKE ALL ON ALL FUNCTIONS IN SCHEMA public FROM PUBLIC;
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO vat_owner;
DO $$ BEGIN EXECUTE format('REVOKE ALL ON DATABASE %I FROM PUBLIC', current_database()); END $$;

CREATE SCHEMA vat        AUTHORIZATION vat_owner;
CREATE SCHEMA vat_stage  AUTHORIZATION vat_owner;
CREATE SCHEMA vat_audit  AUTHORIZATION vat_owner;
CREATE SCHEMA vat_report AUTHORIZATION vat_owner;
COMMENT ON SCHEMA vat        IS 'AccessTrack application tables, and the views and functions of the screens.';
COMMENT ON SCHEMA vat_stage  IS 'Incoming files as received, the record of each load, and rejected rows.';
COMMENT ON SCHEMA vat_audit  IS 'Who changed what, and who opened which patient.';
COMMENT ON SCHEMA vat_report IS 'Reporting views for Quality. No direct identifiers.';

-- From here on everything belongs to vat_owner, and new functions are not open to everyone.
ALTER DEFAULT PRIVILEGES FOR ROLE vat_owner REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
SET ROLE vat_owner;

-- ================================================================================================
-- 3. Functions the tables need
-- ================================================================================================
-- Helpers used by table constraints and defaults.

CREATE FUNCTION vat.app_user_id() RETURNS bigint
LANGUAGE sql STABLE PARALLEL SAFE
AS $$ SELECT nullif(current_setting('app.user_id', true), '')::bigint $$;
COMMENT ON FUNCTION vat.app_user_id() IS 'Key of the signed-in user, from the setting app.user_id. Null when not set.';

-- Partly known dates (OI-2). Stored: the date used for sorting and arithmetic, and how much of it is known.
CREATE FUNCTION vat.date_fits(p_date date, p_precision text) RETURNS boolean
LANGUAGE sql IMMUTABLE PARALLEL SAFE
AS $$
  SELECT CASE p_precision
           WHEN 'DAY'     THEN p_date IS NOT NULL
           WHEN 'MONTH'   THEN p_date IS NOT NULL AND extract(day FROM p_date) = 1
           WHEN 'YEAR'    THEN p_date IS NOT NULL AND extract(month FROM p_date) = 7 AND extract(day FROM p_date) = 1
           ELSE p_date IS NULL           -- UNKNOWN, or no precision at all
         END
$$;
COMMENT ON FUNCTION vat.date_fits(date, text) IS 'True when a stored date follows the convention for its precision: July 1 for a year, the 1st for a month, empty for unknown.';

CREATE FUNCTION vat.date_earliest(p_date date, p_precision text) RETURNS date
LANGUAGE sql IMMUTABLE PARALLEL SAFE
AS $$ SELECT CASE p_precision WHEN 'YEAR' THEN make_date(extract(year FROM p_date)::int, 1, 1) ELSE p_date END $$;
COMMENT ON FUNCTION vat.date_earliest(date, text) IS 'First day a partly known date can stand for.';

CREATE FUNCTION vat.date_latest(p_date date, p_precision text) RETURNS date
LANGUAGE sql IMMUTABLE PARALLEL SAFE
AS $$
  SELECT CASE p_precision
           WHEN 'YEAR'  THEN make_date(extract(year FROM p_date)::int, 12, 31)
           WHEN 'MONTH' THEN (p_date + interval '1 month' - interval '1 day')::date
           ELSE p_date
         END
$$;
COMMENT ON FUNCTION vat.date_latest(date, text) IS 'Last day a partly known date can stand for.';

CREATE FUNCTION vat.date_as_known(p_date date, p_precision text) RETURNS text
LANGUAGE sql STABLE PARALLEL SAFE
AS $$
  SELECT CASE p_precision
           WHEN 'YEAR'    THEN to_char(p_date, 'YYYY')
           WHEN 'MONTH'   THEN to_char(p_date, 'FMMonth YYYY')
           WHEN 'DAY'     THEN to_char(p_date, 'MM/DD/YYYY')
           WHEN 'UNKNOWN' THEN 'unknown'
         END
$$;
COMMENT ON FUNCTION vat.date_as_known(date, text) IS 'A partly known date as it is shown: 2019, March 2021, 03/14/2021 or unknown.';

-- ================================================================================================
-- 4. Tables
-- ================================================================================================
-- Each column comment starts with its data class (DPS-014, section 5). The standard columns created_at to
-- row_version, voided_at and voided_by are C1 and explained in the data dictionary. Foreign keys follow in section 5.

-- 4.1 Code tables ---------------------------------------------------------------------------------
CREATE TABLE vat.region (
    region_code varchar(20)  NOT NULL,
    description varchar(100) NOT NULL,
    sort_order  smallint     NOT NULL,
    is_active   boolean      NOT NULL DEFAULT true,
    created_at  timestamptz  NOT NULL DEFAULT now(),
    created_by  bigint,
    updated_at  timestamptz  NOT NULL DEFAULT now(),
    updated_by  bigint,
    row_version integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_region PRIMARY KEY (region_code)
);
COMMENT ON TABLE vat.region IS 'Code table. Regions, as in facility_list.csv. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.region.region_code IS '[C0] The code.';
COMMENT ON COLUMN vat.region.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.region.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.region.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.facility_type (
    facility_type_code varchar(20)  NOT NULL,
    description        varchar(100) NOT NULL,
    sort_order         smallint     NOT NULL,
    is_active          boolean      NOT NULL DEFAULT true,
    created_at         timestamptz  NOT NULL DEFAULT now(),
    created_by         bigint,
    updated_at         timestamptz  NOT NULL DEFAULT now(),
    updated_by         bigint,
    row_version        integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_facility_type PRIMARY KEY (facility_type_code)
);
COMMENT ON TABLE vat.facility_type IS 'Code table. Kinds of facility. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.facility_type.facility_type_code IS '[C0] The code.';
COMMENT ON COLUMN vat.facility_type.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.facility_type.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.facility_type.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.outside_provider_type (
    outside_provider_type_code varchar(20)  NOT NULL,
    description                varchar(100) NOT NULL,
    sort_order                 smallint     NOT NULL,
    is_active                  boolean      NOT NULL DEFAULT true,
    created_at                 timestamptz  NOT NULL DEFAULT now(),
    created_by                 bigint,
    updated_at                 timestamptz  NOT NULL DEFAULT now(),
    updated_by                 bigint,
    row_version                integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_outside_provider_type PRIMARY KEY (outside_provider_type_code)
);
COMMENT ON TABLE vat.outside_provider_type IS 'Code table. Kinds of outside provider. Application administrators add codes.';
COMMENT ON COLUMN vat.outside_provider_type.outside_provider_type_code IS '[C0] The code.';
COMMENT ON COLUMN vat.outside_provider_type.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.outside_provider_type.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.outside_provider_type.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.user_role (
    user_role_code varchar(20)  NOT NULL,
    description    varchar(100) NOT NULL,
    sort_order     smallint     NOT NULL,
    is_active      boolean      NOT NULL DEFAULT true,
    db_role        varchar(63)  NOT NULL,
    created_at     timestamptz  NOT NULL DEFAULT now(),
    created_by     bigint,
    updated_at     timestamptz  NOT NULL DEFAULT now(),
    updated_by     bigint,
    row_version    integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_user_role PRIMARY KEY (user_role_code),
    CONSTRAINT uq_user_role_db_role UNIQUE (db_role)
);
COMMENT ON TABLE vat.user_role IS 'Code table. User roles of the requirements, section 2, with the database role of each. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.user_role.user_role_code IS '[C0] The code.';
COMMENT ON COLUMN vat.user_role.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.user_role.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.user_role.is_active IS '[C0] False when no longer offered for new entries.';
COMMENT ON COLUMN vat.user_role.db_role IS '[C0] Database role the application switches to for this user role.';
CREATE TABLE vat.sex (
    sex_code    varchar(20)  NOT NULL,
    description varchar(100) NOT NULL,
    sort_order  smallint     NOT NULL,
    is_active   boolean      NOT NULL DEFAULT true,
    created_at  timestamptz  NOT NULL DEFAULT now(),
    created_by  bigint,
    updated_at  timestamptz  NOT NULL DEFAULT now(),
    updated_by  bigint,
    row_version integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_sex PRIMARY KEY (sex_code)
);
COMMENT ON TABLE vat.sex IS 'Code table. Sex as sent in the census. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.sex.sex_code IS '[C0] The code.';
COMMENT ON COLUMN vat.sex.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.sex.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.sex.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.patient_status (
    patient_status_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_patient_status PRIMARY KEY (patient_status_code)
);
COMMENT ON TABLE vat.patient_status IS 'Code table. Patient status as sent in the census. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.patient_status.patient_status_code IS '[C0] The code.';
COMMENT ON COLUMN vat.patient_status.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.patient_status.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.patient_status.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.modality (
    modality_code varchar(20)  NOT NULL,
    description   varchar(100) NOT NULL,
    sort_order    smallint     NOT NULL,
    is_active     boolean      NOT NULL DEFAULT true,
    created_at    timestamptz  NOT NULL DEFAULT now(),
    created_by    bigint,
    updated_at    timestamptz  NOT NULL DEFAULT now(),
    updated_by    bigint,
    row_version   integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_modality PRIMARY KEY (modality_code)
);
COMMENT ON TABLE vat.modality IS 'Code table. Dialysis modality as sent in the census. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.modality.modality_code IS '[C0] The code.';
COMMENT ON COLUMN vat.modality.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.modality.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.modality.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.side (
    side_code   varchar(20)  NOT NULL,
    description varchar(100) NOT NULL,
    sort_order  smallint     NOT NULL,
    is_active   boolean      NOT NULL DEFAULT true,
    created_at  timestamptz  NOT NULL DEFAULT now(),
    created_by  bigint,
    updated_at  timestamptz  NOT NULL DEFAULT now(),
    updated_by  bigint,
    row_version integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_side PRIMARY KEY (side_code)
);
COMMENT ON TABLE vat.side IS 'Code table. Side of the body. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.side.side_code IS '[C0] The code.';
COMMENT ON COLUMN vat.side.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.side.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.side.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.date_precision (
    date_precision_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_date_precision PRIMARY KEY (date_precision_code)
);
COMMENT ON TABLE vat.date_precision IS 'Code table. How much of a date is known (OI-2). New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.date_precision.date_precision_code IS '[C0] The code.';
COMMENT ON COLUMN vat.date_precision.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.date_precision.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.date_precision.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.feed_access (
    feed_access_code varchar(20)  NOT NULL,
    description      varchar(100) NOT NULL,
    sort_order       smallint     NOT NULL,
    is_active        boolean      NOT NULL DEFAULT true,
    created_at       timestamptz  NOT NULL DEFAULT now(),
    created_by       bigint,
    updated_at       timestamptz  NOT NULL DEFAULT now(),
    updated_by       bigint,
    row_version      integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_feed_access PRIMARY KEY (feed_access_code)
);
COMMENT ON TABLE vat.feed_access IS 'Code table. Access used as sent in the treatment feed. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.feed_access.feed_access_code IS '[C0] The code.';
COMMENT ON COLUMN vat.feed_access.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.feed_access.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.feed_access.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.treatment_status (
    treatment_status_code varchar(20)  NOT NULL,
    description           varchar(100) NOT NULL,
    sort_order            smallint     NOT NULL,
    is_active             boolean      NOT NULL DEFAULT true,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_treatment_status PRIMARY KEY (treatment_status_code)
);
COMMENT ON TABLE vat.treatment_status IS 'Code table. Record status as sent in the treatment feed. New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.treatment_status.treatment_status_code IS '[C0] The code.';
COMMENT ON COLUMN vat.treatment_status.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.treatment_status.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.treatment_status.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.access_type (
    access_type_code varchar(20)  NOT NULL,
    description      varchar(100) NOT NULL,
    sort_order       smallint     NOT NULL,
    is_active        boolean      NOT NULL DEFAULT true,
    is_catheter      boolean      NOT NULL,
    feed_access_code varchar(20)  NOT NULL,
    created_at       timestamptz  NOT NULL DEFAULT now(),
    created_by       bigint,
    updated_at       timestamptz  NOT NULL DEFAULT now(),
    updated_by       bigint,
    row_version      integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_access_type PRIMARY KEY (access_type_code)
);
COMMENT ON TABLE vat.access_type IS 'Code table. Access types (A1). Application administrators add codes.';
COMMENT ON COLUMN vat.access_type.access_type_code IS '[C0] The code.';
COMMENT ON COLUMN vat.access_type.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.access_type.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.access_type.is_active IS '[C0] False when no longer offered for new entries.';
COMMENT ON COLUMN vat.access_type.is_catheter IS '[C0] True for catheters. Catheter days are counted for these.';
COMMENT ON COLUMN vat.access_type.feed_access_code IS '[C0] How the treatment feed names this type.';
CREATE TABLE vat.access_site (
    access_site_code varchar(20)  NOT NULL,
    description      varchar(100) NOT NULL,
    sort_order       smallint     NOT NULL,
    is_active        boolean      NOT NULL DEFAULT true,
    created_at       timestamptz  NOT NULL DEFAULT now(),
    created_by       bigint,
    updated_at       timestamptz  NOT NULL DEFAULT now(),
    updated_by       bigint,
    row_version      integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_access_site PRIMARY KEY (access_site_code)
);
COMMENT ON TABLE vat.access_site IS 'Code table. Access sites (A2). The types each one goes with are in access_type_site. Application administrators add codes.';
COMMENT ON COLUMN vat.access_site.access_site_code IS '[C0] The code.';
COMMENT ON COLUMN vat.access_site.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.access_site.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.access_site.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.access_type_site (
    access_type_code varchar(20) NOT NULL,
    access_site_code varchar(20) NOT NULL,
    is_active        boolean     NOT NULL DEFAULT true,
    created_at       timestamptz NOT NULL DEFAULT now(),
    created_by       bigint,
    updated_at       timestamptz NOT NULL DEFAULT now(),
    updated_by       bigint,
    row_version      integer     NOT NULL DEFAULT 1,
    CONSTRAINT pk_access_type_site PRIMARY KEY (access_type_code, access_site_code)
);
COMMENT ON TABLE vat.access_type_site IS 'Link table. Which sites go with which access type (A2). An access can only have a pair listed here (BR-05).';
COMMENT ON COLUMN vat.access_type_site.access_type_code IS '[C0] Access type.';
COMMENT ON COLUMN vat.access_type_site.access_site_code IS '[C0] Site.';
COMMENT ON COLUMN vat.access_type_site.is_active IS '[C0] False when the pair is no longer offered for new entries.';
CREATE TABLE vat.access_status (
    access_status_code varchar(20)  NOT NULL,
    description        varchar(100) NOT NULL,
    sort_order         smallint     NOT NULL,
    is_active          boolean      NOT NULL DEFAULT true,
    created_at         timestamptz  NOT NULL DEFAULT now(),
    created_by         bigint,
    updated_at         timestamptz  NOT NULL DEFAULT now(),
    updated_by         bigint,
    row_version        integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_access_status PRIMARY KEY (access_status_code)
);
COMMENT ON TABLE vat.access_status IS 'Code table. Access status (A3). New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.access_status.access_status_code IS '[C0] The code.';
COMMENT ON COLUMN vat.access_status.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.access_status.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.access_status.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.end_reason (
    end_reason_code varchar(20)  NOT NULL,
    description     varchar(100) NOT NULL,
    sort_order      smallint     NOT NULL,
    is_active       boolean      NOT NULL DEFAULT true,
    created_at      timestamptz  NOT NULL DEFAULT now(),
    created_by      bigint,
    updated_at      timestamptz  NOT NULL DEFAULT now(),
    updated_by      bigint,
    row_version     integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_end_reason PRIMARY KEY (end_reason_code)
);
COMMENT ON TABLE vat.end_reason IS 'Code table. Reasons an access ended (A4). Application administrators add codes.';
COMMENT ON COLUMN vat.end_reason.end_reason_code IS '[C0] The code.';
COMMENT ON COLUMN vat.end_reason.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.end_reason.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.end_reason.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.procedure_type (
    procedure_type_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    access_required     boolean      NOT NULL,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_procedure_type PRIMARY KEY (procedure_type_code)
);
COMMENT ON TABLE vat.procedure_type IS 'Code table. Procedure types (A5). Application administrators add codes.';
COMMENT ON COLUMN vat.procedure_type.procedure_type_code IS '[C0] The code.';
COMMENT ON COLUMN vat.procedure_type.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.procedure_type.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.procedure_type.is_active IS '[C0] False when no longer offered for new entries.';
COMMENT ON COLUMN vat.procedure_type.access_required IS '[C0] True when the procedure has to name the access it was done on. False for vein mapping.';
CREATE TABLE vat.procedure_result (
    procedure_result_code varchar(20)  NOT NULL,
    description           varchar(100) NOT NULL,
    sort_order            smallint     NOT NULL,
    is_active             boolean      NOT NULL DEFAULT true,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_procedure_result PRIMARY KEY (procedure_result_code)
);
COMMENT ON TABLE vat.procedure_result IS 'Code table. Procedure results (A6). Application administrators add codes.';
COMMENT ON COLUMN vat.procedure_result.procedure_result_code IS '[C0] The code.';
COMMENT ON COLUMN vat.procedure_result.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.procedure_result.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.procedure_result.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.infection_kind (
    infection_kind_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_infection_kind PRIMARY KEY (infection_kind_code)
);
COMMENT ON TABLE vat.infection_kind IS 'Code table. Kinds of infection event (A7). Application administrators add codes.';
COMMENT ON COLUMN vat.infection_kind.infection_kind_code IS '[C0] The code.';
COMMENT ON COLUMN vat.infection_kind.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.infection_kind.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.infection_kind.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.culture_result (
    culture_result_code varchar(20)  NOT NULL,
    description         varchar(100) NOT NULL,
    sort_order          smallint     NOT NULL,
    is_active           boolean      NOT NULL DEFAULT true,
    created_at          timestamptz  NOT NULL DEFAULT now(),
    created_by          bigint,
    updated_at          timestamptz  NOT NULL DEFAULT now(),
    updated_by          bigint,
    row_version         integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_culture_result PRIMARY KEY (culture_result_code)
);
COMMENT ON TABLE vat.culture_result IS 'Code table. Whether a culture was taken and what it showed. Not in appendix A; added to tell no culture from a negative one (OI-4). New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.culture_result.culture_result_code IS '[C0] The code.';
COMMENT ON COLUMN vat.culture_result.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.culture_result.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.culture_result.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.organism (
    organism_code varchar(20)  NOT NULL,
    description   varchar(100) NOT NULL,
    sort_order    smallint     NOT NULL,
    is_active     boolean      NOT NULL DEFAULT true,
    created_at    timestamptz  NOT NULL DEFAULT now(),
    created_by    bigint,
    updated_at    timestamptz  NOT NULL DEFAULT now(),
    updated_by    bigint,
    row_version   integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_organism PRIMARY KEY (organism_code)
);
COMMENT ON TABLE vat.organism IS 'Code table. Organisms (A8). Application administrators add codes.';
COMMENT ON COLUMN vat.organism.organism_code IS '[C0] The code.';
COMMENT ON COLUMN vat.organism.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.organism.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.organism.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.measurement_method (
    measurement_method_code varchar(20)  NOT NULL,
    description             varchar(100) NOT NULL,
    sort_order              smallint     NOT NULL,
    is_active               boolean      NOT NULL DEFAULT true,
    result_kind             varchar(10)  NOT NULL,
    created_at              timestamptz  NOT NULL DEFAULT now(),
    created_by              bigint,
    updated_at              timestamptz  NOT NULL DEFAULT now(),
    updated_by              bigint,
    row_version             integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_measurement_method PRIMARY KEY (measurement_method_code),
    CONSTRAINT ck_measurement_method_result_kind CHECK (result_kind IN ('FLOW', 'RATIO'))
);
COMMENT ON TABLE vat.measurement_method IS 'Code table. Measurement methods (A9). Application administrators add codes.';
COMMENT ON COLUMN vat.measurement_method.measurement_method_code IS '[C0] The code.';
COMMENT ON COLUMN vat.measurement_method.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.measurement_method.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.measurement_method.is_active IS '[C0] False when no longer offered for new entries.';
COMMENT ON COLUMN vat.measurement_method.result_kind IS '[C0] FLOW when the method gives mL/min, RATIO when it gives a pressure ratio.';
CREATE TABLE vat.referral_reason (
    referral_reason_code varchar(20)  NOT NULL,
    description          varchar(100) NOT NULL,
    sort_order           smallint     NOT NULL,
    is_active            boolean      NOT NULL DEFAULT true,
    created_at           timestamptz  NOT NULL DEFAULT now(),
    created_by           bigint,
    updated_at           timestamptz  NOT NULL DEFAULT now(),
    updated_by           bigint,
    row_version          integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_referral_reason PRIMARY KEY (referral_reason_code)
);
COMMENT ON TABLE vat.referral_reason IS 'Code table. Referral reasons (A10). Application administrators add codes.';
COMMENT ON COLUMN vat.referral_reason.referral_reason_code IS '[C0] The code.';
COMMENT ON COLUMN vat.referral_reason.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.referral_reason.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.referral_reason.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.referral_urgency (
    referral_urgency_code varchar(20)  NOT NULL,
    description           varchar(100) NOT NULL,
    sort_order            smallint     NOT NULL,
    is_active             boolean      NOT NULL DEFAULT true,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            bigint,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            bigint,
    row_version           integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_referral_urgency PRIMARY KEY (referral_urgency_code)
);
COMMENT ON TABLE vat.referral_urgency IS 'Code table. Referral urgency (A11). Application administrators add codes.';
COMMENT ON COLUMN vat.referral_urgency.referral_urgency_code IS '[C0] The code.';
COMMENT ON COLUMN vat.referral_urgency.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.referral_urgency.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.referral_urgency.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.referral_status (
    referral_status_code varchar(20)  NOT NULL,
    description          varchar(100) NOT NULL,
    sort_order           smallint     NOT NULL,
    is_active            boolean      NOT NULL DEFAULT true,
    created_at           timestamptz  NOT NULL DEFAULT now(),
    created_by           bigint,
    updated_at           timestamptz  NOT NULL DEFAULT now(),
    updated_by           bigint,
    row_version          integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_referral_status PRIMARY KEY (referral_status_code)
);
COMMENT ON TABLE vat.referral_status IS 'Code table. Referral status (A11). New codes come with a new release, because the database or a feed depends on them.';
COMMENT ON COLUMN vat.referral_status.referral_status_code IS '[C0] The code.';
COMMENT ON COLUMN vat.referral_status.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.referral_status.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.referral_status.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.check_finding (
    check_finding_code varchar(20)  NOT NULL,
    description        varchar(100) NOT NULL,
    sort_order         smallint     NOT NULL,
    is_active          boolean      NOT NULL DEFAULT true,
    created_at         timestamptz  NOT NULL DEFAULT now(),
    created_by         bigint,
    updated_at         timestamptz  NOT NULL DEFAULT now(),
    updated_by         bigint,
    row_version        integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_check_finding PRIMARY KEY (check_finding_code)
);
COMMENT ON TABLE vat.check_finding IS 'Code table. Findings of the pre-treatment access check (A12), as sent in the treatment feed. Application administrators add codes.';
COMMENT ON COLUMN vat.check_finding.check_finding_code IS '[C0] The code.';
COMMENT ON COLUMN vat.check_finding.description IS '[C0] What it means.';
COMMENT ON COLUMN vat.check_finding.sort_order IS '[C0] Order in lists.';
COMMENT ON COLUMN vat.check_finding.is_active IS '[C0] False when no longer offered for new entries.';

-- 4.2 Facilities, users and limits ----------------------------------------------------------------
CREATE TABLE vat.facility (
    facility_id        bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    facility_no        varchar(4)  NOT NULL,
    facility_name      varchar(60) NOT NULL,
    facility_type_code varchar(20) NOT NULL,
    region_code        varchar(20) NOT NULL,
    city               varchar(40) NOT NULL,
    state              varchar(2)  NOT NULL,
    station_count      smallint,
    opened_date        date,
    time_zone          varchar(40) NOT NULL,
    is_active          boolean     NOT NULL DEFAULT true,
    load_id            bigint      NOT NULL,
    CONSTRAINT pk_facility PRIMARY KEY (facility_id),
    CONSTRAINT uq_facility_no UNIQUE (facility_no),
    CONSTRAINT ck_facility_no CHECK (facility_no ~ '^[0-9]{4}$'),
    CONSTRAINT ck_facility_station_count CHECK (station_count > 0)
);
COMMENT ON TABLE vat.facility IS 'Our dialysis clinics and access centers, loaded by the DBAs from facility_list.csv.';
COMMENT ON COLUMN vat.facility.facility_id IS '[C0] Surrogate key.';
COMMENT ON COLUMN vat.facility.facility_no IS '[C0] Facility number, four digits with leading zeros, as in RenalPath.';
COMMENT ON COLUMN vat.facility.facility_name IS '[C0] Name of the clinic or access center.';
COMMENT ON COLUMN vat.facility.facility_type_code IS '[C0] Clinic or access center.';
COMMENT ON COLUMN vat.facility.region_code IS '[C0] Region the facility belongs to.';
COMMENT ON COLUMN vat.facility.city IS '[C0] City.';
COMMENT ON COLUMN vat.facility.state IS '[C0] Two-letter state.';
COMMENT ON COLUMN vat.facility.station_count IS '[C0] Number of dialysis stations. Empty for access centers.';
COMMENT ON COLUMN vat.facility.opened_date IS '[C0] Date the facility opened.';
COMMENT ON COLUMN vat.facility.time_zone IS '[C0] Time zone name, for example America/Phoenix. Converts local feed times and decides what "today" is at the facility.';
COMMENT ON COLUMN vat.facility.is_active IS '[C0] False once the facility no longer appears in the list.';
COMMENT ON COLUMN vat.facility.load_id IS '[C1] Load that last wrote the row.';
CREATE TABLE vat.outside_provider (
    outside_provider_id        bigint      GENERATED ALWAYS AS IDENTITY NOT NULL,
    provider_name              varchar(80) NOT NULL,
    outside_provider_type_code varchar(20) NOT NULL,
    city                       varchar(40),
    state                      varchar(2),
    is_active                  boolean     NOT NULL DEFAULT true,
    created_at                 timestamptz NOT NULL DEFAULT now(),
    created_by                 bigint,
    updated_at                 timestamptz NOT NULL DEFAULT now(),
    updated_by                 bigint,
    row_version                integer     NOT NULL DEFAULT 1,
    CONSTRAINT pk_outside_provider PRIMARY KEY (outside_provider_id),
    CONSTRAINT uq_outside_provider_name UNIQUE NULLS NOT DISTINCT (provider_name, city, state)
);
COMMENT ON TABLE vat.outside_provider IS 'Outside surgical practices and hospitals that place or repair accesses. Kept by application administrators. Starts empty.';
COMMENT ON COLUMN vat.outside_provider.outside_provider_id IS '[C0] Surrogate key.';
COMMENT ON COLUMN vat.outside_provider.provider_name IS '[C0] Name of the practice or hospital.';
COMMENT ON COLUMN vat.outside_provider.outside_provider_type_code IS '[C0] Surgical practice or hospital.';
COMMENT ON COLUMN vat.outside_provider.city IS '[C0] City.';
COMMENT ON COLUMN vat.outside_provider.state IS '[C0] Two-letter state.';
COMMENT ON COLUMN vat.outside_provider.is_active IS '[C0] False when no longer offered for new entries.';
CREATE TABLE vat.app_user (
    app_user_id    bigint       GENERATED ALWAYS AS IDENTITY NOT NULL,
    network_login  varchar(60)  NOT NULL,
    first_name     varchar(30)  NOT NULL,
    last_name      varchar(40)  NOT NULL,
    email          varchar(254) NOT NULL,
    user_role_code varchar(20)  NOT NULL,
    facility_id    bigint,
    is_active      boolean      NOT NULL DEFAULT true,
    created_at     timestamptz  NOT NULL DEFAULT now(),
    created_by     bigint,
    updated_at     timestamptz  NOT NULL DEFAULT now(),
    updated_by     bigint,
    row_version    integer      NOT NULL DEFAULT 1,
    CONSTRAINT pk_app_user PRIMARY KEY (app_user_id),
    CONSTRAINT uq_app_user_network_login UNIQUE (network_login),
    CONSTRAINT ck_app_user_network_login CHECK (network_login = lower(network_login)),

… (the rest is in the original file)
```
