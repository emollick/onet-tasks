# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-100\_Database\_Development\_Standard\_v4.2.docx

[Open the file](inputs/DBS-100_Database_Development_Standard_v4.2.docx) · Word document, 41 KB

**DBS-100 Database Development Standard**

| **Version**         | 4.2, effective 1 June 2026                                                       |
|---------------------|----------------------------------------------------------------------------------|
| **Standards Owner** | Michelle Salazar, Manager, Data Governance                                       |
| **Applies to**      | All company PostgreSQL databases in production: stemline, and any that follow it |
| **Next review**     | June 2027                                                                        |

#### 1. Scope

This standard applies to every table, view, function, index and grant in a production database, whoever wrote it and whenever it was written, except where a rule says otherwise. System schemas are out of scope. Partitions follow their parent table and are not reviewed separately.

Each rule has a number. Use the number in registers, change scripts and waivers.

#### 2. Naming

| **Rule**  | **Text**                                                                                                                                                                                                                                                                                                                                       |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **NM-01** | Tables and views are named in lower snake_case, as singular nouns, with no type prefix such as tbl or vw. Views start with v\_ and materialized views with mv\_. Objects created before 1 March 2021 keep their names. A name used by an outside party or a report stays available under the old name for at least one release after a rename. |

#### 3. Keys and constraints

| **Rule**  | **Text**                                                                                                                                                                                        |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **KY-01** | Every table has a primary key.                                                                                                                                                                  |
| **KY-02** | A surrogate key is bigint, generated as an identity column. integer keys, serial and bigserial are not used. Tables in the ref schema with fewer than 10,000 rows may use smaller integer keys. |
| **KY-03** | The business identifier of each entity in Appendix B is protected by a unique constraint.                                                                                                       |
| **KY-04** | A column that holds the key of another table has a foreign key to it. Tables that record the history of removed rows are exempt, as are tables replaced in full by an outside feed.             |
| **KY-05** | Foreign keys do not cascade deletes.                                                                                                                                                            |
| **KY-06** | No constraint is left in the NOT VALID state.                                                                                                                                                   |

#### 4. Data types

| **Rule**  | **Text**                                                                                                                                                                                                                                                                                      |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **DT-01** | A point in time is stored as timestamp with time zone (timestamptz). timestamp without time zone is not used. A change of type must keep the instant each row recorded.                                                                                                                       |
| **DT-02** | Table columns that hold money, prices, costs or exchange rates are numeric. Amounts are numeric(14,2). Unit prices, unit costs and rates are numeric(12,4). real, double precision and money are not used for them. Measurements such as weight, temperature and percentages are not covered. |
| **DT-03** | char(n) is used only for ISO country and currency codes. Other text is text.                                                                                                                                                                                                                  |
| **DT-04** | JSON documents are stored as jsonb.                                                                                                                                                                                                                                                           |
| **DT-05** | Yes/no flags are boolean, not null. A char(1) flag is recorded under this rule and not under DT-03.                                                                                                                                                                                           |

#### 5. Indexes

| **Rule**  | **Text**                                                                                                                                                            |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **IX-01** | Every foreign key column is the leading column of an index. Foreign keys to tables in the ref schema are exempt.                                                    |
| **IX-02** | An index that is the same as another, or is the leading part of another, is removed. Unique, partial and special operator class indexes are judged on what they do. |
| **IX-03** | Invalid indexes are removed or rebuilt.                                                                                                                             |

#### 6. Functions

| **Rule**  | **Text**                                                                                                  |
|-----------|-----------------------------------------------------------------------------------------------------------|
| **PR-01** | A SECURITY DEFINER function sets its own search_path, and PUBLIC has no right to execute it.              |
| **PR-02** | Dynamic SQL is built with format() and bound parameters, not by joining strings.                          |
| **PR-03** | Volatility is declared truthfully. A function that reads a table is not IMMUTABLE.                        |
| **PR-04** | A function does not swallow errors. WHEN OTHERS is followed by a raise or by a logged, specific response. |

#### 7. Security

| **Rule**  | **Text**                                                                                                                                                              |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **SC-01** | PUBLIC has no privileges on tables or views.                                                                                                                          |
| **SC-02** | Every object is owned by stemline_owner. No object is owned by a personal login.                                                                                      |
| **SC-03** | Privileges are granted to group roles, not to login roles.                                                                                                            |
| **SC-04** | A role used by an outside party reads only the rows of its own customer. The database enforces this with row-level security. The application is not relied on for it. |

#### 8. Audit and documentation

| **Rule**  | **Text**                                                                                                                                        |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| **AU-01** | Tables in procure, inbound and sales have created_at timestamptz not null default now(). Tables replaced in full by an outside feed are exempt. |
| **DC-01** | Every table has a comment saying what one row is.                                                                                               |

#### 9. Change scripts

CH-01 Scripts are plain SQL run with psql. They are named NN_PHASE_subject.sql, where NN is the run order and PHASE is PRE (applications up, before an outage), OUT (in the outage) or POST (applications up, after it).

CH-02 Each script opens with a comment block: purpose, objects, rule numbers, expected run time, and how to back it out. A back-out script with the same number and the ending \_backout is supplied wherever the change can be reversed.

CH-03 Each script sets lock_timeout and stops on the first error. It is one transaction, unless it holds statements PostgreSQL will not run in one.

CH-04 A script that changes or removes rows reports the counts before and after and stops if they are not as expected.

CH-05 After the last script, every object has the owner, grants and comment that this standard and the interface inventory call for.

#### 10. Reviews and waivers

A review produces a deviation register in Excel. It has one line for each object and rule, however many columns are affected. A register line carries: number, schema, object, rule, columns or items affected, what was found, severity, disposition, script number or waiver number, and remarks.

The dispositions are Corrected, Waived and Deferred. Waived means a waiver that is in force today. Deferred lines carry a reason, a target date and the waiver being asked for.

Where a rule cannot be met, or meeting it would do harm, the person responsible asks the Standards Owner for a waiver. Only the Standards Owner grants one. A waiver covers the object and rule it names and nothing else. It ends on its expiry date or when its conditions are no longer met, whichever comes first.

Changes to this standard are proposed to the Standards Owner in writing.

#### Appendix A. Severity

| **Severity** | **Rules**                                                            |
|--------------|----------------------------------------------------------------------|
| **Critical** | SC-01, SC-04, PR-01, PR-02, DT-02                                    |
| **Major**    | KY-01, KY-03, KY-04, KY-05, KY-06, DT-01, PR-03, PR-04, SC-02, SC-03 |
| **Minor**    | KY-02, NM-01, DT-03, DT-04, DT-05, IX-01, IX-02, IX-03, AU-01, DC-01 |

The severity of a line may be raised with a reason. It may not be lowered.

#### Appendix B. Business identifiers

| **Entity**         | **Table**              | **Identifier**        |
|--------------------|------------------------|-----------------------|
| **Grower**         | ref.grower             | Grower code           |
| **Variety**        | ref.variety            | Variety code          |
| **Purchase order** | procure.purchase_order | Purchase order number |
| **Shipment**       | inbound.shipment       | Air waybill number    |
| **Box**            | inbound.box            | Box barcode           |
| **Customs entry**  | inbound.customs_entry  | Entry number          |
| **Customer**       | sales.customer         | Account number        |
| **Sales order**    | sales.sales_order      | Order number          |
| **Invoice**        | sales.invoice          | Invoice number        |
| **Credit memo**    | sales."tblCreditMemo"  | Memo number           |
| **Claim**          | sales.claim            | Claim number          |

#### Appendix C. Version history

| **Version** | **Date**          | **Change**                                                                                       |
|-------------|-------------------|--------------------------------------------------------------------------------------------------|
| **3.0**     | 1 March 2021      | Naming rules added. Existing names kept.                                                         |
| **4.0**     | 12 September 2022 | Row-level security required for outside parties. Waiver register started in its present form.    |
| **4.1**     | 1 April 2024      | jsonb rule. Identity columns replace serial.                                                     |
| **4.2**     | 1 June 2026       | Audit column rule limited to business schemas. Register line defined as one object and one rule. |

## DBS-100\_waiver\_register.xlsx

[Open the file](inputs/DBS-100_waiver_register.xlsx) · Excel workbook, 6 KB

**Sheet: Register**

| DBS-100 waiver register. Kept by the Standards Owner. Last edited 2026-09-30. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Waiver | Object | Rule | Reason | Requested by | Approved by | Approved on | Expires | Conditions and notes | Status |
| W-003 | procure.purchase\_order | KY-04 | Grower key added in June 2022 | J. Morris | M. Salazar | 2021-11-15 | 2022-12-31 | Foreign key in place since 13 June 2022 | Closed |
| W-009 | sales."tblCreditMemo" | NM-01 | Table name is printed in the ledger vendor's export mapping | J. Richards | M. Salazar | 2022-01-24 | 2027-06-30 | Name only | Approved |
| W-011 | inbound.scan\_event | KY-02 | Key change needs an outage; growth is slow | J. Richards | M. Salazar | 2023-11-20 | 2026-12-31 | Holds while the sequence is under 70% of the integer maximum. 44% used at approval. Owner reports quarterly. | Approved |
| W-014 | coldchain.temp\_reading | KY-01 | Append-only readings; duplicate reads from loggers are kept on purpose | F. Owens | M. Salazar | 2024-06-10 | 2027-06-30 | Review when partitions are next rebuilt | Approved |
| W-016 | sales.invoice\_line | KY-05 | Invoice rebuild tool relied on the cascade | J. Richards | M. Salazar | 2024-01-08 | 2026-06-30 | Tool to be retired by expiry. Retired 12 May 2026. | Approved |
| W-018 | sales.claim\_photo | KY-05 | A photo row has no meaning without its claim | F. Owens | M. Salazar | 2025-03-17 | 2027-03-31 |   | Approved |
| W-020 | util.fn\_run\_extract | PR-02 | Called only by our own scheduler | J. Richards |   |   |   | Returned with questions 9 Sep 2025 | Requested |
| W-021 | sales.invoice\_line | DT-02 | Wait for ledger interface phase 2 | C. Gordon | M. Salazar | 2025-02-03 | 2026-08-31 | Phase 2 went live 17 Aug 2026 | Approved |
| W-023 | inbound.flight\_arrival\_tmp | KY-01, DC-01 | Trial of the arrival board | J. Richards | M. Salazar | 2025-02-03 | 2025-05-04 | 90 days | Approved |
| W-024 | ref.variety | KY-02 | Integer key | F. Owens |   |   |   | Not needed, see KY-02 exemption | Withdrawn |

## October\_outage\_and\_rehearsal\_timings.eml

[Open the file](inputs/October_outage_and_rehearsal_timings.eml) · email, 2 KB

```
From: Justin Morris <justin.morris@biscaynestem.example>
To: Leilani Scott <leilani.scott@biscaynestem.example>
Cc: Folake Owens <folake.owens@biscaynestem.example>
Date: Fri, 09 Oct 2026 16:42:00 -0400
Subject: October outage and rehearsal timings

Leilani,

Here is what I can give you for the stemline work.

The outage. Applications stop at 22:00 on Saturday 24 October. I need until 22:15 to drain connections and take the snapshot. Your scripts can run from 22:15 to 00:15 on Sunday. Operations then test until 01:00, and the farms start posting again at 02:00. I run one script at a time; two at once saturates the volume and neither goes faster.

Before and after. The holiday and Valentine's freeze starts Monday 9 November and runs through Monday 22 February. No schema changes of any kind in that time. The next outage is Saturday 27 February, same hours. Until the freeze I can run scripts with the applications up on any weeknight from 21:00 to 04:00, as long as nothing holds a lock that blocks reads or writes for more than five seconds.

Timings. I restored last month's backup on the standby hardware and measured:
  - a statement that rewrites a table writes 0.85 GB of table per minute, and then builds that table's indexes at 1.5 GB per minute
  - a check that only reads the table (validating a constraint, for example) covers 7 GB per minute
  - CREATE INDEX CONCURRENTLY with the applications up builds about 0.6 GB per minute
Sizes are in the catalog extract. I did not rehearse any particular script.

Disk. The data volume had 98 GB free this morning. Paging starts at 40 GB free and I will not go below that. More disk is on order for January.

The UAT copy I sent you is a cut-down copy of Friday morning's production, with names masked. Reference tables have fewer growers and varieties than production but the rows are real. It restores on any PostgreSQL 16. Load the globals file first.

Jacob asked me to tell you he is out from the 19th through the 30th.

Justin Morris
Database Administrator
Biscayne Stem Importers, LLC
```

## stemline\_catalog\_extract\_2026-10-09.xlsx

[Open the file](inputs/stemline_catalog_extract_2026-10-09.xlsx) · Excel workbook, 16 KB

**Sheet: Objects**

| stemline (production), extracted 2026-10-09 06:40 ET. created\_on comes from the migration log. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| schema | object | type | created\_on | rows | table\_size\_gb | index\_size\_gb | last\_write |
| ref | country | table | 2017-09-11 | 38 | 0 | 0 | 2022-03-01 |
| ref | currency | table | 2017-09-11 | 11 | 0 | 0 | 2021-08-19 |
| ref | fx\_rate | table | 2017-09-11 | 11904 | 0.0009 | 0.0006 | 2026-10-09 |
| ref | site | table | 2018-01-22 | 5 | 0 | 0 | 2025-02-11 |
| ref | grower | table | 2017-09-11 | 641 | 0.0002 | 0 | 2026-10-06 |
| ref | grower\_merge | table | 2022-05-16 | 4 | 0 | 0 | 2025-06-09 |
| ref | variety | table | 2017-09-11 | 2318 | 0.0003 | 0.0001 | 2026-09-29 |
| ref | carrier | table | 2017-09-11 | 14 | 0 | 0 | 2024-07-08 |
| procure | purchase\_order | table | 2018-04-03 | 121907 | 0.017 | 0.0088 | 2026-10-09 |
| procure | purchase\_order\_line | table | 2018-04-03 | 611452 | 0.061 | 0.0294 | 2026-10-09 |
| procure | GrowerForecast | table | 2023-02-20 | 31208 | 0.0024 | 0 | 2026-10-05 |
| inbound | shipment | table | 2018-01-22 | 212480 | 0.029 | 0.0153 | 2026-10-09 |
| inbound | box | table | 2018-01-22 | 41886114 | 4.9 | 6.17 | 2026-10-09 |
| inbound | scan\_event | table | 2019-08-12 | 62118407 | 9.4 | 7.1 | 2026-10-09 |
| inbound | box\_exceptions | table | 2022-06-13 | 604118 | 0.066 | 0.0435 | 2026-10-09 |
| inbound | customs\_entry | table | 2018-01-22 | 212211 | 0.024 | 0.0153 | 2026-10-09 |
| inbound | usda\_inspection | table | 2019-03-04 | 71330 | 0.0058 | 0.0034 | 2026-10-08 |
| inbound | flight\_arrival\_tmp | table | 2025-02-03 | 412 | 0.0001 | 0 | 2026-10-09 |
| sales | customer | table | 2017-09-11 | 5639 | 0.0008 | 0.0003 | 2026-10-09 |
| sales | customer\_contact | table | 2017-09-11 | 9204 | 0.0012 | 0.0004 | 2026-10-07 |
| sales | sales\_order | table | 2017-09-11 | 8234417 | 2.4 | 0.684 | 2026-10-09 |
| sales | order\_line | table | 2017-09-11 | 96121906 | 24.5 | 5 | 2026-10-09 |
| sales | invoice | table | 2017-09-11 | 11843102 | 3.1 | 1.24 | 2026-10-09 |
| sales | invoice\_line | table | 2017-09-11 | 138410662 | 36.2 | 10.2 | 2026-10-09 |
| sales | tblCreditMemo | table | 2022-01-17 | 184209 | 0.021 | 0.0133 | 2026-10-08 |
| sales | claim | table | 2019-05-20 | 318440 | 0.058 | 0.0306 | 2026-10-09 |
| sales | claim\_photo | table | 2023-04-10 | 61480 | 0.0081 | 0.003 | 2026-10-09 |
| sales | standing\_order | table | 2020-02-10 | 14022 | 0.0014 | 0.0007 | 2026-10-09 |
| sales | standing\_allocation | table | 2020-02-10 | 118021550 | 9.8 | 7.8 | 2026-10-09 |
| sales | price\_list | table | 2018-06-25 | 388 | 0.0001 | 0 | 2026-10-01 |
| sales | price\_list\_item | table | 2024-01-29 | 209114 | 0.013 | 0.01 | 2026-10-01 |
| coldchain | logger | table | 2021-09-06 | 1204 | 0.0001 | 0.0001 | 2026-09-21 |
| coldchain | temp\_reading | partitioned table (17 monthly partitions) | 2021-09-06 | 902114380 | 52.3 | 27.1 | 2026-10-09 |
| coldchain | logger\_message | table | 2021-09-06 | 190216322 | 71.8 | 13.9 | 2026-10-09 |
| coldchain | probe\_check | table | 2023-11-27 | 8990 | 0.0007 | 0.0004 | 2026-10-09 |
| etl | job\_run | table | 2018-01-22 | 48512 | 0.0046 | 0.0012 | 2026-10-09 |
| etl | edi\_message | table | 2020-08-03 | 1014206 | 6.2 | 0.089 | 2026-10-09 |
| notify | outbox | table | 2020-10-19 | 7021188 | 2.9 | 0.261 | 2026-10-09 |
| sales | mv\_daily\_sales | materialized view | 2021-11-08 | 2911804 | 0.22 | 0.0699 | 2026-10-09 |
| sales | v\_invoice\_margin | view | 2021-05-03 |   |   |   |   |
| sales | vwOpenOrders | view | 2020-11-09 |   |   |   |   |
| portal | v\_order\_status | view | 2022-09-12 |   |   |   |   |
| portal | v\_invoice | view | 2022-09-12 |   |   |   |   |
| coldchain | v\_silent\_logger | view | 2022-02-14 |   |   |   |   |
| inbound | v\_receiving\_today | view | 2021-07-19 |   |   |   |   |
| inbound | v\_exception\_aging | view | 2022-06-13 |   |   |   |   |

**Sheet: Indexes**

| From pg\_index and pg\_stat\_user\_indexes. |   |   |   |   |   |
|---|---|---|---|---|---|
| schema | table | index | size\_gb | scans\_since\_2026-01-01 | indisvalid |
| ref | country | country\_pkey | 0 | 340363 | yes |
| ref | currency | currency\_pkey | 0 | 158976 | yes |
| ref | fx\_rate | fx\_rate\_pkey | 0.0003 | 414802 | yes |
| ref | fx\_rate | uq\_fx\_rate\_currency\_date | 0.0003 | 683354 | yes |
| ref | site | site\_pkey | 0 | 51431 | yes |
| ref | grower | grower\_pkey | 0 | 76754 | yes |
| ref | grower | uq\_grower\_code | 0 | 861968 | yes |
| ref | grower\_merge | grower\_merge\_pkey | 0 | 562713 | yes |
| ref | variety | variety\_pkey | 0.0001 | 99502 | yes |
| ref | variety | uq\_variety\_code | 0.0001 | 384252 | yes |
| ref | carrier | carrier\_pkey | 0 | 611897 | yes |
| procure | purchase\_order | purchase\_order\_pkey | 0.0029 | 61616 | yes |
| procure | purchase\_order | uq\_purchase\_order\_no | 0.0029 | 532884 | yes |
| procure | purchase\_order | ix\_purchase\_order\_grower | 0.0029 | 225927 | yes |
| procure | purchase\_order\_line | purchase\_order\_line\_pkey | 0.0147 | 40117 | yes |
| procure | purchase\_order\_line | uq\_po\_line | 0.0147 | 90922 | yes |
| inbound | shipment | shipment\_pkey | 0.0051 | 455510 | yes |
| inbound | shipment | ix\_shipment\_awb | 0.0051 | 439285 | yes |
| inbound | shipment | ix\_shipment\_flight | 0.0051 | 74048 | yes |
| inbound | box | box\_pkey | 0.92 | 988120443 | yes |
| inbound | box | uq\_box\_barcode | 1.3 | 922004118 | yes |
| inbound | box | ix\_box\_barcode | 1.3 | 30212 | yes |
| inbound | box | ix\_box\_barcode\_like | 1.3 | 188204 | yes |
| inbound | box | ix\_box\_shipment | 0.61 | 4090117 | yes |
| inbound | box | ix\_box\_packed\_on\_ccnew | 0.74 | 0 | no |
| inbound | scan\_event | scan\_event\_pkey | 1.4 | 40211873 | yes |
| inbound | scan\_event | uq\_scan\_event\_device | 2.9 | 911402288 | yes |
| inbound | scan\_event | ix\_scan\_event\_box | 1.4 | 7740126 | yes |
| inbound | scan\_event | ix\_scan\_event\_day | 1.4 | 401822 | yes |
| inbound | box\_exceptions | box\_exceptions\_pkey | 0.0145 | 253153 | yes |
| inbound | box\_exceptions | ix\_box\_exceptions\_scan | 0.0145 | 95919 | yes |
| inbound | box\_exceptions | ix\_box\_exceptions\_open | 0.0145 | 578614 | yes |
| inbound | customs\_entry | customs\_entry\_pkey | 0.0051 | 445940 | yes |
| inbound | customs\_entry | uq\_customs\_entry\_no | 0.0051 | 62781 | yes |
| inbound | customs\_entry | ix\_customs\_entry\_shipment | 0.0051 | 867817 | yes |
| inbound | usda\_inspection | usda\_inspection\_pkey | 0.0017 | 593721 | yes |
| inbound | usda\_inspection | ix\_usda\_inspection\_shipment | 0.0017 | 130615 | yes |
| sales | customer | customer\_pkey | 0.0001 | 234883 | yes |
| sales | customer | uq\_customer\_account | 0.0001 | 662059 | yes |
| sales | customer\_contact | customer\_contact\_pkey | 0.0002 | 658711 | yes |
| sales | customer\_contact | ix\_contact\_customer | 0.0002 | 612116 | yes |
| sales | sales\_order | sales\_order\_pkey | 0.18 | 40017233 | yes |
| sales | sales\_order | uq\_sales\_order\_no | 0.25 | 9120441 | yes |
| sales | sales\_order | ix\_sales\_order\_customer | 0.25 | 3301992 | yes |
| sales | sales\_order | ix\_sales\_order\_open | 0.004 | 17400218 | yes |
| sales | order\_line | order\_line\_pkey | 2.1 | 90114520 | yes |
| sales | order\_line | uq\_order\_line | 2.9 | 71200418 | yes |
| sales | invoice | invoice\_pkey | 0.26 | 88120774 | yes |
| sales | invoice | ix\_invoice\_customer | 0.36 | 4120077 | yes |
| sales | invoice | ix\_invoice\_order | 0.26 | 3390112 | yes |
| sales | invoice | ix\_invoice\_usd | 0.36 | 12 | yes |
| sales | invoice\_line | invoice\_line\_pkey | 3 | 2211904 | yes |
| sales | invoice\_line | uq\_invoice\_line | 4.2 | 60418339 | yes |
| sales | invoice\_line | ix\_invoice\_line\_invoice | 3 | 118204 | yes |
| sales | tblCreditMemo | tblCreditMemo\_pkey | 0.0044 | 65667 | yes |
| sales | tblCreditMemo | uq\_credit\_memo\_no | 0.0044 | 605936 | yes |
| sales | tblCreditMemo | ix\_credit\_memo\_invoice | 0.0044 | 614784 | yes |
| sales | claim | claim\_pkey | 0.0076 | 416749 | yes |

… (29 more rows in the original file)

**Sheet: Sequences**

| Month-end readings kept by the monitoring job. |   |   |
|---|---|---|
| sequence | read\_on | last\_value |
| inbound.scan\_event\_scan\_event\_id\_seq | 2025-10-31 | 1686664449 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2025-11-30 | 1716628439 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2025-12-31 | 1749250708 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-01-31 | 1786996332 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-02-28 | 1840254276 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-03-31 | 1871800735 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-04-30 | 1910854322 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-05-31 | 1959769862 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-06-30 | 1986777483 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-07-31 | 2011536732 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-08-31 | 2036414219 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-09-30 | 2062873956 |
| inbound.scan\_event\_scan\_event\_id\_seq | 2026-10-09 | 2071306418 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2025-10-31 | 97281377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2025-11-30 | 99111377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2025-12-31 | 101002377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-01-31 | 102893377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-02-28 | 104601377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-03-31 | 106492377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-04-30 | 108322377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-05-31 | 110213377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-06-30 | 112043377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-07-31 | 113934377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-08-31 | 115825377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-09-30 | 117655377 |
| sales.standing\_allocation\_standing\_allocation\_id\_seq | 2026-10-09 | 118204377 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2025-10-31 | 42635 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2025-11-30 | 44285 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2025-12-31 | 45990 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-01-31 | 47695 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-02-28 | 49235 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-03-31 | 50940 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-04-30 | 52590 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-05-31 | 54295 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-06-30 | 55945 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-07-31 | 57650 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-08-31 | 59355 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-09-30 | 61005 |
| sales.claim\_photo\_claim\_photo\_id\_seq | 2026-10-09 | 61500 |
| etl.job\_run\_job\_run\_id\_seq | 2025-10-31 | 40280 |
| etl.job\_run\_job\_run\_id\_seq | 2025-11-30 | 41000 |
| etl.job\_run\_job\_run\_id\_seq | 2025-12-31 | 41744 |
| etl.job\_run\_job\_run\_id\_seq | 2026-01-31 | 42488 |
| etl.job\_run\_job\_run\_id\_seq | 2026-02-28 | 43160 |
| etl.job\_run\_job\_run\_id\_seq | 2026-03-31 | 43904 |
| etl.job\_run\_job\_run\_id\_seq | 2026-04-30 | 44624 |
| etl.job\_run\_job\_run\_id\_seq | 2026-05-31 | 45368 |
| etl.job\_run\_job\_run\_id\_seq | 2026-06-30 | 46088 |
| etl.job\_run\_job\_run\_id\_seq | 2026-07-31 | 46832 |
| etl.job\_run\_job\_run\_id\_seq | 2026-08-31 | 47576 |
| etl.job\_run\_job\_run\_id\_seq | 2026-09-30 | 48296 |
| etl.job\_run\_job\_run\_id\_seq | 2026-10-09 | 48512 |
| coldchain.probe\_check\_probe\_check\_id\_seq | 2025-10-31 | 5903 |
| coldchain.probe\_check\_probe\_check\_id\_seq | 2025-11-30 | 6173 |
| coldchain.probe\_check\_probe\_check\_id\_seq | 2025-12-31 | 6452 |
| coldchain.probe\_check\_probe\_check\_id\_seq | 2026-01-31 | 6731 |
| coldchain.probe\_check\_probe\_check\_id\_seq | 2026-02-28 | 6983 |
| coldchain.probe\_check\_probe\_check\_id\_seq | 2026-03-31 | 7262 |

… (7 more rows in the original file)

**Sheet: Key checks**

| Run on production 2026-10-09. |   |   |   |
|---|---|---|---|
| table | check | unit | result |
| inbound.shipment | awb\_no | rows / distinct | 212,480 / 212,197 |
| inbound.shipment | shipment\_id referenced by customs\_entry but missing | rows | 0 |
| sales.invoice | invoice\_no | rows / distinct | 11,843,102 / 11,843,102 |
| sales.invoice | round(sum(line\_amount) + freight\_amount, 2) differs from total\_amount | invoices | 0 |
| sales.invoice | total\_amount or freight\_amount not a whole number of cents | rows | 0 |
| sales.claim | grower\_id missing from ref.grower | rows | 1212 |
| sales.claim | of which 412 | rows | 488 |
| sales.claim | of which 518 | rows | 301 |
| sales.claim | of which 289 | rows | 246 |
| sales.claim | of which 377 | rows | 158 |
| sales.claim | of which 0 | rows | 19 |
| inbound.box | grower\_id missing from ref.grower | rows | 0 |
| coldchain.probe\_check | scan\_ref missing from inbound.scan\_event | rows | 0 |
| sales.order\_line | quantity &lt;= 0 | rows | 318406 |
| sales.order\_line | quantity &lt; 0 | rows | 0 |
| procure.GrowerForecast | (grower\_code, week\_start, variety\_code) repeated | rows | 0 |
| inbound.flight\_arrival\_tmp | (flight\_no, flight\_date) repeated | rows | 0 |
| inbound.flight\_arrival\_tmp | flight\_no or flight\_date is null | rows | 0 |
| sales.customer | on\_credit\_hold = 'Y' | rows | 214 |
| sales.customer | on\_credit\_hold = 'N' | rows | 5331 |
| sales.customer | on\_credit\_hold = 'y' | rows | 6 |
| sales.customer | on\_credit\_hold is null | rows | 88 |
| ref.grower | is\_active = 'Y' / 'N' / null | rows | 588 / 41 / 12 |
| sales.invoice\_line | order\_line\_id is null | rows | 0 |

**Sheet: Server**

| item | value |
|---|---|
| Server version | PostgreSQL 16.14 |
| Database TimeZone | America/New\_York (set on the database) |
| Data volume | 1.5 TB, 98 GB free on 2026-10-09 |
| WAL volume | 400 GB, separate |
| maintenance\_work\_mem | 8GB |
| max\_parallel\_maintenance\_workers | 4 |
| Standby | one streaming replica, same volume sizes |
| Extensions | plpgsql |

## stemline\_interface\_inventory.xlsx

[Open the file](inputs/stemline_interface_inventory.xlsx) · Excel workbook, 7 KB

**Sheet: Interfaces**

| Stemline interface inventory, revised 2026-09-22 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ref | Name | Runs as | Objects | Method | Schedule | Owner | Lead time for a change | Notes |
| J-01 | Air waybill import | etl\_loader | inbound.shipment, inbound.customs\_entry | COPY to a temporary table, then INSERT. loaded\_at is left to its default. | Nightly 02:15, rerun by hand after a failure | Folake Owens | 1 week |   |
| J-02 | Handheld gateway | stemline\_app | inbound.fn\_record\_scan, inbound.fn\_open\_exception | Function call per scan. Device buffer is posted again until acknowledged. | Continuous | Folake Owens | 2 weeks | Sends the handheld's own clock, which is set to the local time of its site. Returned id is held as a 64-bit integer. |
| J-03 | AgroVista grower forecast | etl\_loader | procure."GrowerForecast" | TRUNCATE, then COPY from file | Mondays 05:00 | AgroVista (vendor) | Vendor release, next one February 2027 | Table name is fixed in the vendor package |
| J-04 | Bank exchange rates | etl\_loader | ref.fx\_rate | INSERT | Daily 06:10 | Carmen Gordon | 1 week |   |
| J-05 | Ledger posting | etl\_loader | sales.invoice, sales.invoice\_line, sales.fn\_post\_invoice | Selects the day's invoices and posts each one. Invoices not selected stay OPEN. | Nightly 23:30 ET | Carmen Gordon | 1 week | Statement in the job file |
| J-06 | Daily sales refresh | jrichards | sales.mv\_daily\_sales | REFRESH MATERIALIZED VIEW CONCURRENTLY | Daily 05:10, cron on the BI server | Jacob Richards | 2 days | Runs under his own login |
| J-07 | Extract manifest | etl\_loader | util.fn\_run\_extract | Row counts for the bank extract | Nightly 01:00 | Carmen Gordon | 1 week |   |
| J-08 | Outbox sender | etl\_loader | notify.outbox | Reads unsent rows, sends the e-mail, stamps sent\_at | Every 2 minutes | Folake Owens | 1 week | Customers receive these |
| J-09 | EDI intake and audit | etl\_loader | etl.edi\_message | INSERT on receipt; nightly re-check of the digest | Continuous; audit 03:30 | Folake Owens | 2 weeks | Two supermarket contracts require the signed document to be reproducible for seven years |
| R-01 | Tableau | bi\_tableau | sales.v\_invoice\_margin, sales."vwOpenOrders", sales.mv\_daily\_sales, sales.invoice, inbound.box\_exceptions | SELECT | Working hours | Carmen Gordon | 1 month | About 40 workbooks |
| R-02 | Marketing contact list | cgordon | sales.customer\_contact | SELECT from her own login | Monthly | Carmen Gordon | 1 week | Still needed |
| P-01 | Customer portal | portal\_svc | portal.v\_order\_status, portal.v\_invoice, portal.fn\_submit\_claim | SELECT and function call. Sets app.customer\_id when a customer signs in and adds customer\_id to each query. | Continuous | Patrick Ford | 3 weeks | About 2,100 outside users |
| L-01 | Logger gateway | logger\_gw | coldchain.logger\_message, coldchain.temp\_reading | INSERT. received\_at is left to its default; reading\_at comes from the logger. | Continuous | Folake Owens | 2 weeks |   |
| L-02 | Cold chain alert | logger\_gw | coldchain.v\_silent\_logger | SELECT; pages the on-call engineer for each row | Every 15 minutes | Folake Owens | 1 week |   |
| B-01 | Arrival board | stemline\_app | inbound.fn\_arrival\_board | Function call for the dock screens | Every minute | Jacob Richards | 2 days |   |
| B-02 | Flight status feed | jrichards | inbound.flight\_arrival\_tmp | INSERT, UPDATE and DELETE from a script | Every 5 minutes | Jacob Richards | 2 days | Runs under his own login |
| A-01 | Stemline application | stemline\_app | All of procure, inbound and sales | ORM and functions, including sales.fn\_can\_ship at order release | Continuous | Patrick Ford | 3 weeks | Works out line\_amount itself and bills the rounded sum of the lines plus freight |

## stemline\_job\_statements.sql

[Open the file](inputs/stemline_job_statements.sql) · SQL code, 4 KB

```
-- Stemline scheduled job statements, as deployed. Exported from the scheduler 2026-10-09.
-- Login for each job is in the interface inventory.

-- J-01 Air waybill import -------------------------------------------------
CREATE TEMP TABLE awb_in (awb_no text, carrier_id smallint, flight_no text, flight_date date, origin_site text, boxes integer, arrived_at timestamptz);
\copy awb_in FROM 'awb_daily.csv' CSV HEADER
INSERT INTO inbound.shipment (awb_no, carrier_id, flight_no, flight_date, origin_site, boxes_manifested, arrived_at)
SELECT awb_no, carrier_id, flight_no, flight_date, origin_site, boxes, arrived_at FROM awb_in;

-- J-02 Handheld gateway ---------------------------------------------------
SELECT inbound.fn_record_scan($1, $2, $3, $4, $5, $6::timestamp);      -- site, device, device_seq, barcode, type, device clock
SELECT inbound.fn_open_exception($1, $2, $3);                          -- scan id from the call above, reason, note

-- J-03 AgroVista grower forecast (vendor package 7.2) ---------------------
TRUNCATE TABLE procure."GrowerForecast";
COPY procure."GrowerForecast" FROM STDIN WITH (FORMAT csv, HEADER true);

-- J-04 Bank exchange rates ------------------------------------------------
INSERT INTO ref.fx_rate (currency_code, rate_date, rate_to_usd, source) VALUES ($1, $2, $3, 'BANK-FIX');

-- J-05 Ledger posting -----------------------------------------------------
SELECT sales.fn_post_invoice(i.invoice_id)
  FROM sales.invoice i
 WHERE i.invoice_status = 'OPEN'
   AND i.invoice_date <= current_date
   AND round((SELECT sum(l.line_amount) FROM sales.invoice_line l WHERE l.invoice_id = i.invoice_id)::numeric + i.freight_amount::numeric, 2)
       = round(i.total_amount::numeric, 2);

-- J-06 Daily sales refresh ------------------------------------------------
REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_daily_sales;

-- J-07 Extract manifest ---------------------------------------------------
SELECT util.fn_run_extract('sales.invoice', 'invoice_date', current_date - 1, current_date);
SELECT util.fn_run_extract('sales.claim', 'opened_at', current_date - 1, current_date);
SELECT util.fn_run_extract('inbound.customs_entry', 'entry_date', current_date - 1, current_date);

-- J-08 Outbox sender ------------------------------------------------------
SELECT outbox_id, template_code, customer_id, body FROM notify.outbox WHERE sent_at IS NULL ORDER BY created_at LIMIT 500;
UPDATE notify.outbox SET sent_at = now() WHERE outbox_id = ANY ($1);

-- J-09 EDI intake and audit -----------------------------------------------
INSERT INTO etl.edi_message (partner_code, message_ref, payload, payload_sha256) VALUES ($1, $2, $3, $4);
SELECT edi_message_id FROM etl.edi_message
 WHERE encode(sha256(convert_to(payload::text, 'UTF8')), 'hex') <> payload_sha256;

-- P-01 Customer portal ----------------------------------------------------
SELECT set_config('app.customer_id', $1, false);
SELECT * FROM portal.v_order_status WHERE customer_id = $1 ORDER BY ship_on DESC LIMIT 50;
SELECT * FROM portal.v_invoice WHERE customer_id = $1 ORDER BY invoice_date DESC LIMIT 50;
SELECT portal.fn_submit_claim($1, $2, $3, $4);

-- L-01 Logger gateway -----------------------------------------------------
INSERT INTO coldchain.logger_message (logger_id, message_type, raw_text) VALUES ($1, $2, $3);
INSERT INTO coldchain.temp_reading (logger_id, reading_at, temp_c, humidity_pct) VALUES ($1, $2::timestamp, $3, $4);

-- L-02 Cold chain alert ---------------------------------------------------
SELECT serial_no, site_code, last_message_at FROM coldchain.v_silent_logger ORDER BY site_code;
```

## stemline\_prod\_globals\_2026-10-09.sql

[Open the file](inputs/stemline_prod_globals_2026-10-09.sql) · SQL code, 3 KB

```
--
-- PostgreSQL database cluster dump
--


SET default_transaction_read_only = off;

SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;

--
-- Roles
--

CREATE ROLE app_rw;
ALTER ROLE app_rw WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB NOLOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE bi_ro;
ALTER ROLE bi_ro WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB NOLOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE bi_tableau;
ALTER ROLE bi_tableau WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE cgordon;
ALTER ROLE cgordon WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE coldchain_rw;
ALTER ROLE coldchain_rw WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB NOLOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE etl_loader;
ALTER ROLE etl_loader WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE etl_rw;
ALTER ROLE etl_rw WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB NOLOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE jmorris;
ALTER ROLE jmorris WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE jrichards;
ALTER ROLE jrichards WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE logger_gw;
ALTER ROLE logger_gw WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE portal_ro;
ALTER ROLE portal_ro WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB NOLOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE portal_svc;
ALTER ROLE portal_svc WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE stemline_app;
ALTER ROLE stemline_app WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
CREATE ROLE stemline_owner;
ALTER ROLE stemline_owner WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB NOLOGIN NOREPLICATION NOBYPASSRLS;

--
-- User Configurations
--

--
-- User Config "bi_tableau"
--

ALTER ROLE bi_tableau SET statement_timeout TO '15min';

--
-- User Config "etl_loader"
--

ALTER ROLE etl_loader SET "TimeZone" TO 'UTC';
ALTER ROLE etl_loader SET statement_timeout TO '2h';

--
-- User Config "stemline_app"
--

ALTER ROLE stemline_app SET idle_in_transaction_session_timeout TO '60s';


--
-- Role memberships
--

GRANT app_rw TO jrichards WITH INHERIT TRUE GRANTED BY postgres;
GRANT app_rw TO stemline_app WITH INHERIT TRUE GRANTED BY postgres;
GRANT bi_ro TO bi_tableau WITH INHERIT TRUE GRANTED BY postgres;
GRANT bi_ro TO cgordon WITH INHERIT TRUE GRANTED BY postgres;
GRANT coldchain_rw TO logger_gw WITH INHERIT TRUE GRANTED BY postgres;
GRANT etl_rw TO etl_loader WITH INHERIT TRUE GRANTED BY postgres;
GRANT portal_ro TO portal_svc WITH INHERIT TRUE GRANTED BY postgres;
GRANT stemline_owner TO jmorris WITH INHERIT TRUE GRANTED BY postgres;







--
-- PostgreSQL database cluster dump complete
--
```

## stemline\_prod\_schema\_2026-10-09.sql

[Open the file](inputs/stemline_prod_schema_2026-10-09.sql) · SQL code, 117 KB

```
--
-- PostgreSQL database dump
--


-- Dumped from database version 16.14
-- Dumped by pg_dump version 16.14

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

--
-- Name: stemline; Type: DATABASE; Schema: -; Owner: postgres
--

CREATE DATABASE stemline WITH TEMPLATE = template0 ENCODING = 'UTF8' LOCALE_PROVIDER = libc LOCALE = 'C.UTF-8';


ALTER DATABASE stemline OWNER TO postgres;

\connect stemline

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

--
-- Name: stemline; Type: DATABASE PROPERTIES; Schema: -; Owner: postgres
--

ALTER DATABASE stemline SET "TimeZone" TO 'America/New_York';


\connect stemline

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

--
-- Name: coldchain; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA coldchain;


ALTER SCHEMA coldchain OWNER TO stemline_owner;

--
-- Name: etl; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA etl;


ALTER SCHEMA etl OWNER TO stemline_owner;

--
-- Name: inbound; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA inbound;


ALTER SCHEMA inbound OWNER TO stemline_owner;

--
-- Name: notify; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA notify;


ALTER SCHEMA notify OWNER TO stemline_owner;

--
-- Name: portal; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA portal;


ALTER SCHEMA portal OWNER TO stemline_owner;

--
-- Name: procure; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA procure;


ALTER SCHEMA procure OWNER TO stemline_owner;

--
-- Name: ref; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA ref;


ALTER SCHEMA ref OWNER TO stemline_owner;

--
-- Name: sales; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA sales;


ALTER SCHEMA sales OWNER TO stemline_owner;

--
-- Name: util; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA util;


ALTER SCHEMA util OWNER TO stemline_owner;

--
-- Name: fn_arrival_board(); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_arrival_board() RETURNS TABLE(flight_no text, eta timestamp with time zone, gate text, status text)
    LANGUAGE plpgsql STABLE
    AS $$
BEGIN
  RETURN QUERY SELECT t.flight_no, t.eta, t.gate, t.status FROM inbound.flight_arrival_tmp t WHERE t.flight_date = current_date ORDER BY t.eta;
END $$;


ALTER FUNCTION inbound.fn_arrival_board() OWNER TO stemline_owner;

--
-- Name: fn_open_exception(integer, text, text); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_open_exception(p_scan_event_id integer, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exceptions (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;


ALTER FUNCTION inbound.fn_open_exception(p_scan_event_id integer, p_reason_code text, p_note text) OWNER TO stemline_owner;

--
-- Name: fn_record_scan(text, text, bigint, text, text, timestamp without time zone); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_box_id bigint;
  v_scan_id integer;
BEGIN
  SELECT box_id INTO STRICT v_box_id FROM inbound.box WHERE box_barcode = p_barcode;
  -- handhelds re-post the whole buffer until they get an ack
  INSERT INTO inbound.scan_event (site_code, device_id, device_seq, box_id, event_type, scanned_at)
  VALUES (p_site_code, p_device_id, p_device_seq, v_box_id, p_event_type, p_scanned_at)
  ON CONFLICT (site_code, device_id, device_seq) DO NOTHING
  RETURNING scan_event_id INTO v_scan_id;
  IF v_scan_id IS NULL THEN
    SELECT scan_event_id INTO v_scan_id FROM inbound.scan_event
     WHERE site_code = p_site_code AND device_id = p_device_id AND device_seq = p_device_seq;
  END IF;
  RETURN v_scan_id;
END $$;


ALTER FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) OWNER TO stemline_owner;

--
-- Name: fn_submit_claim(bigint, bigint, integer, numeric); Type: FUNCTION; Schema: portal; Owner: stemline_owner
--

CREATE FUNCTION portal.fn_submit_claim(p_invoice_line_id bigint, p_grower_id bigint, p_evidence_scan_id integer, p_amount numeric) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_customer_id bigint := current_setting('app.customer_id')::bigint;
  v_no text;
BEGIN
  PERFORM 1 FROM sales.invoice_line l JOIN sales.invoice i USING (invoice_id) WHERE l.invoice_line_id = p_invoice_line_id AND i.customer_id = v_customer_id;
  IF NOT FOUND THEN RAISE EXCEPTION 'invoice line % is not on this account', p_invoice_line_id; END IF;
  INSERT INTO sales.claim (claim_no, customer_id, invoice_line_id, grower_id, evidence_scan_id, claim_status, claimed_amount)
  VALUES ('CL-' || to_char(now(), 'YYMMDDHH24MISSMS'), v_customer_id, p_invoice_line_id, p_grower_id, p_evidence_scan_id, 'OPEN', p_amount)
  RETURNING claim_no INTO v_no;
  RETURN v_no;
END $$;


ALTER FUNCTION portal.fn_submit_claim(p_invoice_line_id bigint, p_grower_id bigint, p_evidence_scan_id integer, p_amount numeric) OWNER TO stemline_owner;

--
-- Name: fn_to_usd(double precision, text, date); Type: FUNCTION; Schema: ref; Owner: stemline_owner
--

CREATE FUNCTION ref.fn_to_usd(p_amount double precision, p_currency text, p_date date) RETURNS double precision
    LANGUAGE sql IMMUTABLE
    AS $$
  SELECT CASE WHEN p_currency = 'USD' THEN p_amount
              ELSE p_amount * (SELECT r.rate_to_usd FROM ref.fx_rate r WHERE r.currency_code = p_currency AND r.rate_date <= p_date ORDER BY r.rate_date DESC LIMIT 1) END
$$;


ALTER FUNCTION ref.fn_to_usd(p_amount double precision, p_currency text, p_date date) OWNER TO stemline_owner;

--
-- Name: fn_can_ship(bigint); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_can_ship(p_customer_id bigint) RETURNS boolean
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE
  v_hold char(1);
BEGIN
  SELECT c.on_credit_hold INTO v_hold FROM sales.customer c WHERE c.customer_id = p_customer_id;
  RETURN coalesce(v_hold, 'N') <> 'Y';
END $$;


ALTER FUNCTION sales.fn_can_ship(p_customer_id bigint) OWNER TO stemline_owner;

--
-- Name: fn_claim_notify(); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_claim_notify() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO notify.outbox (template_code, customer_id, body)
  VALUES ('CLAIM_UPDATE', NEW.customer_id, json_build_object('claim_no', NEW.claim_no, 'status', NEW.claim_status));
  RETURN NULL;
END $$;


ALTER FUNCTION sales.fn_claim_notify() OWNER TO stemline_owner;

--
-- Name: fn_post_invoice(bigint); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_post_invoice(p_invoice_id bigint) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  UPDATE sales.invoice SET invoice_status = 'POSTED', posted_at = now() WHERE invoice_id = p_invoice_id AND invoice_status = 'OPEN';
EXCEPTION WHEN OTHERS THEN
  NULL;
END $$;


ALTER FUNCTION sales.fn_post_invoice(p_invoice_id bigint) OWNER TO stemline_owner;

--
-- Name: fn_run_extract(text, text, date, date); Type: FUNCTION; Schema: util; Owner: stemline_owner
--

CREATE FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_rows bigint;
BEGIN
  -- row count for the extract manifest
  EXECUTE 'SELECT count(*) FROM ' || p_table || ' WHERE ' || p_column || ' >= ''' || p_from || ''' AND ' || p_column || ' < ''' || p_to || '''' INTO v_rows;
  RETURN v_rows;
END $$;


ALTER FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) OWNER TO stemline_owner;

--
-- Name: fn_touch_updated_at(); Type: FUNCTION; Schema: util; Owner: stemline_owner
--

CREATE FUNCTION util.fn_touch_updated_at() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  NEW.updated_at := now();
  RETURN NEW;
END $$;


ALTER FUNCTION util.fn_touch_updated_at() OWNER TO stemline_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: logger; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.logger (
    logger_id bigint NOT NULL,
    serial_no text NOT NULL,
    model text NOT NULL,
    site_code text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE coldchain.logger OWNER TO stemline_owner;

--
-- Name: TABLE logger; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.logger IS 'Temperature loggers.';


--
-- Name: logger_logger_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE coldchain.logger ALTER COLUMN logger_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME coldchain.logger_logger_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: logger_message; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.logger_message (
    logger_message_id bigint NOT NULL,
    logger_id bigint NOT NULL,
    message_type text NOT NULL,
    raw_text text NOT NULL,
    received_at timestamp without time zone DEFAULT (now() AT TIME ZONE 'UTC'::text) NOT NULL
);


ALTER TABLE coldchain.logger_message OWNER TO stemline_owner;

--
-- Name: TABLE logger_message; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.logger_message IS 'Raw messages as received from the logger gateway.';


--
-- Name: logger_message_logger_message_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE coldchain.logger_message ALTER COLUMN logger_message_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME coldchain.logger_message_logger_message_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: probe_check; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.probe_check (
    probe_check_id integer NOT NULL,
    scan_ref integer NOT NULL,
    probe_temp_c real NOT NULL,
    checked_by text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE coldchain.probe_check OWNER TO stemline_owner;

--
-- Name: probe_check_probe_check_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

CREATE SEQUENCE coldchain.probe_check_probe_check_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE coldchain.probe_check_probe_check_id_seq OWNER TO stemline_owner;

--
-- Name: probe_check_probe_check_id_seq; Type: SEQUENCE OWNED BY; Schema: coldchain; Owner: stemline_owner
--

ALTER SEQUENCE coldchain.probe_check_probe_check_id_seq OWNED BY coldchain.probe_check.probe_check_id;


--
-- Name: temp_reading; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
)
PARTITION BY RANGE (reading_at);


ALTER TABLE coldchain.temp_reading OWNER TO stemline_owner;

--
-- Name: TABLE temp_reading; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.temp_reading IS 'Logger readings, monthly partitions. Logger clock is UTC.';


--
-- Name: temp_reading_2025_07; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_07 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_07 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_08; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_08 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_08 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_09; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_09 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_09 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_10; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_10 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_10 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_11; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_11 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_11 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_12; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_12 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_12 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_01; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_01 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_01 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_02; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_02 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_02 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_03; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_03 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_03 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_04; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_04 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_04 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_05; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_05 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_05 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_06; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_06 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_06 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_07; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_07 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_07 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_08; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_08 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_08 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_09; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_09 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_09 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_10; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_10 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_10 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_11; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_11 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_11 OWNER TO stemline_owner;

--
-- Name: v_silent_logger; Type: VIEW; Schema: coldchain; Owner: stemline_owner
--

CREATE VIEW coldchain.v_silent_logger AS
SELECT
    NULL::bigint AS logger_id,
    NULL::text AS serial_no,
    NULL::text AS site_code,
    NULL::timestamp without time zone AS last_message_at;


ALTER VIEW coldchain.v_silent_logger OWNER TO stemline_owner;

--
-- Name: edi_message; Type: TABLE; Schema: etl; Owner: stemline_owner
--

CREATE TABLE etl.edi_message (
    edi_message_id bigint NOT NULL,
    partner_code text NOT NULL,
    message_ref text NOT NULL,
    payload json NOT NULL,
    payload_sha256 text NOT NULL,
    received_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE etl.edi_message OWNER TO stemline_owner;

--
-- Name: TABLE edi_message; Type: COMMENT; Schema: etl; Owner: stemline_owner
--

COMMENT ON TABLE etl.edi_message IS 'EDI documents as received from partners. payload_sha256 is the digest the partner signed over the document text.';


--
-- Name: edi_message_edi_message_id_seq; Type: SEQUENCE; Schema: etl; Owner: stemline_owner
--

ALTER TABLE etl.edi_message ALTER COLUMN edi_message_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME etl.edi_message_edi_message_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: job_run; Type: TABLE; Schema: etl; Owner: stemline_owner
--

CREATE TABLE etl.job_run (
    job_run_id integer NOT NULL,
    job_code text NOT NULL,
    started_at timestamp without time zone DEFAULT now() NOT NULL,
    finished_at timestamp without time zone,

… (the rest is in the original file)
```

## stemline\_uat\_copy\_2026-10-09.sql

[Open the file](inputs/stemline_uat_copy_2026-10-09.sql) · SQL code, 1.3 MB

```
--
-- PostgreSQL database dump
--


-- Dumped from database version 16.14
-- Dumped by pg_dump version 16.14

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

--
-- Name: stemline_uat; Type: DATABASE; Schema: -; Owner: postgres
--

CREATE DATABASE stemline_uat WITH TEMPLATE = template0 ENCODING = 'UTF8' LOCALE_PROVIDER = libc LOCALE = 'C.UTF-8';


ALTER DATABASE stemline_uat OWNER TO postgres;

\connect stemline_uat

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

--
-- Name: stemline_uat; Type: DATABASE PROPERTIES; Schema: -; Owner: postgres
--

ALTER DATABASE stemline_uat SET "TimeZone" TO 'America/New_York';


\connect stemline_uat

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

--
-- Name: coldchain; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA coldchain;


ALTER SCHEMA coldchain OWNER TO stemline_owner;

--
-- Name: etl; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA etl;


ALTER SCHEMA etl OWNER TO stemline_owner;

--
-- Name: inbound; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA inbound;


ALTER SCHEMA inbound OWNER TO stemline_owner;

--
-- Name: notify; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA notify;


ALTER SCHEMA notify OWNER TO stemline_owner;

--
-- Name: portal; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA portal;


ALTER SCHEMA portal OWNER TO stemline_owner;

--
-- Name: procure; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA procure;


ALTER SCHEMA procure OWNER TO stemline_owner;

--
-- Name: ref; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA ref;


ALTER SCHEMA ref OWNER TO stemline_owner;

--
-- Name: sales; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA sales;


ALTER SCHEMA sales OWNER TO stemline_owner;

--
-- Name: util; Type: SCHEMA; Schema: -; Owner: stemline_owner
--

CREATE SCHEMA util;


ALTER SCHEMA util OWNER TO stemline_owner;

--
-- Name: fn_arrival_board(); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_arrival_board() RETURNS TABLE(flight_no text, eta timestamp with time zone, gate text, status text)
    LANGUAGE plpgsql STABLE
    AS $$
BEGIN
  RETURN QUERY SELECT t.flight_no, t.eta, t.gate, t.status FROM inbound.flight_arrival_tmp t WHERE t.flight_date = current_date ORDER BY t.eta;
END $$;


ALTER FUNCTION inbound.fn_arrival_board() OWNER TO stemline_owner;

--
-- Name: fn_open_exception(integer, text, text); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_open_exception(p_scan_event_id integer, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exceptions (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;


ALTER FUNCTION inbound.fn_open_exception(p_scan_event_id integer, p_reason_code text, p_note text) OWNER TO stemline_owner;

--
-- Name: fn_record_scan(text, text, bigint, text, text, timestamp without time zone); Type: FUNCTION; Schema: inbound; Owner: stemline_owner
--

CREATE FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_box_id bigint;
  v_scan_id integer;
BEGIN
  SELECT box_id INTO STRICT v_box_id FROM inbound.box WHERE box_barcode = p_barcode;
  -- handhelds re-post the whole buffer until they get an ack
  INSERT INTO inbound.scan_event (site_code, device_id, device_seq, box_id, event_type, scanned_at)
  VALUES (p_site_code, p_device_id, p_device_seq, v_box_id, p_event_type, p_scanned_at)
  ON CONFLICT (site_code, device_id, device_seq) DO NOTHING
  RETURNING scan_event_id INTO v_scan_id;
  IF v_scan_id IS NULL THEN
    SELECT scan_event_id INTO v_scan_id FROM inbound.scan_event
     WHERE site_code = p_site_code AND device_id = p_device_id AND device_seq = p_device_seq;
  END IF;
  RETURN v_scan_id;
END $$;


ALTER FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) OWNER TO stemline_owner;

--
-- Name: fn_submit_claim(bigint, bigint, integer, numeric); Type: FUNCTION; Schema: portal; Owner: stemline_owner
--

CREATE FUNCTION portal.fn_submit_claim(p_invoice_line_id bigint, p_grower_id bigint, p_evidence_scan_id integer, p_amount numeric) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_customer_id bigint := current_setting('app.customer_id')::bigint;
  v_no text;
BEGIN
  PERFORM 1 FROM sales.invoice_line l JOIN sales.invoice i USING (invoice_id) WHERE l.invoice_line_id = p_invoice_line_id AND i.customer_id = v_customer_id;
  IF NOT FOUND THEN RAISE EXCEPTION 'invoice line % is not on this account', p_invoice_line_id; END IF;
  INSERT INTO sales.claim (claim_no, customer_id, invoice_line_id, grower_id, evidence_scan_id, claim_status, claimed_amount)
  VALUES ('CL-' || to_char(now(), 'YYMMDDHH24MISSMS'), v_customer_id, p_invoice_line_id, p_grower_id, p_evidence_scan_id, 'OPEN', p_amount)
  RETURNING claim_no INTO v_no;
  RETURN v_no;
END $$;


ALTER FUNCTION portal.fn_submit_claim(p_invoice_line_id bigint, p_grower_id bigint, p_evidence_scan_id integer, p_amount numeric) OWNER TO stemline_owner;

--
-- Name: fn_to_usd(double precision, text, date); Type: FUNCTION; Schema: ref; Owner: stemline_owner
--

CREATE FUNCTION ref.fn_to_usd(p_amount double precision, p_currency text, p_date date) RETURNS double precision
    LANGUAGE sql IMMUTABLE
    AS $$
  SELECT CASE WHEN p_currency = 'USD' THEN p_amount
              ELSE p_amount * (SELECT r.rate_to_usd FROM ref.fx_rate r WHERE r.currency_code = p_currency AND r.rate_date <= p_date ORDER BY r.rate_date DESC LIMIT 1) END
$$;


ALTER FUNCTION ref.fn_to_usd(p_amount double precision, p_currency text, p_date date) OWNER TO stemline_owner;

--
-- Name: fn_can_ship(bigint); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_can_ship(p_customer_id bigint) RETURNS boolean
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE
  v_hold char(1);
BEGIN
  SELECT c.on_credit_hold INTO v_hold FROM sales.customer c WHERE c.customer_id = p_customer_id;
  RETURN coalesce(v_hold, 'N') <> 'Y';
END $$;


ALTER FUNCTION sales.fn_can_ship(p_customer_id bigint) OWNER TO stemline_owner;

--
-- Name: fn_claim_notify(); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_claim_notify() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO notify.outbox (template_code, customer_id, body)
  VALUES ('CLAIM_UPDATE', NEW.customer_id, json_build_object('claim_no', NEW.claim_no, 'status', NEW.claim_status));
  RETURN NULL;
END $$;


ALTER FUNCTION sales.fn_claim_notify() OWNER TO stemline_owner;

--
-- Name: fn_post_invoice(bigint); Type: FUNCTION; Schema: sales; Owner: stemline_owner
--

CREATE FUNCTION sales.fn_post_invoice(p_invoice_id bigint) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  UPDATE sales.invoice SET invoice_status = 'POSTED', posted_at = now() WHERE invoice_id = p_invoice_id AND invoice_status = 'OPEN';
EXCEPTION WHEN OTHERS THEN
  NULL;
END $$;


ALTER FUNCTION sales.fn_post_invoice(p_invoice_id bigint) OWNER TO stemline_owner;

--
-- Name: fn_run_extract(text, text, date, date); Type: FUNCTION; Schema: util; Owner: stemline_owner
--

CREATE FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_rows bigint;
BEGIN
  -- row count for the extract manifest
  EXECUTE 'SELECT count(*) FROM ' || p_table || ' WHERE ' || p_column || ' >= ''' || p_from || ''' AND ' || p_column || ' < ''' || p_to || '''' INTO v_rows;
  RETURN v_rows;
END $$;


ALTER FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) OWNER TO stemline_owner;

--
-- Name: fn_touch_updated_at(); Type: FUNCTION; Schema: util; Owner: stemline_owner
--

CREATE FUNCTION util.fn_touch_updated_at() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  NEW.updated_at := now();
  RETURN NEW;
END $$;


ALTER FUNCTION util.fn_touch_updated_at() OWNER TO stemline_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: logger; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.logger (
    logger_id bigint NOT NULL,
    serial_no text NOT NULL,
    model text NOT NULL,
    site_code text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE coldchain.logger OWNER TO stemline_owner;

--
-- Name: TABLE logger; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.logger IS 'Temperature loggers.';


--
-- Name: logger_logger_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE coldchain.logger ALTER COLUMN logger_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME coldchain.logger_logger_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: logger_message; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.logger_message (
    logger_message_id bigint NOT NULL,
    logger_id bigint NOT NULL,
    message_type text NOT NULL,
    raw_text text NOT NULL,
    received_at timestamp without time zone DEFAULT (now() AT TIME ZONE 'UTC'::text) NOT NULL
);


ALTER TABLE coldchain.logger_message OWNER TO stemline_owner;

--
-- Name: TABLE logger_message; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.logger_message IS 'Raw messages as received from the logger gateway.';


--
-- Name: logger_message_logger_message_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

ALTER TABLE coldchain.logger_message ALTER COLUMN logger_message_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME coldchain.logger_message_logger_message_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: probe_check; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.probe_check (
    probe_check_id integer NOT NULL,
    scan_ref integer NOT NULL,
    probe_temp_c real NOT NULL,
    checked_by text,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE coldchain.probe_check OWNER TO stemline_owner;

--
-- Name: probe_check_probe_check_id_seq; Type: SEQUENCE; Schema: coldchain; Owner: stemline_owner
--

CREATE SEQUENCE coldchain.probe_check_probe_check_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE coldchain.probe_check_probe_check_id_seq OWNER TO stemline_owner;

--
-- Name: probe_check_probe_check_id_seq; Type: SEQUENCE OWNED BY; Schema: coldchain; Owner: stemline_owner
--

ALTER SEQUENCE coldchain.probe_check_probe_check_id_seq OWNED BY coldchain.probe_check.probe_check_id;


--
-- Name: temp_reading; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
)
PARTITION BY RANGE (reading_at);


ALTER TABLE coldchain.temp_reading OWNER TO stemline_owner;

--
-- Name: TABLE temp_reading; Type: COMMENT; Schema: coldchain; Owner: stemline_owner
--

COMMENT ON TABLE coldchain.temp_reading IS 'Logger readings, monthly partitions. Logger clock is UTC.';


--
-- Name: temp_reading_2025_07; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_07 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_07 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_08; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_08 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_08 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_09; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_09 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_09 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_10; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_10 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_10 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_11; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_11 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_11 OWNER TO stemline_owner;

--
-- Name: temp_reading_2025_12; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2025_12 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2025_12 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_01; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_01 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_01 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_02; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_02 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_02 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_03; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_03 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_03 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_04; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_04 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_04 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_05; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_05 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_05 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_06; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_06 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_06 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_07; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_07 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_07 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_08; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_08 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_08 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_09; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_09 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_09 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_10; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_10 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_10 OWNER TO stemline_owner;

--
-- Name: temp_reading_2026_11; Type: TABLE; Schema: coldchain; Owner: stemline_owner
--

CREATE TABLE coldchain.temp_reading_2026_11 (
    logger_id bigint NOT NULL,
    reading_at timestamp without time zone NOT NULL,
    temp_c real NOT NULL,
    humidity_pct real
);


ALTER TABLE coldchain.temp_reading_2026_11 OWNER TO stemline_owner;

--
-- Name: v_silent_logger; Type: VIEW; Schema: coldchain; Owner: stemline_owner
--

CREATE VIEW coldchain.v_silent_logger AS
SELECT
    NULL::bigint AS logger_id,
    NULL::text AS serial_no,
    NULL::text AS site_code,
    NULL::timestamp without time zone AS last_message_at;


ALTER VIEW coldchain.v_silent_logger OWNER TO stemline_owner;

--
-- Name: edi_message; Type: TABLE; Schema: etl; Owner: stemline_owner
--

CREATE TABLE etl.edi_message (
    edi_message_id bigint NOT NULL,
    partner_code text NOT NULL,
    message_ref text NOT NULL,
    payload json NOT NULL,
    payload_sha256 text NOT NULL,
    received_at timestamp without time zone DEFAULT now() NOT NULL
);


ALTER TABLE etl.edi_message OWNER TO stemline_owner;

--
-- Name: TABLE edi_message; Type: COMMENT; Schema: etl; Owner: stemline_owner
--

COMMENT ON TABLE etl.edi_message IS 'EDI documents as received from partners. payload_sha256 is the digest the partner signed over the document text.';


--
-- Name: edi_message_edi_message_id_seq; Type: SEQUENCE; Schema: etl; Owner: stemline_owner
--

ALTER TABLE etl.edi_message ALTER COLUMN edi_message_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME etl.edi_message_edi_message_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: job_run; Type: TABLE; Schema: etl; Owner: stemline_owner
--

CREATE TABLE etl.job_run (
    job_run_id integer NOT NULL,
    job_code text NOT NULL,
    started_at timestamp without time zone DEFAULT now() NOT NULL,

… (the rest is in the original file)
```
