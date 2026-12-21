# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-F02\_review\_log\_DBR-2026-003.xlsx

[Open the file](output/DBS-F02_review_log_DBR-2026-003.xlsx) · Excel workbook, 23 KB

**Sheet: Review log**

| Database Script Review Log |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Box Springs Utility Data Services, Inc.    Form DBS-F02, rev. October 2025 |   |   |   |   |   |   |   |   |   |
| Review no. |   | DBR-2026-003 |   | Scripts reviewed |   | V26\_1\_003\_\_cross\_connection\_control.sql<br>U26\_1\_003\_\_cross\_connection\_control.sql |   |   |   |
| Work order |   | WO-26-0118 |   | Submitted by |   | Dakota Bell |   |   |   |
| Standard |   | DBS-001 rev 3.2 |   | Reviewer |   | Hassan Hawkins |   |   |   |
| Date reviewed |   | 2026-01-12 |   | Disposition |   | Approved as corrected |   |   |   |
| Item | Script | Line | Object | Rule | Class | Deviation found | Correction made | Status | Exception no. |
| 1 | V | 1 | Whole script | DEP-01 | 3 | Header is not the Appendix B block. No script name, work order, reviewer, purpose or rollback. | Appendix B header added. | Corrected |   |
| 2 | V | 7 | Whole script | DEP-02 | 1 | Not in a transaction and the four opening lines are missing. A failure part way leaves a half-built module. | BEGIN, SET LOCAL ROLE db\_owner, lock\_timeout and client\_min\_messages added after the header, COMMIT at the end. | Corrected |   |
| 3 | V | 7 | Whole script | DEP-05 | 1 | DROP TABLE IF EXISTS ... CASCADE on five tables (7-11). OR REPLACE on four functions and two views (117, 138, 186, 217, 230, 246). | Drops removed. Plain CREATE used throughout, so the script fails if an object already exists. | Corrected |   |
| 4 | V | 15 | Whole script | SEC-03 | 1 | No SET ROLE, so every object would be owned by the deployment login and not by db\_owner. | All objects are created under SET LOCAL ROLE db\_owner. | Corrected |   |
| 5 | V | 15 | assembly\_types | NAM-02 | 3 | Plural table name. | Renamed assembly\_type. | Corrected |   |
| 6 | V | 15 | assembly\_types | AUD-01 | 1 | No audit columns and no audit trigger. | Four audit columns and trigger trg\_assembly\_type\_\_audit added. | Corrected |   |
| 7 | V | 15 | assembly\_types | DOC-01 | 3 | No comments on table or columns. | Comments added. | Corrected |   |
| 8 | V | 16 | assembly\_types | NAM-03 | 3 | Key is type\_code, not &lt;table&gt;\_code. | Renamed assembly\_type\_code. | Corrected |   |
| 9 | V | 16 | assembly\_types | NAM-06 | 3 | Primary key not named. | pk\_assembly\_type. | Corrected |   |
| 10 | V | 17 | assembly\_types | NAM-05 | 3 | descr is not an approved abbreviation. | Renamed description. | Corrected |   |
| 11 | V | 17 | assembly\_types | TYP-06 | 2 | descr varchar(255). Field list gives 80. | varchar(80). | Corrected |   |
| 12 | V | 21 | assembly\_types | COD-01 | 2 | Seven INSERT statements with no column list. | One INSERT with the columns listed. | Corrected |   |
| 13 | V | 29 | charge\_type (row CCC\_NC) | COD-01 | 2 | INSERT with no column list. | Columns listed: charge\_type\_code, description, gl\_account\_no, is\_penalty. | Corrected |   |
| 14 | V | 33 | testers | NAM-02 | 3 | Plural table name. | Renamed tester. | Corrected |   |
| 15 | V | 33 | testers | KEY-04 | 1 | No unique tenant key, although backflow\_tests refers to this table. | uq\_tester\_\_tenant\_key (tenant\_id, tester\_id). | Corrected |   |
| 16 | V | 33 | testers | SEC-02 | 1 | Row level security not enabled, not forced, no policy. | Enabled and forced, with the Appendix B policy. | Corrected |   |
| 17 | V | 33 | testers | AUD-01 | 1 | No audit columns and no audit trigger. | Four audit columns and trigger trg\_tester\_\_audit added. | Corrected |   |
| 18 | V | 33 | testers | DOC-01 | 3 | No comments on table or columns. | Comments added, with the meaning of null for company\_name, phone\_no and email. | Corrected |   |
| 19 | V | 34 | testers | NAM-03 | 3 | Surrogate key is id. | Renamed tester\_id. | Corrected |   |
| 20 | V | 34 | testers | NAM-06 | 3 | Primary key not named. | pk\_tester. | Corrected |   |
| 21 | V | 34 | testers | TYP-01 | 2 | Key is serial. | bigint GENERATED ALWAYS AS IDENTITY. | Corrected |   |
| 22 | V | 35 | testers | TYP-07 | 1 | tenant\_id is int. The key is bigint. | bigint. | Corrected |   |
| 23 | V | 35 | testers | KEY-02 | 1 | No foreign key to tenant. | fk\_tester\_\_tenant. | Corrected |   |
| 24 | V | 35 | testers | SEC-01 | 1 | Holds client data, but tenant\_id is not bigint with a foreign key to tenant. | tenant\_id bigint NOT NULL with fk\_tester\_\_tenant. | Corrected |   |
| 25 | V | 36 | testers | TYP-06 | 2 | varchar(255) on tester\_name, company, phone, email and cert\_no. | 120, 120, 20, 254 and 20 from the field list. | Corrected |   |
| 26 | V | 36 | testers | SEC-05 | 1 | tester\_name, phone and email are personal information. They are not marked \[PII\], and the table is granted to report\_ro (262-263). | \[PII\] comments added. report\_ro has no grant on tester. | Corrected |   |
| 27 | V | 37 | testers | NAM-04 | 3 | company, phone, cert\_expires and active have no class word or is\_ prefix. | company\_name, phone\_no, cert\_expiry\_date, is\_active. | Corrected |   |
| 28 | V | 40 | testers | KEY-03 | 1 | cert\_no is unique within a client but this is stated only in a comment. | uq\_tester\_\_cert\_no (tenant\_id, cert\_no). | Corrected |   |
| 29 | V | 41 | testers | TYP-04 | 1 | cert\_expires is a date held as text. | cert\_expiry\_date date. | Corrected |   |
| 30 | V | 42 | testers | TYP-05 | 2 | active is char(1) Y/N. | is\_active boolean, default true. | Corrected |   |
| 31 | V | 262 | testers | SEC-04 | 1 | SELECT granted to report\_ro. The design note gives it none. | app\_rw S I U, app\_ro S. | Corrected |   |
| 32 | V | 47 | backflow\_assemblies | NAM-02 | 3 | Plural table name. | Renamed backflow\_assembly. The primary key and tenant foreign key names follow. | Corrected |   |
| 33 | V | 47 | backflow\_assemblies | KEY-04 | 1 | No unique tenant key, although tests and notices refer to this table. | uq\_backflow\_assembly\_\_tenant\_key (tenant\_id, backflow\_assembly\_id). | Corrected |   |
| 34 | V | 48 | backflow\_assemblies | NAM-03 | 3 | assembly\_id, svc\_conn\_id and type\_code do not match the keys they are or refer to. | backflow\_assembly\_id, service\_connection\_id, assembly\_type\_code. | Corrected |   |
| 35 | V | 48 | backflow\_assemblies | DOC-01 | 3 | Only the table and hazard\_level have comments. | Comments added to the other columns, with the meaning of null for location\_note and install\_date. | Corrected |   |
| 36 | V | 50 | backflow\_assemblies | NAM-05 | 3 | svc, conn, mfr and dt are not approved abbreviations. | Spelled out: service\_connection\_id, manufacturer\_name, install\_date, next\_test\_due\_date. | Corrected |   |
| 37 | V | 50 | backflow\_assemblies | TYP-07 | 1 | svc\_conn\_id is int. The key is bigint. | service\_connection\_id bigint. | Corrected |   |
| 38 | V | 50 | backflow\_assemblies | KEY-02 | 1 | No foreign key to service\_connection. | fk\_backflow\_assembly\_\_service\_connection, composite on (tenant\_id, service\_connection\_id). | Corrected |   |
| 39 | V | 50 | backflow\_assemblies | IDX-01 | 2 | No index for the service connection or the assembly type foreign key. | ix\_backflow\_assembly\_\_service\_connection\_id (tenant\_id, service\_connection\_id) and ix\_backflow\_assembly\_\_assembly\_type\_code. | Corrected |   |
| 40 | V | 51 | backflow\_assemblies | NAM-06 | 3 | Assembly type foreign key (51) and tenant index (77) not named. idx\_assemblies\_due (78) is not in the ix\_ form. | fk\_backflow\_assembly\_\_assembly\_type, ix\_backflow\_assembly\_\_next\_test\_due\_date (now led by tenant\_id). For the index at 77 see IDX-02. | Corrected |   |
| 41 | V | 52 | backflow\_assemblies | NAM-04 | 3 | mfr, hazard\_level, install\_dt, next\_test\_due\_dt and status have no class word. | manufacturer\_name, hazard\_level\_code, install\_date, next\_test\_due\_date, status\_code. | Corrected |   |
| 42 | V | 52 | backflow\_assemblies | TYP-06 | 2 | varchar(255) on mfr, model\_no, serial\_no and location\_note. | 60, 30, 30 and 200 from the field list. | Corrected |   |
| 43 | V | 54 | backflow\_assemblies | KEY-03 | 1 | Serial number is unique within client and manufacturer but this is stated only in a comment. | uq\_backflow\_assembly\_\_serial\_no (tenant\_id, manufacturer\_name, serial\_no). | Corrected |   |
| 44 | V | 55 | backflow\_assemblies | TYP-03 | 1 | size\_in is real. | numeric(4,2). | Corrected |   |
| 45 | V | 57 | backflow\_assemblies | KEY-05 | 1 | hazard\_level and status are not restricted to their values. | ck\_backflow\_assembly\_\_hazard\_level\_code and ck\_backflow\_assembly\_\_status\_code. | Corrected |   |
| 46 | V | 58 | backflow\_assemblies | TYP-04 | 1 | install\_dt and next\_test\_due\_dt are calendar dates held as timestamp. EX-2025-011 covers KEY-06 only, not the type. | Both are date. | Corrected |   |
| 47 | V | 59 | backflow\_assemblies | KEY-06 | 2 | Next test due date is stored although it follows from the last PASS test. | None. Still stored, and still updated on a PASS test. Name and type corrected under NAM-04, NAM-05 and TYP-04. | Excepted | EX-2025-011 |
| 48 | V | 61 | backflow\_assemblies | AUD-01 | 1 | Audit columns are present but no trigger fills them. | trg\_backflow\_assembly\_\_audit added. | Corrected |   |
| 49 | V | 73 | backflow\_assemblies | SEC-02 | 1 | Row level security is enabled but not forced, and the policy has no WITH CHECK. | Forced, and policy replaced with the Appendix B text. | Corrected |   |
| 50 | V | 77 | backflow\_assemblies | IDX-02 | 2 | Index on tenant\_id alone. Those are the leading columns of the unique constraints added under KEY-03 and KEY-04. | Index removed. | Corrected |   |
| 51 | V | 82 | backflow\_tests | NAM-02 | 3 | Plural table name. | Renamed backflow\_test. | Corrected |   |
| 52 | V | 82 | backflow\_tests | SEC-01 | 1 | Child table with client data but no tenant\_id. | tenant\_id bigint NOT NULL added, with fk\_backflow\_test\_\_tenant. | Corrected |   |
| 53 | V | 82 | backflow\_tests | SEC-02 | 1 | Row level security not enabled, not forced, no policy. | Enabled and forced, with the Appendix B policy. | Corrected |   |

… (104 more rows in the original file)

**Sheet: Name changes**

| Objects and columns renamed, added or removed in review |   |   |   |   |
|---|---|---|---|---|
| Used by Development to regenerate entity classes. |   |   |   |   |
| Table, view or function | Name as submitted | Name as corrected | Type as corrected | Remarks |
| assembly\_type | assembly\_types | assembly\_type | table | Renamed. |
| assembly\_type | type\_code | assembly\_type\_code | varchar(10) | Primary key. |
| assembly\_type | descr | description | varchar(80) | Was varchar(255). |
| assembly\_type | (none) | created\_at, created\_by, updated\_at, updated\_by | timestamptz, varchar(60), timestamptz, varchar(60) | Added. All NOT NULL. Filled by trigger. Not set by the application. |
| tester | testers | tester | table | Renamed. |
| tester | id | tester\_id | bigint identity | Primary key. Was serial. |
| tester | tenant\_id | tenant\_id | bigint | Type only. Was int. |
| tester | tester\_name | tester\_name | varchar(120) | Length only. Was 255. |
| tester | company | company\_name | varchar(120) | Nullable. Was 255. |
| tester | phone | phone\_no | varchar(20) | Nullable. Was 255. |
| tester | email | email | varchar(254) | Length only. Nullable. Was 255. |
| tester | cert\_no | cert\_no | varchar(20) | Length only. Was 255. |
| tester | cert\_expires | cert\_expiry\_date | date | Was varchar(10) holding MM/DD/YYYY. |
| tester | active | is\_active | boolean | Was char(1) Y/N. Default true. |
| tester | (none) | created\_at, created\_by, updated\_at, updated\_by | timestamptz, varchar(60), timestamptz, varchar(60) | Added. All NOT NULL. Filled by trigger. Not set by the application. |
| backflow\_assembly | backflow\_assemblies | backflow\_assembly | table | Renamed. |
| backflow\_assembly | assembly\_id | backflow\_assembly\_id | bigint identity | Primary key. |
| backflow\_assembly | svc\_conn\_id | service\_connection\_id | bigint | Was int. |
| backflow\_assembly | type\_code | assembly\_type\_code | varchar(10) | Refers to assembly\_type. |
| backflow\_assembly | mfr | manufacturer\_name | varchar(60) | Was 255. |
| backflow\_assembly | model\_no | model\_no | varchar(30) | Length only. Was 255. |
| backflow\_assembly | serial\_no | serial\_no | varchar(30) | Length only. Was 255. |
| backflow\_assembly | size\_in | size\_in | numeric(4,2) | Type only. Was real. |
| backflow\_assembly | location\_note | location\_note | varchar(200) | Length only. Nullable. Was 255. |
| backflow\_assembly | hazard\_level | hazard\_level\_code | varchar(20) | HIGH, LOW. |
| backflow\_assembly | install\_dt | install\_date | date | Nullable. Was timestamp. |
| backflow\_assembly | next\_test\_due\_dt | next\_test\_due\_date | date | Was timestamp. Stored under EX-2025-011. |
| backflow\_assembly | status | status\_code | varchar(20) | ACTIVE, INACTIVE, REMOVED. |
| backflow\_test | backflow\_tests | backflow\_test | table | Renamed. |
| backflow\_test | test\_id | backflow\_test\_id | bigint identity | Primary key. Was bigserial. |
| backflow\_test | (none) | tenant\_id | bigint | Added. NOT NULL. Must be supplied on insert. |
| backflow\_test | assembly\_id | backflow\_assembly\_id | bigint | Refers to backflow\_assembly. |
| backflow\_test | tester\_id | tester\_id | bigint | Type only. Was int. |
| backflow\_test | test\_dt | test\_at | timestamptz | Was timestamp. Send the form's time as Pacific. |
| backflow\_test | cv1\_psid | cv1\_psid | numeric(3,1) | Type only. Nullable. Was double precision. |
| backflow\_test | cv2\_psid | cv2\_psid | numeric(3,1) | Type only. Nullable. Was double precision. |
| backflow\_test | rv\_open\_psid | rv\_open\_psid | numeric(3,1) | Type only. Nullable. Was double precision. |
| backflow\_test | result | result\_code | varchar(10) | PASS, FAIL. |
| backflow\_test | failed\_components | (removed) |   | Now rows of backflow\_failed\_component. |
| backflow\_test | gauge\_serial\_no | gauge\_serial\_no | varchar(30) | Length only. Was 255. |
| backflow\_test | (none) | created\_at, created\_by, updated\_at, updated\_by | timestamptz, varchar(60), timestamptz, varchar(60) | Added. All NOT NULL. Filled by trigger. Not set by the application. |
| backflow\_failed\_component | (none) | backflow\_failed\_component | table | Added. Replaces backflow\_tests.failed\_components. One row per failed component. |
| backflow\_failed\_component | (none) | backflow\_failed\_component\_id | bigint identity | Added. Primary key. |
| backflow\_failed\_component | (none) | tenant\_id | bigint | Added. NOT NULL. |
| backflow\_failed\_component | (none) | backflow\_test\_id | bigint | Added. NOT NULL. Refers to backflow\_test. |
| backflow\_failed\_component | (none) | component\_code | varchar(10) | Added. NOT NULL. CV1, CV2, RV, AI, SO. Once per test. |
| backflow\_failed\_component | (none) | created\_at, created\_by, updated\_at, updated\_by | timestamptz, varchar(60), timestamptz, varchar(60) | Added. All NOT NULL. Filled by trigger. Not set by the application. |
| ccc\_notice | ccc\_notices | ccc\_notice | table | Renamed. |
| ccc\_notice | notice\_id | ccc\_notice\_id | bigint identity | Primary key. Was serial. |
| ccc\_notice | tenant\_id | tenant\_id | bigint | Type only. Was int. |
| ccc\_notice | assembly\_id | backflow\_assembly\_id | bigint | Was int. |
| ccc\_notice | notice\_type | notice\_type\_code | varchar(10) | FIRST, SECOND, FINAL. |
| ccc\_notice | sent\_to | sent\_to | varchar(254) | Length only. Was 255. |
| ccc\_notice | (none) | created\_at, created\_by, updated\_at, updated\_by | timestamptz, varchar(60), timestamptz, varchar(60) | Added. All NOT NULL. Filled by trigger. Not set by the application. |
| account\_charge | ccc\_notice\_id | ccc\_notice\_id | bigint | Type only. Nullable. Was int. |
| overdue\_assembly\_contact\_v | v\_overdue\_assemblies | overdue\_assembly\_contact\_v | view | Renamed. For the office screen. |
| overdue\_assembly\_contact\_v | assembly\_id | backflow\_assembly\_id | bigint |   |

… (20 more rows in the original file)

## U26\_1\_003\_\_cross\_connection\_control.sql

[Open the file](output/U26_1_003__cross_connection_control.sql) · SQL code, 2 KB

```
-- Script:           U26_1_003__cross_connection_control.sql
-- Work order:       WO-26-0118
-- Author:           Dakota Bell             Reviewer: Hassan Hawkins
-- Date:             2026-01-12
-- Purpose:          Removes the cross-connection control module and returns the database to
--                   the release 26.0 baseline, whether or not the companion script has run.
-- Rollback:         None. This script reverses V26_1_003__cross_connection_control.sql
--                   and V26_1_003_nt__cross_connection_control.sql.
--
-- All assemblies, testers, tests and notices entered since the deployment are lost.
-- If CCC_NC rates have been loaded or fees posted, the first DELETE fails on a foreign key
-- and nothing is changed. Those rows are client billing data, and what happens to them must
-- be decided before this script can be used.

BEGIN;
SET LOCAL ROLE db_owner;
SET LOCAL lock_timeout = '5s';
SET LOCAL client_min_messages = warning;

-- reference row added to an existing table
DELETE FROM billing.charge_type WHERE charge_type_code = 'CCC_NC';

-- column added to an existing table (its index, if built, goes with it)
ALTER TABLE billing.account_charge DROP CONSTRAINT fk_account_charge__ccc_notice;
ALTER TABLE billing.account_charge DROP COLUMN ccc_notice_id;

-- views
DROP VIEW billing.ccc_annual_summary_v;
DROP VIEW billing.overdue_assembly_contact_v;
DROP VIEW billing.overdue_assembly_v;

-- functions
DROP FUNCTION billing.search_assemblies(bigint, varchar, varchar);
DROP FUNCTION billing.post_ccc_fees(bigint, date);
DROP FUNCTION billing.issue_ccc_notices(bigint, date);

-- tables, children first (triggers, policies and indexes go with them)
DROP TABLE billing.ccc_notice;
DROP TABLE billing.backflow_failed_component;
DROP TABLE billing.backflow_test;
DROP FUNCTION billing.set_next_test_due_date();     -- used by the trigger on backflow_test
DROP TABLE billing.backflow_assembly;
DROP TABLE billing.tester;
DROP TABLE billing.assembly_type;

COMMIT;
```

## V26\_1\_003\_\_cross\_connection\_control.sql

[Open the file](output/V26_1_003__cross_connection_control.sql) · SQL code, 31 KB

```
-- Script:           V26_1_003__cross_connection_control.sql
-- Work order:       WO-26-0118
-- Author:           Dakota Bell             Reviewer: Hassan Hawkins
-- Date:             2026-01-12
-- Purpose:          Cross-connection control module: backflow assemblies, testers,
--                   tests, notices and noncompliance fee.
-- Rollback:         U26_1_003__cross_connection_control.sql
--
-- After this script commits, run V26_1_003_nt__cross_connection_control.sql.

BEGIN;
SET LOCAL ROLE db_owner;
SET LOCAL lock_timeout = '5s';
SET LOCAL client_min_messages = warning;

-- ============ assembly types (reference data, all clients) ============

CREATE TABLE billing.assembly_type (
    assembly_type_code    varchar(10)  NOT NULL,
    description           varchar(80)  NOT NULL,
    test_interval_months  integer      NOT NULL DEFAULT 12,
    created_at            timestamptz  NOT NULL DEFAULT now(),
    created_by            varchar(60)  NOT NULL DEFAULT current_user,
    updated_at            timestamptz  NOT NULL DEFAULT now(),
    updated_by            varchar(60)  NOT NULL DEFAULT current_user,
    CONSTRAINT pk_assembly_type PRIMARY KEY (assembly_type_code)
);

COMMENT ON TABLE  billing.assembly_type IS 'Reference list of backflow prevention assembly types common to all clients.';
COMMENT ON COLUMN billing.assembly_type.assembly_type_code IS 'Assembly type code.';
COMMENT ON COLUMN billing.assembly_type.description IS 'Description of the assembly type.';
COMMENT ON COLUMN billing.assembly_type.test_interval_months IS 'Months from a passed test to the next test due date.';

CREATE TRIGGER trg_assembly_type__audit
    BEFORE INSERT OR UPDATE ON billing.assembly_type
    FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();

INSERT INTO billing.assembly_type (assembly_type_code, description, test_interval_months)
VALUES ('RP',   'Reduced pressure principle assembly', 12),
       ('RPDA', 'Reduced pressure principle detector assembly', 12),
       ('DC',   'Double check valve assembly', 12),
       ('DCDA', 'Double check detector assembly', 12),
       ('PVB',  'Pressure vacuum breaker', 12),
       ('SVB',  'Spill-resistant pressure vacuum breaker', 12),
       ('AG',   'Air gap separation (inspection only)', 12);

-- ============ testers ============

CREATE TABLE billing.tester (
    tester_id         bigint        GENERATED ALWAYS AS IDENTITY,
    tenant_id         bigint        NOT NULL,
    tester_name       varchar(120)  NOT NULL,
    company_name      varchar(120),
    phone_no          varchar(20),
    email             varchar(254),
    cert_no           varchar(20)   NOT NULL,
    cert_expiry_date  date          NOT NULL,
    is_active         boolean       NOT NULL DEFAULT true,
    created_at        timestamptz   NOT NULL DEFAULT now(),
    created_by        varchar(60)   NOT NULL DEFAULT current_user,
    updated_at        timestamptz   NOT NULL DEFAULT now(),
    updated_by        varchar(60)   NOT NULL DEFAULT current_user,
    CONSTRAINT pk_tester PRIMARY KEY (tester_id),
    CONSTRAINT uq_tester__tenant_key UNIQUE (tenant_id, tester_id),
    CONSTRAINT uq_tester__cert_no UNIQUE (tenant_id, cert_no),
    CONSTRAINT fk_tester__tenant FOREIGN KEY (tenant_id)
        REFERENCES billing.tenant (tenant_id)
);

COMMENT ON TABLE  billing.tester IS 'Certified backflow tester on a client''s own list.';
COMMENT ON COLUMN billing.tester.tester_id IS 'Surrogate key.';
COMMENT ON COLUMN billing.tester.tester_name IS '[PII] Name of the tester.';
COMMENT ON COLUMN billing.tester.company_name IS 'Company the tester works for. Null if self-employed.';
COMMENT ON COLUMN billing.tester.phone_no IS '[PII] Telephone number. Null where not given.';
COMMENT ON COLUMN billing.tester.email IS '[PII] Email address. Null where not given.';
COMMENT ON COLUMN billing.tester.cert_no IS 'Tester certification number, unique within a client.';
COMMENT ON COLUMN billing.tester.cert_expiry_date IS 'Date the certification expires.';
COMMENT ON COLUMN billing.tester.is_active IS 'False once the client no longer uses the tester.';

CREATE TRIGGER trg_tester__audit
    BEFORE INSERT OR UPDATE ON billing.tester
    FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();

ALTER TABLE billing.tester ENABLE ROW LEVEL SECURITY;
ALTER TABLE billing.tester FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON billing.tester
    USING      (tenant_id = current_setting('app.tenant_id')::bigint)
    WITH CHECK (tenant_id = current_setting('app.tenant_id')::bigint);

-- ============ assemblies ============

CREATE TABLE billing.backflow_assembly (
    backflow_assembly_id   bigint        GENERATED ALWAYS AS IDENTITY,
    tenant_id              bigint        NOT NULL,
    service_connection_id  bigint        NOT NULL,
    assembly_type_code     varchar(10)   NOT NULL,
    manufacturer_name      varchar(60)   NOT NULL,
    model_no               varchar(30)   NOT NULL,
    serial_no              varchar(30)   NOT NULL,
    size_in                numeric(4,2)  NOT NULL,
    location_note          varchar(200),
    hazard_level_code      varchar(20)   NOT NULL,
    install_date           date,
    next_test_due_date     date          NOT NULL,   -- stored under EX-2025-011
    status_code            varchar(20)   NOT NULL DEFAULT 'ACTIVE',
    created_at             timestamptz   NOT NULL DEFAULT now(),
    created_by             varchar(60)   NOT NULL DEFAULT current_user,
    updated_at             timestamptz   NOT NULL DEFAULT now(),
    updated_by             varchar(60)   NOT NULL DEFAULT current_user,
    CONSTRAINT pk_backflow_assembly PRIMARY KEY (backflow_assembly_id),
    CONSTRAINT uq_backflow_assembly__tenant_key UNIQUE (tenant_id, backflow_assembly_id),
    CONSTRAINT uq_backflow_assembly__serial_no UNIQUE (tenant_id, manufacturer_name, serial_no),
    CONSTRAINT fk_backflow_assembly__tenant FOREIGN KEY (tenant_id)
        REFERENCES billing.tenant (tenant_id),
    CONSTRAINT fk_backflow_assembly__service_connection FOREIGN KEY (tenant_id, service_connection_id)
        REFERENCES billing.service_connection (tenant_id, service_connection_id),
    CONSTRAINT fk_backflow_assembly__assembly_type FOREIGN KEY (assembly_type_code)
        REFERENCES billing.assembly_type (assembly_type_code),
    CONSTRAINT ck_backflow_assembly__hazard_level_code
        CHECK (hazard_level_code IN ('HIGH', 'LOW')),
    CONSTRAINT ck_backflow_assembly__status_code
        CHECK (status_code IN ('ACTIVE', 'INACTIVE', 'REMOVED'))
);

COMMENT ON TABLE  billing.backflow_assembly IS 'Backflow prevention assembly installed at a service connection.';
COMMENT ON COLUMN billing.backflow_assembly.backflow_assembly_id IS 'Surrogate key.';
COMMENT ON COLUMN billing.backflow_assembly.service_connection_id IS 'Connection the assembly protects.';
COMMENT ON COLUMN billing.backflow_assembly.assembly_type_code IS 'Type of assembly. Sets the test interval.';
COMMENT ON COLUMN billing.backflow_assembly.manufacturer_name IS 'Manufacturer of the assembly.';
COMMENT ON COLUMN billing.backflow_assembly.model_no IS 'Manufacturer''s model number.';
COMMENT ON COLUMN billing.backflow_assembly.serial_no IS 'Serial number, unique within a client and manufacturer.';
COMMENT ON COLUMN billing.backflow_assembly.size_in IS 'Nominal size in inches, 0.25 to 12.00.';
COMMENT ON COLUMN billing.backflow_assembly.location_note IS 'Where to find the assembly, e.g. NE corner, behind hedge. Null if obvious.';
COMMENT ON COLUMN billing.backflow_assembly.hazard_level_code IS 'Hazard assessed at the premises: HIGH or LOW.';
COMMENT ON COLUMN billing.backflow_assembly.install_date IS 'Date installed. Null if not known.';
COMMENT ON COLUMN billing.backflow_assembly.next_test_due_date IS 'Date the next test is due. First entered by staff, then moved by each PASS test. Stored under exception EX-2025-011.';
COMMENT ON COLUMN billing.backflow_assembly.status_code IS 'ACTIVE, INACTIVE or REMOVED.';

CREATE INDEX ix_backflow_assembly__service_connection_id
    ON billing.backflow_assembly (tenant_id, service_connection_id);
CREATE INDEX ix_backflow_assembly__assembly_type_code
    ON billing.backflow_assembly (assembly_type_code);
CREATE INDEX ix_backflow_assembly__next_test_due_date
    ON billing.backflow_assembly (tenant_id, next_test_due_date);

CREATE TRIGGER trg_backflow_assembly__audit
    BEFORE INSERT OR UPDATE ON billing.backflow_assembly
    FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();

ALTER TABLE billing.backflow_assembly ENABLE ROW LEVEL SECURITY;
ALTER TABLE billing.backflow_assembly FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON billing.backflow_assembly
    USING      (tenant_id = current_setting('app.tenant_id')::bigint)
    WITH CHECK (tenant_id = current_setting('app.tenant_id')::bigint);

-- ============ tests ============

CREATE TABLE billing.backflow_test (
    backflow_test_id      bigint        GENERATED ALWAYS AS IDENTITY,
    tenant_id             bigint        NOT NULL,
    backflow_assembly_id  bigint        NOT NULL,
    tester_id             bigint        NOT NULL,
    test_at               timestamptz   NOT NULL,
    cv1_psid              numeric(3,1),
    cv2_psid              numeric(3,1),
    rv_open_psid          numeric(3,1),
    result_code           varchar(10)   NOT NULL,
    gauge_serial_no       varchar(30)   NOT NULL,
    gauge_payload         jsonb,                     -- jsonb under EX-2025-012
    created_at            timestamptz   NOT NULL DEFAULT now(),
    created_by            varchar(60)   NOT NULL DEFAULT current_user,
    updated_at            timestamptz   NOT NULL DEFAULT now(),
    updated_by            varchar(60)   NOT NULL DEFAULT current_user,
    CONSTRAINT pk_backflow_test PRIMARY KEY (backflow_test_id),
    CONSTRAINT uq_backflow_test__tenant_key UNIQUE (tenant_id, backflow_test_id),
    CONSTRAINT fk_backflow_test__tenant FOREIGN KEY (tenant_id)
        REFERENCES billing.tenant (tenant_id),
    CONSTRAINT fk_backflow_test__backflow_assembly FOREIGN KEY (tenant_id, backflow_assembly_id)
        REFERENCES billing.backflow_assembly (tenant_id, backflow_assembly_id),
    CONSTRAINT fk_backflow_test__tester FOREIGN KEY (tenant_id, tester_id)
        REFERENCES billing.tester (tenant_id, tester_id),
    CONSTRAINT ck_backflow_test__result_code
        CHECK (result_code IN ('PASS', 'FAIL'))
);

COMMENT ON TABLE  billing.backflow_test IS 'Test of a backflow assembly as reported by the tester. Never edited or deleted. A mistake is corrected by entering another test.';
COMMENT ON COLUMN billing.backflow_test.backflow_test_id IS 'Surrogate key.';
COMMENT ON COLUMN billing.backflow_test.backflow_assembly_id IS 'Assembly tested.';
COMMENT ON COLUMN billing.backflow_test.tester_id IS 'Tester who carried out the test.';
COMMENT ON COLUMN billing.backflow_test.test_at IS 'Date and time of the test from the tester''s form.';
COMMENT ON COLUMN billing.backflow_test.cv1_psid IS 'First check valve reading in psid. Null where the assembly type has no such valve.';
COMMENT ON COLUMN billing.backflow_test.cv2_psid IS 'Second check valve reading in psid. Null where the assembly type has no such valve.';
COMMENT ON COLUMN billing.backflow_test.rv_open_psid IS 'Relief valve opening point in psid. Null where the assembly type has no such valve.';
COMMENT ON COLUMN billing.backflow_test.result_code IS 'PASS or FAIL.';
COMMENT ON COLUMN billing.backflow_test.gauge_serial_no IS 'Serial number of the test gauge.';
COMMENT ON COLUMN billing.backflow_test.gauge_payload IS 'Export as received from a digital gauge, held as jsonb under exception EX-2025-012. Null if keyed by hand.';

CREATE INDEX ix_backflow_test__backflow_assembly_id
    ON billing.backflow_test (tenant_id, backflow_assembly_id, test_at);
CREATE INDEX ix_backflow_test__tester_id
    ON billing.backflow_test (tenant_id, tester_id);

CREATE TRIGGER trg_backflow_test__audit
    BEFORE INSERT OR UPDATE ON billing.backflow_test
    FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();

ALTER TABLE billing.backflow_test ENABLE ROW LEVEL SECURITY;
ALTER TABLE billing.backflow_test FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON billing.backflow_test
    USING      (tenant_id = current_setting('app.tenant_id')::bigint)
    WITH CHECK (tenant_id = current_setting('app.tenant_id')::bigint);

-- ============ components failed in a test ============

CREATE TABLE billing.backflow_failed_component (
    backflow_failed_component_id  bigint       GENERATED ALWAYS AS IDENTITY,
    tenant_id                     bigint       NOT NULL,
    backflow_test_id              bigint       NOT NULL,
    component_code                varchar(10)  NOT NULL,
    created_at                    timestamptz  NOT NULL DEFAULT now(),
    created_by                    varchar(60)  NOT NULL DEFAULT current_user,
    updated_at                    timestamptz  NOT NULL DEFAULT now(),
    updated_by                    varchar(60)  NOT NULL DEFAULT current_user,
    CONSTRAINT pk_backflow_failed_component PRIMARY KEY (backflow_failed_component_id),
    CONSTRAINT uq_backflow_failed_component__component_code
        UNIQUE (tenant_id, backflow_test_id, component_code),
    CONSTRAINT fk_backflow_failed_component__tenant FOREIGN KEY (tenant_id)
        REFERENCES billing.tenant (tenant_id),
    CONSTRAINT fk_backflow_failed_component__backflow_test FOREIGN KEY (tenant_id, backflow_test_id)
        REFERENCES billing.backflow_test (tenant_id, backflow_test_id),
    CONSTRAINT ck_backflow_failed_component__component_code
        CHECK (component_code IN ('CV1', 'CV2', 'RV', 'AI', 'SO'))
);

COMMENT ON TABLE  billing.backflow_failed_component IS 'Component that failed in a backflow test. One row per component, none where nothing failed.';
COMMENT ON COLUMN billing.backflow_failed_component.backflow_failed_component_id IS 'Surrogate key.';
COMMENT ON COLUMN billing.backflow_failed_component.backflow_test_id IS 'Test in which the component failed.';
COMMENT ON COLUMN billing.backflow_failed_component.component_code IS 'CV1 first check valve, CV2 second check valve, RV relief valve, AI air inlet, SO shutoff valve.';

CREATE TRIGGER trg_backflow_failed_component__audit
    BEFORE INSERT OR UPDATE ON billing.backflow_failed_component
    FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();

ALTER TABLE billing.backflow_failed_component ENABLE ROW LEVEL SECURITY;
ALTER TABLE billing.backflow_failed_component FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON billing.backflow_failed_component
    USING      (tenant_id = current_setting('app.tenant_id')::bigint)
    WITH CHECK (tenant_id = current_setting('app.tenant_id')::bigint);

-- ============ notices ============

CREATE TABLE billing.ccc_notice (
    ccc_notice_id         bigint        GENERATED ALWAYS AS IDENTITY,
    tenant_id             bigint        NOT NULL,
    backflow_assembly_id  bigint        NOT NULL,
    notice_type_code      varchar(10)   NOT NULL,
    notice_date           date          NOT NULL,
    due_date              date          NOT NULL,
    sent_to               varchar(254)  NOT NULL,
    created_at            timestamptz   NOT NULL DEFAULT now(),
    created_by            varchar(60)   NOT NULL DEFAULT current_user,
    updated_at            timestamptz   NOT NULL DEFAULT now(),
    updated_by            varchar(60)   NOT NULL DEFAULT current_user,
    CONSTRAINT pk_ccc_notice PRIMARY KEY (ccc_notice_id),
    CONSTRAINT uq_ccc_notice__tenant_key UNIQUE (tenant_id, ccc_notice_id),
    CONSTRAINT uq_ccc_notice__notice_type_code
        UNIQUE (tenant_id, backflow_assembly_id, due_date, notice_type_code),
    CONSTRAINT fk_ccc_notice__tenant FOREIGN KEY (tenant_id)
        REFERENCES billing.tenant (tenant_id),
    CONSTRAINT fk_ccc_notice__backflow_assembly FOREIGN KEY (tenant_id, backflow_assembly_id)
        REFERENCES billing.backflow_assembly (tenant_id, backflow_assembly_id),
    CONSTRAINT ck_ccc_notice__notice_type_code
        CHECK (notice_type_code IN ('FIRST', 'SECOND', 'FINAL'))
);

COMMENT ON TABLE  billing.ccc_notice IS 'Notice sent to a customer that a backflow test is due or late. One of each type per assembly per due date.';
COMMENT ON COLUMN billing.ccc_notice.ccc_notice_id IS 'Surrogate key.';
COMMENT ON COLUMN billing.ccc_notice.backflow_assembly_id IS 'Assembly the notice is about.';
COMMENT ON COLUMN billing.ccc_notice.notice_type_code IS 'FIRST, SECOND or FINAL.';
COMMENT ON COLUMN billing.ccc_notice.notice_date IS 'Date the notice was issued.';
COMMENT ON COLUMN billing.ccc_notice.due_date IS 'Test due date the notice refers to.';
COMMENT ON COLUMN billing.ccc_notice.sent_to IS '[PII] Customer''s email address, or mailing address where there is no email.';

CREATE TRIGGER trg_ccc_notice__audit
    BEFORE INSERT OR UPDATE ON billing.ccc_notice
    FOR EACH ROW EXECUTE FUNCTION billing.set_audit_columns();

ALTER TABLE billing.ccc_notice ENABLE ROW LEVEL SECURITY;
ALTER TABLE billing.ccc_notice FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON billing.ccc_notice
    USING      (tenant_id = current_setting('app.tenant_id')::bigint)
    WITH CHECK (tenant_id = current_setting('app.tenant_id')::bigint);

-- ============ next due date after a passed test ============

CREATE FUNCTION billing.set_next_test_due_date() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    IF NEW.result_code = 'PASS' THEN
        UPDATE billing.backflow_assembly AS ba
           SET next_test_due_date = (
                   SELECT ((NEW.test_at AT TIME ZONE 'America/Los_Angeles')::date
                           + make_interval(months => ty.test_interval_months))::date
                     FROM billing.assembly_type AS ty
                    WHERE ty.assembly_type_code = ba.assembly_type_code)
         WHERE ba.tenant_id = NEW.tenant_id
           AND ba.backflow_assembly_id = NEW.backflow_assembly_id;
    END IF;
    RETURN NEW;
END;
$$;

COMMENT ON FUNCTION billing.set_next_test_due_date() IS 'Moves the assembly''s next test due date to the Pacific date of a PASS test plus the interval for its type. A FAIL leaves it unchanged.';

REVOKE ALL ON FUNCTION billing.set_next_test_due_date() FROM PUBLIC;

CREATE TRIGGER trg_backflow_test__next_test_due_date
    AFTER INSERT ON billing.backflow_test
    FOR EACH ROW EXECUTE FUNCTION billing.set_next_test_due_date();

-- ============ nightly job 1: notices ============

CREATE FUNCTION billing.issue_ccc_notices(p_tenant_id bigint, p_as_of_date date) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
    v_first_notice_days  CONSTANT integer := 30;   -- FIRST: up to this many days before the due date
    v_final_notice_days  CONSTANT integer := 30;   -- FINAL: from this many days past due
    v_notice_qty         integer;
BEGIN
    INSERT INTO billing.ccc_notice
        (tenant_id, backflow_assembly_id, notice_type_code, notice_date, due_date, sent_to)
    SELECT due.tenant_id,
           due.backflow_assembly_id,
           due.notice_type_code,
           p_as_of_date,
           due.next_test_due_date,
           coalesce(c.email, c.mailing_address)
      FROM (SELECT ba.tenant_id,
                   ba.backflow_assembly_id,
                   ba.service_connection_id,
                   ba.next_test_due_date,
                   CASE
                       WHEN ba.next_test_due_date >= p_as_of_date THEN 'FIRST'
                       WHEN ba.next_test_due_date > p_as_of_date - v_final_notice_days THEN 'SECOND'
                       ELSE 'FINAL'
                   END AS notice_type_code
              FROM billing.backflow_assembly AS ba
             WHERE ba.tenant_id = p_tenant_id
               AND ba.status_code = 'ACTIVE'
               AND ba.next_test_due_date <= p_as_of_date + v_first_notice_days) AS due
      JOIN billing.service_account AS sa            -- no active account, no notice
        ON sa.tenant_id = due.tenant_id
       AND sa.service_connection_id = due.service_connection_id
       AND sa.account_status_code = 'ACTIVE'
      JOIN billing.customer AS c
        ON c.tenant_id = sa.tenant_id
       AND c.customer_id = sa.customer_id
     WHERE NOT EXISTS (SELECT 1
                         FROM billing.ccc_notice AS n
                        WHERE n.tenant_id = due.tenant_id
                          AND n.backflow_assembly_id = due.backflow_assembly_id
                          AND n.due_date = due.next_test_due_date
                          AND n.notice_type_code = due.notice_type_code);

    GET DIAGNOSTICS v_notice_qty = ROW_COUNT;
    RETURN v_notice_qty;
END;
$$;

COMMENT ON FUNCTION billing.issue_ccc_notices(bigint, date) IS 'Nightly job. Issues the FIRST, SECOND or FINAL test notices due on a date for one client and returns the number issued.';

REVOKE ALL ON FUNCTION billing.issue_ccc_notices(bigint, date) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION billing.issue_ccc_notices(bigint, date) TO app_rw;

-- ============ nightly job 2: noncompliance fee ============

CREATE FUNCTION billing.post_ccc_fees(p_tenant_id bigint, p_as_of_date date) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
    v_fee_wait_days     CONSTANT integer     := 15;         -- days from FINAL notice to fee
    v_charge_type_code  CONSTANT varchar(10) := 'CCC_NC';
    v_rate_amt          numeric(12,2);
    v_fee_qty           integer;
BEGIN
    v_rate_amt := billing.get_charge_rate(p_tenant_id, v_charge_type_code, p_as_of_date);
    IF v_rate_amt IS NULL THEN
        RETURN 0;      -- client has no rate on file and does not charge the fee
    END IF;

    INSERT INTO billing.account_charge
        (tenant_id, service_account_id, charge_type_code, charge_date, charge_amt, ccc_notice_id)
    SELECT n.tenant_id,
           sa.service_account_id,
           v_charge_type_code,
           p_as_of_date,
           v_rate_amt,
           n.ccc_notice_id
      FROM billing.ccc_notice AS n
      JOIN billing.backflow_assembly AS ba
        ON ba.tenant_id = n.tenant_id
       AND ba.backflow_assembly_id = n.backflow_assembly_id
       AND ba.next_test_due_date = n.due_date       -- still no passing test
      JOIN billing.service_account AS sa
        ON sa.tenant_id = ba.tenant_id
       AND sa.service_connection_id = ba.service_connection_id
       AND sa.account_status_code = 'ACTIVE'
     WHERE n.tenant_id = p_tenant_id
       AND n.notice_type_code = 'FINAL'
       AND n.notice_date <= p_as_of_date - v_fee_wait_days
       AND ba.status_code = 'ACTIVE'
       AND NOT EXISTS (SELECT 1
                         FROM billing.account_charge AS ac
                        WHERE ac.tenant_id = n.tenant_id
                          AND ac.ccc_notice_id = n.ccc_notice_id);

    GET DIAGNOSTICS v_fee_qty = ROW_COUNT;
    RETURN v_fee_qty;
END;
$$;

COMMENT ON FUNCTION billing.post_ccc_fees(bigint, date) IS 'Nightly job. Posts the client''s noncompliance fee 15 days after a FINAL notice where there is still no passing test, once per notice, and returns the number posted. Posts nothing where the client has no CCC_NC rate.';

REVOKE ALL ON FUNCTION billing.post_ccc_fees(bigint, date) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION billing.post_ccc_fees(bigint, date) TO app_rw;

-- ============ office screen search ============

CREATE FUNCTION billing.search_assemblies(p_tenant_id bigint, p_search_text varchar, p_sort_column varchar)
    RETURNS SETOF billing.backflow_assembly
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE
    v_pattern  text;
BEGIN
    IF p_sort_column IN ('serial_no', 'manufacturer_name', 'next_test_due_date') THEN
        -- \, % and _ in the search text are matched as ordinary characters
        v_pattern := '%' || replace(replace(replace(p_search_text, '\', '\\'), '%', '\%'), '_', '\_') || '%';

        RETURN QUERY
        SELECT ba.backflow_assembly_id,
               ba.tenant_id,
               ba.service_connection_id,
               ba.assembly_type_code,
               ba.manufacturer_name,
               ba.model_no,
               ba.serial_no,
               ba.size_in,
               ba.location_note,
               ba.hazard_level_code,
               ba.install_date,
               ba.next_test_due_date,
               ba.status_code,
               ba.created_at,
               ba.created_by,
               ba.updated_at,
               ba.updated_by
          FROM billing.backflow_assembly AS ba
         WHERE ba.tenant_id = p_tenant_id
           AND (ba.serial_no ILIKE v_pattern OR ba.manufacturer_name ILIKE v_pattern)
         ORDER BY CASE WHEN p_sort_column = 'manufacturer_name' THEN ba.manufacturer_name END,
                  CASE WHEN p_sort_column = 'next_test_due_date' THEN ba.next_test_due_date END,
                  ba.serial_no,
                  ba.backflow_assembly_id;
    ELSE
        RAISE EXCEPTION 'Sort column % is not allowed. Use serial_no, manufacturer_name or next_test_due_date.',
                        coalesce(quote_literal(p_sort_column), 'null')
              USING ERRCODE = 'invalid_parameter_value';
    END IF;
END;
$$;

COMMENT ON FUNCTION billing.search_assemblies(bigint, varchar, varchar) IS 'Finds a client''s assemblies by part of the serial number or manufacturer, sorted by serial_no, manufacturer_name or next_test_due_date.';

REVOKE ALL ON FUNCTION billing.search_assemblies(bigint, varchar, varchar) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION billing.search_assemblies(bigint, varchar, varchar) TO app_rw, app_ro;

-- ============ views ============

-- overdue list without customer contact, for the monthly report
CREATE VIEW billing.overdue_assembly_v WITH (security_barrier = true) AS
SELECT ba.backflow_assembly_id,
       ba.tenant_id,
       ba.service_connection_id,
       ba.assembly_type_code,
       ba.manufacturer_name,
       ba.model_no,
       ba.serial_no,
       ba.size_in,
       ba.location_note,
       ba.hazard_level_code,
       ba.install_date,
       ba.next_test_due_date,
       ba.status_code,
       ba.created_at,
       ba.created_by,
       ba.updated_at,
       ba.updated_by,
       sc.connection_no,
       sc.service_address,
       (now() AT TIME ZONE 'America/Los_Angeles')::date - ba.next_test_due_date AS overdue_days
  FROM billing.backflow_assembly AS ba
  JOIN billing.service_connection AS sc
    ON sc.tenant_id = ba.tenant_id
   AND sc.service_connection_id = ba.service_connection_id
 WHERE ba.status_code = 'ACTIVE'
   AND ba.next_test_due_date < (now() AT TIME ZONE 'America/Los_Angeles')::date;

COMMENT ON VIEW billing.overdue_assembly_v IS 'Active assemblies past their test due date, with or without an active account. No personal information.';

-- the same list with customer contact, for the office screen
CREATE VIEW billing.overdue_assembly_contact_v WITH (security_barrier = true) AS
SELECT oa.backflow_assembly_id,
       oa.tenant_id,
       oa.service_connection_id,
       oa.assembly_type_code,
       oa.manufacturer_name,
       oa.model_no,
       oa.serial_no,
       oa.size_in,
       oa.location_note,
       oa.hazard_level_code,
       oa.install_date,
       oa.next_test_due_date,
       oa.status_code,
       oa.created_at,
       oa.created_by,
       oa.updated_at,
       oa.updated_by,
       oa.connection_no,
       oa.service_address,
       c.customer_name,
       c.phone_no,
       oa.overdue_days
  FROM billing.overdue_assembly_v AS oa
  LEFT JOIN billing.service_account AS sa
    ON sa.tenant_id = oa.tenant_id
   AND sa.service_connection_id = oa.service_connection_id
   AND sa.account_status_code = 'ACTIVE'
  LEFT JOIN billing.customer AS c
    ON c.tenant_id = sa.tenant_id
   AND c.customer_id = sa.customer_id;

COMMENT ON VIEW billing.overdue_assembly_contact_v IS 'Overdue assemblies with the customer on the active account. Contains personal information and is not for report_ro.';
COMMENT ON COLUMN billing.overdue_assembly_contact_v.customer_name IS '[PII] Name of the customer. Null where there is no active account.';
COMMENT ON COLUMN billing.overdue_assembly_contact_v.phone_no IS '[PII] Daytime telephone number. Null where not given or there is no active account.';

-- counts for the annual report to the State Water Board
CREATE VIEW billing.ccc_annual_summary_v WITH (security_barrier = true) AS
SELECT s.tenant_id,
       s.test_year,
       s.assembly_type_code,
       count(*)                                       AS test_qty,
       count(*) FILTER (WHERE s.result_code = 'PASS') AS pass_qty,
       count(*) FILTER (WHERE s.result_code = 'FAIL') AS fail_qty,
       count(s.component_code)                        AS rv_fail_qty
  FROM (SELECT bt.tenant_id,
               extract(year FROM bt.test_at AT TIME ZONE 'America/Los_Angeles')::integer AS test_year,
               ba.assembly_type_code,
               bt.result_code,
               fc.component_code
          FROM billing.backflow_test AS bt
          JOIN billing.backflow_assembly AS ba
            ON ba.tenant_id = bt.tenant_id
           AND ba.backflow_assembly_id = bt.backflow_assembly_id
          LEFT JOIN billing.backflow_failed_component AS fc    -- at most one RV row per test
            ON fc.tenant_id = bt.tenant_id
           AND fc.backflow_test_id = bt.backflow_test_id
           AND fc.component_code = 'RV') AS s
 GROUP BY s.tenant_id, s.test_year, s.assembly_type_code;

COMMENT ON VIEW billing.ccc_annual_summary_v IS 'Tests, passes, failures and relief valve failures by client, Pacific calendar year and assembly type.';

-- ============ grants on tables and views (design note section 4) ============

GRANT SELECT                 ON billing.assembly_type              TO app_rw, app_ro, report_ro;

GRANT SELECT, INSERT, UPDATE ON billing.tester                     TO app_rw;
GRANT SELECT                 ON billing.tester                     TO app_ro;

GRANT SELECT, INSERT, UPDATE ON billing.backflow_assembly          TO app_rw;
GRANT SELECT                 ON billing.backflow_assembly          TO app_ro, report_ro;

GRANT SELECT, INSERT         ON billing.backflow_test              TO app_rw;
GRANT SELECT                 ON billing.backflow_test              TO app_ro, report_ro;

GRANT SELECT, INSERT         ON billing.backflow_failed_component  TO app_rw;
GRANT SELECT                 ON billing.backflow_failed_component  TO app_ro, report_ro;

GRANT SELECT, INSERT, UPDATE ON billing.ccc_notice                 TO app_rw;
GRANT SELECT                 ON billing.ccc_notice                 TO app_ro;

GRANT SELECT                 ON billing.overdue_assembly_contact_v TO app_rw, app_ro;
GRANT SELECT                 ON billing.overdue_assembly_v         TO report_ro;
GRANT SELECT                 ON billing.ccc_annual_summary_v       TO app_rw, app_ro, report_ro;

-- ============ changes to existing tables ============

INSERT INTO billing.charge_type (charge_type_code, description, gl_account_no, is_penalty)
VALUES ('CCC_NC', 'Backflow test noncompliance fee', '4190-00', true);

-- Link from the fee back to the notice. account_charge has 2.9 million rows, so the
-- foreign key is validated and its index built in the companion script.
ALTER TABLE billing.account_charge ADD COLUMN ccc_notice_id bigint;

COMMENT ON COLUMN billing.account_charge.ccc_notice_id IS 'FINAL notice a backflow noncompliance fee was posted for. Null for all other charges.';

ALTER TABLE billing.account_charge
    ADD CONSTRAINT fk_account_charge__ccc_notice FOREIGN KEY (tenant_id, ccc_notice_id)
        REFERENCES billing.ccc_notice (tenant_id, ccc_notice_id) NOT VALID;

COMMIT;
```

## V26\_1\_003\_nt\_\_cross\_connection\_control.sql

[Open the file](output/V26_1_003_nt__cross_connection_control.sql) · SQL code, 1 KB

```
-- Script:           V26_1_003_nt__cross_connection_control.sql
-- Work order:       WO-26-0118
-- Author:           Dakota Bell             Reviewer: Hassan Hawkins
-- Date:             2026-01-12
-- Purpose:          Companion to V26_1_003: builds the index on account_charge.ccc_notice_id
--                   without blocking writes, then validates the foreign key.
-- Rollback:         U26_1_003__cross_connection_control.sql
--
-- Run after V26_1_003__cross_connection_control.sql has committed, under the deployment
-- login, outside a transaction (not with psql --single-transaction).
-- If the index build is interrupted it leaves an invalid index. As db_owner, run
-- DROP INDEX CONCURRENTLY billing.ix_account_charge__ccc_notice_id; then run this script again.

SET ROLE db_owner;

CREATE INDEX CONCURRENTLY ix_account_charge__ccc_notice_id
    ON billing.account_charge (tenant_id, ccc_notice_id);

RESET ROLE;

ALTER TABLE billing.account_charge VALIDATE CONSTRAINT fk_account_charge__ccc_notice;
```
