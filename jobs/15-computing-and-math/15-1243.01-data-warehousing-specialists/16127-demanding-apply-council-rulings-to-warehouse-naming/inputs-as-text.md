# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-28\_Wong\_128\_characters.eml

[Open the file](inputs/2026-07-28_Wong_128_characters.eml) · email, 1 KB

```
From: Wanda Wong <wwong@comiteind.com>
To: Linh Mason <lmason@comiteind.com>
Cc: Kwame Kelly <kkelly@comiteind.com>, Justin Evans <jevans@comiteind.com>
Date: Tue, 28 Jul 2026 10:07:13 -0500
Subject: 128 characters

Linh,

Following up on Thursday. Oracle 19c takes names up to 128 bytes. I wanted to be sure before I put it in writing, so I ran this in DWDEV this morning:

  create table ww_test (confined_space_attendant_certification_expiration_date_of_card date);
  Table created.

62 characters, no error, and it shows in USER_TAB_COLUMNS in full. DWPRD is the same release, 19.22, patched the same week in March.

So v3.0 can say 128, and for new tables we can write words out and forget the abbreviation list. SSI has been doing that for years and people can read their tables. I'd keep the list only for what already exists.

I've logged it as SR-070.

Wanda
```

## 2026-08-06\_Evans\_rename\_windows.eml

[Open the file](inputs/2026-08-06_Evans_rename_windows.eml) · email, 2 KB

```
From: Justin Evans <jevans@comiteind.com>
To: Linh Mason <lmason@comiteind.com>
Cc: Christian Gilbert <cgilbert@comiteind.com>, Wanda Wong <wwong@comiteind.com>
Date: Thu, 06 Aug 2026 15:22:41 -0500
Subject: Rename windows: how many columns, and a few other things

Linh,

You asked for numbers.

October (24-25): 38 column renames in EDW, no more. Each one invalidates views and mappings that have to be recompiled and regression-run before Monday's load, and 38 is what the weekend holds with the people I have.
February (20-21): 45. We get the Friday night as well.

A column name that changes in nine tables is nine renames. Table renames are quick and don't count against either number. Put them in whichever window suits you, but mark which one. SSI tables don't count either, they're new builds.

I'll need the list by table with the window next to each column. I script straight from your Columns tab, so one row per column and the old name exactly as it stands in the catalog.

Parameters on DWPRD stay exactly as they are until after year-end close. Audit wants the fallback kept, and that isn't up for discussion before March. Dumps for DEV and PRD are in the folder since Wanda asked how they compare.

One thing while you're in the naming rules. Six of the facts have thrown ORA-00955 on the second bitmap index of the exchange table every month since we turned partition exchange on in the spring: craft labor hours, commitments, sub payments, equipment utilization, equipment inspection and material requisition. The other facts never do it. I've been building those indexes by hand with made-up names. LoadGen's pattern file is in the folder if you want it.

Justin
```

## DW-STD-001\_request\_log.xlsx

[Open the file](inputs/DW-STD-001_request_log.xlsx) · Excel workbook, 6 KB

**Sheet: Open requests**

| DW-STD-001 change requests, open as of 2026-08-07 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Received | From | Request | Reason given | Ruling | Ruling basis |
| SR-061 | 2026-05-11 | George Bell | Let \_PCT columns hold 0 to 1 instead of 0 to 100. | Excel shows 0.1 as 10% once you format it. Nobody in project controls thinks in 0 to 100. |   |   |
| SR-062 | 2026-05-19 | Wanda Wong | Make LoadGen name foreign keys {child}\_{parent}\_FK as v2.3 section 6.2 says. It has never done so. | The numbers tell you nothing. The standard is the standard. |   |   |
| SR-063 | 2026-06-02 | Kwame Kelly | Allow quoted column names with spaces and mixed case ("Straight Time Hours") on the facts Power BI reads. | Users see the raw names in the field list and ask what they mean. |   |   |
| SR-064 | 2026-06-04 | Kwame Kelly | Require a column comment on every new column before it can be deployed. | 321 blank comments in EDW on the last count. I spend my week answering what things mean. |   |   |
| SR-065 | 2026-06-16 | George Bell | Allow year-end copies named F\_JOB\_COST\_2026, F\_JOB\_COST\_2027 and so on. | Auditors want a year they can point at. We did it for WIP in 2022. |   |   |
| SR-066 | 2026-06-30 | Julie Adams | Keep DT for double time in F\_PAYROLL only. The payroll screens all say DT. | Payroll staff have read it that way for twenty years. |   |   |
| SR-067 | 2026-07-08 | Julie Adams | No change of any kind to F\_PAYROLL between 15 December and 31 January. | W-2s and year-end close. |   |   |
| SR-068 | 2026-07-20 | Duane Barnes | Bring the SSI tables over with their present names, in quotes, so "FactTimecard"."DTHours" still works. | We have about 140 reports that use the old names. |   |   |
| SR-069 | 2026-07-21 | Christian Gilbert | Put SSI\_ in front of every column that comes from SSI. | So nobody mixes them up with ours. |   |   |
| SR-070 | 2026-07-28 | Wanda Wong | Raise the name length limit from 30 to 128 and drop the abbreviation list for new tables. | We moved to 19c in March and 19c allows 128. I made a 62-character column in DWDEV last week and it went in without a murmur. See my mail of 28 July. |   |   |
| SR-071 | 2026-08-05 | Justin Evans | For the outside readers, keep the old column names alive with synonyms instead of building views. | Fewer objects to look after. |   |   |

## DW-STD-001\_v2.3.docx

[Open the file](inputs/DW-STD-001_v2.3.docx) · Word document, 40 KB

#### DW-STD-001 Warehouse Design and Naming Standard

| Version | Effective     | Owner                         | Approved by                      |
|---------|---------------|-------------------------------|----------------------------------|
| 2.3     | 19 April 2021 | Linh Mason, Data Architecture | Data Warehouse Standards Council |

##### 1 Purpose and scope

This standard fixes how schemas, tables, columns, keys, constraints and indexes in the Enterprise Data Warehouse (EDW) are organized and named. It binds anyone who creates or changes an object in EDW, employees and contractors alike. It does not cover source systems, report titles or file names.

##### 2 Authority

The Data Warehouse Standards Council owns this standard. The data architect keeps it. A change takes effect when the Council has voted it and the new version is published.

##### 3 Structure

3.1 Schemas. STG holds source rows as landed, one table per source table, emptied each load. EDW holds conformed dimensions and facts. MART holds views only.

3.2 Dimensions. One row per business thing, or per version of it where the table is type 2. Every dimension has a single surrogate key. Key -1 is the row for "unknown" and is loaded when the table is created.

3.3 Facts. The grain is stated in the table comment in one sentence beginning "One row per". Every foreign key in a fact is populated. A missing parent points to -1, never to null.

3.4 Type 2 dimensions carry ROW_EFF_DT, ROW_EXP_DT and ROW_CURR_FLG. The open row has ROW_EXP_DT of 9999-12-31. A row is in effect from ROW_EFF_DT up to but not including ROW_EXP_DT.

3.5 Housekeeping. Every EDW table ends with ETL_LOAD_TS, ETL_BATCH_ID and SRC_SYS_CD.

##### 4 Names

4.1 General. Names are upper case words joined by underscores, letters and digits only, starting with a letter. No quoted names. No Oracle reserved word stands alone as a name. No name is longer than 30 characters, which is the limit in Oracle 11g. Table names are no longer than 24 characters, to leave room for what is added to them.

4.2 Tables. D\_ for a dimension, F\_ for a fact, then the subject in the singular. Names carry no dates, years or version numbers.

4.3 Columns. An optional role or qualifier, then the subject, then one class word from section 5. A foreign key column has the name of the key it points to. Where a table points to the same dimension more than once, each such column takes a role in front (APPR_EMP_KEY, FOREMAN_EMP_KEY). Abbreviate with Appendix A. A word that is not in Appendix A is written in full.

4.4 Names that do not fit. Work in this order and stop as soon as the name fits. (a) In a column name, drop a word that is already in the name of the table. (b) Give the longest word still written in full an abbreviation of three to five letters that keeps its first letter and is not already taken. If it still does not fit, go on to the next longest. An abbreviation made this way goes into Appendix A and is then used in every table and column that has the word.

##### 5 Class words

The last word of a column name says what kind of value the column holds. There are sixteen. The class word follows the values stored, not the data type and not the label on the source screen.

| Class word | Stands for  | Holds                                                                                                       |
|------------|-------------|-------------------------------------------------------------------------------------------------------------|
| KEY        | Key         | Surrogate key generated by the warehouse, or a foreign key to one. A whole number with no business meaning. |
| ID         | Identifier  | Number generated by a system for its own use.                                                               |
| NO         | Number      | Identifier that people use and quote: job, invoice, badge, tag. Stored as text. Leading zeros count.        |
| CD         | Code        | One of a short, closed list of values other than plain yes and no.                                          |
| FLG        | Flag        | Y or N. Nothing else.                                                                                       |
| NM         | Name        | Name of a person, place or thing.                                                                           |
| DESC       | Description | Short description that goes with a code or number.                                                          |
| TXT        | Text        | Free text.                                                                                                  |
| DT         | Date        | Calendar day. The time of day is not recorded.                                                              |
| TS         | Timestamp   | Point in time. The time of day is recorded and means something.                                             |
| AMT        | Amount      | US dollars, a total for the row.                                                                            |
| RT         | Rate        | Dollars per unit, a multiplier, or a share stated as a fraction of one.                                     |
| PCT        | Percent     | Share stated per hundred. 10 means ten percent.                                                             |
| QTY        | Quantity    | Measured quantity. The unit is in UOM_CD or in the comment.                                                 |
| CNT        | Count       | Whole number of things counted.                                                                             |
| HRS        | Hours       | Hours in decimal.                                                                                           |

##### 6 Keys, constraints and indexes

6.1 Primary key constraint: the table name followed by \_PK. Unique: \_UK and two digits.

6.2 Foreign key constraint: child table, parent table, then \_FK, joined by underscores.

6.3 Bitmap index on a fact: the table name, \_BX and two digits. One per dimension key.

##### 7 Waivers

The data architect may waive any rule in writing. Waivers are kept in the request log.

##### 8 Change history

| Version | Date       | Change                                                   |
|---------|------------|----------------------------------------------------------|
| 1.0     | 2009-02-02 | First issue, Oracle 10g.                                 |
| 2.0     | 2014-08-11 | Type 2 rules. D\_ and F\_ in place of DIM\_ and FACT\_.  |
| 2.1     | 2016-03-07 | TS added as a class word.                                |
| 2.2     | 2018-10-15 | Abbreviations for labor and billing added to Appendix A. |
| 2.3     | 2021-04-19 | New timekeeping system. ROW_CURR_FLG added.              |

##### Appendix A Abbreviations

Class words are in section 5 and are not repeated here.

| Word                 | Abbr.   | Word                       | Abbr. |
|----------------------|---------|----------------------------|-------|
| account              | ACCT    | original                   | ORIG  |
| acquired             | ACQ     | overtime                   | OT    |
| actual               | ACT     | owner                      | OWNR  |
| address              | ADDR    | paid                       | PD    |
| application          | APP     | payment                    | PMT   |
| apprentice           | APPR    | period                     | PER   |
| approved             | APPR    | positive                   | POS   |
| balance              | BAL     | premium                    | PREM  |
| beginning            | BEG     | purchase order             | PO    |
| budget               | BUD     | reason                     | RSN   |
| certified            | CERT    | received                   | RCVD  |
| change order         | CHG_ORD | replacement                | REPL  |
| class                | CLS     | report                     | RPT   |
| commit               | CMT     | required                   | REQD  |
| company              | CO      | requisition                | REQ   |
| complete, completion | CMPL    | reserve                    | RSRV  |
| condition            | COND    | restricted duty            | RESTR |
| contingency          | CONT    | result                     | RSLT  |
| contract             | CONTR   | retainage                  | RET   |
| current              | CURR    | return                     | RET   |
| customer             | CUST    | revenue                    | REV   |
| discount             | DISC    | revised                    | REV   |
| document             | DOC     | source                     | SRC   |
| double time          | DT      | state                      | ST    |
| earned               | ERND    | status                     | STAT  |
| effective            | EFF     | straight time              | ST    |
| employee             | EMP     | subcontract, subcontractor | SUB   |
| equipment            | EQ      | subsistence                | SUB   |
| estimate             | EST     | system                     | SYS   |
| expiration           | EXP     | termination                | TERM  |
| forecast             | FCST    | turnaround                 | TA    |
| group                | GRP     | type                       | TYP   |
| inspection           | INSP    | unit of measure            | UOM   |
| insurance            | INS     | vendor                     | VEND  |
| invoice              | INV     | work order                 | WO    |
| level                | LVL     | workers' compensation      | COMP  |
| manager              | MGR     | year                       | YR    |
| material             | MATL    |                            |       |

## DWSC\_minutes\_2026-07-23.docx

[Open the file](inputs/DWSC_minutes_2026-07-23.docx) · Word document, 39 KB

#### Data Warehouse Standards Council: minutes

Thursday 23 July 2026, 1:30 to 3:40 p.m., Florida Boulevard office, room 214 and by phone from Sulphur.

Present: Sharon Nunez (chair), Julie Adams (payroll systems), Linh Mason (data architecture), Wanda Wong (modeling), Kwame Kelly (reporting), Christian Gilbert (SSI integration), Duane Barnes (SSI, by phone), Justin Evans (DBA), George Bell (project controls).

##### 1 Why a new version

The SSI_DW warehouse of Sabine Scaffold & Insulation, acquired 1 April, comes into the EDW this winter. It follows its own naming guide. The EDW itself has drifted from v2.3. Sharon asked for one standard that both sets of tables can be held to, and for the decisions below to be applied without a further round of opinions.

##### 2 Decisions

**D-1 One name, one meaning.** A thing has the same column name in every table. Two different things never share a column name. Where two names are in use for one thing, the name on the most live columns stays. Where one name is in use for two things, the thing that has it on the most live columns keeps it, and the other takes a qualifier in front that says how it differs. On a tie the EDW name or meaning stays. Count both warehouses together.

**D-2 One word, one form; one form, one word.** This replaces the choices in Appendix A of v2.3. The form of a word is settled by live use and not by who likes what. For each word, count the live columns that carry each form of it, both warehouses together, as the columns are named today. A word written out in full is a form like any other. Then work from the largest count down. A form that has been taken is gone, and a word that has been settled is settled. On a tie the v2.3 form wins, and if v2.3 is silent the EDW form wins. A word that is left with no form of its own is written in full. Upper case and lower case are the same form. Table names follow the list but are not counted.

**D-3 What counts as one word.** As in the attachment.

**D-4 Class words.** The sixteen class words in v2.3 section 5, with their meanings, stand. They are not put to the count and no other word may use them. The class word comes last.

**D-5 No renaming for taste.** A live name that already meets the rules does not change. When a name does change, its words stay in the order they have today, apart from the class word.

**D-6 Names that do not fit.** v2.3 section 4.4 stands. Linh to restate the limits themselves in v3.0. She is to state the number for each kind of name and show where it comes from.

**D-7 Outside readers under contract.** They go on seeing the field names they were promised until their notice has run. How that is done is for the standard to say.

**D-8 Two windows.** EDW renames go in on the weekend of 24 and 25 October 2026 or the weekend of 20 and 21 February 2027. No third window is planned. A column that changes name changes in one step and in every table in the same window. What can give a reader a wrong answer goes first: a column name that has two meanings in the EDW today, or a class word that misstates what is stored. Spelling goes after. Justin to say how many columns each window can take.

**D-9 SSI tables.** They are loaded into their own schema, EDW_SSI, and are named to v3.0 from the first load. They use none of the window capacity. All SSI dimensions are loaded as type 2. Whether an SSI table is later merged with one of ours is Christian's project and not part of this standard.

##### 3 Timetable

v3.0 goes to the Council for a vote on Thursday 27 August 2026. If it passes, it is published on Monday 31 August and notices to outside readers go out that day. Papers are due the Friday before.

##### 4 Other business

Wanda asked that the length limit be looked at now that we are on 19c. Sharon said it belongs under D-6. Julie asked how often payroll people will have to relearn column names. Sharon said once. Open requests in the log are to be ruled on with v3.0, so that the log starts clean.

Closed 3:40 p.m. Minutes by S. Nunez.

##### Attachment: what counts as one word (D-3)

These sets are one word each. Any form of any member is a form of the word.

- complete, completed, completion; revise, revised, revision.

- approve, approved, approval; require, required.

- return, returned; expire, expiration.

- estimate, estimated; bill, billed, billing.

- request, requested; certify, certified, certificate, certification.

- end, ending; pend, pending.

- earn, earned; inspect, inspection, inspector.

- install, installed; submit, submitted.

- erect, erected, erection; subcontract, subcontractor.

- close, closed; receive, received.

- commit, committed, commitment; remove, removed.

- acquire, acquired, acquisition; rent, rental.

- lose, lost.

These stay separate words even though they look alike: pay, paid and payment; owner and owned; request and requisition; contract and subcontract; hire and rehire; insurance and insulation.

These terms are one word each: change order, purchase order, work order, straight time, double time, overtime, per diem, workers' compensation, turnaround, unit of measure.

## EDW\_catalog\_2026-08-03.xlsx

[Open the file](inputs/EDW_catalog_2026-08-03.xlsx) · Excel workbook, 29 KB

**Sheet: Tables**

| DWPRD / schema EDW |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: ALL\_TABLES, ALL\_TAB\_COMMENTS, ETL control table. Run 03-AUG-2026 06:12 by JEVANS |   |   |   |   |   |   |   |
| OWNER | TABLE\_NAME | STATUS | TABLE\_TYPE | SCD\_TYPE | NUM\_ROWS | LAST\_LOAD | COMMENTS |
| EDW | D\_ACCT | LIVE | DIM | 1 | 1890 | 2026-08-03 | GL account dimension. |
| EDW | D\_CHG\_ORD | LIVE | DIM | 1 | 9320 | 2026-08-03 | Change order dimension. One row per change order. |
| EDW | D\_CO | LIVE | DIM | 1 | 9 | 2026-08-03 | Company dimension. One row per JDE company. |
| EDW | D\_COST\_CD | LIVE | DIM | 1 | 5127 | 2026-08-03 | Cost code dimension. |
| EDW | D\_CRAFT | LIVE | DIM | 1 | 64 | 2026-08-03 | Craft dimension. |
| EDW | D\_CUST | LIVE | DIM | 2 | 1264 | 2026-08-03 | Customer dimension, type 2. |
| EDW | D\_EMP | LIVE | DIM | 2 | 8411 | 2026-08-03 | Employee dimension, type 2. |
| EDW | D\_EQ | LIVE | DIM | 2 | 3906 | 2026-08-03 | Equipment dimension, type 2. |
| EDW | D\_JOB | LIVE | DIM | 2 | 11842 | 2026-08-03 | Job dimension, type 2. One row per job per version. |
| EDW | D\_PERIOD | LIVE | DIM | 1 | 169 | 2026-08-03 | Fiscal period dimension. |
| EDW | D\_PRODUCTIVITY\_FACTOR | LIVE | DIM | 1 | 2240 | 2026-08-03 | Craft productivity factors by site and season. |
| EDW | D\_SITE | LIVE | DIM | 1 | 318 | 2026-08-03 | Work sites (plants). |
| EDW | D\_SUB | LIVE | DIM | 2 | 412 | 2026-08-03 | Subcontractor dimension, type 2. |
| EDW | D\_VEND | LIVE | DIM | 1 | 6733 | 2026-08-03 | Vendor dimension. |
| EDW | F\_AP\_INVOICE | LIVE | FACT |   | 1177092 | 2026-08-03 | Payable invoices. One row per vendor invoice. |
| EDW | F\_AR\_INVOICE | LIVE | FACT |   | 96304 | 2026-08-03 | Receivable invoices. One row per invoice. |
| EDW | F\_CHG\_ORD | LIVE | FACT |   | 27415 | 2026-08-03 | Change order pricing. One row per change order per submission. |
| EDW | F\_CRAFT\_LABOR\_HOURS | LIVE | FACT |   | 14206331 | 2026-08-03 | Craft hours. One row per employee, job, cost code, day. |
| EDW | F\_EQUIPMENT\_INSPECTION | LIVE | FACT |   | 218730 | 2026-08-03 | Equipment inspections. One row per inspection. |
| EDW | F\_EQUIPMENT\_UTILIZATION | LIVE | FACT |   | 1340551 | 2026-08-03 | Equipment use. One row per unit, job, day. |
| EDW | F\_EQUIP\_TRANSFER | LIVE | FACT |   | 47260 | 2026-08-03 | Equipment moves. One row per move. |
| EDW | F\_EQ\_MAINT | LIVE | FACT |   | 88213 | 2026-08-03 | Equipment repairs. One row per shop repair order. |
| EDW | F\_GL\_BALANCE | LIVE | FACT |   | 504112 | 2026-08-03 | Monthly GL balances. |
| EDW | F\_JOB\_BUDGET | LIVE | FACT |   | 741950 | 2026-08-03 | Job budget by cost code and fiscal period. |
| EDW | F\_JOB\_COST | LIVE | FACT |   | 9644812 | 2026-08-03 | Posted job cost. One row per job, cost code, account, ledger, document. |
| EDW | F\_JOB\_COST\_COMMITMENT | LIVE | FACT |   | 388207 | 2026-08-03 | Open and closed commitments. One row per PO or subcontract line. |
| EDW | F\_JOB\_PROGRESS | LIVE | FACT |   | 402119 | 2026-08-03 | Field progress. One row per job, cost code, report date. |
| EDW | F\_JOB\_WIP | LIVE | FACT |   | 61288 | 2026-08-03 | Work in progress schedule. One row per job per fiscal month. |
| EDW | F\_JOB\_WIP\_2022 | RETIRED | FACT |   | 4790 | 2023-01-09 | Copy of the 2022 WIP, kept for the surety audit. Not loaded since 01/2023. |
| EDW | F\_LABOR\_BILLING | LIVE | FACT |   | 1120604 | 2026-08-03 | Billable labor. One row per job, craft, payroll week. |
| EDW | F\_MATERIAL\_REQUISITION | LIVE | FACT |   | 301877 | 2026-08-03 | Material requisitions. One row per requisition line. |
| EDW | F\_PAYROLL | LIVE | FACT |   | 2918440 | 2026-08-03 | Payroll. One row per employee, job, payroll week. |
| EDW | F\_SAFETY\_INCIDENT | LIVE | FACT |   | 4083 | 2026-08-03 | Incidents. One row per person per incident. |
| EDW | F\_SUBCONTRACT\_PAYMENT | LIVE | FACT |   | 18466 | 2026-08-03 | Subcontractor pay applications. One row per application. |
| EDW | F\_TIME\_OLD | RETIRED | FACT |   | 3320118 | 2021-04-12 | Time records before the 2021 timekeeping change. |
| EDW | F\_TOOL\_ISSUE | LIVE | FACT |   | 655020 | 2026-08-03 | Tool crib issues. One row per issue. |

**Sheet: Columns**

| OWNER | TABLE\_NAME | COLUMN\_ID | COLUMN\_NAME | DATA\_TYPE | NULLABLE | FK\_TO | COMMENTS |
|---|---|---|---|---|---|---|---|
| EDW | D\_ACCT | 1 | ACCT\_KEY | NUMBER(10) | N |   | Surrogate key |
| EDW | D\_ACCT | 2 | ACCT\_NO | VARCHAR2(20) | Y |   | JDE object.subsidiary |
| EDW | D\_ACCT | 3 | ACCT\_DESC | VARCHAR2(200) | Y |   |   |
| EDW | D\_ACCT | 4 | ACCT\_TYP\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_ACCT | 5 | NORMAL\_BAL\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_ACCT | 6 | ETL\_LOAD\_TS | TIMESTAMP(6) | N |   |   |
| EDW | D\_ACCT | 7 | ETL\_BATCH\_ID | NUMBER(12) | N |   |   |
| EDW | D\_ACCT | 8 | SRC\_SYS\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CHG\_ORD | 1 | CO\_KEY | NUMBER(10) | N |   | Surrogate key |
| EDW | D\_CHG\_ORD | 2 | CO\_NO | VARCHAR2(20) | Y |   | Change order number within the job |
| EDW | D\_CHG\_ORD | 3 | CO\_TYP\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CHG\_ORD | 4 | CO\_STAT\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CHG\_ORD | 5 | CO\_DESC | VARCHAR2(200) | Y |   |   |
| EDW | D\_CHG\_ORD | 6 | CO\_RSN\_CD | VARCHAR2(10) | Y |   | Why the change was raised |
| EDW | D\_CHG\_ORD | 7 | JOB\_KEY | NUMBER(10) | N | D\_JOB |   |
| EDW | D\_CHG\_ORD | 8 | SUBMITTED\_DT | DATE | Y |   | Date submitted to the owner |
| EDW | D\_CHG\_ORD | 9 | CO\_APPR\_DT | DATE | Y |   | Date the owner signed |
| EDW | D\_CHG\_ORD | 10 | ETL\_LOAD\_TS | TIMESTAMP(6) | N |   |   |
| EDW | D\_CHG\_ORD | 11 | ETL\_BATCH\_ID | NUMBER(12) | N |   |   |
| EDW | D\_CHG\_ORD | 12 | SRC\_SYS\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CO | 1 | CO\_KEY | NUMBER(10) | N |   | Surrogate key |
| EDW | D\_CO | 2 | CO\_CD | VARCHAR2(10) | Y |   | Three-letter ledger company (CIS, CMS, CTS ...) |
| EDW | D\_CO | 3 | CO\_NO | VARCHAR2(20) | Y |   | JDE company, five digits with leading zeros |
| EDW | D\_CO | 4 | CO\_NM | VARCHAR2(80) | Y |   | Short name |
| EDW | D\_CO | 5 | LEGAL\_NM | VARCHAR2(80) | Y |   | Registered legal name |
| EDW | D\_CO | 6 | FED\_TAX\_NO | VARCHAR2(20) | Y |   | FEIN |
| EDW | D\_CO | 7 | ST\_CD | VARCHAR2(10) | Y |   | State of organization |
| EDW | D\_CO | 8 | ACTIVE\_FLG | CHAR(1) | Y |   |   |
| EDW | D\_CO | 9 | ETL\_LOAD\_TS | TIMESTAMP(6) | N |   |   |
| EDW | D\_CO | 10 | ETL\_BATCH\_ID | NUMBER(12) | N |   |   |
| EDW | D\_CO | 11 | SRC\_SYS\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_COST\_CD | 1 | COST\_CD\_KEY | NUMBER(10) | N |   | Surrogate key |
| EDW | D\_COST\_CD | 2 | COST\_CD | VARCHAR2(10) | Y |   | Phase cost code DD-DDD-DDD, from JDE object and subsidiary |
| EDW | D\_COST\_CD | 3 | COST\_CD\_DESC | VARCHAR2(200) | Y |   |   |
| EDW | D\_COST\_CD | 4 | COST\_TYP\_CD | VARCHAR2(10) | Y |   | L labor, M material, E equipment, S subcontract, O other |
| EDW | D\_COST\_CD | 5 | DIVISION\_NO | VARCHAR2(20) | Y |   | First two digits of the cost code |
| EDW | D\_COST\_CD | 6 | UOM\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_COST\_CD | 7 | ACTIVE\_FLG | CHAR(1) | Y |   |   |
| EDW | D\_COST\_CD | 8 | ETL\_LOAD\_TS | TIMESTAMP(6) | N |   |   |
| EDW | D\_COST\_CD | 9 | ETL\_BATCH\_ID | NUMBER(12) | N |   |   |
| EDW | D\_COST\_CD | 10 | SRC\_SYS\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CRAFT | 1 | CRAFT\_KEY | NUMBER(10) | N |   | Surrogate key |
| EDW | D\_CRAFT | 2 | CRAFT\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CRAFT | 3 | CRAFT\_NM | VARCHAR2(80) | Y |   |   |
| EDW | D\_CRAFT | 4 | CRAFT\_GRP\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CRAFT | 5 | COMP\_CD | VARCHAR2(10) | Y |   | NCCI class the craft is usually charged to |
| EDW | D\_CRAFT | 6 | BURDEN\_RT | NUMBER(9,4) | Y |   | Burden as a fraction of gross pay |
| EDW | D\_CRAFT | 7 | ETL\_LOAD\_TS | TIMESTAMP(6) | N |   |   |
| EDW | D\_CRAFT | 8 | ETL\_BATCH\_ID | NUMBER(12) | N |   |   |
| EDW | D\_CRAFT | 9 | SRC\_SYS\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CUST | 1 | CUST\_KEY | NUMBER(10) | N |   | Surrogate key |
| EDW | D\_CUST | 2 | CUST\_NO | VARCHAR2(20) | Y |   | JDE address book number |
| EDW | D\_CUST | 3 | CUST\_NM | VARCHAR2(80) | Y |   |   |
| EDW | D\_CUST | 4 | BILL\_ADDR\_TXT | VARCHAR2(1000) | Y |   |   |
| EDW | D\_CUST | 5 | CITY\_NM | VARCHAR2(80) | Y |   |   |
| EDW | D\_CUST | 6 | ST\_CD | VARCHAR2(10) | Y |   | Mailing state |
| EDW | D\_CUST | 7 | POSTAL\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CUST | 8 | PMT\_TERMS\_CD | VARCHAR2(10) | Y |   |   |
| EDW | D\_CUST | 9 | CREDIT\_LIMIT\_AMT | NUMBER(15,2) | Y |   |   |

… (454 more rows in the original file)

## EDW\_interface\_register.xlsx

[Open the file](inputs/EDW_interface_register.xlsx) · Excel workbook, 8 KB

**Sheet: Agreements**

| EDW outbound interfaces: agreements and notice terms |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by George Bell. Last reviewed 2026-07-14. |   |   |   |   |   |   |   |   |
| Ref | Consumer | What they take | How they connect | Agreement | Notice of a change to field names (days) | Agreement ends | CIS owner | Remarks |
| IF-01 | Norbank Refining Co., St. James plant | Daily craft hours and gate times | Service account NORBANK\_RO selects from EDW.F\_CRAFT\_LABOR\_HOURS by that full name. Their code, not ours. | MSA 4400018827, Exhibit G | 90 | 2028-12-31 | George Bell | Invoices are rejected if the nightly pull fails. |
| IF-02 | CertWage Reporting, Inc. | Weekly certified payroll | Service account CERTWAGE\_RO. Selects from F\_PAYROLL through a private synonym we own in that account. | Services agreement 2023-117 | 60 | 2027-06-30 | Julie Adams | WH-347 filings for public work. |
| IF-03 | Tensas Surety Company | Month-end WIP schedule | CSV we produce and send by SFTP. Field names in the header row are fixed by the agreement. They have no database access. | General indemnity agreement, Sched. 4 | 180 | 2029-03-31 | George Bell | Sent by the 12th working day. |
| IF-04 | Bayou State Comp Fund | Payroll and class codes for premium audit | Service account BSCF\_RO selects from EDW.F\_PAYROLL and EDW.D\_EMP by full name. Monthly. | Policy endorsement 12 | 30 | 2026-12-31 | Julie Adams | Renews each January on the same terms. |
| IF-05 | First Comite Bank | Receivables for the borrowing base | Service account FCB\_RO. Private synonym we own in that account, to F\_AR\_INVOICE. | Credit agreement s. 6.02(f) | 45 | 2028-09-30 | George Bell | Weekly. |
| IF-06 | TraxPoint Telematics | Equipment list | Service account TRAX\_RO. Account locked 2025-07-02. | Order form 8841 | 90 | 2025-06-30 | Kwame Kelly | Not renewed. |
| IF-07 | CIS Power BI models | Everything | Gateway account PBI\_RO, schema EDW | None, internal |   |   | Kwame Kelly | Kwame repoints models in the same window. |
| Notice runs in calendar days from the day we send it. A change made before the notice has run is a breach. |   |   |   |   |   |   |   |   |

**Sheet: Fields**

| Ref | Object | Field as delivered today |
|---|---|---|
| IF-01 | F\_CRAFT\_LABOR\_HOURS | WORK\_DT |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | SHIFT\_CD |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | ST\_HRS |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | OT\_HRS |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | DT\_HRS |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | GATE\_IN\_DT |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | GATE\_OUT\_DT |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | WO\_NO |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | UNIT\_CD |
| IF-01 | F\_CRAFT\_LABOR\_HOURS | SUB\_DAY\_FLG |
| IF-02 | F\_PAYROLL | EMP\_KEY |
| IF-02 | F\_PAYROLL | PER\_END\_DT |
| IF-02 | F\_PAYROLL | CHECK\_NO |
| IF-02 | F\_PAYROLL | CHECK\_DT |
| IF-02 | F\_PAYROLL | ST\_HRS |
| IF-02 | F\_PAYROLL | OT\_HRS |
| IF-02 | F\_PAYROLL | DT\_HRS |
| IF-02 | F\_PAYROLL | BASE\_PAY\_AMT |
| IF-02 | F\_PAYROLL | GROSS\_PAY\_AMT |
| IF-02 | F\_PAYROLL | SUB\_AMT |
| IF-02 | F\_PAYROLL | FRINGE\_AMT |
| IF-03 | F\_JOB\_WIP | PER\_END\_DT |
| IF-03 | F\_JOB\_WIP | ORIG\_CONTR\_AMT |
| IF-03 | F\_JOB\_WIP | REV\_CONTR\_AMT |
| IF-03 | F\_JOB\_WIP | APPR\_CHG\_ORD\_AMT |
| IF-03 | F\_JOB\_WIP | PEND\_CHG\_ORD\_AMT |
| IF-03 | F\_JOB\_WIP | EST\_COST\_AMT |
| IF-03 | F\_JOB\_WIP | ACT\_COST\_AMT |
| IF-03 | F\_JOB\_WIP | CMPL\_PCT |
| IF-03 | F\_JOB\_WIP | REV\_AMT |
| IF-03 | F\_JOB\_WIP | BILL\_AMT |
| IF-03 | F\_JOB\_WIP | OVER\_BILL\_AMT |
| IF-03 | F\_JOB\_WIP | UNDER\_BILL\_AMT |
| IF-03 | F\_JOB\_WIP | BACKLOG\_AMT |
| IF-04 | F\_PAYROLL | EMP\_KEY |
| IF-04 | F\_PAYROLL | PER\_END\_DT |
| IF-04 | F\_PAYROLL | GROSS\_PAY\_AMT |
| IF-04 | F\_PAYROLL | COMP\_CD |
| IF-04 | F\_PAYROLL | COMP\_PREM\_AMT |
| IF-04 | F\_PAYROLL | COMP\_BASE\_AMT |
| IF-04 | D\_EMP | EMP\_KEY |
| IF-04 | D\_EMP | EMP\_NO |
| IF-04 | D\_EMP | COMP\_CD |
| IF-04 | D\_EMP | HIRE\_DT |
| IF-04 | D\_EMP | TERM\_DT |
| IF-05 | F\_AR\_INVOICE | CO\_KEY |
| IF-05 | F\_AR\_INVOICE | INV\_NO |
| IF-05 | F\_AR\_INVOICE | INV\_DT |
| IF-05 | F\_AR\_INVOICE | INV\_AMT |
| IF-05 | F\_AR\_INVOICE | RET\_AMT |
| IF-05 | F\_AR\_INVOICE | RET\_PCT |
| IF-05 | F\_AR\_INVOICE | DUE\_DT |
| IF-05 | F\_AR\_INVOICE | PD\_DT |
| IF-05 | F\_AR\_INVOICE | PD\_AMT |
| IF-06 | D\_EQ | EQ\_NO |
| IF-06 | D\_EQ | EQ\_DESC |
| IF-06 | D\_EQ | EQ\_CLS\_CD |
| IF-06 | D\_EQ | SERIAL\_NO |

## SSI\_DW\_catalog\_2026-08-04.xlsx

[Open the file](inputs/SSI_DW_catalog_2026-08-04.xlsx) · Excel workbook, 15 KB

**Sheet: Tables**

| SSISQL02 / SSI\_DW / schema dbo |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: sys.tables, sys.columns, extended properties. Run 2026-08-04 17:40 by dbarnes. No foreign keys are declared in this database. |   |   |   |   |   |   |
| SCHEMA | TABLE\_NAME | STATUS | TABLE\_TYPE | ROW\_COUNT | LAST\_LOAD | DESCRIPTION |
| dbo | DimClient | LIVE | DIM | 288 | 2026-08-04 | Clients |
| dbo | DimCompany | LIVE | DIM | 3 | 2026-08-04 | SSI legal entities |
| dbo | DimEmployee | LIVE | DIM | 2106 | 2026-08-04 | Employees |
| dbo | DimEquipment | LIVE | DIM | 944 | 2026-08-04 | Equipment |
| dbo | DimJob | LIVE | DIM | 3377 | 2026-08-04 | Jobs |
| dbo | DimPhase | LIVE | DIM | 806 | 2026-08-04 | Phase and cost codes |
| dbo | DimTrade | LIVE | DIM | 31 | 2026-08-04 | Trades |
| dbo | FactAsbestosAbatement | LIVE | FACT | 1318 | 2026-08-04 | Abatement projects |
| dbo | FactBilling | LIVE | FACT | 22719 | 2026-08-04 | Invoices to clients |
| dbo | FactChangeOrder | LIVE | FACT | 5108 | 2026-08-04 | Change orders. One row per change order |
| dbo | FactInsulationProduction | LIVE | FACT | 156090 | 2026-08-04 | Insulation installed. One row per job, phase, day |
| dbo | FactJobCost | LIVE | FACT | 820441 | 2026-08-04 | Job cost. One row per job, phase, month |
| dbo | FactPayroll | LIVE | FACT | 498210 | 2026-08-04 | Payroll. One row per employee, job, week |
| dbo | FactScaffoldInspection | LIVE | FACT | 402655 | 2026-08-04 | Shift inspections of standing scaffold |
| dbo | FactScaffoldRental | LIVE | FACT | 64871 | 2026-08-04 | Scaffold rental. One row per request per billing month |
| dbo | FactScaffoldRequest | LIVE | FACT | 71904 | 2026-08-04 | Scaffold requests. One row per request |
| dbo | FactSubPayment | LIVE | FACT | 2290 | 2026-08-04 | Payments to subs |
| dbo | FactTimecard | LIVE | FACT | 1904227 | 2026-08-04 | Time. One row per employee, job, phase, day |
| dbo | TempTimecardImport | RETIRED | OTHER | 0 | 2023-06-18 | Used for the 2023 conversion |

**Sheet: Columns**

| SCHEMA | TABLE\_NAME | COLUMN\_ID | COLUMN\_NAME | DATA\_TYPE | NULLABLE | DESCRIPTION |
|---|---|---|---|---|---|---|
| dbo | DimClient | 1 | ClientKey | int | N | Surrogate key |
| dbo | DimClient | 2 | ClientNumber | varchar(20) | Y |   |
| dbo | DimClient | 3 | ClientName | varchar(80) | Y |   |
| dbo | DimClient | 4 | StateCode | varchar(10) | Y | Mailing state |
| dbo | DimClient | 5 | PaymentTermsCode | varchar(10) | Y |   |
| dbo | DimClient | 6 | LoadDateTime | datetime | N |   |
| dbo | DimClient | 7 | BatchID | int | N |   |
| dbo | DimCompany | 1 | CompKey | int | N | Surrogate key |
| dbo | DimCompany | 2 | CompCode | varchar(10) | Y | Three-letter company |
| dbo | DimCompany | 3 | CompName | varchar(80) | Y |   |
| dbo | DimCompany | 4 | StateCode | varchar(10) | Y | State of organization |
| dbo | DimCompany | 5 | ActiveFlag | char(1) | Y |   |
| dbo | DimCompany | 6 | LoadDateTime | datetime | N |   |
| dbo | DimCompany | 7 | BatchID | int | N |   |
| dbo | DimEmployee | 1 | EmployeeKey | int | N | Surrogate key |
| dbo | DimEmployee | 2 | BadgeNumber | varchar(20) | Y | SSI-issued at hire, kept for life, prints on the paycheck |
| dbo | DimEmployee | 3 | LastName | varchar(80) | Y |   |
| dbo | DimEmployee | 4 | FirstName | varchar(80) | Y |   |
| dbo | DimEmployee | 5 | TradeKey | int | N |   |
| dbo | DimEmployee | 6 | HireDate | datetime | Y |   |
| dbo | DimEmployee | 7 | TermDate | datetime | Y |   |
| dbo | DimEmployee | 8 | ApprenticeFlag | char(1) | Y |   |
| dbo | DimEmployee | 9 | ApprenticeLevel | varchar(10) | Y | Step 1-8 |
| dbo | DimEmployee | 10 | WCCode | varchar(10) | Y | NCCI class |
| dbo | DimEmployee | 11 | HomeStateCode | varchar(10) | Y |   |
| dbo | DimEmployee | 12 | SupervisorBadgeNumber | varchar(20) | Y | Badge of the crew's foreman |
| dbo | DimEmployee | 13 | ConfinedSpaceAttendantCertificationExpirationDate | datetime | Y | Hole watch card |
| dbo | DimEmployee | 14 | LoadDateTime | datetime | N |   |
| dbo | DimEmployee | 15 | BatchID | int | N |   |
| dbo | DimEquipment | 1 | EquipKey | int | N | Surrogate key |
| dbo | DimEquipment | 2 | EquipNumber | varchar(20) | Y |   |
| dbo | DimEquipment | 3 | EquipDescription | varchar(200) | Y |   |
| dbo | DimEquipment | 4 | EquipClassCode | varchar(10) | Y |   |
| dbo | DimEquipment | 5 | OwnerCode | varchar(10) | Y | How the unit is held |
| dbo | DimEquipment | 6 | SerialNumber | varchar(20) | Y |   |
| dbo | DimEquipment | 7 | Size | varchar(30) | Y | Free text, as the yard writes it |
| dbo | DimEquipment | 8 | LoadDateTime | datetime | N |   |
| dbo | DimEquipment | 9 | BatchID | int | N |   |
| dbo | DimJob | 1 | JobKey | int | N | Surrogate key |
| dbo | DimJob | 2 | JobNumber | varchar(20) | Y | SSI job, C-NNNN |
| dbo | DimJob | 3 | JobName | varchar(80) | Y |   |
| dbo | DimJob | 4 | CompKey | int | N |   |
| dbo | DimJob | 5 | ClientKey | int | N | Who we bill |
| dbo | DimJob | 6 | PlantCode | varchar(10) | Y | Plant where the work is |
| dbo | DimJob | 7 | ContractNumber | varchar(20) | Y |   |
| dbo | DimJob | 8 | ContractTypeCode | varchar(10) | Y |   |
| dbo | DimJob | 9 | ContractAmount | decimal(15,2) | Y | As awarded, before change orders |
| dbo | DimJob | 10 | Status | varchar(10) | Y |   |
| dbo | DimJob | 11 | StartDate | datetime | Y | Date field work began |
| dbo | DimJob | 12 | EstCompletionDate | datetime | Y |   |
| dbo | DimJob | 13 | LoadDateTime | datetime | N |   |
| dbo | DimJob | 14 | BatchID | int | N |   |
| dbo | DimPhase | 1 | PhaseKey | int | N | Surrogate key |
| dbo | DimPhase | 2 | PhaseCode | varchar(10) | Y | DD-DDD-DDD, same chart as the parent since 2024 |
| dbo | DimPhase | 3 | PhaseDescription | varchar(200) | Y |   |
| dbo | DimPhase | 4 | CostCode | varchar(10) | Y |   |
| dbo | DimPhase | 5 | Unit | varchar(10) | Y | Billing unit |
| dbo | DimPhase | 6 | LoadDateTime | datetime | N |   |
| dbo | DimPhase | 7 | BatchID | int | N |   |

… (159 more rows in the original file)

## SSI\_DW\_naming\_guide\_2022.pdf

[Open the file](inputs/SSI_DW_naming_guide_2022.pdf) · PDF, 3 KB

```
Sabine Scaffold & Insulation, Inc.
SSI_DW naming guide
Duane Barnes, IT, Sulphur. Revised March 2022. SQL Server 2019.
Tables
Dim or Fact, then the subject. One word after another, each with a capital. No underscores. Temp for
anything we mean to throw away.
Columns
PascalCase. Write words out. SQL Server lets you have 128 characters, so use them. The short forms
below are the only ones allowed.
Last word
End with what it is: Key, Number, Code, Name, Description, Date, Amount, Rate, Pct, Quantity, Hours,
Count, Flag. When it is obvious, leave it off (Status, Shift, Size, Level, Unit, Comment).
Keys
Key is the identity column. Number is what is printed on the paper. We do not declare foreign keys. The
names match, and that is enough.
Dates
Everything is datetime. Most of them have no time in them.
Hours
Timecard and payroll hours come straight from the timekeeping extract.
Units
Unit is the unit we bill in.
Short forms
Short form
Means
Short form
Means
App
Application
OT
Overtime
CO
Change order
Pct
Percent
Comp
Company
Rev
Revised
DT
Double time
ST
Straight time
Equip
Equipment
Sub
Subcontractor
Est
Estimated
Term
Termination
Ins
Insulation
WC
Workers' compensation
```

## column\_profile\_2026-08.csv

[Open the file](inputs/column_profile_2026-08.csv) · CSV table, 52 KB

| warehouse | table\_name | column\_name | data\_type | row\_count | null\_count | distinct\_count | min\_value | max\_value | rows\_with\_time\_of\_day | sample\_values |
|---|---|---|---|---|---|---|---|---|---|---|
| EDW | D\_ACCT | ACCT\_KEY | NUMBER(10) | 1890 | 0 | 1890 | 1 | 1890 |   |   |
| EDW | D\_ACCT | ACCT\_NO | VARCHAR2(20) | 1890 | 0 | 1890 | 25613 | 101478 |   | 25630; 25817; 29004 |
| EDW | D\_ACCT | ACCT\_DESC | VARCHAR2(200) | 1890 | 0 | 1701 |   |   |   | (text) |
| EDW | D\_ACCT | ACCT\_TYP\_CD | VARCHAR2(10) | 1890 | 0 | 5 | AST | REV |   | AST; LIA; EQY; REV; EXP |
| EDW | D\_ACCT | NORMAL\_BAL\_CD | VARCHAR2(10) | 1890 | 3 | 2 | C | D |   | D; C |
| EDW | D\_ACCT | ETL\_LOAD\_TS | TIMESTAMP(6) | 1890 | 0 | 1373 | 2021-05-17 06:03:19 | 2026-07-24 23:11:52 | 1890 |   |
| EDW | D\_ACCT | ETL\_BATCH\_ID | NUMBER(12) | 1890 | 0 | 1505 | 100021 | 104536 |   |   |
| EDW | D\_ACCT | SRC\_SYS\_CD | VARCHAR2(10) | 1890 | 0 | 4 | FLD | TMS |   | JDE; TMS; FLD; HCS |
| EDW | D\_CHG\_ORD | CO\_KEY | NUMBER(10) | 9320 | 0 | 9320 | 1 | 9320 |   |   |
| EDW | D\_CHG\_ORD | CO\_NO | VARCHAR2(20) | 9320 | 0 | 143 | 001 | 143 |   | 001; 002; 003; 014 |
| EDW | D\_CHG\_ORD | CO\_TYP\_CD | VARCHAR2(10) | 9320 | 0 | 4 | FLD | SCP |   | SCP; QTY; SCH; FLD |
| EDW | D\_CHG\_ORD | CO\_STAT\_CD | VARCHAR2(10) | 9320 | 0 | 5 | APPR | VOID |   | DRFT; SUBM; APPR; REJ; VOID |
| EDW | D\_CHG\_ORD | CO\_DESC | VARCHAR2(200) | 9320 | 0 | 3951 |   |   |   | (text) |
| EDW | D\_CHG\_ORD | CO\_RSN\_CD | VARCHAR2(10) | 9320 | 0 | 4 | DES | WTH |   | OWN; DES; FLD; WTH |
| EDW | D\_CHG\_ORD | JOB\_KEY | NUMBER(10) | 9320 | 0 | 6185 | 1 | 6988 |   |   |
| EDW | D\_CHG\_ORD | SUBMITTED\_DT | DATE | 9320 | 0 | 1703 | 2021-06-03 | 2026-08-02 | 0 |   |
| EDW | D\_CHG\_ORD | CO\_APPR\_DT | DATE | 9320 | 0 | 1113 | 2021-04-25 | 2026-07-28 | 0 |   |
| EDW | D\_CHG\_ORD | ETL\_LOAD\_TS | TIMESTAMP(6) | 9320 | 0 | 8961 | 2021-05-04 05:12:44 | 2026-07-29 17:40:05 | 9320 |   |
| EDW | D\_CHG\_ORD | ETL\_BATCH\_ID | NUMBER(12) | 9320 | 0 | 1551 | 100021 | 104674 |   |   |
| EDW | D\_CHG\_ORD | SRC\_SYS\_CD | VARCHAR2(10) | 9320 | 0 | 4 | FLD | TMS |   | JDE; TMS; FLD; HCS |
| EDW | D\_CO | CO\_KEY | NUMBER(10) | 9 | 0 | 9 | 1 | 9 |   |   |
| EDW | D\_CO | CO\_CD | VARCHAR2(10) | 9 | 0 | 9 | CIS | SSI |   | CIS; CMS; CTS; CRE; SSI |
| EDW | D\_CO | CO\_NO | VARCHAR2(20) | 9 | 0 | 9 | 00100 | 00450 |   | 00100; 00110; 00200; 00300; 00450 |
| EDW | D\_CO | CO\_NM | VARCHAR2(80) | 9 | 0 | 9 |   |   |   | (text) |
| EDW | D\_CO | LEGAL\_NM | VARCHAR2(80) | 9 | 0 |   |   |   |   | (not profiled, personal or tax data) |
| EDW | D\_CO | FED\_TAX\_NO | VARCHAR2(20) | 9 | 0 |   |   |   |   | (not profiled, personal or tax data) |
| EDW | D\_CO | ST\_CD | VARCHAR2(10) | 9 | 0 | 3 | DE | TX |   | LA; TX; DE |
| EDW | D\_CO | ACTIVE\_FLG | CHAR(1) | 9 | 0 | 2 | N | Y |   | Y; N |
| EDW | D\_CO | ETL\_LOAD\_TS | TIMESTAMP(6) | 9 | 0 | 8 | 2021-04-21 06:03:19 | 2026-07-26 23:11:52 | 9 |   |
| EDW | D\_CO | ETL\_BATCH\_ID | NUMBER(12) | 9 | 0 | 9 | 100021 | 105067 |   |   |
| EDW | D\_CO | SRC\_SYS\_CD | VARCHAR2(10) | 9 | 0 | 3 | FLD | TMS |   | JDE; TMS; FLD; HCS |
| EDW | D\_COST\_CD | COST\_CD\_KEY | NUMBER(10) | 5127 | 0 | 5127 | 1 | 5127 |   |   |
| EDW | D\_COST\_CD | COST\_CD | VARCHAR2(10) | 5127 | 0 | 5127 | 01-110-100 | 33-490-300 |   | 03-150-210; 15-060-110; 15-080-400; 01-540-020 |
| EDW | D\_COST\_CD | COST\_CD\_DESC | VARCHAR2(200) | 5127 | 0 | 5127 |   |   |   | (text) |
| EDW | D\_COST\_CD | COST\_TYP\_CD | VARCHAR2(10) | 5127 | 0 | 5 | E | S |   | L; M; E; S; O |
| EDW | D\_COST\_CD | DIVISION\_NO | VARCHAR2(20) | 5127 | 0 | 24 | 01 | 33 |   | 15; 03; 01; 05; 26 |
| EDW | D\_COST\_CD | UOM\_CD | VARCHAR2(10) | 5127 | 0 | 6 | CY | TN |   | LF; SF; EA; CY; TN |
| EDW | D\_COST\_CD | ACTIVE\_FLG | CHAR(1) | 5127 | 0 | 2 | N | Y |   | Y; N |
| EDW | D\_COST\_CD | ETL\_LOAD\_TS | TIMESTAMP(6) | 5127 | 0 | 3893 | 2021-05-17 04:51:07 | 2026-07-24 17:40:05 | 5127 |   |
| EDW | D\_COST\_CD | ETL\_BATCH\_ID | NUMBER(12) | 5127 | 0 | 1537 | 100021 | 104632 |   |   |
| EDW | D\_COST\_CD | SRC\_SYS\_CD | VARCHAR2(10) | 5127 | 0 | 4 | FLD | TMS |   | JDE; TMS; FLD; HCS |
| EDW | D\_CRAFT | CRAFT\_KEY | NUMBER(10) | 64 | 0 | 64 | 1 | 64 |   |   |
| EDW | D\_CRAFT | CRAFT\_CD | VARCHAR2(10) | 64 | 0 | 64 | AB | WT |   | PF; WE; BM; IN; SC |
| EDW | D\_CRAFT | CRAFT\_NM | VARCHAR2(80) | 64 | 0 | 64 |   |   |   | (text) |
| EDW | D\_CRAFT | CRAFT\_GRP\_CD | VARCHAR2(10) | 64 | 0 | 3 | DIR | SUP |   | DIR; IND; SUP |
| EDW | D\_CRAFT | COMP\_CD | VARCHAR2(10) | 64 | 0 | 38 | 3724 | 9534 |   | 3724; 5183; 5403; 9534; 5037 |
| EDW | D\_CRAFT | BURDEN\_RT | NUMBER(9,4) | 64 | 0 | 64 | 0.2810 | 0.4475 |   |   |
| EDW | D\_CRAFT | ETL\_LOAD\_TS | TIMESTAMP(6) | 64 | 0 | 60 | 2021-05-18 05:12:44 | 2026-07-27 23:11:52 | 64 |   |
| EDW | D\_CRAFT | ETL\_BATCH\_ID | NUMBER(12) | 64 | 0 | 64 | 100021 | 104701 |   |   |
| EDW | D\_CRAFT | SRC\_SYS\_CD | VARCHAR2(10) | 64 | 0 | 4 | FLD | TMS |   | JDE; TMS; FLD; HCS |
| EDW | D\_CUST | CUST\_KEY | NUMBER(10) | 1264 | 0 | 1264 | 1 | 1264 |   |   |
| EDW | D\_CUST | CUST\_NO | VARCHAR2(20) | 1264 | 0 | 1264 | 13326 | 52754 |   | 13343; 13530; 16717 |
| EDW | D\_CUST | CUST\_NM | VARCHAR2(80) | 1264 | 0 | 1248 |   |   |   | (text) |
| EDW | D\_CUST | BILL\_ADDR\_TXT | VARCHAR2(1000) | 1264 | 16 | 820 |   |   |   | (text) |
| EDW | D\_CUST | CITY\_NM | VARCHAR2(80) | 1264 | 0 | 1259 |   |   |   | (text) |
| EDW | D\_CUST | ST\_CD | VARCHAR2(10) | 1264 | 0 | 4 | LA | TX |   | LA; TX; OK; NJ |
| EDW | D\_CUST | POSTAL\_CD | VARCHAR2(10) | 1264 | 0 | 611 | 07030 | 79924 |   | 70802; 70805; 77705 |
| EDW | D\_CUST | PMT\_TERMS\_CD | VARCHAR2(10) | 1264 | 0 | 4 | 2T10 | N60 |   | N30; N45; N60; 2T10 |
| EDW | D\_CUST | CREDIT\_LIMIT\_AMT | NUMBER(15,2) | 1264 | 2 | 1262 | 0.00 | 386982.11 |   |   |

… (640 more rows in the original file)

## loadgen\_naming\_r118.json

[Open the file](inputs/loadgen_naming_r118.json) · JSON data, 2 KB

```
{
  "generator": "LoadGen 6.2.4",
  "environment": "DWPRD",
  "config_rev": "r118",
  "last_change": "2026-05-18 JEVANS",
  "identifier_case": "UPPER",
  "identifier_limit": "database",
  "on_overlength": "truncate_right",
  "tokens": {
    "table": "target table name as deployed",
    "object": "name of the generated or deployed object the rule is applied to",
    "column": "target column name as deployed",
    "yymm": "4 digits",
    "yymmdd": "6 digits",
    "nn": "2 digits, from 01"
  },
  "objects": [
    {
      "id": "PK",
      "applies_to": [
        "DIM",
        "FACT"
      ],
      "pattern": "{table}_PK"
    },
    {
      "id": "FK",
      "applies_to": [
        "DIM",
        "FACT"
      ],
      "pattern": "{table}_FK{nn}"
    },
    {
      "id": "ERR",
      "applies_to": [
        "DIM",
        "FACT"
      ],
      "pattern": "E_{table}",
      "purpose": "rejected rows"
    },
    {
      "id": "SNAP",
      "applies_to": [
        "DIM"
      ],
      "pattern": "{table}_S{yymmdd}",
      "purpose": "copy before load, kept 10 days"
    },
    {
      "id": "WRK",
      "applies_to": [
        "DIM"
      ],
      "pattern": "W_{table}",
      "purpose": "merge work table"
    },
    {
      "id": "UK",
      "applies_to": [
        "DIM",
        "WRK"
      ],
      "pattern": "{object}_UK{nn}"
    },
    {
      "id": "XCH",
      "applies_to": [
        "FACT"
      ],
      "pattern": "X_{table}_{yymm}",
      "purpose": "monthly partition exchange"
    },
    {
      "id": "BMX",
      "applies_to": [
        "FACT",
        "XCH"
      ],
      "pattern": "{object}_BX{nn}",
      "purpose": "bitmap index per dimension key"
    }
  ],
  "columns": [
    {
      "id": "CMP",
      "applies_to": [
        "WRK"
      ],
      "when": "scd_type = 2",
      "pattern": [
        "O_{column}",
        "N_{column}"
      ],
      "purpose": "old and new values side by side for change detection"
    }
  ],
  "parallel_degree": 8,
  "commit_interval": 50000,
  "stats": {
    "method": "AUTO",
    "stale_percent": 10
  }
}
```

## oracle\_parameters\_DWDEV\_DWPRD.txt

[Open the file](inputs/oracle_parameters_DWDEV_DWPRD.txt) · text, 12 KB

```
SQL> spool dwdev_params.lst
SQL> select instance_name, host_name, status from v$instance;

INSTANCE_NAME    HOST_NAME                  STATUS
---------------- -------------------------- ------------
DWDEV            cis-dwdev01.comiteind.com  OPEN

SQL> select banner_full from v$version;

BANNER_FULL
--------------------------------------------------------------------------------
Oracle Database 19c Enterprise Edition Release 19.0.0.0.0 - Production
Version 19.22.0.0.0

SQL> show parameter

NAME                                 TYPE        VALUE
------------------------------------ ----------- ----------------------------------------
audit_file_dest                      string      /u01/app/oracle/admin/DWDEV/adump
audit_sys_operations                 boolean     TRUE
audit_trail                          string      DB
awr_snapshot_time_offset             integer     0
background_core_dump                 string      partial
bitmap_merge_area_size               integer     1048576
blank_trimming                       boolean     FALSE
buffer_pool_keep                     string
circuits                             integer
client_result_cache_lag              big integer 3000
client_result_cache_size             big integer 0
cluster_database                     boolean     FALSE
commit_logging                       string
commit_wait                          string
compatible                           string      19.0.0
containers_parallel_degree           integer     65535
control_file_record_keep_time        integer     7
control_files                        string      +DATA/DWDEV/control01.ctl, +FRA/DWDEV/control02.ctl
control_management_pack_access       string      DIAGNOSTIC+TUNING
cpu_count                            integer     16
cursor_bind_capture_destination      string      memory+disk
cursor_sharing                       string      EXACT
db_block_checking                    string      FALSE
db_block_checksum                    string      TYPICAL
db_block_size                        integer     16384
db_cache_size                        big integer 0
db_create_file_dest                  string      +DATA
db_domain                            string      comiteind.com
db_file_multiblock_read_count        integer     64
db_files                             integer     800
db_flashback_retention_target        integer     1440
db_name                              string      DWDEV
db_recovery_file_dest                string      +FRA
db_recovery_file_dest_size           big integer 2T
db_unique_name                       string      DWDEV
db_writer_processes                  integer     2
ddl_lock_timeout                     integer     30
deferred_segment_creation            boolean     TRUE
dg_broker_start                      boolean     FALSE
dispatchers                          string      (PROTOCOL=TCP) (SERVICE=DWDEVXDB)
enable_ddl_logging                   boolean     TRUE
enable_goldengate_replication        boolean     FALSE
enable_pluggable_database            boolean     FALSE
event                                string
fast_start_mttr_target               integer     300
fast_start_parallel_rollback         string      LOW
filesystemio_options                 string      SETALL
global_names                         boolean     FALSE
inmemory_size                        big integer 0
job_queue_processes                  integer     40
large_pool_size                      big integer 1G
local_listener                       string      LISTENER_DWDEV
log_archive_config                   string
log_archive_dest_1                   string      LOCATION=USE_DB_RECOVERY_FILE_DEST
log_archive_format                   string      %t_%s_%r.arc
log_buffer                           big integer 128M
max_dump_file_size                   string      unlimited
max_string_size                      string      STANDARD
memory_target                        big integer 0
nls_date_format                      string      DD-MON-RR
nls_language                         string      AMERICAN
nls_length_semantics                 string      BYTE
nls_territory                        string      AMERICA
open_cursors                         integer     1200
open_links                           integer     4
optimizer_adaptive_plans             boolean     TRUE
optimizer_adaptive_statistics        boolean     FALSE
optimizer_dynamic_sampling           integer     4
optimizer_features_enable            string      19.1.0
optimizer_index_caching              integer     0
optimizer_index_cost_adj             integer     100
optimizer_mode                       string      ALL_ROWS
parallel_adaptive_multi_user         boolean     FALSE
parallel_degree_policy               string      AUTO
parallel_max_servers                 integer     64
parallel_min_servers                 integer     16
parallel_threads_per_cpu             integer     1
pga_aggregate_limit                  big integer 48G
pga_aggregate_target                 big integer 24G
processes                            integer     1500
query_rewrite_enabled                string      TRUE
query_rewrite_integrity              string      stale_tolerated
recyclebin                           string      on
remote_login_passwordfile            string      EXCLUSIVE
resource_manager_plan                string
result_cache_max_size                big integer 512M
sec_case_sensitive_logon             boolean     TRUE
session_cached_cursors               integer     200
sessions                             integer     2272
sga_max_size                         big integer 64G
sga_target                           big integer 64G
shared_pool_size                     big integer 8G
skip_unusable_indexes                boolean     TRUE
spfile                               string      +DATA/DWDEV/spfileDWDEV.ora
star_transformation_enabled          string      TRUE
statistics_level                     string      TYPICAL
streams_pool_size                    big integer 0
temp_undo_enabled                    boolean     FALSE
undo_management                      string      AUTO
undo_retention                       integer     10800
undo_tablespace                      string      UNDOTBS1
workarea_size_policy                 string      AUTO
SQL> spool off
-- 05-AUG-2026 08:31  JEVANS


SQL> spool dwprd_params.lst
SQL> select instance_name, host_name, status from v$instance;

INSTANCE_NAME    HOST_NAME                  STATUS
---------------- -------------------------- ------------
DWPRD            cis-dwprd01.comiteind.com  OPEN

SQL> select banner_full from v$version;

BANNER_FULL
--------------------------------------------------------------------------------
Oracle Database 19c Enterprise Edition Release 19.0.0.0.0 - Production
Version 19.22.0.0.0

SQL> show parameter

NAME                                 TYPE        VALUE
------------------------------------ ----------- ----------------------------------------
audit_file_dest                      string      /u01/app/oracle/admin/DWPRD/adump
audit_sys_operations                 boolean     TRUE
audit_trail                          string      DB
awr_snapshot_time_offset             integer     0
background_core_dump                 string      partial
bitmap_merge_area_size               integer     1048576
blank_trimming                       boolean     FALSE
buffer_pool_keep                     string
circuits                             integer
client_result_cache_lag              big integer 3000
client_result_cache_size             big integer 0
cluster_database                     boolean     FALSE
commit_logging                       string
commit_wait                          string
compatible                           string      12.1.0.2.0
containers_parallel_degree           integer     65535
control_file_record_keep_time        integer     31
control_files                        string      +DATA/DWPRD/control01.ctl, +FRA/DWPRD/control02.ctl
control_management_pack_access       string      DIAGNOSTIC+TUNING
cpu_count                            integer     64
cursor_bind_capture_destination      string      memory+disk
cursor_sharing                       string      EXACT
db_block_checking                    string      FALSE
db_block_checksum                    string      TYPICAL
db_block_size                        integer     16384
db_cache_size                        big integer 0
db_create_file_dest                  string      +DATA
db_domain                            string      comiteind.com
db_file_multiblock_read_count        integer     64
db_files                             integer     800
db_flashback_retention_target        integer     4320
db_name                              string      DWPRD
db_recovery_file_dest                string      +FRA
db_recovery_file_dest_size           big integer 18T
db_unique_name                       string      DWPRD_BR
db_writer_processes                  integer     8
ddl_lock_timeout                     integer     30
deferred_segment_creation            boolean     TRUE
dg_broker_start                      boolean     TRUE
dispatchers                          string      (PROTOCOL=TCP) (SERVICE=DWPRDXDB)
enable_ddl_logging                   boolean     FALSE
enable_goldengate_replication        boolean     FALSE
enable_pluggable_database            boolean     FALSE
event                                string
fast_start_mttr_target               integer     300
fast_start_parallel_rollback         string      LOW
filesystemio_options                 string      SETALL
global_names                         boolean     FALSE
inmemory_size                        big integer 0
job_queue_processes                  integer     160
large_pool_size                      big integer 1G
local_listener                       string      LISTENER_DWPRD
log_archive_config                   string      DG_CONFIG=(DWPRD_BR,DWPRD_SV)
log_archive_dest_1                   string      LOCATION=USE_DB_RECOVERY_FILE_DEST
log_archive_format                   string      %t_%s_%r.arc
log_buffer                           big integer 128M
max_dump_file_size                   string      unlimited
max_string_size                      string      STANDARD
memory_target                        big integer 0
nls_date_format                      string      DD-MON-RR
nls_language                         string      AMERICAN
nls_length_semantics                 string      BYTE
nls_territory                        string      AMERICA
open_cursors                         integer     1200
open_links                           integer     4
optimizer_adaptive_plans             boolean     TRUE
optimizer_adaptive_statistics        boolean     FALSE
optimizer_dynamic_sampling           integer     4
optimizer_features_enable            string      19.1.0
optimizer_index_caching              integer     0
optimizer_index_cost_adj             integer     100
optimizer_mode                       string      ALL_ROWS
parallel_adaptive_multi_user         boolean     FALSE
parallel_degree_policy               string      MANUAL
parallel_max_servers                 integer     256
parallel_min_servers                 integer     16
parallel_threads_per_cpu             integer     1
pga_aggregate_limit                  big integer 384G
pga_aggregate_target                 big integer 192G
processes                            integer     1500
query_rewrite_enabled                string      TRUE
query_rewrite_integrity              string      trusted
recyclebin                           string      on
remote_login_passwordfile            string      EXCLUSIVE
resource_manager_plan                string      DW_PLAN
result_cache_max_size                big integer 512M
sec_case_sensitive_logon             boolean     TRUE
session_cached_cursors               integer     200
sessions                             integer     2272
sga_max_size                         big integer 512G
sga_target                           big integer 512G
shared_pool_size                     big integer 8G
skip_unusable_indexes                boolean     TRUE
spfile                               string      +DATA/DWPRD/spfileDWPRD.ora
star_transformation_enabled          string      TRUE
statistics_level                     string      TYPICAL
streams_pool_size                    big integer 0
temp_undo_enabled                    boolean     FALSE
undo_management                      string      AUTO
undo_retention                       integer     10800
undo_tablespace                      string      UNDOTBS1
workarea_size_policy                 string      AUTO
SQL> spool off
-- 05-AUG-2026 08:44  JEVANS
```
