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
| 3.0 | 2026-11-02 | 35 abbreviations added: utc (CR-058), overcharge and undercharge (CR-061), consignee (CR-066), detention and tender (CR-067), currency and exchange (CR-071), 27 parcel terms (CR-073). Class words: msr added and wt is pounds (CR-075), amt is US dollars (CR-060), dtm takes utc or local (CR-058). Do … |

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
| destination | dest | Rule | 1.0 |

… (143 more rows in the original file)

**Sheet: Class words**

| Class word | Stands for | Meaning | Data type |
|---|---|---|---|
| amt | Amount | Money, in US dollars unless txn comes right before it | decimal(12,2) |
| cd | Code | A value from a fixed list | varchar(10) |
| cnt | Count | A whole number of things | int |
| desc | Description | Text that explains a code or a name | varchar(255) |
| dist | Distance | Miles | decimal(8,1) |
| dt | Date | A calendar date with no time | date |
| dtm | Date and time | A date with a time of day. utc or local comes right before it | datetime2(0) |
| flag | Flag | Yes or no, stored as Y or N | char(1) |
| id | Identifier | The source system's own key for a person, place or thing | varchar(30) |
| key | Surrogate key | A key the warehouse assigns. Integer, no meaning | int (bigint in facts) |
| msr | Measurement | A length, width or height, in inches | decimal(7,2) |
| name | Name | What a person, place or thing is called | varchar(100) |
| nbr | Number | A number used as a label, such as an invoice or PRO number | varchar(30) |
| pct | Percent | Stored as 12.5 for 12.5 percent | decimal(7,4) |
| qty | Quantity | A measured or billed quantity that may have decimals | decimal(12,3) |
| rate | Rate | A price or factor applied to something else | decimal(12,6) |
| txt | Text | Free text, addresses, comments | varchar(1000) |
| wt | Weight | Weight in pounds | decimal(10,2) |

**Sheet: Do not use**

| Do not use | Use | Abbreviation | Why |
|---|---|---|---|
| bill (freight bill) | invoice | inv | Old freight bill tables said bill. EDI 210 and the clients say invoice. |
| contract | agreement | agrmt | Rate agreements only. Nothing else in the warehouse is a contract. |
| customer | client | clnt | A shipper we audit for is a client. Customer gets read as the client's own customer. |
| haulier, trucker | carrier | carr |   |
| incentive | discount | dscnt | Parcel carriers' word for a discount tier. It means the same thing here. |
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

**5.1** Dimensions shared by two or more subject areas take no subject area code (dim_carr, dim_clnt). A dimension that only one subject area will ever use takes the code after the prefix: dim\_\<subject\>\_\<noun\>, as in dim_pcl_svc.

**5.2** The job step is pull (source to stg), load (stg to dw) or build (mart). The last piece says how often the job runs: dly, wkly, mthly, or adhoc for one run by hand. Older jobs without that piece are being renamed by the end of 2026. They are not in Appendix B.

**5.3** When a key or index name would run past 128 characters, shorten the column part. The 40-character limit does not apply to keys, indexes or jobs. A table has only one columnstore index, so its name needs no column.

**5.4** A periodic snapshot fact ends in snap plus its period: snap_dly, snap_wkly or snap_mthly. This replaces the old ending mth.

**5.5** A view name carries no subject area code, because the mart schema already says it: mart_frt.vw_inv_dtl, not mart_frt.vw_frt_inv_dtl.

#### 6. Column names

**6.1** A column name is built in this order: qualifier, noun, class word. The qualifier is optional and there can be more than one. The class word is always last and always there. Some columns also need a marker right before the class word: utc or local (8.4), txn (6.5) or last4 (6.6).

**6.2** The qualifier says which one: orig and dest, plnd and actl, bld and aprvd.

**6.3** A column means the same thing and has the same name everywhere it appears.

**6.4** Weight is always in pounds (wt), distance in miles (dist) and length, width and height in inches (msr). Convert on the way in. The unit never goes in the name of a wt, dist or msr column.

**6.5** A plain amt column is always US dollars. If the table also keeps the amount in the currency on the invoice, that column gets txn right before amt: aprvd_amt and aprvd_txn_amt. A table with any txn amount must also carry txn_crncy_cd (three-letter ISO code) and exch_rate (invoice currency to US dollars).

**6.6** Full bank account and routing numbers stop at staging. They never go in dw, ref or a mart. The last four digits are allowed, and the column ends in last4_nbr: bank_acct_last4_nbr.

| **Meaning**                                   | **Name**             | **How it breaks down**                                   |
|-----------------------------------------------|----------------------|----------------------------------------------------------|
| Billed weight, pounds                         | bld_wt               | qualifier bld, class word wt                             |
| Actual delivery date and time, at the dock    | actl_dlvry_local_dtm | qualifier actl, noun dlvry, marker local, class word dtm |
| Invoice received date and time, on our server | inv_rcvd_utc_dtm     | inv and rcvd for the event, marker utc, class word dtm   |
| Approved amount, US dollars                   | aprvd_amt            | qualifier aprvd, class word amt                          |
| Approved amount, invoice currency             | aprvd_txn_amt        | qualifier aprvd, marker txn, class word amt              |
| Package length, inches                        | pkg_len_msr          | nouns pkg and len, class word msr                        |
| Carrier status code                           | carr_stat_cd         | nouns carr and stat, class word cd                       |
| Duplicate flag                                | dup_flag             | noun dup, class word flag                                |

#### 7. Class words

The class word tells the reader what kind of value is in the column and sets its data type. Use only these. The same list is on the Class words tab of the abbreviation workbook.

| **Class word** | **Stands for** | **Meaning**                                                   | **Data type**         |
|----------------|----------------|---------------------------------------------------------------|-----------------------|
| amt            | Amount         | Money, in US dollars unless txn comes right before it         | decimal(12,2)         |
| cd             | Code           | A value from a fixed list                                     | varchar(10)           |
| cnt            | Count          | A whole number of things                                      | int                   |
| desc           | Description    | Text that explains a code or a name                           | varchar(255)          |
| dist           | Distance       | Miles                                                         | decimal(8,1)          |
| dt             | Date           | A calendar date with no time                                  | date                  |
| dtm            | Date and time  | A date with a time of day. utc or local comes right before it | datetime2(0)          |
| flag           | Flag           | Yes or no, stored as Y or N                                   | char(1)               |
| id             | Identifier     | The source system's own key for a person, place or thing      | varchar(30)           |
| key            | Surrogate key  | A key the warehouse assigns. Integer, no meaning              | int (bigint in facts) |
| msr            | Measurement    | A length, width or height, in inches                          | decimal(7,2)          |
| name           | Name           | What a person, place or thing is called                       | varchar(100)          |
| nbr            | Number         | A number used as a label, such as an invoice or PRO number    | varchar(30)           |
| pct            | Percent        | Stored as 12.5 for 12.5 percent                               | decimal(7,4)          |
| qty            | Quantity       | A measured or billed quantity that may have decimals          | decimal(12,3)         |
| rate           | Rate           | A price or factor applied to something else                   | decimal(12,6)         |
| txt            | Text           | Free text, addresses, comments                                | varchar(1000)         |
| wt             | Weight         | Weight in pounds                                              | decimal(10,2)         |

#### 8. Keys, dates and history

**8.1** A table's surrogate key is the table name without its prefix or any period ending, plus key: frt_inv_key in fact_frt_inv, pcl_pkg_vol_key in fact_pcl_pkg_vol_snap_mthly. Facts use bigint and dimensions use int.

**8.2** A foreign key column has the same name as the key it points to. When a table points to the same dimension twice, put a qualifier in front: orig_clnt_loc_key, dest_clnt_loc_key.

**8.3** Keys to the date dimension are integers in the form yyyymmdd and are named for the date they hold: inv_date_key, pmt_date_key.

**8.4** Use dt for a date and dtm for a date and time. Don't store dates as text. Every dtm column says which clock it is on, right before dtm: utc or local. utc is our servers and mailboxes. local is the wall clock where the thing happened, so a dock, a stop or a terminal. Spell out local, because LCL already means something else in freight. For new columns, the two audit columns in 8.6 are the only exception.

**8.5** Dimensions that keep history (type 2) carry three columns with exactly these names: eff_start_dt, eff_end_dt and curr_flag. The open row gets eff_end_dt 9999-12-31, never null. A dimension with no history may have an active_flag, where it just means in use.

**8.6** Every table in dw and ref ends with four audit columns: etl_batch_id, etl_load_dtm, etl_upd_dtm and src_sys_cd. etl_load_dtm and etl_upd_dtm are always UTC and keep those names everywhere. Views leave all four out.

#### 9. Abbreviations

**9.1** Only abbreviations in the workbook may be used. A listed abbreviation must be used, so the same word is never spelled two ways.

**9.2** A word of five letters or fewer is spelled out, unless the freight or accounting trade has a customary short form that people would expect to see (pmt is expected, stp for stop is not).

**9.3** An abbreviation is two to five lowercase letters and starts with the same letter as the word.

**9.4** One word, one abbreviation. One abbreviation, one word. This holds across the abbreviation list, the class words, the subject area codes and the prefixes in section 5. A subject area code may match the abbreviation for the same word (frt for freight, pcl for parcel).

**9.5** When the trade has its own short form, use it (bol, scac, cwt). Otherwise keep the first letter, drop the vowels, then drop letters until it is five or fewer and can still be read.

**9.6** A term of several words gets its own abbreviation only when the trade calls it by its initials (bol, nmfc). Build any other term from its single words.

**9.7** Sometimes an abbreviation is already in warehouse columns but was never put on the list. When two forms are in use, the one found in more columns goes on the list. Columns with the other form go in Appendix B.

**9.8** When two words mean the same thing here, one is approved. The other goes on the Do not use tab and points to the approved one.

#### 10. Revision history

| **Version** | **Effective** | **Change**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | **By**      |
|-------------|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| 1.0         | 04/15/2019    | First issue, with the new warehouse                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Joseph Rose |
| 1.1         | 02/10/2020    | Payment and GL terms added. Postal added for Canadian lanes. CR-004, CR-006 to CR-009                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Joseph Rose |
| 2.0         | 03/01/2021    | flag and nbr replace ind and no. Client replaces customer. Invoice replaces bill. Appendix B started. CR-011 to CR-026                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Joseph Rose |
| 2.1         | 06/07/2021    | Abbreviations added. Bridge table pattern added. CR-027 to CR-038                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Wei Hill    |
| 2.2         | 07/18/2022    | Benchmark, customs and forecast added. Dimension rule for a single subject area added (5.1). CR-039 to CR-049                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Wei Hill    |
| 2.3         | 02/16/2026    | Checklist added (Appendix A). Server note changed to SQL Server 2022. No names changed. CR-050 to CR-057                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Wei Hill    |
| 3.0         | 11/02/2026    | utc or local in datetime names (CR-058). US dollars and txn amounts (CR-060). Columnstore index prefix (CR-062). Type 2 column names (CR-064). How often a job runs (CR-065). snap endings replace mth (CR-068). Bank details (CR-070). Parcel subject area (CR-072). 40 characters, up from 30 (CR-074). msr and units (CR-075). Parcel names, Appendix C (CR-076). View names explained (CR-077). Abbreviations added (CR-058, CR-061, CR-066, CR-067, CR-071, CR-073). Appendix B: 41 lines added (CR-058, CR-060, CR-064, CR-066, CR-067, CR-068, CR-073), and fact_frt_bill_old taken off because it was dropped | Wei Hill    |

#### Appendix A. Checklist before you create anything

☐ Right schema for the layer, and the right subject area code. No code in view names

☐ Table prefix matches the kind of table. Snapshots end in snap_dly, snap_wkly or snap_mthly

☐ 40 characters or fewer, lowercase, singular

☐ Every word is either on the abbreviation list or spelled out

☐ Every column ends in a class word from section 7, with the data type shown there

☐ dt for dates, dtm for dates with times, and utc or local right before dtm

☐ Weight in pounds, distance in miles, measurements in inches. No unit in the name

☐ Plain amt is US dollars. Any txn amount comes with txn_crncy_cd and exch_rate in the same table

☐ No full bank account or routing number in dw, ref or a mart. Last four digits only, ending in last4_nbr

☐ Surrogate key named for its table

☐ eff_start_dt, eff_end_dt and curr_flag on type 2 dimensions. Open row ends 9999-12-31

☐ Four audit columns at the end of each dw and ref table

☐ Keys and indexes follow the patterns in section 5. Job names end in dly, wkly, mthly or adhoc

☐ No name copied from Appendix B

☐ Parcel names taken from Appendix C where they are listed

#### Appendix B. Existing objects that keep their old names

See 2.7. Don't copy these. If something new needs one of them, give it the name the rules call for. Checked against the column export of October 9, 2026.

| **Schema and object**      | **Column**         | **Reason**                           | **Since** |
|----------------------------|--------------------|--------------------------------------|-----------|
| dw.dim_carr                | smartway_ind       | Ends in ind, not flag                | 2.0       |
| dw.dim_clnt                | cust_ref_no        | Says customer. Ends in no, not nbr   | 2.0       |
| dw.dim_rate_agrmt          | eff_dt             | Type 2 start date is eff_start_dt    | 3.0       |
| dw.dim_rate_agrmt          | end_dt             | Type 2 end date is eff_end_dt        | 3.0       |
| dw.dim_rate_agrmt          | active_flag        | Type 2 current row flag is curr_flag | 3.0       |
| dw.fact_aud_carr_scrcd_mth | (table)            | Ends in mth, not snap_mthly          | 3.0       |
| dw.fact_aud_carr_scrcd_mth | fuel_schg_var_amt  | Surcharge is srchg, not schg         | 3.0       |
| dw.fact_aud_exc            | exc_open_dtm       | No utc or local before dtm           | 3.0       |
| dw.fact_aud_exc            | exc_close_dtm      | No utc or local before dtm           | 3.0       |
| dw.fact_clm_claim          | carr_claim_no      | Ends in no, not nbr                  | 2.0       |
| dw.fact_frt_accsl          | aprvl_rqst_dtm     | No utc or local before dtm           | 3.0       |
| dw.fact_frt_accsl          | aprvl_dtm          | No utc or local before dtm           | 3.0       |
| dw.fact_frt_inv            | edi_rcvd_dtm       | No utc or local before dtm           | 3.0       |
| dw.fact_frt_inv            | audit_start_dtm    | No utc or local before dtm           | 3.0       |
| dw.fact_frt_inv            | audit_end_dtm      | No utc or local before dtm           | 3.0       |
| dw.fact_frt_inv            | aprvd_dtm          | No utc or local before dtm           | 3.0       |
| dw.fact_frt_inv            | inv_cad_amt        | Says cad, not txn                    | 3.0       |
| dw.fact_gla_accrl_mth      | (table)            | Ends in mth, not snap_mthly          | 3.0       |
| dw.fact_gla_alloc          | posted_dtm         | No utc or local before dtm           | 3.0       |
| dw.fact_pay_pmt            | pmt_cad_amt        | Says cad, not txn                    | 3.0       |
| dw.fact_pay_pmt            | posted_dtm         | No utc or local before dtm           | 3.0       |
| dw.fact_shp_event          | event_dtm          | No utc or local before dtm           | 3.0       |
| dw.fact_shp_event          | edi_rcvd_dtm       | No utc or local before dtm           | 3.0       |
| dw.fact_shp_load           | tndr_sent_dtm      | No utc or local before dtm           | 3.0       |
| dw.fact_shp_load           | tndr_accepted_dtm  | No utc or local before dtm           | 3.0       |
| dw.fact_shp_load           | actl_pkup_dtm      | No utc or local before dtm           | 3.0       |
| dw.fact_shp_load           | actl_dlvry_dtm     | No utc or local before dtm           | 3.0       |
| dw.fact_shp_load           | gross_wt_kg        | Unit follows the class word          | 2.0       |
| dw.fact_shp_load           | hazmat_ind         | Ends in ind, not flag                | 2.0       |
| dw.fact_shp_load           | temp_ctrl_ind      | Ends in ind, not flag                | 2.0       |
| dw.fact_shp_stop           | consg_name         | Consignee is cnsgn, not consg        | 3.0       |
| dw.fact_shp_stop           | consg_city_name    | Consignee is cnsgn, not consg        | 3.0       |
| dw.fact_shp_stop           | consg_state_cd     | Consignee is cnsgn, not consg        | 3.0       |
| dw.fact_shp_stop           | appointment_dtm    | No utc or local before dtm           | 3.0       |
| dw.fact_shp_stop           | arvl_dtm           | No utc or local before dtm           | 3.0       |
| dw.fact_shp_stop           | departure_dtm      | No utc or local before dtm           | 3.0       |
| dw.fact_shp_stop           | det_hours_qty      | Detention is detn, not det           | 3.0       |
| dw.fact_shp_stop           | det_amt            | Detention is detn, not det           | 3.0       |
| mart_aud.vw_exc_aging      | exc_open_dtm       | No utc or local before dtm           | 3.0       |
| mart_frt.vw_fuel_var       | bld_fuel_schg_amt  | Surcharge is srchg, not schg         | 3.0       |
| mart_frt.vw_fuel_var       | calc_fuel_schg_amt | Surcharge is srchg, not schg         | 3.0       |
| mart_frt.vw_inv_dtl        | edi_rcvd_dtm       | No utc or local before dtm           | 3.0       |
| mart_frt.vw_inv_dtl        | aprvd_dtm          | No utc or local before dtm           | 3.0       |
| mart_pay.vw_pmt_register   | posted_dtm         | No utc or local before dtm           | 3.0       |
| mart_shp.vw_on_time        | actl_dlvry_dtm     | No utc or local before dtm           | 3.0       |
| mart_shp.vw_tndr_perf      | tend_cnt           | Tender is tndr, not tend             | 3.0       |
| mart_shp.vw_tndr_perf      | tend_accepted_cnt  | Tender is tndr, not tend             | 3.0       |
| mart_shp.vw_tndr_perf      | hazmat_ind         | Ends in ind, not flag                | 2.0       |

#### Appendix C. Parcel names

These are worked out from the rules above, so use them as they are. For any other parcel name, the abbreviations are in DW_Abbreviations_v3.0.xlsx.

##### Tables, all in the dw schema

| **What it is**                     | **Name**                    | **Notes**                                         |
|------------------------------------|-----------------------------|---------------------------------------------------|
| Parcel invoice fact                | fact_pcl_inv                | One row per carrier invoice                       |
| Parcel package fact                | fact_pcl_pkg                | One row per tracking number                       |
| Parcel charge fact                 | fact_pcl_chrg               | One row per charge on a tracking number           |
| Parcel service dimension           | dim_pcl_svc                 | Ground, express and so on. Only parcel uses it    |
| Monthly snapshot of package volume | fact_pcl_pkg_vol_snap_mthly | One row per client, carrier and zone at month end |

##### Columns

| **In table**  | **What it is**                                                                 | **Name**             | **Data type** |
|---------------|--------------------------------------------------------------------------------|----------------------|---------------|
| fact_pcl_inv  | Invoice date key. Points to the date dimension                                 | inv_date_key         | int           |
| fact_pcl_inv  | Shipper account number. The client's account with the carrier                  | shpr_acct_nbr        | varchar(30)   |
| fact_pcl_inv  | Invoice received date and time. When the file landed on our server, UTC        | inv_rcvd_utc_dtm     | datetime2(0)  |
| fact_pcl_pkg  | Surrogate key of the package row                                               | pcl_pkg_key          | bigint        |
| fact_pcl_pkg  | Tracking number                                                                | trkg_nbr             | varchar(30)   |
| fact_pcl_pkg  | Zone code                                                                      | zone_cd              | varchar(10)   |
| fact_pcl_pkg  | Actual weight. Scale weight, pounds                                            | actl_wt              | decimal(10,2) |
| fact_pcl_pkg  | Dimensional weight, pounds. Length x width x height over the carrier's divisor | dmnsl_wt             | decimal(10,2) |
| fact_pcl_pkg  | Billed weight, pounds. The one the carrier charged on                          | bld_wt               | decimal(10,2) |
| fact_pcl_pkg  | Package length, inches                                                         | pkg_len_msr          | decimal(7,2)  |
| fact_pcl_pkg  | Package width, inches                                                          | pkg_width_msr        | decimal(7,2)  |
| fact_pcl_pkg  | Package height, inches                                                         | pkg_hgt_msr          | decimal(7,2)  |
| fact_pcl_pkg  | Declared value amount, US dollars                                              | decl_value_amt       | decimal(12,2) |
| fact_pcl_pkg  | Residential delivery flag                                                      | resi_dlvry_flag      | char(1)       |
| fact_pcl_pkg  | Address correction flag                                                        | addr_correction_flag | char(1)       |
| fact_pcl_pkg  | Guaranteed service refund eligible flag                                        | gsr_elig_flag        | char(1)       |
| fact_pcl_pkg  | Actual pickup date and time. Carrier scan, local to the pickup                 | actl_pkup_local_dtm  | datetime2(0)  |
| fact_pcl_pkg  | Actual delivery date and time. Carrier scan, local to the delivery             | actl_dlvry_local_dtm | datetime2(0)  |
| fact_pcl_chrg | Charge type code                                                               | chrg_type_cd         | varchar(10)   |
| fact_pcl_chrg | Published charge amount, US dollars                                            | publ_chrg_amt        | decimal(12,2) |
| fact_pcl_chrg | Net charge amount, US dollars                                                  | net_chrg_amt         | decimal(12,2) |
| fact_pcl_chrg | Net charge amount in the invoice currency                                      | net_chrg_txn_amt     | decimal(12,2) |
| fact_pcl_chrg | Currency code of the invoice, USD or CAD                                       | txn_crncy_cd         | varchar(10)   |
| fact_pcl_chrg | Exchange rate, invoice currency to US dollars                                  | exch_rate            | decimal(12,6) |

##### What is not listed

Everything else on these tables follows the rules. The other surrogate keys are pcl_inv_key, pcl_chrg_key and pcl_pkg_vol_key (bigint) and pcl_svc_key (int), by 8.1. A table that points to one of these tables uses the same key name, by 8.2. Every table ends with the four audit columns in 8.6. Parcel views go in mart_pcl. A daily load job for the invoice fact would be job_pcl_fact_pcl_inv_load_dly.

## Standards\_Change\_Requests\_2026Q3.xlsx

[Open the file](output/Standards_Change_Requests_2026Q3.xlsx) · Excel workbook, 14 KB

**Sheet: Requests**

| CR | Received | From | Kind | Request | Why | Answer | Reason | Decided by | Decided on | Where it went |
|---|---|---|---|---|---|---|---|---|---|---|
| CR-058 | 2026-07-06 | Yuki Rogers | Rule | Say what clock a datetime column is on | An EDI 214 delivery time is local to the dock and the received time is our server. Both are just \_dtm. Two clients have already asked why loads look like they delivered before they arrived. | Approved | New datetime columns say utc or local right before dtm. utc is our servers and mailboxes. local is the clock where it happened. Existing columns keep their names. | Design review | 2026-09-30 | Standard 6.1, 8.4, 8.6, section 7 and Appendix B. Abbreviations tab (utc). Class words tab (dtm) |
| CR-059 | 2026-07-09 | Lorraine Graham | Rule | Let flags start with is\_, like is\_duplicate | Reads better in reports. | Declined | Every flag we have ends in flag, and the class word always goes last. Duplicate stays dup\_flag. | Design review | 2026-09-30 | No change |
| CR-060 | 2026-07-14 | Rachel Crawford | Rule | Rule for amounts in Canadian dollars | Three clients now have Canadian carriers. Nothing says whether an amt column is USD or CAD. | Approved | A plain amt is always US dollars. An amount in the invoice currency gets txn right before amt, and its table also carries txn\_crncy\_cd and exch\_rate. | Design review | 2026-09-30 | Standard 6.1, 6.5, section 7 and Appendix B. Class words tab (amt) |
| CR-061 | 2026-07-21 | Olivia Jacobs | Abbreviation | Add overcharge = ovchg and undercharge = undchg | Audit wants both as amounts next year. | Approved with change | ovchg is in as you asked. undchg is six letters and the limit is five, so undercharge is udchg. | Wei Hill | 2026-10-16 | Abbreviations tab |
| CR-062 | 2026-07-22 | Joseph Rose | Rule | Add a prefix for columnstore indexes | Section 5 only has ix and ux. I've been using cci\_ plus the table name. | Approved | One columnstore index per table, so cci\_ and the table name is all it needs. | Design review | 2026-09-30 | Standard section 5 (table) and 5.3 |
| CR-063 | 2026-07-30 | Lorraine Graham | Abbreviation | Add customer = cust | Clients call themselves customers and I keep typing it. | Declined | Here the shipper we audit for is a client. Customer gets read as the client's own customer. Please use client, clnt. | Wei Hill | 2026-10-16 | No change. Already on the Do not use tab |
| CR-064 | 2026-08-04 | Yuki Rogers | Rule | Name the type 2 columns | 8.5 says effective dates and a flag but not what to call them. dim\_rate\_agrmt doesn't match the other two. | Approved | The names are eff\_start\_dt, eff\_end\_dt and curr\_flag, same as dim\_clnt and dim\_carr. The open row ends 9999-12-31, never null. dim\_rate\_agrmt keeps its names. | Design review | 2026-09-30 | Standard 8.5 and Appendix B |
| CR-065 | 2026-08-11 | Joseph Rose | Rule | Put how often it runs in the job name | I have to open the job to find out if it's daily or monthly. | Approved | Job names now end in dly, wkly, mthly or adhoc. You are renaming the current jobs by year end. | Design review | 2026-09-30 | Standard section 5 (table) and 5.2 |
| CR-066 | 2026-08-12 | Olivia Jacobs | Abbreviation | Put consignee on the list | It's in the warehouse already but not on the list, and I've seen it two ways. Either is fine with me. | Approved | cnsgn is in 12 columns and consg in 3, so cnsgn goes on the list. The 3 keep their names. | Wei Hill | 2026-10-16 | Abbreviations tab. Standard Appendix B |
| CR-067 | 2026-08-12 | Olivia Jacobs | Abbreviation | Put detention and tender on the list | Same problem as consignee. | Approved | Detention is detn (4 columns, against 2 for det). Tender is tndr (9 columns, against 2 for tend). The other 4 columns keep their names. | Wei Hill | 2026-10-16 | Abbreviations tab. Standard Appendix B |
| CR-068 | 2026-08-20 | Yuki Rogers | Rule | Change the ending for monthly tables | \_mth only covers monthly and you can't tell it's a snapshot. Weekly ones are coming. | Approved | Snapshots now end in snap\_dly, snap\_wkly or snap\_mthly. The two mth tables keep their names. | Design review | 2026-09-30 | Standard section 5 (table), 5.4, 8.1 and Appendix B |
| CR-069 | 2026-08-27 | Lorraine Graham | Rule | Plain English column names in the mart views | Clients see vw columns in Power BI. I rename them by hand every time. | Deferred | Not yet. It depends on whether we build a Power BI semantic model, and we won't know before the 2027 budget is set. Back on the agenda in January. | Design review | 2026-09-30 | No change |
| CR-070 | 2026-09-02 | Rachel Crawford | Rule | Rule for carrier bank account numbers | The bank asked how we keep them out of reporting. Nothing in the standard says. | Approved | Full account and routing numbers stop at staging and never go in dw, ref or a mart. The last four digits are allowed, in a column ending in last4\_nbr. | Design review | 2026-09-30 | Standard 6.1 and 6.6 |
| CR-071 | 2026-09-08 | Rachel Crawford | Abbreviation | Add currency = curr and exchange = exch | Goes with CR-060. | Approved with change | exch is in as you asked. curr already means current, so currency is crncy. | Wei Hill | 2026-10-16 | Abbreviations tab |
| CR-072 | 2026-09-14 | Zachary Burns | Rule | New subject area for parcel, code pcl | Parcel audit goes live in January. Build starts November 2. | Approved | Parcel gets its own subject area, code pcl. Everything else about it follows the rules we have. | Design review | 2026-09-30 | Standard 3.1 and 3.2 |
| CR-073 | 2026-09-14 | Zachary Burns | Abbreviation | Add the parcel terms on the Parcel terms tab | 40 words out of the carrier invoice files. Some may be on the list already, I didn't check them all. | Approved with change | Of the 40 terms, 23 are in as asked, 4 are in with a different abbreviation, 7 were already on the list and 6 are declined. Each one is answered on the Parcel terms tab. | Wei Hill | 2026-10-16 | Abbreviations tab. Do not use tab (incentive). Standard Appendix B (surcharge) |
| CR-074 | 2026-09-15 | Zachary Burns | Rule | Raise the 30-character limit | Parcel surcharge names will hit it. | Approved | The limit is now 40 for tables, views and columns. The 30 came from Oracle, which has been gone since 2022. | Design review | 2026-09-30 | Standard section 4 and 5.3 |
| CR-075 | 2026-09-16 | Zachary Burns | Rule | Class word for package length, width and height. Also say what unit wt is in | Carriers send inches and pounds. One Canadian carrier sends kilos. | Approved | New class word msr for length, width and height, always in inches. wt is always pounds, so kilos are converted on the way in. | Design review | 2026-09-30 | Standard 6.4 and section 7. Class words tab (msr, wt) |
| CR-076 | 2026-09-22 | Zachary Burns | Rule | Work out the main parcel names in the standard | See the Parcel names tab. Lars George is doing the build and he's new to us. | Approved | All 29 names are worked out, with their data types. | Design review | 2026-09-30 | Standard Appendix C |
| CR-077 | 2026-09-25 | Joseph Rose | Rule | Does a view name carry the subject area code? | Section 5 says vw\_&lt;noun&gt;. Zachary read it one way and I read it the other. | Already covered | No, it doesn't. The mart schema already says which subject area it is. Section 5 now says so. | Design review | 2026-09-30 | Standard 5.5 |

**Sheet: Parcel terms**

| CR | Term | What it is | Zachary's abbreviation | Zachary's note | Answer | Approved form | Reason |
|---|---|---|---|---|---|---|---|
| CR-073 | additional handling surcharge | Carrier fee for heavy, long or odd-shaped packages | ahs | Carriers use AHS | Approved | ahs | The carriers call it AHS. |
| CR-073 | address correction | Fee when the carrier fixes a bad address | adcor | Just something I made up | Declined | addr\_correction | Only terms the trade calls by initials get one short form. Build this from address (addr) and correction, which is spelled out. |
| CR-073 | commercial | Delivery to a business address | comm |   | Approved with change | cmrcl | comm already means commission. |
| CR-073 | consolidation | Several packages billed as one shipment | consl |   | Approved | consl | Short enough, easy to read and not taken. |
| CR-073 | declared | As in declared value | decl |   | Approved | decl | Short enough, easy to read and not taken. |
| CR-073 | delivery |   | dlv |   | Already covered | dlvry | On the list since 1.0 as dlvry. One word gets one abbreviation. |
| CR-073 | delivery area surcharge | Fee for remote ZIP codes | das | Carriers use DAS | Approved | das | The carriers call it DAS. |
| CR-073 | dimensional | As in dimensional weight | dim | What everybody calls it | Approved with change | dmnsl | dim is already the prefix on every dimension table. |
| CR-073 | discount |   | disc |   | Already covered | dscnt | On the list since 1.0 as dscnt. |
| CR-073 | domestic |   | dom |   | Approved | dom | Common short form, and not taken. |
| CR-073 | eligible |   | elig |   | Approved | elig | Short enough, easy to read and not taken. |
| CR-073 | express | Air service levels | exp |   | Approved with change | exprs | exp already means expense. |
| CR-073 | ground |   | grnd |   | Approved | grnd | Follows the rules, and not taken. |
| CR-073 | guaranteed service refund | Money back when a package is late | gsr | Carriers use GSR | Approved | gsr | The carriers call it GSR. |
| CR-073 | height |   | hgt |   | Approved | hgt | Follows the rules, and not taken. |
| CR-073 | hundredweight | Multi-package rate by the hundred pounds | cwt |   | Already covered | cwt | On the list since 1.0, same form you asked for. |
| CR-073 | incentive | The carriers' word for a discount tier | incnt |   | Declined | dscnt | It means the same thing as discount here, so we use one word. Incentive is now on the Do not use tab. |
| CR-073 | international |   | intl |   | Approved | intl | Common short form, and not taken. |
| CR-073 | label |   | lbl |   | Declined | label | Five letters or fewer, so it is spelled out. |
| CR-073 | large package surcharge |   | lps | Carriers use LPS | Approved | lps | The carriers call it LPS. |
| CR-073 | length |   | len |   | Approved | len | Common short form, and not taken. |
| CR-073 | manifest | End of day list the shipper sends the carrier | mnfst |   | Approved | mnfst | Follows the rules, and not taken. |
| CR-073 | minimum |   | min |   | Already covered | min | On the list since 1.0, same form you asked for. |
| CR-073 | oversize |   | ovsz |   | Approved | ovsz | Follows the rules, and not taken. |
| CR-073 | package | One box, one tracking number | pkg |   | Approved | pkg | Common short form, and not taken. |
| CR-073 | parcel |   | pcl | Same as the subject area code, CR-072 | Approved | pcl | Same word as the subject area code, so the two can match. |
| CR-073 | peak | Holiday season surcharges | pk |   | Declined | peak | Five letters or fewer, so it is spelled out. pk is also the primary key prefix. |
| CR-073 | pickup |   | pu |   | Already covered | pkup | On the list since 1.0 as pkup. |
| CR-073 | published | List price before our client's discount | publ |   | Approved | publ | Short enough, easy to read and not taken. |
| CR-073 | refund |   | rfnd |   | Approved | rfnd | Follows the rules, and not taken. |
| CR-073 | residential |   | resi | Carriers and clients both say resi | Approved | resi | Carriers and clients both say resi. |
| CR-073 | return | Package coming back to the shipper | rtn |   | Approved | rtn | Common short form, and not taken. |
| CR-073 | saturday | Saturday delivery and pickup fees | sat |   | Approved | sat | Common short form, and not taken. |
| CR-073 | shipper |   | shpr |   | Already covered | shpr | On the list since 1.0, same form you asked for. |
| CR-073 | signature | Signature required fees | sig |   | Approved | sig | Common short form, and not taken. |
| CR-073 | surcharge |   | schg | Seen it in the fuel view | Approved with change | srchg | We had it two ways. srchg is in 5 columns and schg in 3, so srchg goes on the list. |
| CR-073 | tracking |   | trkg |   | Approved | trkg | Follows the rules, and not taken. |
| CR-073 | volume |   | vol |   | Already covered | vol | On the list since 1.0, same form you asked for. |
| CR-073 | width |   | wid |   | Declined | width | Five letters or fewer, so it is spelled out. |
| CR-073 | zone | Rate zone, 2 to 8 and up | zn |   | Declined | zone | Five letters or fewer, so it is spelled out. |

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
