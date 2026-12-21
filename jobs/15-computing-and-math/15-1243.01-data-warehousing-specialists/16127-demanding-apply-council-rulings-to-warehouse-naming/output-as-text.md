# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Council\_memo\_2026-08-27.docx

[Open the file](output/Council_memo_2026-08-27.docx) · Word document, 38 KB

**To:** Sharon Nunez, chair, and the Data Warehouse Standards Council

**From:** Data Architecture **For the vote of:** 27 August 2026

##### What a yes commits you to

- **79 of 488 live EDW columns change name:** 37 on 24-25 October (Justin can take 38) and 42 on 20-21 February (he can take 45). 17 EDW tables are renamed, 13 and 4. All 211 SSI columns are named to v3.0 at their first load.

- **Notices to five outside readers on Monday 31 August.** Norbank and CertWage keep their old names through views until 31 March 2027. Tensas keeps its old file header until the file due 16 March. First Comite Bank and the Comp Fund change with us in October.

- **Names stay at 30 characters.** The 128 in the request works in DWDEV only; DWPRD is held at an older setting until March at the earliest. Table names are held to 22 (dimensions) and 18 (facts), which ends the index failure on six facts.

- **All 11 open requests are ruled on.** Two are granted: comments on every new column (SR-064), and no change to F_PAYROLL from 15 December to 31 January (SR-067).

##### What I had to decide

- **CO now means change order, not company.** This is your count at work, 18 live columns to 14. Company becomes COMP, and workers' compensation, which had COMP, becomes WC. I did not choose it, but it is the change people will notice most.

- **Words first, then names.** D-1 alone would have left CO_KEY with company. D-2 gives CO to change order, so company has to move.

- **What fills October.** 29 columns can mislead a reader today and must go first. February cannot hold the other 50, so I brought forward the 8 that free COMP. F_PAYROLL therefore changes in both windows, 8 columns and then 2; all of it in October would have made 39.

- **What counts as two things.** Retainage we hold and retainage held from us; hours worked and SSI hours already multiplied by 1.5 or 2; rent we bill and rent we charge to a job. Each pair now has two names.

- **What counts as one.** State, active and closed flags, and equipment status keep one name in every table.

- **One key keeps its role.** OWNR_KEY becomes OWNR_CUST_KEY, not plain CUST_KEY, so the plant owner is not taken for the customer billed.

- **Views outlast the notices.** Norbank's notice runs out on 29 November and CertWage's on 30 October. Both stay on views until after February, so that they change their code once.

- **Six new short forms** to make names fit: UTIL, MAINT, ABATE, CONF, ATTND, ACCRD. Two of them rename one EDW column each.

##### What could still go wrong

- **Four names come back with a new meaning in February:** table D_CO, COMP_CD, CO_NO in F_AP_INV and CO_KEY in F_SUB_PMT. I left each one empty from October, so old code fails where it can be seen. Anything not mended by 20 February will run and return the wrong thing.

- **The Comp Fund has no cushion.** It reads two tables whose names do not change, so no view can cover it. Julie needs its written agreement by 9 October.

- **Late notices.** First Comite's must leave by 9 September and the Comp Fund's by 24 September, or the October change breaches the agreement unless a fallback view is in place.

- **There is little room.** October has one column to spare and February three. A column found late has no third window.

- **SSI gaps Christian has to close before the first load:** subcontractor payments point to a subcontractor table that does not exist in SSI_DW, and 139 columns have no description, which SR-064 now requires.

## DW-STD-001\_v3.0.docx

[Open the file](output/DW-STD-001_v3.0.docx) · Word document, 55 KB

| **Version** | **Effective**                               | **Owner**         | **Approved by**                                           |
|-------------|---------------------------------------------|-------------------|-----------------------------------------------------------|
| 3.0         | 31 August 2026, if passed on 27 August 2026 | Data Architecture | Data Warehouse Standards Council, for vote 27 August 2026 |

This version replaces v2.3 in full. It comes with a register, DW-STD-001_v3.0_register.xlsx, which gives every live table and column its v3.0 name.

**To name something new:** build the name by rule 4.2 or 4.3, take each word from Appendix A, pick the class word from section 5, and check the length in section 7.

**To find what an old name became:** look in the Columns tab of the register. EDW names change on two weekends, 24-25 October 2026 and 20-21 February 2027. Until its weekend, a present name stands. Names that will come to mean something else are in Appendix B.

#### 1 Purpose and scope

This standard fixes how schemas, tables, columns, keys, constraints and indexes in the Enterprise Data Warehouse are organized and named. It binds anyone who creates or changes an object there, employees and contractors alike. It covers the schemas STG, EDW, EDW_SSI and MART. It does not cover source systems, report titles or file names.

Two retired EDW tables, F_JOB_WIP_2022 and F_TIME_OLD, keep their old names and are not renamed. Read them with the old meanings: CO_KEY in them is the company, COMP_CD is the workers' compensation class. The retired SSI table TempTimecardImport is not brought over.

#### 2 Authority

The Data Warehouse Standards Council owns this standard. The data architect keeps it. A change takes effect when the Council has voted it and the new version is published. The register is part of the standard. The decisions behind this version, D-1 to D-9, are the Council's of 23 July 2026; Appendix D shows where each one went.

#### 3 Structure

**3.1 Schemas.** STG holds source rows as landed, one table per source table, emptied each load. EDW holds conformed dimensions and facts. EDW_SSI holds the tables of Sabine Scaffold & Insulation (SSI), named to this standard from the first load. MART holds views only. Many tables have the same name in EDW and EDW_SSI, so always write the schema: EDW.D_JOB, EDW_SSI.D_JOB.

**3.2 Dimensions.** One row per business thing, or per version of it where the table is type 2. Every dimension has a single surrogate key. Key -1 is the row for "unknown" and is loaded when the table is created.

**3.3 Facts.** The grain is stated in the table comment in one sentence beginning "One row per". Every foreign key in a fact is populated. A missing parent points to -1, never to null.

**3.4 Type 2 dimensions** carry ROW_EFF_DT, ROW_EXP_DT and ROW_CURR_FLG. The open row has ROW_EXP_DT of 9999-12-31. A row is in effect from ROW_EFF_DT up to but not including ROW_EXP_DT. In EDW these are D_CUST, D_EMP, D_EQUIP, D_JOB and D_SUB. In EDW_SSI every dimension is type 2.

**3.5 Housekeeping.** Every EDW and EDW_SSI table ends with ETL_LOAD_TS, ETL_BATCH_ID and SRC_SYS_CD.

**3.6 What the SSI tables gain at the first load.** The register gives a v3.0 name to every column SSI has today. The columns below do not exist in SSI_DW and have to be added so that 3.2, 3.4 and 3.5 hold.

| **Add**                              | **To**                                                                      | **Value**                                              |
|--------------------------------------|-----------------------------------------------------------------------------|--------------------------------------------------------|
| ROW_EFF_DT, ROW_EXP_DT, ROW_CURR_FLG | The 7 dimensions: D_COMP, D_COST_CD, D_CRAFT, D_CUST, D_EMP, D_EQUIP, D_JOB | As in 3.4                                              |
| SRC_SYS_CD                           | All 18 tables                                                               | SSI. The codes in use today are JDE, TMS, FLD and HCS. |
| The row with key -1                  | The 7 dimensions                                                            | As in 3.2                                              |

SSI stores every date as datetime. In EDW_SSI a column ending in DT is loaded as DATE with no time of day, and one ending in TS as TIMESTAMP(6). FactTimecard.Comment is varchar(max). DWPRD holds at most 4,000 bytes in a VARCHAR2 (max_string_size is STANDARD), so COMMENT_TXT is a CLOB unless no comment is longer than that.

SSI declares no foreign keys; the names are the only link. FactSubPayment.SubKey has no dimension in SSI_DW at all. Until a subcontractor dimension is built in EDW_SSI, rule 3.3 requires SUB_KEY there to be loaded as -1; the SSI values stay in STG.

#### 4 Names

**4.1 General.** Names are upper case words joined by underscores, letters and digits only, starting with a letter. No quoted names. No Oracle reserved word stands alone as a name. Limits on length are in section 7.

**4.2 Tables.** D\_ for a dimension, F\_ for a fact, then the subject in the singular, with words from Appendix A. A dimension is named for its key: CUST_KEY is the key of D_CUST. Names carry no dates, years or version numbers.

**4.3 Columns.** An optional role or qualifier, then the subject, then one class word from section 5. Every column has a class word and it comes last. A foreign key column has the name of the key it points to; a role may stand in front of that name but does not replace it (OWNR_CUST_KEY, not OWNR_KEY). Where a table points to the same dimension more than once, each such column takes a role in front (APPR_EMP_KEY, FOREMAN_EMP_KEY); a plain EMP_KEY may stand beside them for the employee the row is about. Abbreviate with Appendix A. A word that is not in Appendix A is written in full.

**4.4 Names that do not fit.** The limits are in section 7. Work in this order and stop as soon as the name fits.

\(a\) In a column name, drop a word that is already in the name of the table. If there is a choice, drop the one the name can best spare.

\(b\) Give the longest word still written in full an abbreviation of three to five letters that keeps its first letter and is not already taken. If it still does not fit, go on to the next longest. An abbreviation made this way goes into Appendix A and is then used in every table and column that has the word.

Applied to the live names, this rule gave:

| **In full**                           | **Length** | **Limit** | **Step**                                  | **v3.0 name**                | **Length** |
|---------------------------------------|------------|-----------|-------------------------------------------|------------------------------|------------|
| F_EQUIP_UTILIZATION                   | 19         | 18        | \(b\) UTIL                                | F_EQUIP_UTIL                 | 12         |
| F_EQUIP_MAINTENANCE                   | 19         | 18        | \(b\) MAINT                               | F_EQUIP_MAINT                | 13         |
| F_ASBESTOS_ABATEMENT                  | 20         | 18        | \(b\) ABATE                               | F_ASBESTOS_ABATE             | 16         |
| CONFINED_SPACE_ATTENDANT_CERT_EXP_DT  | 36         | 28        | \(b\) ATTND gives 32, then CONF           | CONF_SPACE_ATTND_CERT_EXP_DT | 28         |
| ABATE_NOTIFICATION_SUBMITTED_DT       | 31         | 30        | \(a\) drop ABATE                          | NOTIFICATION_SUBMITTED_DT    | 25         |
| ABATE_SUPERVISOR_ACCREDITATION_EXP_DT | 37         | 30        | \(a\) drop ABATE gives 31, then (b) ACCRD | SUPERVISOR_ACCRD_EXP_DT      | 23         |
| SCAFFOLD_DISMANTLE_REQUEST_CMPL_DT    | 34         | 30        | \(a\) drop SCAFFOLD                       | DISMANTLE_REQUEST_CMPL_DT    | 25         |

**4.5 One name, one meaning.** A thing has the same column name in every table. Two different things never share a column name. Where they would, the one with fewer live columns takes a qualifier in front that says how it differs. Where two names are in use for one thing, the one on more live columns stays. On a tie the EDW name or meaning stays. Settle the words first (4.6), then the names. These readings apply:

- An attribute that describes the row's own subject is one thing in every table: ACTIVE_FLG, CLOSED_FLG, STATE_CD. So is a status or code copied from a dimension into a fact as it stood on the day (EQUIP_STAT_CD).

- Money held from us and money we hold are two things: RET_AMT, SUB_RET_AMT. So are money we bill and money we charge to a job: BILL_RENT_AMT, RENT_AMT.

- Hours worked and hours multiplied for payroll are two things: OT_HRS, EXTENDED_OT_HRS. Only hours worked can be added across tables.

- The same thing in a different unit keeps its words and changes its class word: SUB_RET_RT is a fraction, SUB_RET_PCT is per hundred.

**4.6 One word, one form; one form, one word.** Appendix A gives each word the one form it has in every name. No form stands for two words. For this version the forms were settled by counting live columns in both warehouses, largest count first. A form once taken was gone; on a tie the v2.3 form won, then the EDW form; a word left with no form is written in full. The counts are in the Words tab. A new word is written in full unless rule 4.4(b) shortens it.

These sets are one word each. Any form of any member is a form of the word:

- complete, completed, completion; revise, revised, revision; approve, approved, approval; require, required.

- return, returned; expire, expiration; estimate, estimated; bill, billed, billing; request, requested.

- certify, certified, certificate, certification; end, ending; pend, pending; earn, earned; inspect, inspection, inspector.

- install, installed; submit, submitted; erect, erected, erection; subcontract, subcontractor; close, closed; receive, received.

- commit, committed, commitment; remove, removed; acquire, acquired, acquisition; rent, rental; lose, lost.

These stay separate words: pay, paid and payment; owner and owned; request and requisition; contract and subcontract; hire and rehire; insurance and insulation. These terms are one word each: change order, purchase order, work order, straight time, double time, overtime, per diem, workers' compensation, turnaround, unit of measure.

**4.7 Comments.** No new column is deployed without a column comment. This holds from 31 August 2026 and covers the SSI columns, of which 139 of 211 have no description today. A comment says what the column holds and, for a quantity, the unit if UOM_CD does not.

**4.8 No renaming for taste.** A live name that already meets the rules does not change. When a name does change, its words stay in the order they have, apart from the class word.

#### 5 Class words

The last word of a column name says what kind of value the column holds. There are sixteen. The class word follows the values stored, not the data type and not the label on the source screen. No other word may use one of these forms.

| **Class word** | **Stands for** | **Holds**                                                                                                   | **Example**  |
|----------------|----------------|-------------------------------------------------------------------------------------------------------------|--------------|
| **KEY**        | Key            | Surrogate key generated by the warehouse, or a foreign key to one. A whole number with no business meaning. | JOB_KEY      |
| **ID**         | Identifier     | Number generated by a system for its own use.                                                               | ETL_BATCH_ID |
| **NO**         | Number         | Identifier that people use and quote: job, invoice, badge, tag. Stored as text. Leading zeros count.        | TOOL_NO      |
| **CD**         | Code           | One of a short, closed list of values other than plain yes and no.                                          | LEDGER_CD    |
| **FLG**        | Flag           | Y or N. Nothing else.                                                                                       | ACTIVE_FLG   |
| **NM**         | Name           | Name of a person, place or thing.                                                                           | CUST_NM      |
| **DESC**       | Description    | Short description that goes with a code or number.                                                          | COST_CD_DESC |
| **TXT**        | Text           | Free text.                                                                                                  | COMMENT_TXT  |
| **DT**         | Date           | Calendar day. The time of day is not recorded.                                                              | INV_DT       |
| **TS**         | Timestamp      | Point in time. The time of day is recorded and means something.                                             | GATE_IN_TS   |
| **AMT**        | Amount         | US dollars, a total for the row.                                                                            | INV_AMT      |
| **RT**         | Rate           | Dollars per unit, a multiplier, or a share stated as a fraction of one.                                     | BURDEN_RT    |
| **PCT**        | Percent        | Share stated per hundred. 10 means ten percent.                                                             | RET_PCT      |
| **QTY**        | Quantity       | Measured quantity. The unit is in UOM_CD or in the comment.                                                 | METER_QTY    |
| **CNT**        | Count          | Whole number of things counted.                                                                             | DEFECT_CNT   |
| **HRS**        | Hours          | Hours in decimal.                                                                                           | ST_HRS       |

**Where people go wrong.** Each of these came up in the live columns.

- **RT or PCT.** Look at the values. 0.10 for ten percent is RT; 10 is PCT. DRUG_TEST_POS_PCT stays PCT because 0.92 there means 0.92 percent.

- **RT or AMT.** Dollars per hour or per day are RT (BASE_PAY_RT, DAY_RENT_RT). A total for the row is AMT.

- **TS or DT.** If the rows carry a time of day, it is TS. A stray time on a few rows is bad data, not a timestamp: HIRE_DT has 3 in 8,411.

- **CD or FLG.** FLG is Y or N only. Three values or more are CD (OWNED_CD, RECORDABLE_CD). A closed list is CD even when it is long (COST_CD, POSTAL_CD).

- **NO or KEY.** If it is printed on something, it is NO. KEY is a whole number the warehouse made up.

#### 6 Keys, constraints, indexes and generated names

**6.1 Primary key constraint:** the table name followed by \_PK. Unique: \_UK and two digits.

**6.2 Foreign key constraint:** the child table name, \_FK and two digits from 01. This is what LoadGen has always made. The form in v2.3, child and parent names together, is dropped. It repeats where a table points twice to the same parent, and it can pass 30 characters: D_PRODUCTIVITY_FACTOR_D_CRAFT_FK is 32.

**6.3 Bitmap index on a fact:** the table name, \_BX and two digits. One per dimension key.

**6.4 Names LoadGen makes.** LoadGen 6.2.4 (pattern file r118) builds the names below from the table and column names. They are not typed by hand. They set the limits in section 7.

| **Object**                           | **On**                           | **Pattern**              | **Life**     |
|--------------------------------------|----------------------------------|--------------------------|--------------|
| Primary key                          | Dimensions and facts             | {table}\_PK              | Permanent    |
| Foreign key                          | Dimensions and facts             | {table}\_FK{nn}          | Permanent    |
| Rejected rows                        | Dimensions and facts             | E\_{table}               | Permanent    |
| Snapshot before load                 | Dimensions                       | {table}\_S{yymmdd}       | 10 days      |
| Merge work table                     | Dimensions                       | W\_{table}               | Load         |
| Unique constraint                    | Dimensions and their work tables | {object}\_UK{nn}         | As its table |
| Old and new values in the work table | Columns of type 2 dimensions     | O\_{column}, N\_{column} | Load         |
| Partition exchange table             | Facts                            | X\_{table}\_{yymm}       | Monthly      |
| Bitmap index                         | Facts and their exchange tables  | {object}\_BX{nn}         | As its table |

#### 7 Length limits

##### 7.1 The database limit is 30

No name in DWPRD may be longer than 30 bytes. Names use plain letters, digits and underscores, so a byte is a character.

Oracle 19c can take 128, but only where the COMPATIBLE parameter is 12.2 or higher. DWPRD runs with COMPATIBLE at 12.1.0.2.0 (parameter dump of 5 August 2026). DWDEV runs at 19.0.0, so a name of 62 characters that was accepted in DWDEV fails in DWPRD. The setting stays until after year-end close and is not open for discussion before March 2027. Test lengths against this section, not against DWDEV.

##### 7.2 Table names: 22 for a dimension, 18 for a fact

LoadGen adds characters to the table name. When the result passes 30 it cuts the right-hand end without warning. The table name therefore has to leave room for the longest name LoadGen makes from it: 30 less the characters added.

| **Name LoadGen makes**     | **Characters added**           | **Dimension: 30 less added** | **Fact: 30 less added** |
|----------------------------|--------------------------------|------------------------------|-------------------------|
| {table}\_PK                | \_PK = 3                       | 27                           | 27                      |
| {table}\_FK{nn}            | \_FK01 = 5                     | 25                           | 25                      |
| E\_{table}                 | E\_ = 2                        | 28                           | 28                      |
| {table}\_UK{nn}            | \_UK01 = 5                     | 25                           | not made                |
| W\_{table}                 | W\_ = 2                        | 28                           | not made                |
| W\_{table}\_UK{nn}         | W\_ and \_UK01 = 7             | 23                           | not made                |
| {table}\_S{yymmdd}         | \_S261024 = 8                  | **22**                       | not made                |
| {table}\_BX{nn}            | \_BX01 = 5                     | not made                     | 25                      |
| X\_{table}\_{yymm}         | X\_ and \_2610 = 7             | not made                     | 23                      |
| X\_{table}\_{yymm}\_BX{nn} | X\_ and \_2610 and \_BX01 = 12 | not made                     | **18**                  |

The smallest number in each column is the limit. Check: D_PRODUCTIVITY_FACTOR is 21, and its snapshot D_PRODUCTIVITY_FACTOR_S261024 is 29. F_SCAFFOLD_REQUEST is 18, and X_F_SCAFFOLD_REQUEST_2610_BX01 is exactly 30.

The old limit of 24 was too long for both. Six facts are over 18 today, from F_CRAFT_LABOR_HOURS (19) to F_EQUIPMENT_UTILIZATION (23). Their exchange indexes lose the digits at the end: X_F_CRAFT_LABOR_HOURS_2608_BX01 is 31, so BX01 and BX02 are both cut to X_F_CRAFT_LABOR_HOURS_2608_BX0, and the second one fails each month with ORA-00955. All six get names that fit in October.

##### 7.3 Column names: 30, and 28 in a type 2 dimension

For a type 2 dimension LoadGen puts O\_ and N\_ in front of each column name in the work table, 2 characters, so the limit is 30 - 2 = 28. This covers every dimension in EDW_SSI. It makes nothing from the column names of facts and type 1 dimensions, so the limit there is the database limit, 30.

##### 7.4 All limits

| **Kind of name**                   | **Limit** | **Where it comes from**                                     |
|------------------------------------|-----------|-------------------------------------------------------------|
| Dimension table, EDW and EDW_SSI   | 22        | 30 - 8 for the snapshot                                     |
| Fact table, EDW and EDW_SSI        | 18        | 30 - 12 for the bitmap index on the exchange table          |
| Column in a type 2 dimension       | 28        | 30 - 2 for O\_ and N\_                                      |
| Any other column                   | 30        | Database                                                    |
| STG table, MART view, schema       | 30        | Database. LoadGen makes nothing from these names.           |
| Constraint, index, generated table | 30        | Database. Always met if the table name is within its limit. |

#### 8 Changing names

**8.1 Windows.** EDW columns are renamed on two weekends and no third is planned. A column that changes name changes in one step, and in every table that has that name for that thing in the same window. SSI tables are new builds and use no capacity. Table renames do not count against it.

| **Window**          | **Columns it can take** | **Columns in it** | **Left over** | **Tables renamed** |
|---------------------|-------------------------|-------------------|---------------|--------------------|
| 24-25 October 2026  | 38                      | 37                | 1             | 13                 |
| 20-21 February 2027 | 45                      | 42                | 3             | 4                  |
| Both                | 83                      | 79                | 4             | 17                 |

**8.2 What goes when.** October takes the 29 columns that can give a reader a wrong answer today: 18 whose name has two meanings in the EDW, and 11 more whose class word misstates what is stored. The other 50 are spelling. February holds 45, so at least 5 of those had to come forward. The 8 chosen are the live uses of COMP that do not mean company: seven for workers' compensation and F_JOB_PROGRESS.COMP_DT. That empties COMP before company takes it.

**8.3 Names that come back with a new meaning.** No name is given up and taken over in the same window. D_CO is the company table until October, is no table at all until February, and is then the change order table. COMP_CD, CO_NO in F_AP_INV and CO_KEY in F_SUB_PMT follow the same course. Old code therefore fails in October, where it can be seen, and does not return wrong rows. Anything that still fails on these names must be mended before 20 February. Appendix B lists them.

**8.4 Payroll freeze.** EDW.F_PAYROLL is not changed in any way from 15 December to 31 January, every year. Both windows fall outside it.

**8.5 What moves with a table.** When a table is renamed, the objects in 6.4 that LoadGen made from its name are renamed or dropped in the same window. E_D_CO, W_D_CO and the constraints on D_CO must be gone in October, or change orders will find them in February.

**8.6 Order of work in a window.** Columns first, then tables, then the views and synonyms of section 9, then a test query under each outside reader's own account, before the accounts are opened again. In February, look for a table under the name in "Table name when the window opens" in the Columns tab.

#### 9 Outside readers under contract

**9.1 Rule.** A reader under contract sees the field names it was promised until its notice has run. Notice runs in calendar days from the day it is sent; a change made sooner is a breach. One notice goes to each reader on Monday 31 August 2026. It lists every field of theirs that changes in either window, so nobody is told twice.

**9.2 How it is done.** Where notice has not run, a view gives the new columns their old names. A synonym cannot do this: it gives another name to a table, not to its columns. Where notice has run before the window, the reader takes the new names in that window. Readers on a view stay on it until after the February window, so that they change their code once. All views are dropped on Wednesday 31 March 2027.

[TABLE]

**9.3 Where there is no cushion.** The Comp Fund selects from EDW.F_PAYROLL and EDW.D_EMP by full name, and neither table changes its name, so no view can stand in their place. Their code must carry the new names at the first pull after 25 October. Julie Adams gets their agreement in writing by Friday 9 October. If they are not ready, we offer views under the old column names, MART.IF04_PAYROLL and MART.IF04_EMP; it still costs them a change of table name. First Comite confirms to George Bell by the same date. If they are not ready, their synonym is pointed at a view, MART.IF05_AR_INV, with the old names.

**9.4 If the notices are late.** For the October dates to hold, the notice to First Comite must leave by 9 September and the one to the Comp Fund by 24 September. After that they need the fallback views. For Tensas, after 17 September the March file keeps the old header too.

**9.5 The views.** Each view carries every column its table has today, not only the promised fields, because the register does not show what else a reader filters on. It is read only. SELECT is granted on the view to that one account and to nobody else; a grant on the table follows it through a rename and is revoked. The views are the only exception to section 4, and LoadGen does not manage them. The pattern is:

> CREATE VIEW EDW.F_CRAFT_LABOR_HOURS AS  
> SELECT EMP_KEY, JOB_KEY, ..., ST_HRS, OT_HRS, DT_HRS,  
> GATE_IN_TS AS GATE_IN_DT, GATE_OUT_TS AS GATE_OUT_DT, ...  
> FROM EDW.F_CRAFT_LABOR_HRS WITH READ ONLY;  
> -- February: DBL_HRS AS DT_HRS, PER_DIEM_DAY_FLG AS SUB_DAY_FLG

##### 9.6 Calendar

| **Date**         | **What**                                                                                   |
|------------------|--------------------------------------------------------------------------------------------|
| Thu 27 Aug 2026  | Council votes                                                                              |
| Mon 31 Aug 2026  | v3.0 published. Notices to IF-01, 02, 03, 04 and 05.                                       |
| Wed 30 Sep 2026  | Comp Fund notice has run                                                                   |
| Fri 9 Oct 2026   | Written confirmation due from the Comp Fund (Julie Adams) and First Comite (George Bell)   |
| Thu 15 Oct 2026  | First Comite notice has run                                                                |
| 24-25 Oct 2026   | First window. Views in place for Norbank and CertWage; synonyms moved; Tensas header held. |
| Fri 30 Oct 2026  | CertWage notice has run                                                                    |
| Sun 29 Nov 2026  | Norbank notice has run                                                                     |
| 15 Dec to 31 Jan | F_PAYROLL frozen                                                                           |
| 20-21 Feb 2027   | Second window. Views rebuilt.                                                              |
| Sat 27 Feb 2027  | Tensas notice has run                                                                      |
| Tue 16 Mar 2027  | Tensas file due, first with the new header (12th working day)                              |
| Wed 31 Mar 2027  | Views dropped                                                                              |

#### 10 Waivers

The data architect may waive any rule in writing. Waivers are kept in the request log. A waiver does not lengthen a name past section 7: the database refuses it, or LoadGen cuts it.

#### 11 Change history

| **Version** | **Date**   | **Change**                                                                                                                                                                                                                                                                              |
|-------------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | 2009-02-02 | First issue, Oracle 10g.                                                                                                                                                                                                                                                                |
| 2.0         | 2014-08-11 | Type 2 rules. D\_ and F\_ in place of DIM\_ and FACT\_.                                                                                                                                                                                                                                 |
| 2.1         | 2016-03-07 | TS added as a class word.                                                                                                                                                                                                                                                               |
| 2.2         | 2018-10-15 | Abbreviations for labor and billing added to Appendix A.                                                                                                                                                                                                                                |
| 2.3         | 2021-04-19 | New timekeeping system. ROW_CURR_FLG added.                                                                                                                                                                                                                                             |
| 3.0         | 2026-08-31 | One form for each word, settled by count. One name for each thing. Limits worked out from LoadGen: 22 and 18 for tables, 28 and 30 for columns. Schema EDW_SSI. Foreign keys named as LoadGen names them. Comments required. Rules for windows, outside readers and the payroll freeze. |

#### Appendix A Words

Class words are in section 5 and are not repeated here. An asterisk marks a form that is not what v2.3 gave, or a short form made for this version. Counts and reasons are in the Words tab of the register.

##### A.1 Short forms

| **Word**                                       | **Form**         | **Word**                   | **Form**       |
|------------------------------------------------|------------------|----------------------------|----------------|
| abatement                                      | **ABATE\***      | lose, lost                 | **LOST**       |
| account                                        | **ACCT**         | maintenance                | **MAINT\***    |
| accounts payable                               | **AP**           | manager                    | **MGR**        |
| accounts receivable                            | **AR**           | material                   | **MATL**       |
| accreditation                                  | **ACCRD\***      | original                   | **ORIG**       |
| acquire, acquired, acquisition                 | **ACQ**          | overtime                   | **OT**         |
| actual                                         | **ACT**          | owner                      | **OWNR**       |
| address                                        | **ADDR**         | paid                       | **PD**         |
| application                                    | **APP**          | payment                    | **PMT**        |
| apprentice                                     | **APPRENTICE\*** | per diem, subsistence      | **PER_DIEM\*** |
| approve, approved, approval                    | **APPR**         | period                     | **PER**        |
| attendant                                      | **ATTND\***      | positive                   | **POS**        |
| balance                                        | **BAL**          | post, posted               | **POSTED**     |
| beginning                                      | **BEG**          | premium                    | **PREM**       |
| budget                                         | **BUD**          | purchase order             | **PO**         |
| certify, certified, certificate, certification | **CERT**         | reason                     | **RSN**        |
| change order                                   | **CO\***         | receive, received          | **RCVD**       |
| class                                          | **CLS**          | remove, removed            | **REMOVED**    |
| close, closed                                  | **CLOSED**       | replacement                | **REPL**       |
| commit, committed, commitment                  | **CMT**          | report                     | **RPT**        |
| company                                        | **COMP\***       | require, required          | **REQD**       |
| complete, completed, completion                | **CMPL**         | requisition                | **REQ**        |
| condition                                      | **COND**         | reserve                    | **RSRV**       |
| confined                                       | **CONF\***       | restricted duty            | **RESTR**      |
| contingency                                    | **CONT**         | result                     | **RESULT\***   |
| contract                                       | **CONTR**        | retainage                  | **RET**        |
| current                                        | **CURR**         | return, returned           | **RETURN\***   |
| customer                                       | **CUST**         | revenue                    | **REVENUE\***  |
| discount                                       | **DISC**         | revise, revised, revision  | **REV**        |
| document                                       | **DOC**          | source                     | **SRC**        |
| double time                                    | **DBL\***        | state                      | **STATE\***    |
| earn, earned                                   | **ERND**         | status                     | **STAT**       |
| effective                                      | **EFF**          | straight time              | **ST**         |
| employee                                       | **EMP**          | subcontract, subcontractor | **SUB**        |
| equipment                                      | **EQUIP\***      | submit, submitted          | **SUBMITTED**  |
| erect, erected, erection                       | **ERECTED**      | system                     | **SYS**        |
| estimate, estimated                            | **EST**          | termination                | **TERM**       |
| expire, expiration                             | **EXP**          | terms (of payment)         | **TERMS**      |
| extended (hours multiplied for payroll)        | **EXTENDED**     | turnaround                 | **TA**         |
| extract, transform, load (ETL)                 | **ETL**          | type                       | **TYP**        |
| federal                                        | **FED**          | unit (process unit)        | **UNIT**       |
| forecast                                       | **FCST**         | unit of measure            | **UOM**        |
| general ledger                                 | **GL**           | utilization                | **UTIL\***     |
| group                                          | **GRP**          | vendor                     | **VEND**       |
| inspect, inspection, inspector                 | **INSP**         | W-9 (tax form)             | **W9**         |
| insulation                                     | **INS\***        | work in progress           | **WIP**        |
| insurance                                      | **INSURANCE\***  | work order                 | **WO**         |
| invoice                                        | **INV**          | workers' compensation      | **WC\***       |
| level                                          | **LEVEL\***      | year                       | **YR**         |

##### A.2 Forms that more than one word wanted

These are the ones to watch. Each short form now means one thing only.

| **Form** | **Means**                       | **Does not mean**                                  | **Write instead** |
|----------|---------------------------------|----------------------------------------------------|-------------------|
| **CO**   | change order (18 live columns)  | company (14)                                       | COMP              |
| **COMP** | company (6)                     | workers' compensation (has WC, 9 to 7); completion | WC; CMPL          |
| **DT**   | date, as a class word           | double time                                        | DBL               |
| **ST**   | straight time (7)               | state (6); start (1)                               | STATE; START      |
| **REV**  | revise, revised, revision (9)   | revenue (3)                                        | REVENUE           |
| **RET**  | retainage (6)                   | return (3)                                         | RETURN            |
| **REQ**  | requisition (5)                 | required (2); request                              | REQD; REQUEST     |
| **SUB**  | subcontract, subcontractor (7)  | per diem, subsistence (2)                          | PER_DIEM          |
| **APPR** | approve, approved, approval (5) | apprentice (2)                                     | APPRENTICE        |
| **INS**  | insulation (6)                  | insurance (2)                                      | INSURANCE         |
| **UNIT** | process unit (3)                | unit of measure (has UOM, 5 to 4)                  | UOM               |
| **EQ**   | nothing: out of use             | equipment (has EQUIP, 9 to 8)                      | EQUIP             |

##### A.3 Words in use that are written in full

ACTIVE, AIR, ASBESTOS, BACKLOG, BADGE, BASE, BATCH, BILL, BODY, BOND, BURDEN, CHECK, CITY, CLAIM, CLEARANCE, COLOR, COMMENT, COST, CRAFT, CREDIT, CREW, DAY, DEBIT, DEFECT, DISMANTLE, DIVISION, DOWN, DRUG, DUE, END, FACTOR, FIRST, FISCAL, FOREMAN, FRINGE, FROM, GATE, GROSS, HEIGHT, HIRE, HOME, IDLE, IN, INCIDENT, INCURRED, INSTALL, ISSUE, ITEM, JACKET, JOB, LABOR, LAST, LEDGER, LEGAL, LICENSE, LIEN, LIMIT, LINE, LOAD, MANIFEST, METER, NET, NEXT, NORMAL, NOTIFICATION, OPEN, OPERATOR, OUT, OVER, OWNED, PARISH, PART, PAY, PAYROLL, PEND, POSTAL, PRIOR, PRODUCTION, PRODUCTIVITY, PROGRESS, RECORDABLE, REHIRE, RENT, REPAIR, REQUEST, ROW, SAFETY, SALES, SCAFFOLD, SEASON, SERIAL, SHIFT, SHOP, SITE, SIZE, SPACE, STANDBY, START, SUPERVISOR, TAG, TAX, TEST, THICKNESS, TIMECARD, TO, TOOL, TOTAL, TRANSFER, TRUCKING, UNDER, USE, WAIVER, WASTE, WEEK, WORK, YARD.

Any other word is also written in full, until rule 4.4(b) shortens it. Do not use project (write JOB) or the SSI words client, trade, phase, plant and process (Appendix B.2).

#### Appendix B Names to take care with

##### B.1 EDW names that lose a meaning or take a new one

| **Name**             | **Today**                                                   | **In v3.0**                                                                | **The other meaning is now** |
|----------------------|-------------------------------------------------------------|----------------------------------------------------------------------------|------------------------------|

… (the rest is in the original file)

## DW-STD-001\_v3.0\_register.xlsx

[Open the file](output/DW-STD-001_v3.0_register.xlsx) · Excel workbook, 73 KB

**Sheet: Words**

| Word | Approved form | Kind | v2.3 form | Form in use 1 | Live columns | Form in use 2 | Live columns | Form in use 3 | Live columns | Form in use 4 | Live columns | How it was settled | Use in new names |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| abatement | ABATE | Word | not listed | ABATEMENT | 3 |   |   |   |   |   |   | Shortened under rule 4.4(b): F\_ASBESTOS\_ABATEMENT is 20, limit 18. | Yes |
| account | ACCT | Word | ACCT | ACCT | 6 | ACCOUNT | 1 |   |   |   |   | Largest count. | Yes |
| accounts payable | AP | Table names only | not listed | AP | 0 |   |   |   |   |   |   | Used in table names only. Initials already in use stand (D-5). | Yes |
| accounts receivable | AR | Table names only | not listed | AR | 0 |   |   |   |   |   |   | Used in table names only. Initials already in use stand (D-5). | Yes |
| accreditation | ACCRD | Word | not listed | ACCREDITATION | 1 |   |   |   |   |   |   | Shortened under rule 4.4(b): SUPERVISOR\_ACCREDITATION\_EXP\_DT is 31, limit 30. | Yes |
| acquire, acquired, acquisition | ACQ | Word | ACQ | ACQ | 2 |   |   |   |   |   |   | The only form in use. | Yes |
| active | ACTIVE | Word | not listed | ACTIVE | 5 |   |   |   |   |   |   | The only form in use. | Yes |
| actual | ACT | Word | ACT | ACT | 3 | ACTUAL | 1 |   |   |   |   | Largest count. | Yes |
| address | ADDR | Word | ADDR | ADDR | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| air | AIR | Word | not listed | AIR | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| amount | AMT | Class word | AMT | AMT | 63 | AMOUNT | 22 |   |   |   |   | Class word (D-4). Stands as in v2.3 and is not put to the count. No other word may use AMT. | Yes |
| application | APP | Word | APP | APP | 4 |   |   |   |   |   |   | The only form in use. | Yes |
| apprentice | APPRENTICE | Word | APPR | APPR | 2 | APPRENTICE | 2 |   |   |   |   | APPR (2) had gone to approve (5). Next form in use: APPRENTICE (2). | Yes |
| approve, approved, approval | APPR | Word | APPR | APPR | 5 | APPROVED | 1 |   |   |   |   | Largest count. | Yes |
| asbestos | ASBESTOS | Table names only | not listed | ASBESTOS | 0 |   |   |   |   |   |   | Used in table names only, so no count. Written in full. | Yes |
| attendant | ATTND | Word | not listed | ATTENDANT | 1 |   |   |   |   |   |   | Shortened under rule 4.4(b): the confined space card column in D\_EMP is 36, limit 28. | Yes |
| backlog | BACKLOG | Word | not listed | BACKLOG | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| badge | BADGE | Word | not listed | BADGE | 4 |   |   |   |   |   |   | The only form in use. | Only for a gate badge issued by a plant owner. An SSI badge number is EMP\_NO. |
| balance | BAL | Word | BAL | BAL | 3 |   |   |   |   |   |   | The only form in use. | Yes |
| base | BASE | Word | not listed | BASE | 2 |   |   |   |   |   |   | The only form in use. | Yes |
| batch | BATCH | Word | not listed | BATCH | 52 |   |   |   |   |   |   | The only form in use. | Yes |
| beginning | BEG | Word | BEG | BEG | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| bill, billed, billing | BILL | Word | not listed | BILL | 9 |   |   |   |   |   |   | The only form in use. | Yes |
| body | BODY | Word | not listed | BODY | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| bond | BOND | Word | not listed | BOND | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| budget | BUD | Word | BUD | BUD | 6 | BUDGET | 2 |   |   |   |   | Largest count. | Yes |
| burden | BURDEN | Word | not listed | BURDEN | 4 |   |   |   |   |   |   | The only form in use. | Yes |
| certify, certified, certificate, certification | CERT | Word | CERT | CERT | 2 | CERTIFICATION | 1 |   |   |   |   | Largest count. | Yes |
| change order | CO | Word | CHG\_ORD | CO | 18 | CHG\_ORD | 4 |   |   |   |   | Largest count. | Yes |
| check | CHECK | Word | not listed | CHECK | 4 |   |   |   |   |   |   | The only form in use. | Yes |
| city | CITY | Word | not listed | CITY | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| claim | CLAIM | Word | not listed | CLAIM | 2 |   |   |   |   |   |   | The only form in use. | Yes |
| class | CLS | Word | CLS | CLASS | 1 | CLS | 1 |   |   |   |   | Tie, 1 to 1 with CLASS. The v2.3 form wins. | Yes |
| clearance | CLEARANCE | Word | not listed | CLEARANCE | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| client | CLIENT | Word | not listed | CLIENT | 6 |   |   |   |   |   |   | The only form in use. | No. Write CUST: SSI client is our customer. |
| close, closed | CLOSED | Word | not listed | CLOSED | 3 |   |   |   |   |   |   | The only form in use. | Yes |
| code | CD | Class word | CD | CD | 93 | CODE | 26 |   |   |   |   | Class word (D-4). Stands as in v2.3 and is not put to the count. No other word may use CD. | Yes |
| color | COLOR | Word | not listed | COLOR | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| comment | COMMENT | Word | not listed | COMMENT | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| commit, committed, commitment | CMT | Word | CMT | CMT | 4 |   |   |   |   |   |   | The only form in use. | Yes |
| company | COMP | Word | CO | CO | 14 | COMP | 6 |   |   |   |   | CO (14) had gone to change order (18). Next form in use: COMP (6). | Yes |
| complete, completed, completion | CMPL | Word | CMPL | CMPL | 4 | COMPLETION | 2 | COMP | 1 | COMPLETE | 1 | Largest count. | Yes |
| condition | COND | Word | COND | COND | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| confined | CONF | Word | not listed | CONFINED | 3 |   |   |   |   |   |   | Shortened under rule 4.4(b): still 32 after ATTND, limit 28. | Yes |
| contingency | CONT | Word | CONT | CONT | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| contract | CONTR | Word | CONTR | CONTR | 5 | CONTRACT | 3 |   |   |   |   | Largest count. | Yes |
| cost | COST | Word | not listed | COST | 24 |   |   |   |   |   |   | The only form in use. | Yes |
| count | CNT | Class word | CNT | CNT | 4 | COUNT | 1 |   |   |   |   | Class word (D-4). Stands as in v2.3 and is not put to the count. No other word may use CNT. | Yes |
| craft | CRAFT | Word | not listed | CRAFT | 8 |   |   |   |   |   |   | The only form in use. | Yes |
| credit | CREDIT | Word | not listed | CREDIT | 2 |   |   |   |   |   |   | The only form in use. | Yes |
| crew | CREW | Word | not listed | CREW | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| current | CURR | Word | CURR | CURR | 5 |   |   |   |   |   |   | The only form in use. | Yes |
| customer | CUST | Word | CUST | CUST | 7 |   |   |   |   |   |   | The only form in use. | Yes |
| date | DT | Class word | DT | DT | 55 | DATE | 27 |   |   |   |   | Class word (D-4). Stands as in v2.3 and is not put to the count. No other word may use DT. | Yes |
| day | DAY | Word | not listed | DAY | 5 |   |   |   |   |   |   | The only form in use. | Yes |
| debit | DEBIT | Word | not listed | DEBIT | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| defect | DEFECT | Word | not listed | DEFECT | 1 |   |   |   |   |   |   | The only form in use. | Yes |
| description | DESC | Class word | DESC | DESC | 6 | DESCRIPTION | 2 |   |   |   |   | Class word (D-4). Stands as in v2.3 and is not put to the count. No other word may use DESC. | Yes |
| discount | DISC | Word | DISC | DISC | 1 |   |   |   |   |   |   | The only form in use. | Yes |

… (177 more rows in the original file)

**Sheet: Tables**

| Warehouse | Present name | v3.0 name | v3.0 schema | Kind | Present length | v3.0 length | Limit | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| EDW | D\_ACCT | D\_ACCT | EDW | Dimension | 6 | 6 | 22 | No change | Name already meets the rules. |
| EDW | D\_CHG\_ORD | D\_CO | EDW | Dimension | 9 | 4 | 22 | February | Waits for February, so that D\_CO is never reused in the window that vacates it. |
| EDW | D\_CO | D\_COMP | EDW | Dimension | 4 | 6 | 22 | October | Goes first, so that the name D\_CO is empty for four months before change orders take it. |
| EDW | D\_COST\_CD | D\_COST\_CD | EDW | Dimension | 9 | 9 | 22 | No change | Name already meets the rules. |
| EDW | D\_CRAFT | D\_CRAFT | EDW | Dimension | 7 | 7 | 22 | No change | Name already meets the rules. |
| EDW | D\_CUST | D\_CUST | EDW | Dimension | 6 | 6 | 22 | No change | Name already meets the rules. |
| EDW | D\_EMP | D\_EMP | EDW | Dimension | 5 | 5 | 22 | No change | Name already meets the rules. |
| EDW | D\_EQ | D\_EQUIP | EDW | Dimension | 4 | 7 | 22 | October | Its first column changes are in October. |
| EDW | D\_JOB | D\_JOB | EDW | Dimension | 5 | 5 | 22 | No change | Name already meets the rules. |
| EDW | D\_PERIOD | D\_PER | EDW | Dimension | 8 | 5 | 22 | February | No column of it changes; no hurry. |
| EDW | D\_PRODUCTIVITY\_FACTOR | D\_PRODUCTIVITY\_FACTOR | EDW | Dimension | 21 | 21 | 22 | No change | Name already meets the rules. |
| EDW | D\_SITE | D\_SITE | EDW | Dimension | 6 | 6 | 22 | No change | Name already meets the rules. |
| EDW | D\_SUB | D\_SUB | EDW | Dimension | 5 | 5 | 22 | No change | Name already meets the rules. |
| EDW | D\_VEND | D\_VEND | EDW | Dimension | 6 | 6 | 22 | No change | Name already meets the rules. |
| EDW | F\_AP\_INVOICE | F\_AP\_INV | EDW | Fact | 12 | 8 | 18 | October | Its first column changes are in October. |
| EDW | F\_AR\_INVOICE | F\_AR\_INV | EDW | Fact | 12 | 8 | 18 | October | Columns change in October. First Comite Bank's synonym is repointed the same weekend (IF-05). |
| EDW | F\_CHG\_ORD | F\_CO | EDW | Fact | 9 | 4 | 18 | February | Goes with D\_CHG\_ORD. |
| EDW | F\_CRAFT\_LABOR\_HOURS | F\_CRAFT\_LABOR\_HRS | EDW | Fact | 19 | 17 | 18 | October | Present name is 19, over the limit of 18: one of the six facts that fail with ORA-00955 each month. October ends that. The old name becomes a view for Norbank (IF-01). |
| EDW | F\_EQUIPMENT\_INSPECTION | F\_EQUIP\_INSP | EDW | Fact | 22 | 12 | 18 | October | Present name is 22, over the limit of 18: one of the six facts that fail with ORA-00955 each month. October ends that. |
| EDW | F\_EQUIPMENT\_UTILIZATION | F\_EQUIP\_UTIL | EDW | Fact | 23 | 12 | 18 | October | Present name is 23, over the limit of 18: one of the six facts that fail with ORA-00955 each month. October ends that. |
| EDW | F\_EQUIP\_TRANSFER | F\_EQUIP\_TRANSFER | EDW | Fact | 16 | 16 | 18 | No change | Name already meets the rules. |
| EDW | F\_EQ\_MAINT | F\_EQUIP\_MAINT | EDW | Fact | 10 | 13 | 18 | October | Its first column changes are in October. |
| EDW | F\_GL\_BALANCE | F\_GL\_BAL | EDW | Fact | 12 | 8 | 18 | October | Its first column changes are in October. |
| EDW | F\_JOB\_BUDGET | F\_JOB\_BUD | EDW | Fact | 12 | 9 | 18 | February | No column of it changes; no hurry. |
| EDW | F\_JOB\_COST | F\_JOB\_COST | EDW | Fact | 10 | 10 | 18 | No change | Name already meets the rules. |
| EDW | F\_JOB\_COST\_COMMITMENT | F\_JOB\_COST\_CMT | EDW | Fact | 21 | 14 | 18 | October | Present name is 21, over the limit of 18: one of the six facts that fail with ORA-00955 each month. October ends that. |
| EDW | F\_JOB\_PROGRESS | F\_JOB\_PROGRESS | EDW | Fact | 14 | 14 | 18 | No change | Name already meets the rules. |
| EDW | F\_JOB\_WIP | F\_JOB\_WIP | EDW | Fact | 9 | 9 | 18 | No change | Name already meets the rules. |
| EDW | F\_LABOR\_BILLING | F\_LABOR\_BILL | EDW | Fact | 15 | 12 | 18 | October | Its first column changes are in October. |
| EDW | F\_MATERIAL\_REQUISITION | F\_MATL\_REQ | EDW | Fact | 22 | 10 | 18 | October | Present name is 22, over the limit of 18: one of the six facts that fail with ORA-00955 each month. October ends that. |
| EDW | F\_PAYROLL | F\_PAYROLL | EDW | Fact | 9 | 9 | 18 | No change | Name already meets the rules. |
| EDW | F\_SAFETY\_INCIDENT | F\_SAFETY\_INCIDENT | EDW | Fact | 17 | 17 | 18 | No change | Name already meets the rules. |
| EDW | F\_SUBCONTRACT\_PAYMENT | F\_SUB\_PMT | EDW | Fact | 21 | 9 | 18 | October | Present name is 21, over the limit of 18: one of the six facts that fail with ORA-00955 each month. October ends that. |
| EDW | F\_TOOL\_ISSUE | F\_TOOL\_ISSUE | EDW | Fact | 12 | 12 | 18 | No change | Name already meets the rules. |
| SSI\_DW | DimClient | D\_CUST | EDW\_SSI | Dimension | 9 | 6 | 22 | First load | Client is customer. |
| SSI\_DW | DimCompany | D\_COMP | EDW\_SSI | Dimension | 10 | 6 | 22 | First load | Words take their approved forms. |
| SSI\_DW | DimEmployee | D\_EMP | EDW\_SSI | Dimension | 11 | 5 | 22 | First load | Words take their approved forms. |
| SSI\_DW | DimEquipment | D\_EQUIP | EDW\_SSI | Dimension | 12 | 7 | 22 | First load | Words take their approved forms. |
| SSI\_DW | DimJob | D\_JOB | EDW\_SSI | Dimension | 6 | 5 | 22 | First load | Words take their approved forms. |
| SSI\_DW | DimPhase | D\_COST\_CD | EDW\_SSI | Dimension | 8 | 9 | 22 | First load | Phase is cost code. |
| SSI\_DW | DimTrade | D\_CRAFT | EDW\_SSI | Dimension | 8 | 7 | 22 | First load | Trade is craft. |
| SSI\_DW | FactAsbestosAbatement | F\_ASBESTOS\_ABATE | EDW\_SSI | Fact | 21 | 16 | 18 | First load | F\_ASBESTOS\_ABATEMENT is 20; ABATEMENT is shortened to ABATE under rule 4.4(b). |
| SSI\_DW | FactBilling | F\_BILL | EDW\_SSI | Fact | 11 | 6 | 18 | First load | Words take their approved forms. |
| SSI\_DW | FactChangeOrder | F\_CO | EDW\_SSI | Fact | 15 | 4 | 18 | First load | SSI has no change order dimension. CO\_KEY is the key of this table itself. |
| SSI\_DW | FactInsulationProduction | F\_INS\_PRODUCTION | EDW\_SSI | Fact | 24 | 16 | 18 | First load | Words take their approved forms. |
| SSI\_DW | FactJobCost | F\_JOB\_COST | EDW\_SSI | Fact | 11 | 10 | 18 | First load | Words take their approved forms. |
| SSI\_DW | FactPayroll | F\_PAYROLL | EDW\_SSI | Fact | 11 | 9 | 18 | First load | Words take their approved forms. |
| SSI\_DW | FactScaffoldInspection | F\_SCAFFOLD\_INSP | EDW\_SSI | Fact | 22 | 15 | 18 | First load | Words take their approved forms. |
| SSI\_DW | FactScaffoldRental | F\_SCAFFOLD\_RENT | EDW\_SSI | Fact | 18 | 15 | 18 | First load | Words take their approved forms. |
| SSI\_DW | FactScaffoldRequest | F\_SCAFFOLD\_REQUEST | EDW\_SSI | Fact | 19 | 18 | 18 | First load | Exactly at the limit. It cannot grow. |
| SSI\_DW | FactSubPayment | F\_SUB\_PMT | EDW\_SSI | Fact | 14 | 9 | 18 | First load | Its SubKey has no dimension in SSI\_DW. A parent has to be built or the key loaded as -1. |
| SSI\_DW | FactTimecard | F\_TIMECARD | EDW\_SSI | Fact | 12 | 10 | 18 | First load | Words take their approved forms. |

**Sheet: Columns**

| Warehouse | Table | Present name | v3.0 name | Rule that moved it | Window | Table name when the window opens | v3.0 table name | Length | Limit | Changed | Reason |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EDW | D\_ACCT | ACCT\_KEY | ACCT\_KEY | None | No change | Not applicable | D\_ACCT | 8 | 30 | No | Already meets the rules. |
| EDW | D\_ACCT | ACCT\_NO | ACCT\_NO | None | No change | Not applicable | D\_ACCT | 7 | 30 | No | Already meets the rules. |
| EDW | D\_ACCT | ACCT\_DESC | ACCT\_DESC | None | No change | Not applicable | D\_ACCT | 9 | 30 | No | Already meets the rules. |
| EDW | D\_ACCT | ACCT\_TYP\_CD | ACCT\_TYP\_CD | None | No change | Not applicable | D\_ACCT | 11 | 30 | No | Already meets the rules. |
| EDW | D\_ACCT | NORMAL\_BAL\_CD | NORMAL\_BAL\_CD | None | No change | Not applicable | D\_ACCT | 13 | 30 | No | Already meets the rules. |
| EDW | D\_ACCT | ETL\_LOAD\_TS | ETL\_LOAD\_TS | None | No change | Not applicable | D\_ACCT | 11 | 30 | No | Already meets the rules. |
| EDW | D\_ACCT | ETL\_BATCH\_ID | ETL\_BATCH\_ID | None | No change | Not applicable | D\_ACCT | 12 | 30 | No | Already meets the rules. |
| EDW | D\_ACCT | SRC\_SYS\_CD | SRC\_SYS\_CD | None | No change | Not applicable | D\_ACCT | 10 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | CO\_KEY | CO\_KEY | None | No change | Not applicable | D\_CO | 6 | 30 | No | CO belongs to change order (18 live columns to 14 for company). |
| EDW | D\_CHG\_ORD | CO\_NO | CO\_NO | None | No change | Not applicable | D\_CO | 5 | 30 | No | CO belongs to change order (18 live columns to 14 for company). |
| EDW | D\_CHG\_ORD | CO\_TYP\_CD | CO\_TYP\_CD | None | No change | Not applicable | D\_CO | 9 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | CO\_STAT\_CD | CO\_STAT\_CD | None | No change | Not applicable | D\_CO | 10 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | CO\_DESC | CO\_DESC | None | No change | Not applicable | D\_CO | 7 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | CO\_RSN\_CD | CO\_RSN\_CD | None | No change | Not applicable | D\_CO | 9 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | JOB\_KEY | JOB\_KEY | None | No change | Not applicable | D\_CO | 7 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | SUBMITTED\_DT | SUBMITTED\_DT | None | No change | Not applicable | D\_CO | 12 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | CO\_APPR\_DT | CO\_APPR\_DT | None | No change | Not applicable | D\_CO | 10 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | ETL\_LOAD\_TS | ETL\_LOAD\_TS | None | No change | Not applicable | D\_CO | 11 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | ETL\_BATCH\_ID | ETL\_BATCH\_ID | None | No change | Not applicable | D\_CO | 12 | 30 | No | Already meets the rules. |
| EDW | D\_CHG\_ORD | SRC\_SYS\_CD | SRC\_SYS\_CD | None | No change | Not applicable | D\_CO | 10 | 30 | No | Already meets the rules. |
| EDW | D\_CO | CO\_KEY | COMP\_KEY | D-1, D-2 | October | D\_CO | D\_COMP | 8 | 30 | Yes | CO\_KEY means company here and change order in D\_CHG\_ORD and F\_CHG\_ORD. CO belongs to change order (18 live columns to 14); company is COMP. |
| EDW | D\_CO | CO\_CD | COMP\_CD | D-2 | February | D\_COMP | D\_COMP | 7 | 30 | Yes | Company is COMP: CO belongs to change order. |
| EDW | D\_CO | CO\_NO | COMP\_NO | D-1, D-2 | October | D\_CO | D\_COMP | 7 | 30 | Yes | CO\_NO means company here and change order in D\_CHG\_ORD. CO belongs to change order (18 live columns to 14); company is COMP. |
| EDW | D\_CO | CO\_NM | COMP\_NM | D-2 | February | D\_COMP | D\_COMP | 7 | 30 | Yes | Company is COMP: CO belongs to change order. |
| EDW | D\_CO | LEGAL\_NM | LEGAL\_NM | None | No change | Not applicable | D\_COMP | 8 | 30 | No | Already meets the rules. |
| EDW | D\_CO | FED\_TAX\_NO | FED\_TAX\_NO | None | No change | Not applicable | D\_COMP | 10 | 30 | No | Already meets the rules. |
| EDW | D\_CO | ST\_CD | STATE\_CD | D-2 | February | D\_COMP | D\_COMP | 8 | 30 | Yes | State is STATE: ST belongs to straight time. |
| EDW | D\_CO | ACTIVE\_FLG | ACTIVE\_FLG | None | No change | Not applicable | D\_COMP | 10 | 30 | No | Already meets the rules. |
| EDW | D\_CO | ETL\_LOAD\_TS | ETL\_LOAD\_TS | None | No change | Not applicable | D\_COMP | 11 | 30 | No | Already meets the rules. |
| EDW | D\_CO | ETL\_BATCH\_ID | ETL\_BATCH\_ID | None | No change | Not applicable | D\_COMP | 12 | 30 | No | Already meets the rules. |
| EDW | D\_CO | SRC\_SYS\_CD | SRC\_SYS\_CD | None | No change | Not applicable | D\_COMP | 10 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | COST\_CD\_KEY | COST\_CD\_KEY | None | No change | Not applicable | D\_COST\_CD | 11 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | COST\_CD | COST\_CD | None | No change | Not applicable | D\_COST\_CD | 7 | 30 | No | A long list, but a closed one. CD stays. |
| EDW | D\_COST\_CD | COST\_CD\_DESC | COST\_CD\_DESC | None | No change | Not applicable | D\_COST\_CD | 12 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | COST\_TYP\_CD | COST\_TYP\_CD | None | No change | Not applicable | D\_COST\_CD | 11 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | DIVISION\_NO | DIVISION\_NO | None | No change | Not applicable | D\_COST\_CD | 11 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | UOM\_CD | UOM\_CD | None | No change | Not applicable | D\_COST\_CD | 6 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | ACTIVE\_FLG | ACTIVE\_FLG | None | No change | Not applicable | D\_COST\_CD | 10 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | ETL\_LOAD\_TS | ETL\_LOAD\_TS | None | No change | Not applicable | D\_COST\_CD | 11 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | ETL\_BATCH\_ID | ETL\_BATCH\_ID | None | No change | Not applicable | D\_COST\_CD | 12 | 30 | No | Already meets the rules. |
| EDW | D\_COST\_CD | SRC\_SYS\_CD | SRC\_SYS\_CD | None | No change | Not applicable | D\_COST\_CD | 10 | 30 | No | Already meets the rules. |
| EDW | D\_CRAFT | CRAFT\_KEY | CRAFT\_KEY | None | No change | Not applicable | D\_CRAFT | 9 | 30 | No | Already meets the rules. |
| EDW | D\_CRAFT | CRAFT\_CD | CRAFT\_CD | None | No change | Not applicable | D\_CRAFT | 8 | 30 | No | Already meets the rules. |
| EDW | D\_CRAFT | CRAFT\_NM | CRAFT\_NM | None | No change | Not applicable | D\_CRAFT | 8 | 30 | No | Already meets the rules. |
| EDW | D\_CRAFT | CRAFT\_GRP\_CD | CRAFT\_GRP\_CD | None | No change | Not applicable | D\_CRAFT | 12 | 30 | No | Already meets the rules. |
| EDW | D\_CRAFT | COMP\_CD | WC\_CD | D-2 | October | D\_CRAFT | D\_CRAFT | 5 | 30 | Yes | Workers' compensation is WC: COMP belongs to company. Goes in October so that COMP is free before company takes COMP\_CD in February. |
| EDW | D\_CRAFT | BURDEN\_RT | BURDEN\_RT | None | No change | Not applicable | D\_CRAFT | 9 | 30 | No | Already meets the rules. |
| EDW | D\_CRAFT | ETL\_LOAD\_TS | ETL\_LOAD\_TS | None | No change | Not applicable | D\_CRAFT | 11 | 30 | No | Already meets the rules. |
| EDW | D\_CRAFT | ETL\_BATCH\_ID | ETL\_BATCH\_ID | None | No change | Not applicable | D\_CRAFT | 12 | 30 | No | Already meets the rules. |
| EDW | D\_CRAFT | SRC\_SYS\_CD | SRC\_SYS\_CD | None | No change | Not applicable | D\_CRAFT | 10 | 30 | No | Already meets the rules. |
| EDW | D\_CUST | CUST\_KEY | CUST\_KEY | None | No change | Not applicable | D\_CUST | 8 | 28 | No | Already meets the rules. |
| EDW | D\_CUST | CUST\_NO | CUST\_NO | None | No change | Not applicable | D\_CUST | 7 | 28 | No | Already meets the rules. |
| EDW | D\_CUST | CUST\_NM | CUST\_NM | None | No change | Not applicable | D\_CUST | 7 | 28 | No | Already meets the rules. |
| EDW | D\_CUST | BILL\_ADDR\_TXT | BILL\_ADDR\_TXT | None | No change | Not applicable | D\_CUST | 13 | 28 | No | Already meets the rules. |
| EDW | D\_CUST | CITY\_NM | CITY\_NM | None | No change | Not applicable | D\_CUST | 7 | 28 | No | Already meets the rules. |
| EDW | D\_CUST | ST\_CD | STATE\_CD | D-2 | February | D\_CUST | D\_CUST | 8 | 28 | Yes | State is STATE: ST belongs to straight time. |
| EDW | D\_CUST | POSTAL\_CD | POSTAL\_CD | None | No change | Not applicable | D\_CUST | 9 | 28 | No | A long list, but a closed one kept by the postal service. CD stays. |
| EDW | D\_CUST | PMT\_TERMS\_CD | PMT\_TERMS\_CD | None | No change | Not applicable | D\_CUST | 12 | 28 | No | Already meets the rules. |
| EDW | D\_CUST | CREDIT\_LIMIT\_AMT | CREDIT\_LIMIT\_AMT | None | No change | Not applicable | D\_CUST | 16 | 28 | No | Already meets the rules. |

… (640 more rows in the original file)

**Sheet: Requests**

| No. | Received | From | Request | Reason given | Ruling | Reason for the ruling |
|---|---|---|---|---|---|---|
| SR-061 | 2026-05-11 | George Bell | Let \_PCT columns hold 0 to 1 instead of 0 to 100. | Excel shows 0.1 as 10% once you format it. Nobody in project controls thinks in 0 to 100. | Refused | D-4 keeps the class words as they are: PCT is a share per hundred, RT is a share stated as a fraction of one. A column that holds 0 to 1 ends in RT, and Excel will still show it as a percent. |
| SR-062 | 2026-05-19 | Wanda Wong | Make LoadGen name foreign keys {child}\_{parent}\_FK as v2.3 section 6.2 says. It has never done so. | The numbers tell you nothing. The standard is the standard. | Refused | LoadGen is right and section 6.2 is changed to match it: {table}\_FK{nn}. Child and parent names together can pass 30 characters, and they repeat where one table points twice to the same parent: F\_CRAFT\_LABOR\_HRS has three keys to D\_EMP. |
| SR-063 | 2026-06-02 | Kwame Kelly | Allow quoted column names with spaces and mixed case ("Straight Time Hours") on the facts Power BI reads. | Users see the raw names in the field list and ask what they mean. | Refused | Rule 4.1 bars quoted names, and a name with spaces would have to be quoted in every query, view and mapping. Give the column a display name in the Power BI model; the comments required under SR-064 will say what it means. |
| SR-064 | 2026-06-04 | Kwame Kelly | Require a column comment on every new column before it can be deployed. | 321 blank comments in EDW on the last count. I spend my week answering what things mean. | Granted | Now rule 4.7: no new column is deployed without a comment, from 31 August 2026, and the SSI columns count as new. The count is right, 321 live EDW columns have none; this ruling does not fill those in. |
| SR-065 | 2026-06-16 | George Bell | Allow year-end copies named F\_JOB\_COST\_2026, F\_JOB\_COST\_2027 and so on. | Auditors want a year they can point at. We did it for WIP in 2022. | Refused | Rule 4.2 allows no year in a name. F\_JOB\_COST carries PER\_KEY, so the auditors can point at FISCAL\_YR\_NO in the period dimension; if they need a frozen copy, export it and file it outside the warehouse. |
| SR-066 | 2026-06-30 | Julie Adams | Keep DT for double time in F\_PAYROLL only. The payroll screens all say DT. | Payroll staff have read it that way for twenty years. | Refused | D-4 gives DT to date and lets no other word use it, and D-2 gives a word one form in every table. Double time is DBL in F\_PAYROLL as elsewhere; screens and reports may go on showing DT. |
| SR-067 | 2026-07-08 | Julie Adams | No change of any kind to F\_PAYROLL between 15 December and 31 January. | W-2s and year-end close. | Granted | Now rule 8.4, and it costs nothing: both windows, 24-25 October and 20-21 February, fall outside 15 December to 31 January. It covers EDW.F\_PAYROLL. |
| SR-068 | 2026-07-20 | Duane Barnes | Bring the SSI tables over with their present names, in quotes, so "FactTimecard"."DTHours" still works. | We have about 140 reports that use the old names. | Refused | D-9 names SSI tables to v3.0 from the first load, and rule 4.1 bars quoted names. The Columns tab gives the new name for every old one the 140 reports use; note that DTHours and OTHours are multiplied hours, and their new names say so. |
| SR-069 | 2026-07-21 | Christian Gilbert | Put SSI\_ in front of every column that comes from SSI. | So nobody mixes them up with ours. | Refused | D-1 gives a thing the same column name in every table, ours or SSI's. The schema EDW\_SSI and the column SRC\_SYS\_CD already say where a row came from. |
| SR-070 | 2026-07-28 | Wanda Wong | Raise the name length limit from 30 to 128 and drop the abbreviation list for new tables. | We moved to 19c in March and 19c allows 128. I made a 62-character column in DWDEV last week and it went in without a murmur. See my mail of 28 July. | Refused | DWPRD runs with COMPATIBLE at 12.1.0.2.0, and a name over 30 bytes needs 12.2 or higher; the test passed because DWDEV is at 19.0.0. The setting stays until March 2027 at the earliest. The word list applies to every table, new ones too (D-2). |
| SR-071 | 2026-08-05 | Justin Evans | For the outside readers, keep the old column names alive with synonyms instead of building views. | Fewer objects to look after. | Refused | A synonym gives another name to a table, not to its columns, so the old column names would still be gone. The old names are kept by views; the two private synonyms we already own are pointed at what each reader should see (section 9). |
