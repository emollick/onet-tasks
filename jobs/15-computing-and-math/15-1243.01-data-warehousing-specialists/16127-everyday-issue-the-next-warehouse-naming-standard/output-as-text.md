# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DW\_Abbreviations\_v3.0.xlsx

[Open the file](output/DW_Abbreviations_v3.0.xlsx) · Excel workbook, 14 KB

**Sheet: About**

| Approved abbreviations for the data warehouse, v3.0 |   |   |
|---|---|---|
| Effective November 2, 2026. Goes with DW\_Naming\_Standard\_v3.0.docx. Steward: Wei Hill |   |   |
| Rules are in section 9 of the standard. Basis: Rule = made by 9.5, Trade = the trade's own short form. |   |   |
| Version | Effective | Change |
| 1.0 | 2019-04-15 | First list |
| 1.1 | 2020-02-10 | Payment, GL and claims terms. Postal added. CR-004, CR-006 to CR-009 |
| 2.0 | 2021-03-01 | Do not use tab added. flag and nbr replace ind and no. New terms for TMS feeds and snapshots. CR-011 to CR-026 |
| 2.1 | 2021-06-07 | New terms. CR-027 to CR-038 |
| 2.2 | 2022-07-18 | Benchmark, customs, forecast. CR-039 to CR-049 |
| 2.3 | 2026-02-16 | No changes to the lists. Renumbered to match the standard |
| 3.0 | 2026-11-02 | 36 terms added: utc (CR-058), overcharge and undercharge (CR-061), consignee (CR-066), detention and tender (CR-067), currency and exchange (CR-071), 28 parcel terms (CR-073). Class word msr added, with inches, pounds and miles spelled out for msr, wt and dist (CR-075). amt says US dollars … |

**Sheet: Abbreviations**

| Term | Abbreviation | Basis | Since |
|---|---|---|---|
| accessorial | accsl | Rule | 1.0 |
| account | acct | Trade | 1.0 |
| accounting | acctg | Rule | 2.1 |
| accrual | accrl | Rule | 1.1 |
| actual | actl | Rule | 1.0 |
| additional handling surcharge | ahs | Trade | 3.0 |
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
| commercial | cmrcl | Rule | 3.0 |
| commission | comm | Rule | 1.1 |
| commodity | cmdty | Rule | 1.0 |
| company | co | Trade | 1.0 |
| consignee | cnsgn | Rule | 3.0 |
| consolidation | consl | Rule | 3.0 |
| contact | cntct | Rule | 1.0 |
| container | cntr | Rule | 2.0 |
| contingency | cntng | Rule | 1.1 |
| control | ctrl | Rule | 1.0 |
| correction | crctn | Rule | 3.0 |
| country | ctry | Rule | 1.0 |
| credit | cr | Trade | 1.1 |
| currency | crncy | Rule | 3.0 |
| current | curr | Rule | 1.0 |
| customs | cstms | Rule | 2.2 |
| daily | dly | Trade | 1.0 |
| debit | dr | Trade | 1.1 |
| declared | decl | Rule | 3.0 |
| deduction | ded | Trade | 1.1 |
| delivery | dlvry | Rule | 1.0 |
| delivery area surcharge | das | Trade | 3.0 |
| department | dept | Trade | 1.0 |

… (144 more rows in the original file)

**Sheet: Class words**

| Class word | Stands for | Meaning | Data type |
|---|---|---|---|
| amt | Amount | Money, in US dollars. With txn in front, the currency on the invoice | decimal(12,2) |
| cd | Code | A value from a fixed list | varchar(10) |
| cnt | Count | A whole number of things | int |
| desc | Description | Text that explains a code or a name | varchar(255) |
| dist | Distance | Always miles | decimal(8,1) |
| dt | Date | A calendar date with no time | date |
| dtm | Date and time | A date with a time of day. The clock, utc or local, goes right before it | datetime2(0) |
| flag | Flag | Yes or no, stored as Y or N | char(1) |
| id | Identifier | The source system's own key for a person, place or thing | varchar(30) |
| key | Surrogate key | A key the warehouse assigns. Integer, no meaning | int (bigint in facts) |
| msr | Measurement | A linear measurement, always inches | decimal(7,2) |
| name | Name | What a person, place or thing is called | varchar(100) |
| nbr | Number | A number used as a label, such as an invoice or PRO number | varchar(30) |
| pct | Percent | Stored as 12.5 for 12.5 percent | decimal(7,4) |
| qty | Quantity | A measured or billed quantity that may have decimals | decimal(12,3) |
| rate | Rate | A price or factor applied to something else | decimal(12,6) |
| txt | Text | Free text, addresses, comments | varchar(1000) |
| wt | Weight | Always pounds | decimal(10,2) |

**Sheet: Do not use**

| Do not use | Use | Abbreviation | Why |
|---|---|---|---|
| bill (freight bill) | invoice | inv | Old freight bill tables said bill. EDI 210 and the clients say invoice. |
| contract | agreement | agrmt | Rate agreements only. Nothing else in the warehouse is a contract. |
| customer | client | clnt | A shipper we audit for is a client. Customer gets read as the client's own customer. |
| haulier, trucker | carrier | carr |   |
| incentive | discount | dscnt | Parcel carriers say incentive for a discount tier. The warehouse says discount. |
| rebill | revised | rvsd |   |
| stop-off | stop | (spell out) |   |
| vendor | carrier | carr | Finance says vendor in AP. The warehouse says carrier. |
| zip | postal | pstl | Canadian lanes since 2020. |

## DW\_Naming\_Standard\_v3.0.docx

[Open the file](output/DW_Naming_Standard_v3.0.docx) · Word document, 48 KB

| **Document control** |                                                         |
|----------------------|---------------------------------------------------------|
| Issued by            | Tower Drive Freight Audit, Inc., Green Bay, Wisconsin   |
| Document             | DW_Naming_Standard_v3.0.docx                            |
| Version              | 3.0                                                     |
| Effective            | November 2, 2026                                        |
| Replaces             | 2.3, February 16, 2026                                  |
| Owner                | Wei Hill, data warehouse specialist (standards steward) |
| Goes with            | DW_Abbreviations_v3.0.xlsx                              |
| Applies to           | TDDW on SQL Server 2022, all schemas                    |

| **Role**    | **Name**                                    | **Date**   |
|-------------|---------------------------------------------|------------|
| Prepared by | Wei Hill                                    | 10/16/2026 |
| Approved by | Denise Rodriguez, director of data services |            |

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

| **Schema**        | **Holds**                                        | **Named**                    |
|-------------------|--------------------------------------------------|------------------------------|
| stg\_\<source\>   | Data as it arrived                               | stg_edi, stg_tms, stg_ap     |
| dw                | Dimensions, facts and bridges                    | dw                           |
| ref               | Small code tables                                | ref                          |
| mart\_\<subject\> | Views for reporting, one schema per subject area | mart_frt, mart_aud, mart_pcl |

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
| pcl      | Parcel                 | Parcel carrier invoices, packages, charges and refunds                       |

##### 3.3 Bank account details

Full bank account and routing numbers stop at staging. They never go in dw, ref or a mart. The last four digits are allowed, and the column ends in last4_nbr: bank_acct_last4_nbr.

#### 4. Rules for every name

- Lowercase letters, digits and underscores only. Start with a letter.

- Put an underscore between words. No double underscores.

- 40 characters at most for any table, view or column name.

- Singular, not plural: fact_frt_inv, not fact_frt_invs.

- No version numbers, dates, people's names or words like new, old, copy or test.

- Never use a T-SQL reserved word by itself as a name.

- Use the approved abbreviation when the word has one. Spell the word out when it doesn't.

#### 5. Tables, views, keys and jobs

| **Object**        | **Pattern**                                      | **Example**                   |
|-------------------|--------------------------------------------------|-------------------------------|
| Dimension         | dim\_\<noun\>                                    | dim_carr                      |
| Fact              | fact\_\<subject\>\_\<noun\>                      | fact_frt_inv                  |
| Snapshot fact     | fact\_\<subject\>\_\<noun\>\_snap\_\<period\>    | fact_pcl_pkg_vol_snap_mthly   |
| Bridge            | brdg\_\<noun\>\_\<noun\>                         | brdg_clnt_carr                |
| Code table        | ref\_\<noun\>                                    | ref_inv_stat                  |
| Reporting view    | vw\_\<noun\>                                     | vw_pmt_register               |
| Primary key       | pk\_\<table\>                                    | pk_fact_frt_inv               |
| Foreign key       | fk\_\<table\>\_\<column\>                        | fk_fact_frt_inv_carr_key      |
| Index             | ix\_\<table\>\_\<column\>                        | ix_fact_frt_inv_pro_nbr       |
| Unique index      | ux\_\<table\>\_\<column\>                        | ux_dim_carr_scac_cd           |
| Columnstore index | cci\_\<table\>                                   | cci_fact_frt_inv              |
| Load job          | job\_\<subject\>\_\<target\>\_\<step\>\_\<freq\> | job_frt_fact_frt_inv_load_dly |

**5.1** Dimensions shared by two or more subject areas take no subject area code (dim_carr, dim_clnt). A dimension that only one subject area will ever use takes the code after the prefix: dim\_\<subject\>\_\<noun\> (dim_pcl_svc).

**5.2** The job step is pull (source to stg), load (stg to dw) or build (mart). The last piece (freq) says how often the job runs: dly, wkly, mthly, or adhoc for run by hand. Jobs built before version 3.0 don't have this piece yet and are being renamed by the end of 2026.

**5.3** When a key or index name would run past 128 characters, shorten the column part. The 40-character limit does not apply to keys, indexes or jobs.

**5.4** A periodic snapshot is a fact table that holds one set of rows for each day, week or month. Its name ends in snap and the period, in the same words the jobs use: \_snap_dly, \_snap_wkly or \_snap_mthly.

**5.5** View names don't carry the subject area code, because the mart schema already has it: mart_frt.vw_inv_dtl, not mart_frt.vw_frt_inv_dtl.

**5.6** A table has one columnstore index at most, so its name needs no column.

#### 6. Column names

**6.1** A column name is built in this order: qualifier, noun, class word. The qualifier is optional and there can be more than one. The class word is always last and always there. Two kinds of column have one more word right before the class word: the clock before dtm (8.4), and txn before amt when the amount is in the invoice currency (7.1).

**6.2** The qualifier says which one: orig and dest, plnd and actl, bld and aprvd.

**6.3** A column means the same thing and has the same name everywhere it appears.

**6.4** The main parcel columns are already named in Appendix C. Use those names.

| **Meaning**                                | **Name**             | **How it breaks down**                                  |
|--------------------------------------------|----------------------|---------------------------------------------------------|
| Billed weight                              | bld_wt               | qualifier bld, class word wt                            |
| Actual delivery date and time, at the dock | actl_dlvry_local_dtm | qualifier actl, noun dlvry, clock local, class word dtm |
| Approved amount, US dollars                | aprvd_amt            | qualifier aprvd, class word amt                         |
| Approved amount, invoice currency          | aprvd_txn_amt        | qualifier aprvd, then txn, class word amt               |
| Carrier status code                        | carr_stat_cd         | nouns carr and stat, class word cd                      |
| Duplicate flag                             | dup_flag             | noun dup, class word flag                               |
| Package length                             | pkg_len_msr          | nouns pkg and len, class word msr                       |

#### 7. Class words

The class word tells the reader what kind of value is in the column and sets its data type. Use only these. The same list is on the Class words tab of the abbreviation workbook.

| **Class word** | **Stands for** | **Meaning**                                                              | **Data type**         |
|----------------|----------------|--------------------------------------------------------------------------|-----------------------|
| amt            | Amount         | Money, in US dollars. With txn in front, the currency on the invoice     | decimal(12,2)         |
| cd             | Code           | A value from a fixed list                                                | varchar(10)           |
| cnt            | Count          | A whole number of things                                                 | int                   |
| desc           | Description    | Text that explains a code or a name                                      | varchar(255)          |
| dist           | Distance       | Always miles                                                             | decimal(8,1)          |
| dt             | Date           | A calendar date with no time                                             | date                  |
| dtm            | Date and time  | A date with a time of day. The clock, utc or local, goes right before it | datetime2(0)          |
| flag           | Flag           | Yes or no, stored as Y or N                                              | char(1)               |
| id             | Identifier     | The source system's own key for a person, place or thing                 | varchar(30)           |
| key            | Surrogate key  | A key the warehouse assigns. Integer, no meaning                         | int (bigint in facts) |
| msr            | Measurement    | A linear measurement, always inches                                      | decimal(7,2)          |
| name           | Name           | What a person, place or thing is called                                  | varchar(100)          |
| nbr            | Number         | A number used as a label, such as an invoice or PRO number               | varchar(30)           |
| pct            | Percent        | Stored as 12.5 for 12.5 percent                                          | decimal(7,4)          |
| qty            | Quantity       | A measured or billed quantity that may have decimals                     | decimal(12,3)         |
| rate           | Rate           | A price or factor applied to something else                              | decimal(12,6)         |
| txt            | Text           | Free text, addresses, comments                                           | varchar(1000)         |
| wt             | Weight         | Always pounds                                                            | decimal(10,2)         |

**7.1** A plain amt column is always US dollars. If the table also keeps the amount in the currency on the invoice, that column gets txn right before amt: aprvd_amt and aprvd_txn_amt. A table with any txn amount must also carry txn_crncy_cd (the three-letter ISO code) and exch_rate (invoice currency to USD).

**7.2** Weight is always pounds, distance is always miles and msr is always inches. Convert on the way in. The unit never goes in the column name.

**7.3** Use msr for a linear measurement. Length, width and height are nouns in front of it: pkg_len_msr, pkg_width_msr, pkg_hgt_msr.

#### 8. Keys, dates and history

**8.1** A table's surrogate key is the table name without its prefix or its snapshot ending (snap and the period), plus key: frt_inv_key in fact_frt_inv, pcl_pkg_vol_key in fact_pcl_pkg_vol_snap_mthly. Facts use bigint and dimensions use int.

**8.2** A foreign key column has the same name as the key it points to. When a table points to the same dimension twice, put a qualifier in front: orig_clnt_loc_key, dest_clnt_loc_key.

**8.3** Keys to the date dimension are integers in the form yyyymmdd and are named for the date they hold: inv_date_key, pmt_date_key.

**8.4** Use dt for a date and dtm for a date and time. Don't store dates as text. Every datetime column says which clock it is on, right before dtm: utc or local. utc is our servers and mailboxes (inv_rcvd_utc_dtm). local is the wall clock where the thing happened, so a dock, a stop or a terminal (actl_dlvry_local_dtm). Spell local out, because LCL already means something else in freight. The only exceptions are the two audit columns in 8.6.

**8.5** Dimensions that keep history (type 2) carry three columns with exactly these names: eff_start_dt, eff_end_dt and curr_flag. The open row gets eff_end_dt 9999-12-31, never null. active_flag is only for a dimension with no history, where it means in use.

**8.6** Every table in dw and ref ends with four audit columns: etl_batch_id, etl_load_dtm, etl_upd_dtm and src_sys_cd. Views leave them out. etl_load_dtm and etl_upd_dtm are UTC. They keep these names everywhere, without utc.

#### 9. Abbreviations

**9.1** Only abbreviations in the workbook may be used. A listed abbreviation must be used, so the same word is never spelled two ways.

**9.2** A word of five letters or fewer is spelled out, unless the freight or accounting trade has a customary short form that people would expect to see (pmt is expected, stp for stop is not).

**9.3** An abbreviation is two to five lowercase letters and starts with the same letter as the word.

**9.4** One word, one abbreviation. One abbreviation, one word. This holds across the abbreviation list, the class words, the subject area codes and the prefixes in section 5. A subject area code may match the abbreviation for the same word (frt for freight, pcl for parcel).

**9.5** When the trade has its own short form, use it (bol, scac, cwt). Otherwise keep the first letter, drop the vowels, then drop letters until it is five or fewer and can still be read.

**9.6** A term of several words gets its own abbreviation only when the trade calls it by its initials (bol, nmfc, gsr). Build any other term from its single words.

**9.7** Sometimes an abbreviation is already in warehouse columns but was never put on the list. When two forms are in use, the one found in more columns goes on the list. Columns with the other form go in Appendix B.

**9.8** When two words mean the same thing here, one is approved. The other goes on the Do not use tab and points to the approved one.

#### 10. Revision history

| **Version** | **Effective** | **Change**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | **By**      |
|-------------|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| 1.0         | 04/15/2019    | First issue, with the new warehouse                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Joseph Rose |
| 1.1         | 02/10/2020    | Payment and GL terms added. Postal added for Canadian lanes. CR-004, CR-006 to CR-009                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Joseph Rose |
| 2.0         | 03/01/2021    | flag and nbr replace ind and no. Client replaces customer. Invoice replaces bill. Appendix B started. CR-011 to CR-026                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Joseph Rose |
| 2.1         | 06/07/2021    | Abbreviations added. Bridge table pattern added. CR-027 to CR-038                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Wei Hill    |
| 2.2         | 07/18/2022    | Benchmark, customs and forecast added. Dimension rule for a single subject area added (5.1). CR-039 to CR-049                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Wei Hill    |
| 2.3         | 02/16/2026    | Checklist added (Appendix A). Server note changed to SQL Server 2022. No names changed. CR-050 to CR-057                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Wei Hill    |
| 3.0         | 11/02/2026    | Added: clock on datetimes (CR-058), US dollars and txn amounts (CR-060), columnstore index (CR-062), how often in job names (CR-065), bank account details (CR-070), parcel subject area (CR-072), class word msr and units (CR-075), Appendix C (CR-076). Changed: type 2 column names set (CR-064), snap and the period replace mth (CR-068), limit raised from 30 characters to 40 (CR-074). Clarified: no subject area code in view names (CR-077). Appendix B: old names added (CR-058, CR-060, CR-064, CR-066, CR-067, CR-068, CR-073). fact_frt_bill_old taken off, dropped August 21, 2026 | Wei Hill    |

#### Appendix A. Checklist before you create anything

☐ Right schema for the layer, and the right subject area code

☐ Table prefix matches the kind of table. Snapshots end in snap and the period: dly, wkly or mthly

☐ No subject area code in a view name

☐ 40 characters or fewer, lowercase, singular

☐ Every word is either on the abbreviation list or spelled out

☐ Every column ends in a class word from section 7, with the data type shown there

☐ dt for dates, dtm for dates with times

☐ utc or local right before every dtm, except etl_load_dtm and etl_upd_dtm

☐ Every plain amt is US dollars. A table with a txn amount also has txn_crncy_cd and exch_rate

☐ Weights in pounds, distances in miles, measurements in inches. No unit in the name

☐ No full bank account or routing number outside staging. Last four digits only, ending in last4_nbr

☐ Surrogate key named for its table

☐ Type 2 dimensions have eff_start_dt, eff_end_dt and curr_flag. Open row ends 9999-12-31, not null

☐ Four audit columns at the end of each dw and ref table

☐ Columnstore index is cci\_ and the table name

☐ Job name ends in dly, wkly, mthly or adhoc

☐ Parcel names match Appendix C

☐ No name copied from Appendix B

#### Appendix B. Existing objects that keep their old names

See 2.7. Don't copy these. active_flag is here for one type 2 dimension only. It is still fine on a dimension with no history (8.5).

| **Schema and object**      | **Column**         | **Reason**                          | **Since** |
|----------------------------|--------------------|-------------------------------------|-----------|
| dw.dim_carr                | smartway_ind       | Ends in ind, not flag               | 2.0       |
| dw.dim_clnt                | cust_ref_no        | Says customer. Ends in no, not nbr  | 2.0       |
| dw.dim_rate_agrmt          | eff_dt             | Type 2 start date. Not eff_start_dt | 3.0       |
| dw.dim_rate_agrmt          | end_dt             | Type 2 end date. Not eff_end_dt     | 3.0       |
| dw.dim_rate_agrmt          | active_flag        | Type 2 current row. Not curr_flag   | 3.0       |
| dw.fact_aud_carr_scrcd_mth | (table)            | Ends in mth, not snap_mthly         | 3.0       |
| dw.fact_aud_carr_scrcd_mth | fuel_schg_var_amt  | Says schg, not srchg                | 3.0       |
| dw.fact_aud_exc            | exc_open_dtm       | Doesn't say utc or local            | 3.0       |
| dw.fact_aud_exc            | exc_close_dtm      | Doesn't say utc or local            | 3.0       |
| dw.fact_clm_claim          | carr_claim_no      | Ends in no, not nbr                 | 2.0       |
| dw.fact_frt_accsl          | aprvl_rqst_dtm     | Doesn't say utc or local            | 3.0       |
| dw.fact_frt_accsl          | aprvl_dtm          | Doesn't say utc or local            | 3.0       |
| dw.fact_frt_inv            | edi_rcvd_dtm       | Doesn't say utc or local            | 3.0       |
| dw.fact_frt_inv            | audit_start_dtm    | Doesn't say utc or local            | 3.0       |
| dw.fact_frt_inv            | audit_end_dtm      | Doesn't say utc or local            | 3.0       |
| dw.fact_frt_inv            | aprvd_dtm          | Doesn't say utc or local            | 3.0       |
| dw.fact_frt_inv            | inv_cad_amt        | Canadian dollars. Says cad, not txn | 3.0       |
| dw.fact_gla_accrl_mth      | (table)            | Ends in mth, not snap_mthly         | 3.0       |
| dw.fact_gla_alloc          | posted_dtm         | Doesn't say utc or local            | 3.0       |
| dw.fact_pay_pmt            | pmt_cad_amt        | Canadian dollars. Says cad, not txn | 3.0       |
| dw.fact_pay_pmt            | posted_dtm         | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_event          | event_dtm          | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_event          | edi_rcvd_dtm       | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_load           | tndr_sent_dtm      | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_load           | tndr_accepted_dtm  | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_load           | actl_pkup_dtm      | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_load           | actl_dlvry_dtm     | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_load           | gross_wt_kg        | Unit follows the class word         | 2.0       |
| dw.fact_shp_load           | hazmat_ind         | Ends in ind, not flag               | 2.0       |
| dw.fact_shp_load           | temp_ctrl_ind      | Ends in ind, not flag               | 2.0       |
| dw.fact_shp_stop           | consg_name         | Says consg, not cnsgn               | 3.0       |
| dw.fact_shp_stop           | consg_city_name    | Says consg, not cnsgn               | 3.0       |
| dw.fact_shp_stop           | consg_state_cd     | Says consg, not cnsgn               | 3.0       |
| dw.fact_shp_stop           | appointment_dtm    | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_stop           | arvl_dtm           | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_stop           | departure_dtm      | Doesn't say utc or local            | 3.0       |
| dw.fact_shp_stop           | det_hours_qty      | Says det, not detn                  | 3.0       |
| dw.fact_shp_stop           | det_amt            | Says det, not detn                  | 3.0       |
| mart_aud.vw_exc_aging      | exc_open_dtm       | Doesn't say utc or local            | 3.0       |
| mart_frt.vw_fuel_var       | bld_fuel_schg_amt  | Says schg, not srchg                | 3.0       |
| mart_frt.vw_fuel_var       | calc_fuel_schg_amt | Says schg, not srchg                | 3.0       |
| mart_frt.vw_inv_dtl        | edi_rcvd_dtm       | Doesn't say utc or local            | 3.0       |
| mart_frt.vw_inv_dtl        | aprvd_dtm          | Doesn't say utc or local            | 3.0       |
| mart_pay.vw_pmt_register   | posted_dtm         | Doesn't say utc or local            | 3.0       |
| mart_shp.vw_on_time        | actl_dlvry_dtm     | Doesn't say utc or local            | 3.0       |
| mart_shp.vw_tndr_perf      | tend_cnt           | Says tend, not tndr                 | 3.0       |
| mart_shp.vw_tndr_perf      | tend_accepted_cnt  | Says tend, not tndr                 | 3.0       |
| mart_shp.vw_tndr_perf      | hazmat_ind         | Ends in ind, not flag               | 2.0       |

#### Appendix C. Parcel names

The main parcel tables and columns, named by the rules in this document. Use them as they are. Everything else in a parcel table follows the same rules, including foreign keys (8.2) and the four audit columns (8.6).

##### C.1 Tables, all in dw

| **What it is**                     | **Name**                    | **Surrogate key** | **One row per**                           |
|------------------------------------|-----------------------------|-------------------|-------------------------------------------|
| Parcel invoice fact                | fact_pcl_inv                | pcl_inv_key       | Carrier invoice                           |
| Parcel package fact                | fact_pcl_pkg                | pcl_pkg_key       | Tracking number                           |
| Parcel charge fact                 | fact_pcl_chrg               | pcl_chrg_key      | Charge on a tracking number               |
| Parcel service dimension           | dim_pcl_svc                 | pcl_svc_key       | Parcel service, such as ground or express |
| Monthly snapshot of package volume | fact_pcl_pkg_vol_snap_mthly | pcl_pkg_vol_key   | Client, carrier and zone at month end     |

The surrogate key is bigint in the facts and int in the dimension (8.1).

##### C.2 Columns in fact_pcl_inv

| **What it is**                 | **Name**         | **Data type** | **Notes**                             |
|--------------------------------|------------------|---------------|---------------------------------------|
| Invoice date key               | inv_date_key     | int           | Points to dim_date                    |
| Shipper account number         | shpr_acct_nbr    | varchar(30)   | The client's account with the carrier |
| Invoice received date and time | inv_rcvd_utc_dtm | datetime2(0)  | When the file landed on our server    |

##### C.3 Columns in fact_pcl_pkg

| **What it is**                          | **Name**             | **Data type** | **Notes**                                                  |
|-----------------------------------------|----------------------|---------------|------------------------------------------------------------|
| Surrogate key of the package row        | pcl_pkg_key          | bigint        |                                                            |
| Tracking number                         | trkg_nbr             | varchar(30)   |                                                            |
| Zone code                               | zone_cd              | varchar(10)   |                                                            |
| Actual weight                           | actl_wt              | decimal(10,2) | Scale weight, pounds                                       |
| Dimensional weight                      | dmnsl_wt             | decimal(10,2) | Length x width x height over the carrier's divisor, pounds |
| Billed weight                           | bld_wt               | decimal(10,2) | The one the carrier charged on, pounds                     |
| Package length                          | pkg_len_msr          | decimal(7,2)  | Inches                                                     |
| Package width                           | pkg_width_msr        | decimal(7,2)  | Inches                                                     |
| Package height                          | pkg_hgt_msr          | decimal(7,2)  | Inches                                                     |
| Declared value amount                   | decl_value_amt       | decimal(12,2) | USD                                                        |
| Residential delivery flag               | resi_dlvry_flag      | char(1)       | Y or N                                                     |
| Address correction flag                 | addr_crctn_flag      | char(1)       | Y or N                                                     |
| Guaranteed service refund eligible flag | gsr_elig_flag        | char(1)       | Y or N                                                     |
| Actual pickup date and time             | actl_pkup_local_dtm  | datetime2(0)  | Carrier scan, where the pickup happened                    |
| Actual delivery date and time           | actl_dlvry_local_dtm | datetime2(0)  | Carrier scan, where the delivery happened                  |

##### C.4 Columns in fact_pcl_chrg

| **What it is**                            | **Name**         | **Data type** | **Notes**                   |
|-------------------------------------------|------------------|---------------|-----------------------------|
| Charge type code                          | chrg_type_cd     | varchar(10)   |                             |
| Published charge amount                   | publ_chrg_amt    | decimal(12,2) | USD                         |
| Net charge amount                         | net_chrg_amt     | decimal(12,2) | USD                         |
| Net charge amount in the invoice currency | net_chrg_txn_amt | decimal(12,2) | Currency is in txn_crncy_cd |
| Currency code of the invoice              | txn_crncy_cd     | varchar(10)   | USD or CAD                  |
| Exchange rate                             | exch_rate        | decimal(12,6) | Invoice currency to USD     |

## Standards\_Change\_Requests\_2026Q3.xlsx

[Open the file](output/Standards_Change_Requests_2026Q3.xlsx) · Excel workbook, 14 KB

**Sheet: Requests**

| CR | Received | From | Kind | Request | Why | Answer | Reason | Decided by | Decided on | Where it went |
|---|---|---|---|---|---|---|---|---|---|---|
| CR-058 | 2026-07-06 | Yuki Rogers | Rule | Say what clock a datetime column is on | An EDI 214 delivery time is local to the dock and the received time is our server. Both are just \_dtm. Two clients have already asked why loads look like they delivered before they arrived. | Approved | New datetime columns say utc or local right before dtm. Columns we already have keep their names. | Design review | 2026-09-30 | Standard 6.1, 8.4, 8.6, App. A, App. B. Workbook, Abbreviations tab (utc). Class words tab (dtm) |
| CR-059 | 2026-07-09 | Lorraine Graham | Rule | Let flags start with is\_, like is\_duplicate | Reads better in reports. | Declined | Every flag we have ends in flag, and the class word always goes last. So it stays dup\_flag, not is\_duplicate. | Design review | 2026-09-30 | No change |
| CR-060 | 2026-07-14 | Rachel Crawford | Rule | Rule for amounts in Canadian dollars | Three clients now have Canadian carriers. Nothing says whether an amt column is USD or CAD. | Approved | A plain amt is always US dollars. An amount in the invoice currency gets txn before amt, and its table also carries txn\_crncy\_cd and exch\_rate. | Design review | 2026-09-30 | Standard 6.1, 7, 7.1, App. A, App. B. Workbook, Class words tab (amt) |
| CR-061 | 2026-07-21 | Olivia Jacobs | Abbreviation | Add overcharge = ovchg and undercharge = undchg | Audit wants both as amounts next year. | Approved with change | ovchg is fine. undchg is six letters and the limit is five, so undercharge is udchg. | Wei Hill | 2026-10-16 | Workbook, Abbreviations tab |
| CR-062 | 2026-07-22 | Joseph Rose | Rule | Add a prefix for columnstore indexes | Section 5 only has ix and ux. I've been using cci\_ plus the table name. | Approved | cci\_ plus the table name, the way you've been doing it. A table only has one, so no column name. | Design review | 2026-09-30 | Standard 5, 5.6, App. A |
| CR-063 | 2026-07-30 | Lorraine Graham | Abbreviation | Add customer = cust | Clients call themselves customers and I keep typing it. | Declined | We say client (clnt) here. Customer gets read as the client's own customer, so it stays on the Do not use tab. | Wei Hill | 2026-10-16 | No change |
| CR-064 | 2026-08-04 | Yuki Rogers | Rule | Name the type 2 columns | 8.5 says effective dates and a flag but not what to call them. dim\_rate\_agrmt doesn't match the other two. | Approved | The names are eff\_start\_dt, eff\_end\_dt and curr\_flag, same as dim\_clnt and dim\_carr. dim\_rate\_agrmt keeps its old ones. | Design review | 2026-09-30 | Standard 8.5, App. A, App. B |
| CR-065 | 2026-08-11 | Joseph Rose | Rule | Put how often it runs in the job name | I have to open the job to find out if it's daily or monthly. | Approved | New job names end in dly, wkly, mthly or adhoc. You're renaming the old jobs by year end. | Design review | 2026-09-30 | Standard 5, 5.2, App. A |
| CR-066 | 2026-08-12 | Olivia Jacobs | Abbreviation | Put consignee on the list | It's in the warehouse already but not on the list, and I've seen it two ways. Either is fine with me. | Approved | Consignee is cnsgn. 12 columns spell it that way and 3 say consg. Those 3 keep their names. | Wei Hill | 2026-10-16 | Workbook, Abbreviations tab. Standard App. B |
| CR-067 | 2026-08-12 | Olivia Jacobs | Abbreviation | Put detention and tender on the list | Same problem as consignee. | Approved | Detention is detn (4 columns, 2 say det). Tender is tndr (9 columns, 2 say tend). The odd ones keep their names. | Wei Hill | 2026-10-16 | Workbook, Abbreviations tab. Standard App. B |
| CR-068 | 2026-08-20 | Yuki Rogers | Rule | Change the ending for monthly tables | \_mth only covers monthly and you can't tell it's a snapshot. Weekly ones are coming. | Approved | Snapshots now end in snap\_dly, snap\_wkly or snap\_mthly. The two mth tables we have keep their names. | Design review | 2026-09-30 | Standard 5, 5.4, 8.1, App. A, App. B |
| CR-069 | 2026-08-27 | Lorraine Graham | Rule | Plain English column names in the mart views | Clients see vw columns in Power BI. I rename them by hand every time. | Deferred | It depends on whether we build a Power BI semantic model, and that waits on the 2027 budget. Back on the agenda in January. | Design review | 2026-09-30 | No change yet. Design review, January 2027 |
| CR-070 | 2026-09-02 | Rachel Crawford | Rule | Rule for carrier bank account numbers | The bank asked how we keep them out of reporting. Nothing in the standard says. | Approved | Full account and routing numbers stop at staging. Only the last four digits go further, in a column ending last4\_nbr. | Design review | 2026-09-30 | Standard 3.3, App. A |
| CR-071 | 2026-09-08 | Rachel Crawford | Abbreviation | Add currency = curr and exchange = exch | Goes with CR-060. | Approved with change | exch is fine. curr already means current, so currency is crncy. | Wei Hill | 2026-10-16 | Workbook, Abbreviations tab |
| CR-072 | 2026-09-14 | Zachary Burns | Rule | New subject area for parcel, code pcl | Parcel audit goes live in January. Build starts November 2. | Approved | Code is pcl, name is Parcel. It follows the same rules as the other subject areas. | Design review | 2026-09-30 | Standard 3.1, 3.2 |
| CR-073 | 2026-09-14 | Zachary Burns | Abbreviation | Add the parcel terms on the Parcel terms tab | 40 words out of the carrier invoice files. Some may be on the list already, I didn't check them all. | Approved with change | 23 approved as asked, 5 with a different form, 7 were on the list already, 5 declined. Each word has its answer on the Parcel terms tab. | Wei Hill | 2026-10-16 | Workbook, Abbreviations tab and Do not use tab. Standard App. B (surcharge) |
| CR-074 | 2026-09-15 | Zachary Burns | Rule | Raise the 30-character limit | Parcel surcharge names will hit it. | Approved | The limit is now 40 for tables, views and columns. The old one came from Oracle, which is gone. | Design review | 2026-09-30 | Standard 4, 5.3, App. A |
| CR-075 | 2026-09-16 | Zachary Burns | Rule | Class word for package length, width and height. Also say what unit wt is in | Carriers send inches and pounds. One Canadian carrier sends kilos. | Approved | New class word msr for length, width and height, always inches. wt is always pounds, so convert kilos on the way in. | Design review | 2026-09-30 | Standard 7, 7.2, 7.3, App. A. Workbook, Class words tab (msr, wt, dist) |
| CR-076 | 2026-09-22 | Zachary Burns | Rule | Work out the main parcel names in the standard | See the Parcel names tab. Lars George is doing the build and he's new to us. | Approved | All 29 names on the Parcel names tab are worked out, with data types. | Design review | 2026-09-30 | Standard 6.4, App. A, App. C |
| CR-077 | 2026-09-25 | Joseph Rose | Rule | Does a view name carry the subject area code? | Section 5 says vw\_&lt;noun&gt;. Zachary read it one way and I read it the other. | Already covered | No, it doesn't. The mart schema already says which subject area. The standard now says so. | Design review | 2026-09-30 | Standard 5.5, App. A |

**Sheet: Parcel terms**

| CR | Term | What it is | Zachary's abbreviation | Zachary's note | Answer | Approved form | Reason |
|---|---|---|---|---|---|---|---|
| CR-073 | additional handling surcharge | Carrier fee for heavy, long or odd-shaped packages | ahs | Carriers use AHS | Approved | ahs | Carriers call it by its initials. |
| CR-073 | address correction | Fee when the carrier fixes a bad address | adcor | Just something I made up | Approved with change | addr\_crctn | Carriers don't use initials for it, so it's built from its two words. addr is on the list and correction is now crctn. |
| CR-073 | commercial | Delivery to a business address | comm |   | Approved with change | cmrcl | comm already means commission. |
| CR-073 | consolidation | Several packages billed as one shipment | consl |   | Approved | consl | Fits the rules and isn't taken. |
| CR-073 | declared | As in declared value | decl |   | Approved | decl | Fits the rules and isn't taken. |
| CR-073 | delivery |   | dlv |   | Already covered | dlvry | Already on the list as dlvry. |
| CR-073 | delivery area surcharge | Fee for remote ZIP codes | das | Carriers use DAS | Approved | das | Carriers call it by its initials. |
| CR-073 | dimensional | As in dimensional weight | dim | What everybody calls it | Approved with change | dmnsl | dim is the prefix on every dimension table. |
| CR-073 | discount |   | disc |   | Already covered | dscnt | Already on the list as dscnt. |
| CR-073 | domestic |   | dom |   | Approved | dom | Fits the rules and isn't taken. |
| CR-073 | eligible |   | elig |   | Approved | elig | Fits the rules and isn't taken. |
| CR-073 | express | Air service levels | exp |   | Approved with change | exprs | exp already means expense. |
| CR-073 | ground |   | grnd |   | Approved | grnd | Fits the rules and isn't taken. |
| CR-073 | guaranteed service refund | Money back when a package is late | gsr | Carriers use GSR | Approved | gsr | Carriers call it by its initials. |
| CR-073 | height |   | hgt |   | Approved | hgt | Fits the rules and isn't taken. |
| CR-073 | hundredweight | Multi-package rate by the hundred pounds | cwt |   | Already covered | cwt | Already on the list, same as yours. |
| CR-073 | incentive | The carriers' word for a discount tier | incnt |   | Declined | dscnt | It's the carriers' word for a discount. We use one word for it, so say discount. Incentive is on the Do not use tab. |
| CR-073 | international |   | intl |   | Approved | intl | Fits the rules and isn't taken. |
| CR-073 | label |   | lbl |   | Declined | label (spell out) | Five letters, so it's spelled out. |
| CR-073 | large package surcharge |   | lps | Carriers use LPS | Approved | lps | Carriers call it by its initials. |
| CR-073 | length |   | len |   | Approved | len | Fits the rules and isn't taken. |
| CR-073 | manifest | End of day list the shipper sends the carrier | mnfst |   | Approved | mnfst | Fits the rules and isn't taken. |
| CR-073 | minimum |   | min |   | Already covered | min | Already on the list, same as yours. |
| CR-073 | oversize |   | ovsz |   | Approved | ovsz | Fits the rules and isn't taken. |
| CR-073 | package | One box, one tracking number | pkg |   | Approved | pkg | Fits the rules and isn't taken. |
| CR-073 | parcel |   | pcl | Same as the subject area code, CR-072 | Approved | pcl | Same word as the subject area code, so it can match. |
| CR-073 | peak | Holiday season surcharges | pk |   | Declined | peak (spell out) | Four letters, so it's spelled out. pk is also the primary key prefix. |
| CR-073 | pickup |   | pu |   | Already covered | pkup | Already on the list as pkup. |
| CR-073 | published | List price before our client's discount | publ |   | Approved | publ | Fits the rules and isn't taken. |
| CR-073 | refund |   | rfnd |   | Approved | rfnd | Fits the rules and isn't taken. |
| CR-073 | residential |   | resi | Carriers and clients both say resi | Approved | resi | It's what the carriers and clients say. |
| CR-073 | return | Package coming back to the shipper | rtn |   | Approved | rtn | Fits the rules and isn't taken. |
| CR-073 | saturday | Saturday delivery and pickup fees | sat |   | Approved | sat | Fits the rules and isn't taken. |
| CR-073 | shipper |   | shpr |   | Already covered | shpr | Already on the list, same as yours. |
| CR-073 | signature | Signature required fees | sig |   | Approved | sig | Fits the rules and isn't taken. |
| CR-073 | surcharge |   | schg | Seen it in the fuel view | Approved with change | srchg | 5 columns spell it srchg and 3 say schg. The more common one goes on the list. |
| CR-073 | tracking |   | trkg |   | Approved | trkg | Fits the rules and isn't taken. |
| CR-073 | volume |   | vol |   | Already covered | vol | Already on the list, same as yours. |
| CR-073 | width |   | wid |   | Declined | width (spell out) | Five letters, so it's spelled out. |
| CR-073 | zone | Rate zone, 2 to 8 and up | zn |   | Declined | zone (spell out) | Four letters, so it's spelled out. |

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
