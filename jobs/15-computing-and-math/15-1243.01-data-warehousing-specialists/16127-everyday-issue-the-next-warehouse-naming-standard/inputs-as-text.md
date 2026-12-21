# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DW\_Abbreviations\_v2.3.xlsx

[Open the file](inputs/DW_Abbreviations_v2.3.xlsx) · Excel workbook, 13 KB

**Sheet: About**

| Approved abbreviations for the data warehouse, v2.3 |   |   |
|---|---|---|
| Effective February 16, 2026. Goes with DW\_Naming\_Standard\_v2.3.docx. Steward: Wei Hill |   |   |
| Rules are in section 9 of the standard. Basis: Rule = made by 9.5, Trade = the trade's own short form. |   |   |
| Version | Effective | Change |
| 1.0 | 2019-04-15 | First list |
| 1.1 | 2020-02-10 | Payment, GL and claims terms. Postal added. CR-004, CR-006 to CR-009 |
| 2.0 | 2021-03-01 | Do not use tab added. flag and nbr replace ind and no. New terms for TMS feeds and snapshots. CR-011 to CR-026 |
| 2.1 | 2021-06-07 | New terms. CR-027 to CR-038 |
| 2.2 | 2022-07-18 | Benchmark, customs, forecast. CR-039 to CR-049 |
| 2.3 | 2026-02-16 | No changes to the lists. Renumbered to match the standard |

**Sheet: Abbreviations**

| Term | Abbreviation | Basis | Since |
|---|---|---|---|
| accessorial | accsl | Rule | 1.0 |
| account | acct | Trade | 1.0 |
| accounting | acctg | Rule | 2.1 |
| accrual | accrl | Rule | 1.1 |
| actual | actl | Rule | 1.0 |
| address | addr | Trade | 1.0 |
| adjustment | adj | Trade | 1.0 |
| agreement | agrmt | Rule | 1.0 |
| allocation | alloc | Rule | 1.1 |
| allowance | alwnc | Rule | 1.0 |
| amendment | amnd | Rule | 2.0 |
| application | appl | Rule | 2.0 |
| approval | aprvl | Rule | 1.0 |
| approved | aprvd | Rule | 1.0 |
| arrival | arvl | Rule | 1.0 |
| auditor | audtr | Rule | 1.0 |
| authorization | auth | Trade | 1.0 |
| automated clearing house | ach | Trade | 1.1 |
| average | avg | Trade | 1.0 |
| balance | bal | Trade | 1.1 |
| benchmark | bnmk | Rule | 2.2 |
| bill of lading | bol | Trade | 1.0 |
| billed | bld | Rule | 1.0 |
| broker | brkr | Rule | 1.0 |
| business | bus | Rule | 1.0 |
| calculated | calc | Rule | 1.0 |
| calendar | cal | Rule | 1.0 |
| cancelled | cncld | Rule | 1.1 |
| capacity | cpcty | Rule | 2.0 |
| carrier | carr | Rule | 1.0 |
| category | ctgry | Rule | 1.0 |
| center | ctr | Trade | 1.0 |
| charge | chrg | Rule | 1.0 |
| client | clnt | Rule | 1.0 |
| collect (freight terms) | coll | Rule | 1.0 |
| commission | comm | Rule | 1.1 |
| commodity | cmdty | Rule | 1.0 |
| company | co | Trade | 1.0 |
| contact | cntct | Rule | 1.0 |
| container | cntr | Rule | 2.0 |
| contingency | cntng | Rule | 1.1 |
| control | ctrl | Rule | 1.0 |
| country | ctry | Rule | 1.0 |
| credit | cr | Trade | 1.1 |
| current | curr | Rule | 1.0 |
| customs | cstms | Rule | 2.2 |
| daily | dly | Trade | 1.0 |
| debit | dr | Trade | 1.1 |
| deduction | ded | Trade | 1.1 |
| delivery | dlvry | Rule | 1.0 |
| department | dept | Trade | 1.0 |
| destination | dest | Rule | 1.0 |
| detail | dtl | Rule | 1.0 |
| difference | diff | Rule | 1.0 |
| discount | dscnt | Rule | 1.0 |
| distribution | dstrb | Rule | 2.1 |
| division | div | Trade | 1.0 |
| document | doc | Rule | 1.0 |
| duplicate | dup | Rule | 1.0 |

… (108 more rows in the original file)

**Sheet: Class words**

| Class word | Stands for | Meaning | Data type |
|---|---|---|---|
| amt | Amount | Money | decimal(12,2) |
| cd | Code | A value from a fixed list | varchar(10) |
| cnt | Count | A whole number of things | int |
| desc | Description | Text that explains a code or a name | varchar(255) |
| dist | Distance | Miles | decimal(8,1) |
| dt | Date | A calendar date with no time | date |
| dtm | Date and time | A date with a time of day | datetime2(0) |
| flag | Flag | Yes or no, stored as Y or N | char(1) |
| id | Identifier | The source system's own key for a person, place or thing | varchar(30) |
| key | Surrogate key | A key the warehouse assigns. Integer, no meaning | int (bigint in facts) |
| name | Name | What a person, place or thing is called | varchar(100) |
| nbr | Number | A number used as a label, such as an invoice or PRO number | varchar(30) |
| pct | Percent | Stored as 12.5 for 12.5 percent | decimal(7,4) |
| qty | Quantity | A measured or billed quantity that may have decimals | decimal(12,3) |
| rate | Rate | A price or factor applied to something else | decimal(12,6) |
| txt | Text | Free text, addresses, comments | varchar(1000) |
| wt | Weight | Weight | decimal(10,2) |

**Sheet: Do not use**

| Do not use | Use | Abbreviation | Why |
|---|---|---|---|
| bill (freight bill) | invoice | inv | Old freight bill tables said bill. EDI 210 and the clients say invoice. |
| contract | agreement | agrmt | Rate agreements only. Nothing else in the warehouse is a contract. |
| customer | client | clnt | A shipper we audit for is a client. Customer gets read as the client's own customer. |
| haulier, trucker | carrier | carr |   |
| rebill | revised | rvsd |   |
| stop-off | stop | (spell out) |   |
| vendor | carrier | carr | Finance says vendor in AP. The warehouse says carrier. |
| zip | postal | pstl | Canadian lanes since 2020. |

## DW\_Naming\_Standard\_v2.3.docx

[Open the file](inputs/DW_Naming_Standard_v2.3.docx) · Word document, 44 KB

| **Document control** |                                                         |
|----------------------|---------------------------------------------------------|
| Issued by            | Tower Drive Freight Audit, Inc., Green Bay, Wisconsin   |
| Document             | DW_Naming_Standard_v2.3.docx                            |
| Version              | 2.3                                                     |
| Effective            | February 16, 2026                                       |
| Replaces             | 2.2, July 18, 2022                                      |
| Owner                | Wei Hill, data warehouse specialist (standards steward) |
| Goes with            | DW_Abbreviations_v2.3.xlsx                              |
| Applies to           | TDDW on SQL Server 2022, all schemas                    |

| **Role**    | **Name**                                    | **Date**   |
|-------------|---------------------------------------------|------------|
| Prepared by | Wei Hill                                    | 02/13/2026 |
| Approved by | Denise Rodriguez, director of data services | 02/16/2026 |

#### 1. Purpose and scope

**1.1** This standard says how to name the databases, schemas, tables, views, columns, keys, indexes and load jobs in the Tower Drive warehouse (TDDW). Anyone who builds in the warehouse follows it, employees and contractors alike.

**1.2** It covers the dw, ref and mart schemas in full. For staging it covers the schema names only. Staging tables and columns keep the names the source gave them.

#### 2. How the standard is kept

**2.1** The standards steward owns this document, the abbreviation workbook and the change request log.

**2.2** Anyone may ask for a change. Requests go in the log and get the next CR number.

**2.3** The steward decides requests for abbreviations, using section 9. Requests that add or change a rule go to the design review, and the steward writes up what it decides.

**2.4** Every request gets one of five answers: Approved, Approved with change, Declined, Deferred, or Already covered. The log also gives a short reason the requester can understand, who decided, the date, and where the change went in the standard or the workbook.

**2.5** A release takes the next minor number (2.1 to 2.2) when it only adds to or clarifies the one before. It takes the next whole number (1.1 to 2.0) when something built correctly under the old release would no longer meet the new one.

**2.6** A release is three files: this document, the abbreviation workbook and the closed request log. The document and the workbook carry the same version number and effective date, even if one of them hardly changed. Both have a revision history that names the CR behind each change.

**2.7** A new release does not force renames. Tables, views and columns already in the warehouse that don't meet it keep their names and are listed in Appendix B, one line each, with the reason and the release that put them there. An entry comes off when the object is renamed or dropped. Nothing new may copy a name from Appendix B.

#### 3. Layers and subject areas

##### 3.1 Schemas

| **Schema**        | **Holds**                                        | **Named**                |
|-------------------|--------------------------------------------------|--------------------------|
| stg\_\<source\>   | Data as it arrived                               | stg_edi, stg_tms, stg_ap |
| dw                | Dimensions, facts and bridges                    | dw                       |
| ref               | Small code tables                                | ref                      |
| mart\_\<subject\> | Views for reporting, one schema per subject area | mart_frt, mart_aud       |

##### 3.2 Subject area codes

Three letters each. The code appears in fact table names, in mart schema names and in job names.

| **Code** | **Subject area**       | **Covers**                                                                   |
|----------|------------------------|------------------------------------------------------------------------------|
| frt      | Freight billing        | Truckload, LTL and ocean invoices from carriers, with lines and accessorials |
| shp      | Shipments              | Loads, stops and status events from client TMS feeds and EDI 214             |
| aud      | Audit                  | Audit results, exceptions and carrier scorecards                             |
| pay      | Payment                | Payments to carriers and what each one covered                               |
| clm      | Claims                 | Loss and damage claims                                                       |
| gla      | GL coding and accruals | Cost allocation to client ledgers, monthly freight accruals                  |

#### 4. Rules for every name

- Lowercase letters, digits and underscores only. Start with a letter.

- Put an underscore between words. No double underscores.

- 30 characters at most for any table, view or column name. This dates from the Oracle server.

- Singular, not plural: fact_frt_inv, not fact_frt_invs.

- No version numbers, dates, people's names or words like new, old, copy or test.

- Never use a T-SQL reserved word by itself as a name.

- Use the approved abbreviation when the word has one. Spell the word out when it doesn't.

#### 5. Tables, views, keys and jobs

| **Object**           | **Pattern**                            | **Example**               |
|----------------------|----------------------------------------|---------------------------|
| Dimension            | dim\_\<noun\>                          | dim_carr                  |
| Fact                 | fact\_\<subject\>\_\<noun\>            | fact_frt_inv              |
| Monthly summary fact | fact\_\<subject\>\_\<noun\>\_mth       | fact_gla_accrl_mth        |
| Bridge               | brdg\_\<noun\>\_\<noun\>               | brdg_clnt_carr            |
| Code table           | ref\_\<noun\>                          | ref_inv_stat              |
| Reporting view       | vw\_\<noun\>                           | vw_pmt_register           |
| Primary key          | pk\_\<table\>                          | pk_fact_frt_inv           |
| Foreign key          | fk\_\<table\>\_\<column\>              | fk_fact_frt_inv_carr_key  |
| Index                | ix\_\<table\>\_\<column\>              | ix_fact_frt_inv_pro_nbr   |
| Unique index         | ux\_\<table\>\_\<column\>              | ux_dim_carr_scac_cd       |
| Load job             | job\_\<subject\>\_\<target\>\_\<step\> | job_frt_fact_frt_inv_load |

**5.1** Dimensions shared by two or more subject areas take no subject area code (dim_carr, dim_clnt). A dimension that only one subject area will ever use takes the code after the prefix: dim\_\<subject\>\_\<noun\>.

**5.2** The job step is pull (source to stg), load (stg to dw) or build (mart).

**5.3** When a key or index name would run past 128 characters, shorten the column part. The 30-character limit does not apply to keys, indexes or jobs.

#### 6. Column names

**6.1** A column name is built in this order: qualifier, noun, class word. The qualifier is optional and there can be more than one. The class word is always last and always there.

**6.2** The qualifier says which one: orig and dest, plnd and actl, bld and aprvd.

**6.3** A column means the same thing and has the same name everywhere it appears.

| **Meaning**                   | **Name**       | **How it breaks down**                     |
|-------------------------------|----------------|--------------------------------------------|
| Billed weight                 | bld_wt         | qualifier bld, class word wt               |
| Actual delivery date and time | actl_dlvry_dtm | qualifier actl, noun dlvry, class word dtm |
| Approved amount               | aprvd_amt      | qualifier aprvd, class word amt            |
| Carrier status code           | carr_stat_cd   | nouns carr and stat, class word cd         |
| Duplicate flag                | dup_flag       | noun dup, class word flag                  |

#### 7. Class words

The class word tells the reader what kind of value is in the column and sets its data type. Use only these. The same list is on the Class words tab of the abbreviation workbook.

| **Class word** | **Stands for** | **Meaning**                                                | **Data type**         |
|----------------|----------------|------------------------------------------------------------|-----------------------|
| amt            | Amount         | Money                                                      | decimal(12,2)         |
| cd             | Code           | A value from a fixed list                                  | varchar(10)           |
| cnt            | Count          | A whole number of things                                   | int                   |
| desc           | Description    | Text that explains a code or a name                        | varchar(255)          |
| dist           | Distance       | Miles                                                      | decimal(8,1)          |
| dt             | Date           | A calendar date with no time                               | date                  |
| dtm            | Date and time  | A date with a time of day                                  | datetime2(0)          |
| flag           | Flag           | Yes or no, stored as Y or N                                | char(1)               |
| id             | Identifier     | The source system's own key for a person, place or thing   | varchar(30)           |
| key            | Surrogate key  | A key the warehouse assigns. Integer, no meaning           | int (bigint in facts) |
| name           | Name           | What a person, place or thing is called                    | varchar(100)          |
| nbr            | Number         | A number used as a label, such as an invoice or PRO number | varchar(30)           |
| pct            | Percent        | Stored as 12.5 for 12.5 percent                            | decimal(7,4)          |
| qty            | Quantity       | A measured or billed quantity that may have decimals       | decimal(12,3)         |
| rate           | Rate           | A price or factor applied to something else                | decimal(12,6)         |
| txt            | Text           | Free text, addresses, comments                             | varchar(1000)         |
| wt             | Weight         | Weight                                                     | decimal(10,2)         |

#### 8. Keys, dates and history

**8.1** A table's surrogate key is the table name without its prefix or any period ending, plus key: frt_inv_key in fact_frt_inv. Facts use bigint and dimensions use int.

**8.2** A foreign key column has the same name as the key it points to. When a table points to the same dimension twice, put a qualifier in front: orig_clnt_loc_key, dest_clnt_loc_key.

**8.3** Keys to the date dimension are integers in the form yyyymmdd and are named for the date they hold: inv_date_key, pmt_date_key.

**8.4** Use dt for a date and dtm for a date and time. Don't store dates as text.

**8.5** Dimensions that keep history (type 2) carry effective dates and a flag for the current row.

**8.6** Every table in dw and ref ends with four audit columns: etl_batch_id, etl_load_dtm, etl_upd_dtm and src_sys_cd. Views leave them out.

#### 9. Abbreviations

**9.1** Only abbreviations in the workbook may be used. A listed abbreviation must be used, so the same word is never spelled two ways.

**9.2** A word of five letters or fewer is spelled out, unless the freight or accounting trade has a customary short form that people would expect to see (pmt is expected, stp for stop is not).

**9.3** An abbreviation is two to five lowercase letters and starts with the same letter as the word.

**9.4** One word, one abbreviation. One abbreviation, one word. This holds across the abbreviation list, the class words, the subject area codes and the prefixes in section 5. A subject area code may match the abbreviation for the same word (frt for freight).

**9.5** When the trade has its own short form, use it (bol, scac, cwt). Otherwise keep the first letter, drop the vowels, then drop letters until it is five or fewer and can still be read.

**9.6** A term of several words gets its own abbreviation only when the trade calls it by its initials (bol, nmfc). Build any other term from its single words.

**9.7** Sometimes an abbreviation is already in warehouse columns but was never put on the list. When two forms are in use, the one found in more columns goes on the list. Columns with the other form go in Appendix B.

**9.8** When two words mean the same thing here, one is approved. The other goes on the Do not use tab and points to the approved one.

#### 10. Revision history

| **Version** | **Effective** | **Change**                                                                                                             | **By**      |
|-------------|---------------|------------------------------------------------------------------------------------------------------------------------|-------------|
| 1.0         | 04/15/2019    | First issue, with the new warehouse                                                                                    | Joseph Rose |
| 1.1         | 02/10/2020    | Payment and GL terms added. Postal added for Canadian lanes. CR-004, CR-006 to CR-009                                  | Joseph Rose |
| 2.0         | 03/01/2021    | flag and nbr replace ind and no. Client replaces customer. Invoice replaces bill. Appendix B started. CR-011 to CR-026 | Joseph Rose |
| 2.1         | 06/07/2021    | Abbreviations added. Bridge table pattern added. CR-027 to CR-038                                                      | Wei Hill    |
| 2.2         | 07/18/2022    | Benchmark, customs and forecast added. Dimension rule for a single subject area added (5.1). CR-039 to CR-049          | Wei Hill    |
| 2.3         | 02/16/2026    | Checklist added (Appendix A). Server note changed to SQL Server 2022. No names changed. CR-050 to CR-057               | Wei Hill    |

#### Appendix A. Checklist before you create anything

☐ Right schema for the layer, and the right subject area code

☐ Table prefix matches the kind of table. Monthly summaries end in mth

☐ 30 characters or fewer, lowercase, singular

☐ Every word is either on the abbreviation list or spelled out

☐ Every column ends in a class word from section 7, with the data type shown there

☐ dt for dates, dtm for dates with times

☐ Surrogate key named for its table

☐ History columns on type 2 dimensions

☐ Four audit columns at the end of each dw and ref table

☐ No name copied from Appendix B

#### Appendix B. Existing objects that keep their old names

See 2.7. Don't copy these.

| **Schema and object** | **Column**    | **Reason**                                            | **Since** |
|-----------------------|---------------|-------------------------------------------------------|-----------|
| dw.dim_clnt           | cust_ref_no   | Says customer. Ends in no, not nbr                    | 2.0       |
| dw.dim_carr           | smartway_ind  | Ends in ind, not flag                                 | 2.0       |
| dw.fact_shp_load      | hazmat_ind    | Ends in ind, not flag                                 | 2.0       |
| dw.fact_shp_load      | temp_ctrl_ind | Ends in ind, not flag                                 | 2.0       |
| dw.fact_shp_load      | gross_wt_kg   | Unit follows the class word                           | 2.0       |
| dw.fact_clm_claim     | carr_claim_no | Ends in no, not nbr                                   | 2.0       |
| dw.fact_frt_bill_old  | (table)       | Says bill. Suffix old. Kept for 2017 and 2018 history | 2.0       |
| dw.fact_frt_bill_old  | cust_no       | Says customer. Ends in no, not nbr                    | 2.0       |
| mart_shp.vw_tndr_perf | hazmat_ind    | Ends in ind, not flag                                 | 2.0       |

## Design\_Review\_Notes\_2026-09-30.docx

[Open the file](inputs/Design_Review_Notes_2026-09-30.docx) · Word document, 38 KB

#### Design review notes

Wednesday, September 30, 2026, 1:00 to 2:20, small conference room  
Here: Denise Rodriguez, Wei Hill, Joseph Rose, Zachary Burns, Rachel Crawford, Yuki Rogers (notes). By phone: Lorraine Graham. Out: Olivia Jacobs.  
We went through the open rule requests in the log. Abbreviation requests are Wei's call and were not discussed, except where noted.

##### CR-058 Which clock are datetimes on (Yuki)

- Every new datetime column says which clock it is on, right before dtm: utc or local. utc is our servers and mailboxes. local is the wall clock where the thing happened, so a dock, a stop or a terminal.

- local is spelled out. LCL already means something else in freight.

- utc goes on the abbreviation list as a trade form.

- etl_load_dtm and etl_upd_dtm keep their names everywhere. The standard should just say they are UTC.

- No renames. Existing datetime columns without utc or local go in Appendix B, views included.

##### CR-059 is\_ in front of flags (Lorraine)

- No. Every flag we have ends in flag and the class word always goes last. Lorraine is fine with it.

##### CR-060 Canadian dollars (Rachel)

- A plain amt column is always US dollars.

- If we also keep the amount in the currency on the invoice, that column gets txn right before amt, like aprvd_txn_amt.

- A table with any txn amount must also carry txn_crncy_cd (three-letter ISO code) and exch_rate (invoice currency to USD).

- The two cad_amt columns we already have stay and go in Appendix B.

##### CR-062 Columnstore indexes (Joseph)

- Yes. cci\_\<table\>. One per table so no column name needed.

##### CR-064 Type 2 columns (Yuki)

- Spell out the three names: eff_start_dt, eff_end_dt, curr_flag. Same as dim_clnt and dim_carr now.

- The open row gets eff_end_dt 9999-12-31, never null.

- dim_rate_agrmt was built its own way (eff_dt, end_dt, active_flag). It stays. Those three go in Appendix B. active_flag is still fine on a dimension with no history, where it just means in use.

##### CR-065 How often a job runs (Joseph)

- Job names get one more piece at the end: dly, wkly, mthly, or adhoc for run by hand.

- Joseph will rename the jobs we have by year end. Appendix B doesn't list jobs, so nothing to do there.

##### CR-068 Monthly tables (Yuki)

- Periodic snapshots end in snap plus the period, same words as the jobs: \_snap_dly, \_snap_wkly, \_snap_mthly. This replaces the mth ending.

- The two mth tables stay and go in Appendix B as tables. Their columns don't need lines for this.

##### CR-069 Plain English names in the mart views (Lorraine)

- Not yet. It depends on whether we build a Power BI semantic model, and Denise won't know before the 2027 budget is set. Back on the agenda for January.

##### CR-070 Bank details (Rachel)

- Full account and routing numbers stop at staging. They never go in dw, ref or a mart.

- The last four digits are allowed and the column ends in last4_nbr, like bank_acct_last4_nbr. Those are fine as they are.

##### CR-072 Parcel subject area (Zachary)

- Code is pcl, name is Parcel. Covers parcel carrier invoices, packages, charges and refunds. Everything else about it follows the rules we have.

##### CR-074 Name length (Zachary)

- Up from 30 to 40 for tables, views and columns. Oracle has been gone since 2022. Take the Oracle remark out.

##### CR-075 Package size and weight units (Zachary)

- One new class word, msr, for a linear measurement. Always inches, decimal(7,2). Length, width and height are nouns in front of it.

- Weight is always pounds and distance is always miles. Convert on the way in. The unit never goes in the column name.

##### CR-076 Parcel names worked out ahead (Zachary)

- Yes. New Appendix C in the standard, from the Parcel names tab of the log. Lars starts November 2 and will have the standard and not much else, so the names should be done for him. Give the data type too.

##### CR-077 Subject code in view names (Joseph)

- No. The mart schema already has it. Not a change, just say so in section 5.

##### Housekeeping

- fact_frt_bill_old was dropped August 21. Archived to file first (Joseph).

- Joseph will export the column catalog for Wei on October 9.

- Next review: Wednesday, December 16.

## Standards\_Change\_Requests\_2026Q3.xlsx

[Open the file](inputs/Standards_Change_Requests_2026Q3.xlsx) · Excel workbook, 12 KB

**Sheet: Requests**

| CR | Received | From | Kind | Request | Why | Answer | Reason | Decided by | Decided on | Where it went |
|---|---|---|---|---|---|---|---|---|---|---|
| CR-058 | 2026-07-06 | Yuki Rogers | Rule | Say what clock a datetime column is on | An EDI 214 delivery time is local to the dock and the received time is our server. Both are just \_dtm. Two clients have already asked why loads look like they delivered before they arrived. |   |   |   |   |   |
| CR-059 | 2026-07-09 | Lorraine Graham | Rule | Let flags start with is\_, like is\_duplicate | Reads better in reports. |   |   |   |   |   |
| CR-060 | 2026-07-14 | Rachel Crawford | Rule | Rule for amounts in Canadian dollars | Three clients now have Canadian carriers. Nothing says whether an amt column is USD or CAD. |   |   |   |   |   |
| CR-061 | 2026-07-21 | Olivia Jacobs | Abbreviation | Add overcharge = ovchg and undercharge = undchg | Audit wants both as amounts next year. |   |   |   |   |   |
| CR-062 | 2026-07-22 | Joseph Rose | Rule | Add a prefix for columnstore indexes | Section 5 only has ix and ux. I've been using cci\_ plus the table name. |   |   |   |   |   |
| CR-063 | 2026-07-30 | Lorraine Graham | Abbreviation | Add customer = cust | Clients call themselves customers and I keep typing it. |   |   |   |   |   |
| CR-064 | 2026-08-04 | Yuki Rogers | Rule | Name the type 2 columns | 8.5 says effective dates and a flag but not what to call them. dim\_rate\_agrmt doesn't match the other two. |   |   |   |   |   |
| CR-065 | 2026-08-11 | Joseph Rose | Rule | Put how often it runs in the job name | I have to open the job to find out if it's daily or monthly. |   |   |   |   |   |
| CR-066 | 2026-08-12 | Olivia Jacobs | Abbreviation | Put consignee on the list | It's in the warehouse already but not on the list, and I've seen it two ways. Either is fine with me. |   |   |   |   |   |
| CR-067 | 2026-08-12 | Olivia Jacobs | Abbreviation | Put detention and tender on the list | Same problem as consignee. |   |   |   |   |   |
| CR-068 | 2026-08-20 | Yuki Rogers | Rule | Change the ending for monthly tables | \_mth only covers monthly and you can't tell it's a snapshot. Weekly ones are coming. |   |   |   |   |   |
| CR-069 | 2026-08-27 | Lorraine Graham | Rule | Plain English column names in the mart views | Clients see vw columns in Power BI. I rename them by hand every time. |   |   |   |   |   |
| CR-070 | 2026-09-02 | Rachel Crawford | Rule | Rule for carrier bank account numbers | The bank asked how we keep them out of reporting. Nothing in the standard says. |   |   |   |   |   |
| CR-071 | 2026-09-08 | Rachel Crawford | Abbreviation | Add currency = curr and exchange = exch | Goes with CR-060. |   |   |   |   |   |
| CR-072 | 2026-09-14 | Zachary Burns | Rule | New subject area for parcel, code pcl | Parcel audit goes live in January. Build starts November 2. |   |   |   |   |   |
| CR-073 | 2026-09-14 | Zachary Burns | Abbreviation | Add the parcel terms on the Parcel terms tab | 40 words out of the carrier invoice files. Some may be on the list already, I didn't check them all. |   |   |   |   |   |
| CR-074 | 2026-09-15 | Zachary Burns | Rule | Raise the 30-character limit | Parcel surcharge names will hit it. |   |   |   |   |   |
| CR-075 | 2026-09-16 | Zachary Burns | Rule | Class word for package length, width and height. Also say what unit wt is in | Carriers send inches and pounds. One Canadian carrier sends kilos. |   |   |   |   |   |
| CR-076 | 2026-09-22 | Zachary Burns | Rule | Work out the main parcel names in the standard | See the Parcel names tab. Lars George is doing the build and he's new to us. |   |   |   |   |   |
| CR-077 | 2026-09-25 | Joseph Rose | Rule | Does a view name carry the subject area code? | Section 5 says vw\_&lt;noun&gt;. Zachary read it one way and I read it the other. |   |   |   |   |   |

**Sheet: Parcel terms**

| CR | Term | What it is | Zachary's abbreviation | Zachary's note | Answer | Approved form | Reason |
|---|---|---|---|---|---|---|---|
| CR-073 | additional handling surcharge | Carrier fee for heavy, long or odd-shaped packages | ahs | Carriers use AHS |   |   |   |
| CR-073 | address correction | Fee when the carrier fixes a bad address | adcor | Just something I made up |   |   |   |
| CR-073 | commercial | Delivery to a business address | comm |   |   |   |   |
| CR-073 | consolidation | Several packages billed as one shipment | consl |   |   |   |   |
| CR-073 | declared | As in declared value | decl |   |   |   |   |
| CR-073 | delivery |   | dlv |   |   |   |   |
| CR-073 | delivery area surcharge | Fee for remote ZIP codes | das | Carriers use DAS |   |   |   |
| CR-073 | dimensional | As in dimensional weight | dim | What everybody calls it |   |   |   |
| CR-073 | discount |   | disc |   |   |   |   |
| CR-073 | domestic |   | dom |   |   |   |   |
| CR-073 | eligible |   | elig |   |   |   |   |
| CR-073 | express | Air service levels | exp |   |   |   |   |
| CR-073 | ground |   | grnd |   |   |   |   |
| CR-073 | guaranteed service refund | Money back when a package is late | gsr | Carriers use GSR |   |   |   |
| CR-073 | height |   | hgt |   |   |   |   |
| CR-073 | hundredweight | Multi-package rate by the hundred pounds | cwt |   |   |   |   |
| CR-073 | incentive | The carriers' word for a discount tier | incnt |   |   |   |   |
| CR-073 | international |   | intl |   |   |   |   |
| CR-073 | label |   | lbl |   |   |   |   |
| CR-073 | large package surcharge |   | lps | Carriers use LPS |   |   |   |
| CR-073 | length |   | len |   |   |   |   |
| CR-073 | manifest | End of day list the shipper sends the carrier | mnfst |   |   |   |   |
| CR-073 | minimum |   | min |   |   |   |   |
| CR-073 | oversize |   | ovsz |   |   |   |   |
| CR-073 | package | One box, one tracking number | pkg |   |   |   |   |
| CR-073 | parcel |   | pcl | Same as the subject area code, CR-072 |   |   |   |
| CR-073 | peak | Holiday season surcharges | pk |   |   |   |   |
| CR-073 | pickup |   | pu |   |   |   |   |
| CR-073 | published | List price before our client's discount | publ |   |   |   |   |
| CR-073 | refund |   | rfnd |   |   |   |   |
| CR-073 | residential |   | resi | Carriers and clients both say resi |   |   |   |
| CR-073 | return | Package coming back to the shipper | rtn |   |   |   |   |
| CR-073 | saturday | Saturday delivery and pickup fees | sat |   |   |   |   |
| CR-073 | shipper |   | shpr |   |   |   |   |
| CR-073 | signature | Signature required fees | sig |   |   |   |   |
| CR-073 | surcharge |   | schg | Seen it in the fuel view |   |   |   |
| CR-073 | tracking |   | trkg |   |   |   |   |
| CR-073 | volume |   | vol |   |   |   |   |
| CR-073 | width |   | wid |   |   |   |   |
| CR-073 | zone | Rate zone, 2 to 8 and up | zn |   |   |   |   |

**Sheet: Parcel names**

| CR | Kind | In table | What it is | Notes |
|---|---|---|---|---|
| CR-076 | Table |   | Parcel invoice fact | One row per carrier invoice |
| CR-076 | Table |   | Parcel package fact | One row per tracking number |
| CR-076 | Table |   | Parcel charge fact | One row per charge on a tracking number |
| CR-076 | Table |   | Parcel service dimension | Ground, express and so on. Nothing but parcel will use it |
| CR-076 | Table |   | Monthly snapshot of package volume | One row per client, carrier and zone at month end |
| CR-076 | Column | Parcel invoice fact | Invoice date key | Points to the date dimension |
| CR-076 | Column | Parcel invoice fact | Shipper account number | The client's account with the carrier |
| CR-076 | Column | Parcel invoice fact | Invoice received date and time | When the file landed on our server. UTC |
| CR-076 | Column | Parcel package fact | Surrogate key of the package row |   |
| CR-076 | Column | Parcel package fact | Tracking number |   |
| CR-076 | Column | Parcel package fact | Zone code |   |
| CR-076 | Column | Parcel package fact | Actual weight | Scale weight |
| CR-076 | Column | Parcel package fact | Dimensional weight | Length x width x height over the carrier's divisor |
| CR-076 | Column | Parcel package fact | Billed weight | The one the carrier charged on |
| CR-076 | Column | Parcel package fact | Package length | Inches |
| CR-076 | Column | Parcel package fact | Package width | Inches |
| CR-076 | Column | Parcel package fact | Package height | Inches |
| CR-076 | Column | Parcel package fact | Declared value amount | USD |
| CR-076 | Column | Parcel package fact | Residential delivery flag |   |
| CR-076 | Column | Parcel package fact | Address correction flag |   |
| CR-076 | Column | Parcel package fact | Guaranteed service refund eligible flag |   |
| CR-076 | Column | Parcel package fact | Actual pickup date and time | Carrier scan, where the pickup happened |
| CR-076 | Column | Parcel package fact | Actual delivery date and time | Carrier scan, where the delivery happened |
| CR-076 | Column | Parcel charge fact | Charge type code |   |
| CR-076 | Column | Parcel charge fact | Published charge amount | USD |
| CR-076 | Column | Parcel charge fact | Net charge amount | USD |
| CR-076 | Column | Parcel charge fact | Net charge amount in the invoice currency |   |
| CR-076 | Column | Parcel charge fact | Currency code of the invoice | USD or CAD |
| CR-076 | Column | Parcel charge fact | Exchange rate | Invoice currency to USD |

## tddw\_columns\_2026-10-09.csv

[Open the file](inputs/tddw_columns_2026-10-09.csv) · CSV table, 43 KB

| table\_schema | table\_name | object\_type | object\_create\_date | ordinal\_position | column\_name | data\_type | char\_max\_length | numeric\_precision | numeric\_scale | is\_nullable |
|---|---|---|---|---|---|---|---|---|---|---|
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 1 | clnt\_key | int |   | 10 | 0 | NO |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 2 | carr\_key | int |   | 10 | 0 | NO |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 3 | rate\_agrmt\_key | int |   | 10 | 0 | NO |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 4 | acct\_nbr | varchar | 30 |   |   | YES |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 5 | prim\_carr\_flag | char | 1 |   |   | YES |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 6 | alloc\_pct | decimal |   | 7 | 4 | YES |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 7 | etl\_batch\_id | varchar | 30 |   |   | NO |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 8 | etl\_load\_dtm | datetime2 |   |   |   | NO |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 9 | etl\_upd\_dtm | datetime2 |   |   |   | YES |
| dw | brdg\_clnt\_carr | BASE TABLE | 2021-06-07 | 10 | src\_sys\_cd | varchar | 10 |   |   | NO |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 1 | accsl\_key | int |   | 10 | 0 | NO |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 2 | accsl\_cd | varchar | 10 |   |   | YES |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 3 | accsl\_name | varchar | 100 |   |   | YES |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 4 | accsl\_desc | varchar | 255 |   |   | YES |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 5 | accsl\_ctgry\_cd | varchar | 10 |   |   | YES |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 6 | edi\_cd | varchar | 10 |   |   | YES |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 7 | aprvl\_reqd\_flag | char | 1 |   |   | YES |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 8 | etl\_batch\_id | varchar | 30 |   |   | NO |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 9 | etl\_load\_dtm | datetime2 |   |   |   | NO |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 10 | etl\_upd\_dtm | datetime2 |   |   |   | YES |
| dw | dim\_accsl | BASE TABLE | 2019-04-15 | 11 | src\_sys\_cd | varchar | 10 |   |   | NO |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 1 | audtr\_key | int |   | 10 | 0 | NO |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 2 | empl\_id | varchar | 30 |   |   | YES |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 3 | audtr\_name | varchar | 100 |   |   | YES |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 4 | team\_name | varchar | 100 |   |   | YES |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 5 | mgr\_name | varchar | 100 |   |   | YES |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 6 | hire\_dt | date |   |   |   | YES |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 7 | active\_flag | char | 1 |   |   | NO |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 8 | etl\_batch\_id | varchar | 30 |   |   | NO |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 9 | etl\_load\_dtm | datetime2 |   |   |   | NO |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 10 | etl\_upd\_dtm | datetime2 |   |   |   | YES |
| dw | dim\_audtr | BASE TABLE | 2019-04-15 | 11 | src\_sys\_cd | varchar | 10 |   |   | NO |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 1 | carr\_key | int |   | 10 | 0 | NO |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 2 | carr\_id | varchar | 30 |   |   | NO |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 3 | scac\_cd | varchar | 10 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 4 | carr\_name | varchar | 100 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 5 | carr\_type\_cd | varchar | 10 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 6 | dot\_nbr | varchar | 30 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 7 | mc\_nbr | varchar | 30 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 8 | parent\_carr\_id | varchar | 30 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 9 | remit\_name | varchar | 100 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 10 | remit\_addr\_line\_1\_txt | varchar | 1000 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 11 | remit\_city\_name | varchar | 100 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 12 | remit\_state\_cd | varchar | 10 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 13 | remit\_pstl\_cd | varchar | 10 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 14 | remit\_ctry\_cd | varchar | 10 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 15 | pmt\_terms\_cd | varchar | 10 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 16 | pmt\_terms\_days\_cnt | int |   | 10 | 0 | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 17 | pmt\_mthd\_cd | varchar | 10 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 18 | bank\_acct\_last4\_nbr | varchar | 30 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 19 | edi\_flag | char | 1 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 20 | smartway\_ind | char | 1 |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 21 | eff\_start\_dt | date |   |   |   | NO |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 22 | eff\_end\_dt | date |   |   |   | NO |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 23 | curr\_flag | char | 1 |   |   | NO |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 24 | etl\_batch\_id | varchar | 30 |   |   | NO |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 25 | etl\_load\_dtm | datetime2 |   |   |   | NO |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 26 | etl\_upd\_dtm | datetime2 |   |   |   | YES |
| dw | dim\_carr | BASE TABLE | 2019-04-15 | 27 | src\_sys\_cd | varchar | 10 |   |   | NO |

… (582 more rows in the original file)
