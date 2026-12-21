# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CCC\_module\_design\_note\_v1\_3.docx

[Open the file](inputs/CCC_module_design_note_v1_3.docx) · Word document, 40 KB

Release 26.1 \| Version 1.3, January 7, 2026  
Author: Dakota Bell, Developer \| Product owner: Kelly Hernandez

#### 1 What the module does

State rules require our clients to keep an inventory of the backflow prevention assemblies on their customers' connections and to have each one tested at least once a year by a certified tester. The module holds that inventory and the test results, sends notices when a test is due or late, posts a noncompliance fee, and gives the client its counts for the annual report to the State Water Board.

Each client keeps its own list of testers. The list of assembly types is shared by all clients.

#### 2 How it behaves

- When a PASS test is entered, the assembly's next test due date moves to the date of the test plus the test interval for its type. A FAIL leaves it where it was. Office staff enter the first due date when they register an assembly.

- A test keeps the date and time on the tester's form. All clients are on Pacific time.

- A test record is never edited or deleted. A mistake is corrected by entering another test.

- A test can have none, one or several failed components: CV1, CV2, RV (relief valve), AI (air inlet), SO (shutoff valve).

- Notices. From 30 days before the due date up to the due date itself: FIRST. From 1 to 29 days past due: SECOND. From 30 days past due: FINAL. One notice of each type is sent per assembly per due date. A notice goes to the customer on the active account, by email if we have one and otherwise by mail. If there is no active account no notice is issued.

- Noncompliance fee. Posted to the active account, charge type CCC_NC, 15 days after the FINAL notice if the assembly still has no passing test. One fee per notice. Each client's board sets its own amount, and Operations loads these into tenant_charge_rate once the release has been signed off. A client with no rate on file does not charge the fee.

- The two nightly jobs are called by the scheduler once per client, with app.tenant_id already set, as the existing billing jobs are. Each returns the number of rows it added. The scheduler entries are already loaded, so keep the function names and the order of the parameters: issue_ccc_notices (tenant, as-of date) and post_ccc_fees (tenant, as-of date).

- Search on the office screen finds assemblies by part of the serial number or manufacturer, sorted by serial number, manufacturer or next due date.

- An assembly is overdue from the day after its due date. The overdue list shows every overdue active assembly, whether or not the connection has an active account. Office staff see the customer's name and telephone number beside it. The monthly overdue report uses the same list without them.

- The annual summary counts tests, passes, failures and relief valve failures by client, year and assembly type.

#### 3 Field list

Lengths and precision agreed with Kelly Hernandez on December 11, 2025. Fields are required unless the last column says otherwise.

| **Record**    | **Field**                                          | **Length, precision or values** | **Remarks**                             |
|---------------|----------------------------------------------------|---------------------------------|-----------------------------------------|
| Assembly type | Code                                               | 10                              |                                         |
|               | Description                                        | 80                              |                                         |
|               | Test interval                                      | whole months                    |                                         |
| Tester        | Name                                               | 120                             |                                         |
|               | Company                                            | 120                             | Blank if self-employed                  |
|               | Telephone                                          | 20                              | Optional                                |
|               | Email                                              | 254                             | Optional                                |
|               | Certification number                               | 20                              | Unique within a client                  |
|               | Certification expiry                               | date                            |                                         |
|               | Active                                             | yes / no                        |                                         |
| Assembly      | Manufacturer                                       | 60                              |                                         |
|               | Model number                                       | 30                              |                                         |
|               | Serial number                                      | 30                              | Unique within a client and manufacturer |
|               | Size                                               | inches, 0.25 to 12.00           |                                         |
|               | Location note                                      | 200                             | Optional                                |
|               | Hazard level                                       | HIGH, LOW                       |                                         |
|               | Installed                                          | date                            | Blank if not known                      |
|               | Next test due                                      | date                            |                                         |
|               | Status                                             | ACTIVE, INACTIVE, REMOVED       |                                         |
| Test          | Date and time of test                              | date and time                   |                                         |
|               | Check valve 1, check valve 2, relief valve opening | psid, one decimal, up to 99.9   | Blank where the type has no such valve  |
|               | Result                                             | PASS, FAIL                      |                                         |
|               | Failed components                                  | see section 2                   |                                         |
|               | Gauge serial number                                | 30                              |                                         |
|               | Gauge export                                       | as received from the gauge      | Blank if keyed by hand                  |
| Notice        | Type                                               | FIRST, SECOND, FINAL            |                                         |
|               | Notice date                                        | date                            |                                         |
|               | Test due date                                      | date                            |                                         |
|               | Sent to                                            | 254                             |                                         |

#### 4 Access

S = select, I = insert, U = update, X = execute. Nobody deletes.

| **Object**                                   | **app_rw** | **app_ro** | **report_ro** |
|----------------------------------------------|------------|------------|---------------|
| Assembly types                               | S          | S          | S             |
| Testers                                      | S I U      | S          |               |
| Assemblies                                   | S I U      | S          | S             |
| Tests, with everything recorded for the test | S I        | S          | S             |
| Notices                                      | S I U      | S          |               |
| Overdue list with customer contact           | S          | S          |               |
| Overdue list without contact                 |            |            | S             |
| Annual summary                               | S          | S          | S             |
| Nightly jobs (both)                          | X          |            |               |
| Search                                       | X          | X          |               |

#### 5 Status

The scripts run clean on my development copy. Screens and API are not written against the tables yet. The entity classes are generated from the deployed schema in the next sprint, so table and column names can still change in review. No existing data is converted. Clients key or import their inventories after go-live.

Two exceptions were approved in December for this module: EX-2025-011 and EX-2025-012.

## DBS-001\_Database\_Development\_Standard\_r3\_2.pdf

[Open the file](inputs/DBS-001_Database_Development_Standard_r3_2.pdf) · PDF, 158 KB

```
--- page 1 of 5 ---
Database Development Standard
Box Springs Utility Data Services, Inc.  |  Riverside, California
Document no.
Revision
Effective
Approved by
DBS-001
3.2
October 1, 2025
Alice Hill, Director of Engineering
1  Scope
This standard applies to every object created or changed in the production PostgreSQL 16 databases, and to the 
scripts that create or change them. It does not require existing objects to be reworked. An existing object that 
does not comply is either listed in the exceptions register or is corrected when it is next changed.
2  Review before deployment
Every deployment script is reviewed against this standard by a database architect before it enters a release. The 
reviewer corrects the script and does not merely mark it up. The corrected script must load without error on the 
current production baseline, and must do what the design note says the module does.
Findings go in the review log, form DBS-F02. Each rule that an object breaks takes one line. If several columns of 
one object break the same rule they share a line. Give the line number in the submitted script where the 
deviation first appears. If an approved exception covers a deviation, leave the object as it is in that respect and log 
it with the status "Excepted" and the exception number.
Class
Meaning
1
Security, tenant isolation or data integrity
2
Performance, operations or maintainability
3
Naming or documentation
Deviations of all three classes are corrected before deployment. A script with any Class 1 finding is recorded as 
"Approved as corrected" and the submitting developer countersigns the log.
3  Naming
Rule
Class
Requirement
NAM-01
3
Names are lower case with underscores, unquoted, 63 characters or fewer, and are not SQL reserved 
words.
NAM-02
3
Tables are singular nouns with no prefix (customer, service_account). Views are singular and end in _v. 
Functions begin with a verb and have no prefix (issue_..., set_...). Triggers are named 
trg_<table>__<purpose>.
NAM-03
3
A surrogate key is named <table>_id. The key of a reference table is <table>_code. A foreign key column 
has the same name as the key it refers to, with a role in front where a table refers to the same parent 
twice.
NAM-04
3
Columns end in a class word or unit: _id, _code, _no, _name, _date (calendar date), _at (point in time), 
_amt (money), _qty (count), or a unit, either from Appendix A (_in, _psid) or spelled out (_months). 
Booleans begin with is_ or has_. Free text columns (description, note, address, email, sent_to) are 
exempt.
DBS-001  Database Development Standard  Rev 3.2   |   Page 1

--- page 2 of 5 ---
Rule
Class
Requirement
NAM-05
3
Only abbreviations in Appendix A are used. Anything else is spelled out.
NAM-06
3
Every constraint and index is named explicitly: pk_<table>, fk_<table>__<parent>, uq_<table>__<column 
or purpose>, ck_<table>__<column>, ix_<table>__<column or purpose>. tenant_id is not repeated in the 
name of an index or constraint that leads with it.
4  Data types
Rule
Class
Requirement
TYP-01
2
Surrogate keys are bigint GENERATED ALWAYS AS IDENTITY. serial and bigserial are not used.
TYP-02
1
Money is numeric(12,2).
TYP-03
1
Measurements are numeric with a stated precision and scale. real and double precision are not used.
TYP-04
1
A calendar date is date. A point in time is timestamptz. timestamp without time zone, and dates held as 
text, are not used. The database time zone is America/Los_Angeles in every environment. State the zone 
explicitly when a calendar date or year is taken from a timestamptz.
TYP-05
2
Two-state values are boolean.
TYP-06
2
Character columns are varchar(n), with n taken from the field list in the design note. varchar(255) is not 
used as a default.
TYP-07
1
A foreign key column, and a parameter or variable that carries a key, has the data type of the key.
TYP-08
2
One column holds one value. Delimited lists are held as rows of a child table. json and jsonb columns 
need an exception.
5  Keys and constraints
Rule
Class
Requirement
KEY-01
1
Every table has a primary key.
KEY-02
1
Every relationship is enforced by a foreign key. ON DELETE CASCADE and ON UPDATE CASCADE are not 
used.
KEY-03
1
Every natural key is enforced by a unique constraint. In a tenant table it begins with tenant_id.
KEY-04
1
A foreign key between two tenant tables is composite, (tenant_id, <parent>_id), so that a row cannot 
refer to another client's row. Every tenant table that has children carries the unique constraint 
uq_<table>__tenant_key (tenant_id, <table>_id) to support this.
KEY-05
1
A code column is restricted to its valid values: by a named CHECK constraint where there are six or fewer 
fixed values with no attributes of their own, otherwise by a foreign key to a reference table.
KEY-06
2
Values that can be derived from other stored data are not stored.
6  Security and tenant isolation
Rule
Class
Requirement
SEC-01
1
Every table holding client data (a "tenant table") has tenant_id bigint NOT NULL with a foreign key to 
tenant. This includes child tables.
SEC-02
1
Row level security is enabled and forced on every tenant table, with the policy in Appendix B. Forcing 
matters because views and SECURITY DEFINER functions run as db_owner, who would otherwise see 
every client's rows. Views are created WITH (security_barrier = true).
SEC-03
1
Objects are created in the application schema, named with the schema, and owned by db_owner.
DBS-001  Database Development Standard  Rev 3.2   |   Page 2

--- page 3 of 5 ---
Rule
Class
Requirement
SEC-04
1
Privileges are granted only to app_rw, app_ro and report_ro, object by object, and only as listed in the 
design note. GRANT ALL, ALL TABLES IN SCHEMA, and grants to PUBLIC or to a person's login are not 
used. Every function is followed by REVOKE ALL ... FROM PUBLIC and by the grants the design note calls 
for.
SEC-05
1
Personal information is the name, telephone number, email address or mailing address of a person. The 
comment on a column that holds it begins with [PII]. report_ro is given no table or view that contains it. 
Service addresses and connection numbers are not personal information.
SEC-06
1
Functions are SECURITY INVOKER. SECURITY DEFINER needs an exception and a fixed search_path.
SEC-07
1
Values are never concatenated into dynamic SQL. Use static SQL where possible. Where an identifier 
must vary, check it against a fixed list, insert it with format('%I'), and pass values with USING.
7  Indexes
Rule
Class
Requirement
IDX-01
2
Every foreign key is supported by an index, or by a primary key or unique constraint, whose leading 
columns are the foreign key columns.
IDX-02
2
An index whose columns are the leading columns of another index, primary key or unique constraint on 
the same table is not created.
IDX-03
2
An index on an existing table of more than 1,000,000 rows is built with CREATE INDEX CONCURRENTLY, in 
the companion script (DEP-03).
8  Functions, views and queries
Rule
Class
Requirement
COD-01
2
Columns are listed. SELECT * and INSERT without a column list are not used.
COD-02
2
Joins use JOIN ... ON. GROUP BY and ORDER BY name their columns and do not use positions.
COD-03
2
Work that one SQL statement can do is not done row by row in a loop.
COD-04
2
A filter or join does not apply a function, cast or arithmetic to an indexed column. The other side of the 
comparison is adjusted.
COD-05
1
NOT IN is not used with a subquery. Use NOT EXISTS.
COD-06
1
Errors are not swallowed. WHEN OTHERS is used only to add context and re-raise.
COD-07
1
Fees and rates are not written into code. They are read from tenant_charge_rate. Fixed day counts given 
in the design note are declared as CONSTANT at the top of the function.
COD-08
3
Parameters begin with p_ and variables and constants with v_. Functions declare their volatility unless 
they are VOLATILE.
9  Audit columns and documentation
Rule
Class
Requirement
AUD-01
1
Every table, including reference tables, has created_at, created_by, updated_at and updated_by as in 
Appendix B, filled by a trigger trg_<table>__audit that calls billing.set_audit_columns().
DOC-01
3
Every table, view, function and column has a COMMENT. tenant_id, the audit columns and view columns 
are exempt. The comment on a nullable column says what null means.
DBS-001  Database Development Standard  Rev 3.2   |   Page 3

--- page 4 of 5 ---
10  Deployment scripts
Row counts are those in the latest table statistics published by Database Operations.
Rule
Class
Requirement
DEP-01
3
Scripts are named V<yy>_<release>_<nnn>__<description>.sql, with a rollback script of the same name 
beginning with U. Each begins with the header block in Appendix B.
DEP-02
1
A script runs in one transaction and opens with the four lines in Appendix B.
DEP-03
2
Statements that cannot run in a transaction, and validation under DEP-04, go in a companion script 
named V<yy>_<release>_<nnn>_nt__<description>.sql. It is run after the main script has committed. One 
rollback script covers both.
DEP-04
2
A foreign key or CHECK constraint on an existing table of more than 1,000,000 rows is added NOT VALID 
in the main script and validated in the companion script.
DEP-05
1
A deployment script contains no DROP TABLE, IF EXISTS, IF NOT EXISTS or OR REPLACE for a new object. If 
the object is already there, the script should fail.
DEP-06
1
The rollback script returns the database to its state before the deployment, including added columns, 
constraints and reference rows. It drops objects in dependency order, without CASCADE, in one 
transaction.
11  Exceptions
An exception is requested by the developer, recorded in the exceptions register and approved by the Director of 
Engineering. It covers only the object, column and rule named in it.
Appendix A  Approved abbreviations
Abbreviation
Meaning
Abbreviation
Meaning
amt
amount
in
inches
ccc
cross-connection control
max, min
maximum, minimum
ccf
hundred cubic feet
no
number
cert
certificate, certification
psi
pounds per square inch
cv1, cv2
first and second check valve
psid
pounds per square inch differential
gal
gallons
pws
public water system
gl
general ledger
qty
quantity, count
gpm
gallons per minute
rv
relief valve
id
identifier
uom
unit of measure
Appendix B  Standard text
Header block
-- Script:       <file name>
-- Work order:   <number>
-- Author:       <name>            Reviewer: <name>
-- Date:         <yyyy-mm-dd>
-- Purpose:      <one or two lines>
-- Rollback:     <file name>
Opening lines of a script that runs in a transaction. It ends with COMMIT.
DBS-001  Database Development Standard  Rev 3.2   |   Page 4

--- page 5 of 5 ---
BEGIN;
SET LOCAL ROLE db_owner;
SET LOCAL lock_timeout = '5s';
SET LOCAL client_min_messages = warning;
A companion script cannot use SET LOCAL. Indexes are built after SET ROLE db_owner. RESET ROLE comes next, 
and constraints are validated under the deployment login. That login bypasses row level security. db_owner does 
not, and validation as db_owner stops with an error because app.tenant_id is not set.
Audit columns
created_at    timestamptz  NOT NULL DEFAULT now(),
created_by    varchar(60)  NOT NULL DEFAULT current_user,
updated_at    timestamptz  NOT NULL DEFAULT now(),
updated_by    varchar(60)  NOT NULL DEFAULT current_user
CREATE TRIGGER trg_<table>__audit
    BEFORE INSERT OR UPDATE ON billing.<table>
    FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();
Row level security
ALTER TABLE billing.<table> ENABLE ROW LEVEL SECURITY;
ALTER TABLE billing.<table> FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON billing.<table>
    USING      (tenant_id = current_setting('app.tenant_id')::bigint)
    WITH CHECK (tenant_id = current_setting('app.tenant_id')::bigint);
Appendix C  Revision history
Rev
Date
Change
1.0
March 14, 2019
First issue.
2.0
June 7, 2021
Tenant isolation by row level security. Section 6 rewritten.
3.0
August 21, 2023
Exceptions register introduced. Composite tenant keys (KEY-04).
3.1
May 6, 2024
PostgreSQL 16. Companion scripts (DEP-03).
3.2
October 1, 2025
Abbreviations added for the cross-connection control module. Form DBS-F02 revised.
DBS-001  Database Development Standard  Rev 3.2   |   Page 5
```

## DBS-F02\_review\_log\_DBR-2026-003.xlsx

[Open the file](inputs/DBS-F02_review_log_DBR-2026-003.xlsx) · Excel workbook, 11 KB

**Sheet: Review log**

| Database Script Review Log |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Box Springs Utility Data Services, Inc.    Form DBS-F02, rev. October 2025 |   |   |   |   |   |   |   |   |   |
| Review no. |   | DBR-2026-003 |   | Scripts reviewed |   | V26\_1\_003\_\_cross\_connection\_control.sql<br>U26\_1\_003\_\_cross\_connection\_control.sql |   |   |   |
| Work order |   | WO-26-0118 |   | Submitted by |   | Dakota Bell |   |   |   |
| Standard |   | DBS-001 rev 3.2 |   | Reviewer |   |   |   |   |   |
| Date reviewed |   |   |   | Disposition |   |   |   |   |   |
| Item | Script | Line | Object | Rule | Class | Deviation found | Correction made | Status | Exception no. |

**Sheet: Name changes**

| Objects and columns renamed, added or removed in review |   |   |   |   |
|---|---|---|---|---|
| Used by Development to regenerate entity classes. |   |   |   |   |
| Table, view or function | Name as submitted | Name as corrected | Type as corrected | Remarks |

## DBS\_exceptions\_register.xlsx

[Open the file](inputs/DBS_exceptions_register.xlsx) · Excel workbook, 7 KB

**Sheet: Register**

| Database Standard Exceptions Register |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| DBS-001 section 11. Updated January 5, 2026. |   |   |   |   |   |   |   |   |   |   |
| Exception no. | Raised | Raised by | Object | Rule | Exception granted | Reason | Approved by | Approved | Review by | Status |
| EX-2023-001 | 2023-08-28 | Roy Esposito | meterdata.read\_import\_2019 | AUD-01 | Table has no audit columns. | Frozen import archive. Not written since 2020. | Alice Hill | 2023-09-06 | 2025-09-06 | Closed |
| EX-2023-002 | 2023-08-28 | Roy Esposito | billing.route\_tbl | NAM-02 | Table keeps its name. | Handheld reader software refers to it by name. | Alice Hill | 2023-09-06 | 2026-09-06 | Active |
| EX-2023-003 | 2023-09-11 | Cheyenne Shaw | meterdata.meter\_read | KEY-02 | No foreign key to the import batch. | Batches are purged after 13 months. Reads are kept. | Alice Hill | 2023-09-20 | 2026-09-20 | Active |
| EX-2023-005 | 2023-10-02 | Cheyenne Shaw | billing.bill.total\_amt | KEY-06 | Bill total is stored. | The total as issued is a legal record and must not change if a charge is later corrected. | Alice Hill | 2023-10-04 | 2026-10-04 | Active |
| EX-2024-002 | 2024-02-12 | Dakota Bell | meterdata.ami\_message.payload | TYP-08 | jsonb column. | Head-end vendor changes the layout without notice. | Alice Hill | 2024-02-14 | 2026-02-14 | Active |
| EX-2024-004 | 2024-06-17 | Wei Long | report.usage\_rank\_mv | SEC-02 | Materialized view without row level security. | PostgreSQL does not support it on materialized views. report\_ro reads it only through report.usage\_rank\_v. | Alice Hill | 2024-06-19 | 2026-06-19 | Active |
| EX-2025-003 | 2025-03-10 | Cheyenne Shaw | meterdata.purge\_old\_batches() | SEC-06 | SECURITY DEFINER with search\_path fixed to meterdata, pg\_temp. | Scheduler login may not delete directly. | Alice Hill | 2025-03-12 | 2027-03-12 | Active |
| EX-2025-007 | 2025-07-21 | Wei Long | report.leak\_alert.reason\_text | TYP-08 | Reasons held as a delimited list. | Temporary, until release 25.4. | Alice Hill | 2025-07-23 | 2025-12-01 | Closed |
| EX-2025-011 | 2025-12-15 | Dakota Bell | CCC module: assembly next test due date | KEY-06 | Next test due date is stored on the assembly and updated when a PASS test is entered. | The first due date is entered by staff and cannot be derived, and the nightly notice job selects on it. | Alice Hill | 2025-12-19 | 2027-12-19 | Active |
| EX-2025-012 | 2025-12-15 | Dakota Bell | CCC module: backflow test gauge payload | TYP-08 | jsonb column. | Digital gauge exports differ by maker. Kept for dispute only and not queried. | Alice Hill | 2025-12-19 | 2027-12-19 | Active |

## U26\_1\_003\_\_cross\_connection\_control.sql

[Open the file](inputs/U26_1_003__cross_connection_control.sql) · SQL code, 1 KB

```
-- Rollback for V26_1_003 cross-connection control
-- D. Bell  01/08/2026

DROP TABLE billing.assembly_types CASCADE;
DROP TABLE billing.testers CASCADE;
DROP TABLE billing.backflow_assemblies CASCADE;
DROP TABLE billing.backflow_tests CASCADE;
DROP TABLE billing.ccc_notices CASCADE;

DROP FUNCTION billing.issue_ccc_notices(int, date);
DROP FUNCTION billing.post_ccc_fees(int, date);
```

## V26\_1\_003\_\_cross\_connection\_control.sql

[Open the file](inputs/V26_1_003__cross_connection_control.sql) · SQL code, 11 KB

```
-- ------------------------------------------------------------
-- Cross-connection control module (CCC)
-- D. Bell  01/08/2026
-- Backflow assemblies, testers, tests, notices, noncompliance fee
-- ------------------------------------------------------------

DROP TABLE IF EXISTS billing.ccc_notices CASCADE;
DROP TABLE IF EXISTS billing.backflow_tests CASCADE;
DROP TABLE IF EXISTS billing.backflow_assemblies CASCADE;
DROP TABLE IF EXISTS billing.testers CASCADE;
DROP TABLE IF EXISTS billing.assembly_types CASCADE;

-- ============ reference data ============

CREATE TABLE billing.assembly_types (
    type_code        varchar(10) PRIMARY KEY,
    descr            varchar(255) NOT NULL,
    test_interval_months int NOT NULL DEFAULT 12
);

INSERT INTO billing.assembly_types VALUES ('RP',   'Reduced pressure principle assembly', 12);
INSERT INTO billing.assembly_types VALUES ('RPDA', 'Reduced pressure principle detector assembly', 12);
INSERT INTO billing.assembly_types VALUES ('DC',   'Double check valve assembly', 12);
INSERT INTO billing.assembly_types VALUES ('DCDA', 'Double check detector assembly', 12);
INSERT INTO billing.assembly_types VALUES ('PVB',  'Pressure vacuum breaker', 12);
INSERT INTO billing.assembly_types VALUES ('SVB',  'Spill-resistant pressure vacuum breaker', 12);
INSERT INTO billing.assembly_types VALUES ('AG',   'Air gap separation (inspection only)', 12);

INSERT INTO billing.charge_type VALUES ('CCC_NC', 'Backflow test noncompliance fee', '4190-00', true);

-- ============ testers ============

CREATE TABLE billing.testers (
    id               serial PRIMARY KEY,
    tenant_id        int NOT NULL,
    tester_name      varchar(255) NOT NULL,
    company          varchar(255),              -- null if self-employed
    phone            varchar(255),
    email            varchar(255),
    cert_no          varchar(255) NOT NULL,     -- one tester per cert number within a company
    cert_expires     varchar(10) NOT NULL,      -- MM/DD/YYYY
    active           char(1) NOT NULL DEFAULT 'Y'
);

-- ============ assemblies ============

CREATE TABLE billing.backflow_assemblies (
    assembly_id      bigint GENERATED ALWAYS AS IDENTITY,
    tenant_id        bigint NOT NULL,
    svc_conn_id      int NOT NULL,
    type_code        varchar(10) NOT NULL REFERENCES billing.assembly_types,
    mfr              varchar(255) NOT NULL,
    model_no         varchar(255) NOT NULL,
    serial_no        varchar(255) NOT NULL,     -- unique per manufacturer within a company
    size_in          real NOT NULL,
    location_note    varchar(255),              -- e.g. 'NE corner, behind hedge'; null if obvious
    hazard_level     varchar(20) NOT NULL,      -- HIGH, LOW
    install_dt       timestamp,                 -- null if not known
    next_test_due_dt timestamp NOT NULL,        -- EX-2025-011
    status           varchar(20) NOT NULL DEFAULT 'ACTIVE',   -- ACTIVE, INACTIVE, REMOVED
    created_at       timestamptz NOT NULL DEFAULT now(),
    created_by       varchar(60) NOT NULL DEFAULT current_user,
    updated_at       timestamptz NOT NULL DEFAULT now(),
    updated_by       varchar(60) NOT NULL DEFAULT current_user,
    CONSTRAINT pk_backflow_assemblies PRIMARY KEY (assembly_id),
    CONSTRAINT fk_backflow_assemblies__tenant FOREIGN KEY (tenant_id)
        REFERENCES billing.tenant (tenant_id)
);

COMMENT ON TABLE billing.backflow_assemblies IS 'Backflow prevention assembly installed at a service connection.';
COMMENT ON COLUMN billing.backflow_assemblies.hazard_level IS 'Hazard assessed at the premises: HIGH or LOW.';

ALTER TABLE billing.backflow_assemblies ENABLE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON billing.backflow_assemblies
    USING (tenant_id = current_setting('app.tenant_id')::bigint);

CREATE INDEX ON billing.backflow_assemblies (tenant_id);
CREATE INDEX idx_assemblies_due ON billing.backflow_assemblies (next_test_due_dt);

-- ============ tests ============

CREATE TABLE billing.backflow_tests (
    test_id          bigserial PRIMARY KEY,
    assembly_id      bigint NOT NULL REFERENCES billing.backflow_assemblies (assembly_id) ON DELETE CASCADE,
    tester_id        int NOT NULL REFERENCES billing.testers (id),
    test_dt          timestamp NOT NULL,        -- date and time from the test form
    cv1_psid         double precision,          -- null where the assembly has no such valve
    cv2_psid         double precision,
    rv_open_psid     double precision,
    result           varchar(10) NOT NULL,      -- PASS, FAIL
    failed_components varchar(255),             -- comma list of CV1, CV2, RV, AI, SO
    gauge_serial_no  varchar(255) NOT NULL,
    gauge_payload    jsonb                      -- EX-2025-012
);

CREATE INDEX idx_tests_assembly ON billing.backflow_tests (assembly_id);
CREATE INDEX idx_tests_assembly_dt ON billing.backflow_tests (assembly_id, test_dt);

-- ============ notices ============

CREATE TABLE billing.ccc_notices (
    notice_id        serial,
    tenant_id        int NOT NULL,
    assembly_id      int NOT NULL,
    notice_type      varchar(10) NOT NULL,      -- FIRST, SECOND, FINAL
    notice_date      date NOT NULL,
    due_date         date NOT NULL,             -- test due date the notice refers to
    sent_to          varchar(255) NOT NULL      -- customer email, or mailing address if no email
);

-- link from the fee back to the notice
ALTER TABLE billing.account_charge ADD COLUMN ccc_notice_id int;
CREATE INDEX idx_charge_notice ON billing.account_charge (ccc_notice_id);

-- ============ next due date after a passed test ============

CREATE OR REPLACE FUNCTION billing.fn_next_due() RETURNS trigger AS $$
DECLARE
    a   record;
    typ record;
BEGIN
    IF NEW.result = 'PASS' THEN
        SELECT * INTO a   FROM billing.backflow_assemblies WHERE assembly_id = NEW.assembly_id;
        SELECT * INTO typ FROM billing.assembly_types WHERE type_code = a.type_code;
        UPDATE billing.backflow_assemblies
           SET next_test_due_dt = NEW.test_dt::date + (typ.test_interval_months || ' months')::interval
         WHERE assembly_id = NEW.assembly_id;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_next_due AFTER INSERT ON billing.backflow_tests
    FOR EACH ROW EXECUTE FUNCTION billing.fn_next_due();

-- ============ nightly job 1: notices ============

CREATE OR REPLACE FUNCTION billing.issue_ccc_notices(tid int, as_of date) RETURNS int AS $$
DECLARE
    rec    record;
    cust   record;
    ntype  varchar(10);
    n      int;
    cnt    int := 0;
BEGIN
    FOR rec IN
        SELECT * FROM billing.backflow_assemblies
         WHERE tenant_id = tid
           AND status = 'ACTIVE'
           AND to_char(next_test_due_dt, 'YYYYMMDD') <= to_char(as_of + 30, 'YYYYMMDD')
    LOOP
        IF rec.next_test_due_dt::date >= as_of THEN
            ntype := 'FIRST';
        ELSIF as_of - rec.next_test_due_dt::date < 30 THEN
            ntype := 'SECOND';
        ELSE
            ntype := 'FINAL';
        END IF;

        SELECT c.* INTO cust
          FROM billing.service_account sa, billing.customer c
         WHERE sa.customer_id = c.customer_id
           AND sa.service_connection_id = rec.svc_conn_id
           AND sa.account_status_code = 'ACTIVE';
        IF NOT FOUND THEN
            CONTINUE;      -- no active account, hold the notice
        END IF;

        SELECT count(*) INTO n FROM billing.ccc_notices
         WHERE assembly_id = rec.assembly_id
           AND notice_type = ntype
           AND due_date = rec.next_test_due_dt::date;
        IF n = 0 THEN
            INSERT INTO billing.ccc_notices
            VALUES (DEFAULT, tid, rec.assembly_id, ntype, as_of,
                    rec.next_test_due_dt::date, coalesce(cust.email, cust.mailing_address));
            cnt := cnt + 1;
        END IF;
    END LOOP;
    RETURN cnt;
END;
$$ LANGUAGE plpgsql;

-- ============ nightly job 2: noncompliance fee ============

CREATE OR REPLACE FUNCTION billing.post_ccc_fees(tid int, as_of date) RETURNS int AS $$
DECLARE
    rec  record;
    cnt  int := 0;
BEGIN
    FOR rec IN
        SELECT n.notice_id, sa.service_account_id
          FROM billing.ccc_notices n, billing.backflow_assemblies a, billing.service_account sa
         WHERE a.assembly_id = n.assembly_id
           AND sa.service_connection_id = a.svc_conn_id
           AND sa.account_status_code = 'ACTIVE'
           AND n.tenant_id = tid
           AND n.notice_type = 'FINAL'
           AND n.notice_date + 15 <= as_of
           AND a.status = 'ACTIVE'
           AND a.next_test_due_dt::date = n.due_date      -- still no passing test
           AND n.notice_id NOT IN (SELECT ccc_notice_id FROM billing.account_charge)
    LOOP
        INSERT INTO billing.account_charge
            (tenant_id, service_account_id, charge_type_code, charge_date, charge_amt, ccc_notice_id)
        VALUES (tid, rec.service_account_id, 'CCC_NC', as_of, 75.00, rec.notice_id);
        cnt := cnt + 1;
    END LOOP;
    RETURN cnt;
EXCEPTION WHEN OTHERS THEN
    RETURN 0;
END;
$$ LANGUAGE plpgsql;

-- ============ office screen search ============

CREATE OR REPLACE FUNCTION search_assemblies(tid int, txt varchar, sort_col varchar)
RETURNS SETOF billing.backflow_assemblies AS $$
BEGIN
    RETURN QUERY EXECUTE
        'SELECT * FROM billing.backflow_assemblies WHERE tenant_id = ' || tid ||
        ' AND (serial_no ILIKE ''%' || txt || '%'' OR mfr ILIKE ''%' || txt || '%'')' ||
        ' ORDER BY ' || sort_col;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- ============ views ============

-- overdue list, office screen and monthly report
CREATE OR REPLACE VIEW billing.v_overdue_assemblies AS
SELECT a.*,
       sc.connection_no,
       sc.service_address,
       c.customer_name,
       c.phone_no,
       current_date - a.next_test_due_dt::date AS days_overdue
  FROM billing.backflow_assemblies a
  JOIN billing.service_connection sc ON sc.service_connection_id = a.svc_conn_id
  LEFT JOIN billing.service_account sa ON sa.service_connection_id = sc.service_connection_id
                                      AND sa.account_status_code = 'ACTIVE'
  LEFT JOIN billing.customer c ON c.customer_id = sa.customer_id
 WHERE a.status = 'ACTIVE'
   AND to_char(a.next_test_due_dt, 'YYYYMMDD') < to_char(now(), 'YYYYMMDD');

-- counts for the annual report to the State Water Board
CREATE OR REPLACE VIEW billing.v_ccc_annual_summary AS
SELECT a.tenant_id,
       extract(year FROM t.test_dt)::int AS test_year,
       a.type_code,
       count(*)                                                AS tests,
       sum(CASE WHEN t.result = 'PASS' THEN 1 ELSE 0 END)      AS passed,
       sum(CASE WHEN t.result = 'FAIL' THEN 1 ELSE 0 END)      AS failed,
       sum(CASE WHEN t.failed_components LIKE '%RV%' THEN 1 ELSE 0 END) AS rv_failed
  FROM billing.backflow_tests t, billing.backflow_assemblies a
 WHERE a.assembly_id = t.assembly_id
 GROUP BY 1, 2, 3;

-- ============ grants ============

GRANT ALL ON ALL TABLES IN SCHEMA billing TO app_rw;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA billing TO app_rw;
GRANT SELECT ON billing.assembly_types, billing.testers, billing.backflow_assemblies,
                billing.backflow_tests, billing.ccc_notices TO app_ro, report_ro;
GRANT SELECT ON billing.v_overdue_assemblies, billing.v_ccc_annual_summary TO PUBLIC;
```

## prod\_table\_stats\_2026-01-09.csv

[Open the file](inputs/prod_table_stats_2026-01-09.csv) · CSV table, 1 KB

| schema\_name | table\_name | live\_rows | table\_mb | index\_mb | last\_analyze |
|---|---|---|---|---|---|
| billing | account\_charge | 2914388 | 412 | 538 | 2026-01-09 02:14:25-08 |
| billing | bill | 1187042 | 171 | 203 | 2026-01-09 02:14:15-08 |
| billing | charge\_type | 34 | 0.1 | 0.1 | 2026-01-09 02:14:22-08 |
| billing | customer | 44617 | 9.4 | 7.8 | 2026-01-09 02:14:19-08 |
| billing | route\_tbl | 312 | 0.1 | 0.1 | 2026-01-09 02:14:20-08 |
| billing | service\_account | 58930 | 8.1 | 13.6 | 2026-01-09 02:14:26-08 |
| billing | service\_connection | 41206 | 6.9 | 8.8 | 2026-01-09 02:14:29-08 |
| billing | tenant | 23 | 0.1 | 0.1 | 2026-01-09 02:14:17-08 |
| billing | tenant\_charge\_rate | 1406 | 0.3 | 0.3 | 2026-01-09 02:14:29-08 |
| meterdata | ami\_message | 6203177 | 3920 | 611 | 2026-01-09 02:14:22-08 |
| meterdata | meter | 43871 | 7.2 | 6.4 | 2026-01-09 02:14:16-08 |
| meterdata | meter\_read | 31460925 | 3874 | 4102 | 2026-01-09 02:14:21-08 |
| meterdata | read\_import\_2019 | 894210 | 96 | 0 | 2026-01-09 02:14:27-08 |

## schema\_baseline\_26\_0.sql

[Open the file](inputs/schema_baseline_26_0.sql) · SQL code, 44 KB

```
--
-- Box Springs Utility Data Services, Inc.
-- Production schema baseline, release 26.0, database bsuds_prod, schema billing
-- Taken 2026-01-09 by R. Esposito with pg_dump --schema-only --schema=billing (PostgreSQL 16)
-- Group roles are listed first so that the file loads into an empty database.
--

DO $$
DECLARE
    v_role text;
BEGIN
    FOREACH v_role IN ARRAY ARRAY['db_owner', 'app_rw', 'app_ro', 'report_ro'] LOOP
        IF NOT EXISTS (SELECT 1 FROM pg_catalog.pg_roles WHERE rolname = v_role) THEN
            EXECUTE format('CREATE ROLE %I NOLOGIN NOSUPERUSER NOBYPASSRLS', v_role);
        END IF;
    END LOOP;
END;
$$;

--
-- PostgreSQL database dump
--


-- Dumped from database version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)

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
-- Name: billing; Type: SCHEMA; Schema: -; Owner: db_owner
--

CREATE SCHEMA billing;


ALTER SCHEMA billing OWNER TO db_owner;

--
-- Name: SCHEMA billing; Type: COMMENT; Schema: -; Owner: db_owner
--

COMMENT ON SCHEMA billing IS 'Utility billing: customers, connections, accounts and charges.';


--
-- Name: get_charge_rate(bigint, character varying, date); Type: FUNCTION; Schema: billing; Owner: db_owner
--

CREATE FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) RETURNS numeric
    LANGUAGE sql STABLE
    AS $$
    SELECT r.rate_amt
      FROM billing.tenant_charge_rate AS r
     WHERE r.tenant_id = p_tenant_id
       AND r.charge_type_code = p_charge_type_code
       AND r.effective_date <= p_as_of_date
       AND (r.end_date IS NULL OR r.end_date >= p_as_of_date)
     ORDER BY r.effective_date DESC
     LIMIT 1;
$$;


ALTER FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) OWNER TO db_owner;

--
-- Name: FUNCTION get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date); Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON FUNCTION billing.get_charge_rate(p_tenant_id bigint, p_charge_type_code character varying, p_as_of_date date) IS 'Returns the client''s rate for a charge type on a date, or null where the client has no rate in effect.';


--
-- Name: set_audit_columns(); Type: FUNCTION; Schema: billing; Owner: db_owner
--

CREATE FUNCTION billing.set_audit_columns() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    NEW.updated_at := now();
    NEW.updated_by := coalesce(nullif(current_setting('app.user_name', true), ''), session_user);
    IF TG_OP = 'INSERT' THEN
        NEW.created_at := NEW.updated_at;
        NEW.created_by := NEW.updated_by;
    ELSE
        NEW.created_at := OLD.created_at;
        NEW.created_by := OLD.created_by;
    END IF;
    RETURN NEW;
END;
$$;


ALTER FUNCTION billing.set_audit_columns() OWNER TO db_owner;

--
-- Name: FUNCTION set_audit_columns(); Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON FUNCTION billing.set_audit_columns() IS 'Fills the four audit columns. Attached to every table by a BEFORE INSERT OR UPDATE trigger (AUD-01).';


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: account_charge; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.account_charge (
    account_charge_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    service_account_id bigint NOT NULL,
    charge_type_code character varying(10) NOT NULL,
    charge_date date NOT NULL,
    charge_amt numeric(12,2) NOT NULL,
    bill_id bigint,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.account_charge FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.account_charge OWNER TO db_owner;

--
-- Name: TABLE account_charge; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.account_charge IS 'Individual charge posted to a service account.';


--
-- Name: COLUMN account_charge.account_charge_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.account_charge_id IS 'Surrogate key.';


--
-- Name: COLUMN account_charge.service_account_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.service_account_id IS 'Account charged.';


--
-- Name: COLUMN account_charge.charge_type_code; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.charge_type_code IS 'Type of charge.';


--
-- Name: COLUMN account_charge.charge_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.charge_date IS 'Date the charge applies to.';


--
-- Name: COLUMN account_charge.charge_amt; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.charge_amt IS 'Amount in dollars. Credits are negative.';


--
-- Name: COLUMN account_charge.bill_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.account_charge.bill_id IS 'Bill the charge appeared on. Null until billed.';


--
-- Name: account_charge_account_charge_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.account_charge ALTER COLUMN account_charge_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.account_charge_account_charge_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: bill; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.bill (
    bill_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    service_account_id bigint NOT NULL,
    bill_no character varying(15) NOT NULL,
    bill_date date NOT NULL,
    due_date date NOT NULL,
    total_amt numeric(12,2) NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.bill FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.bill OWNER TO db_owner;

--
-- Name: TABLE bill; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.bill IS 'Bill issued to a service account for a billing period.';


--
-- Name: COLUMN bill.bill_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.bill_id IS 'Surrogate key.';


--
-- Name: COLUMN bill.service_account_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.service_account_id IS 'Account billed.';


--
-- Name: COLUMN bill.bill_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.bill_no IS 'Bill number.';


--
-- Name: COLUMN bill.bill_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.bill_date IS 'Date of the bill.';


--
-- Name: COLUMN bill.due_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.due_date IS 'Date payment is due.';


--
-- Name: COLUMN bill.total_amt; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.bill.total_amt IS 'Bill total as issued, stored under exception EX-2023-005.';


--
-- Name: bill_bill_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.bill ALTER COLUMN bill_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.bill_bill_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: charge_type; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.charge_type (
    charge_type_code character varying(10) NOT NULL,
    description character varying(80) NOT NULL,
    gl_account_no character varying(12) NOT NULL,
    is_penalty boolean DEFAULT false NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);


ALTER TABLE billing.charge_type OWNER TO db_owner;

--
-- Name: TABLE charge_type; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.charge_type IS 'Reference list of charge types common to all clients.';


--
-- Name: COLUMN charge_type.charge_type_code; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.charge_type.charge_type_code IS 'Charge type code.';


--
-- Name: COLUMN charge_type.description; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.charge_type.description IS 'Description printed on the bill.';


--
-- Name: COLUMN charge_type.gl_account_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.charge_type.gl_account_no IS 'Default general ledger account.';


--
-- Name: COLUMN charge_type.is_penalty; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.charge_type.is_penalty IS 'True for fees and penalties, which are excluded from rate studies.';


--
-- Name: customer; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.customer (
    customer_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    customer_no character varying(12) NOT NULL,
    customer_name character varying(120) NOT NULL,
    phone_no character varying(20),
    email character varying(254),
    mailing_address character varying(200) NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.customer FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.customer OWNER TO db_owner;

--
-- Name: TABLE customer; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.customer IS 'Person or organization responsible for one or more service accounts.';


--
-- Name: COLUMN customer.customer_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.customer_id IS 'Surrogate key.';


--
-- Name: COLUMN customer.customer_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.customer_no IS 'Customer number printed on the bill.';


--
-- Name: COLUMN customer.customer_name; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.customer_name IS '[PII] Name of the customer.';


--
-- Name: COLUMN customer.phone_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.phone_no IS '[PII] Daytime telephone number. Null where not given.';


--
-- Name: COLUMN customer.email; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.email IS '[PII] Email address. Null where the customer receives mail only.';


--
-- Name: COLUMN customer.mailing_address; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.customer.mailing_address IS '[PII] Mailing address on one line.';


--
-- Name: customer_customer_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.customer ALTER COLUMN customer_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.customer_customer_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: route_tbl; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.route_tbl (
    route_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    route_no character varying(10) NOT NULL,
    description character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.route_tbl FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.route_tbl OWNER TO db_owner;

--
-- Name: TABLE route_tbl; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.route_tbl IS 'Meter reading route. Legacy name retained under exception EX-2023-002.';


--
-- Name: COLUMN route_tbl.route_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.route_tbl.route_id IS 'Surrogate key.';


--
-- Name: COLUMN route_tbl.route_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.route_tbl.route_no IS 'Route number as printed on the reading sheet.';


--
-- Name: COLUMN route_tbl.description; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.route_tbl.description IS 'Free description. Null where the client has not named the route.';


--
-- Name: service_account; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.service_account (
    service_account_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    account_no character varying(15) NOT NULL,
    customer_id bigint NOT NULL,
    service_connection_id bigint NOT NULL,
    account_status_code character varying(10) DEFAULT 'ACTIVE'::character varying NOT NULL,
    open_date date NOT NULL,
    close_date date,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    CONSTRAINT ck_service_account__account_status_code CHECK (((account_status_code)::text = ANY ((ARRAY['ACTIVE'::character varying, 'CLOSED'::character varying])::text[])))
);

ALTER TABLE ONLY billing.service_account FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.service_account OWNER TO db_owner;

--
-- Name: TABLE service_account; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.service_account IS 'Billing account joining a customer to a service connection for a period of occupancy.';


--
-- Name: COLUMN service_account.service_account_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.service_account_id IS 'Surrogate key.';


--
-- Name: COLUMN service_account.account_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.account_no IS 'Account number printed on the bill.';


--
-- Name: COLUMN service_account.customer_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.customer_id IS 'Customer responsible for the account.';


--
-- Name: COLUMN service_account.service_connection_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.service_connection_id IS 'Connection the account is billed for.';


--
-- Name: COLUMN service_account.account_status_code; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.account_status_code IS 'ACTIVE or CLOSED.';


--
-- Name: COLUMN service_account.open_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.open_date IS 'Date service began in the customer''s name.';


--
-- Name: COLUMN service_account.close_date; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_account.close_date IS 'Date service ended. Null while the account is open.';


--
-- Name: service_connection; Type: TABLE; Schema: billing; Owner: db_owner
--

CREATE TABLE billing.service_connection (
    service_connection_id bigint NOT NULL,
    tenant_id bigint NOT NULL,
    connection_no character varying(15) NOT NULL,
    route_id bigint NOT NULL,
    service_address character varying(200) NOT NULL,
    size_in numeric(4,2) NOT NULL,
    is_active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    created_by character varying(60) DEFAULT CURRENT_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_by character varying(60) DEFAULT CURRENT_USER NOT NULL
);

ALTER TABLE ONLY billing.service_connection FORCE ROW LEVEL SECURITY;


ALTER TABLE billing.service_connection OWNER TO db_owner;

--
-- Name: TABLE service_connection; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON TABLE billing.service_connection IS 'Physical water service connection at a premises.';


--
-- Name: COLUMN service_connection.service_connection_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.service_connection_id IS 'Surrogate key.';


--
-- Name: COLUMN service_connection.connection_no; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.connection_no IS 'Connection number assigned by the client.';


--
-- Name: COLUMN service_connection.route_id; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.route_id IS 'Reading route the connection belongs to.';


--
-- Name: COLUMN service_connection.service_address; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.service_address IS 'Address of the premises served. Not personal information under SEC-05.';


--
-- Name: COLUMN service_connection.size_in; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.size_in IS 'Nominal size of the service line in inches.';


--
-- Name: COLUMN service_connection.is_active; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON COLUMN billing.service_connection.is_active IS 'False once the service has been abandoned.';


--
-- Name: open_account_v; Type: VIEW; Schema: billing; Owner: db_owner
--

CREATE VIEW billing.open_account_v WITH (security_barrier='true') AS
 SELECT sa.tenant_id,
    sa.service_account_id,
    sa.account_no,
    sc.connection_no,
    sc.service_address,
    rt.route_no,
    sa.open_date
   FROM ((billing.service_account sa
     JOIN billing.service_connection sc ON (((sc.tenant_id = sa.tenant_id) AND (sc.service_connection_id = sa.service_connection_id))))
     JOIN billing.route_tbl rt ON (((rt.tenant_id = sc.tenant_id) AND (rt.route_id = sc.route_id))))
  WHERE ((sa.account_status_code)::text = 'ACTIVE'::text);


ALTER VIEW billing.open_account_v OWNER TO db_owner;

--
-- Name: VIEW open_account_v; Type: COMMENT; Schema: billing; Owner: db_owner
--

COMMENT ON VIEW billing.open_account_v IS 'Accounts currently open, with connection and route. No personal information.';


--
-- Name: route_tbl_route_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.route_tbl ALTER COLUMN route_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.route_tbl_route_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: service_account_service_account_id_seq; Type: SEQUENCE; Schema: billing; Owner: db_owner
--

ALTER TABLE billing.service_account ALTER COLUMN service_account_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME billing.service_account_service_account_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--

… (the rest is in the original file)
```
