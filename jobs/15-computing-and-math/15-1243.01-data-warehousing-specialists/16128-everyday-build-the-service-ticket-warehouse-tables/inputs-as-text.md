# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KEDW\_conventions\_v2.3.docx

[Open the file](inputs/KEDW_conventions_v2.3.docx) · Word document, 39 KB

**KEDW database conventions**

Version 2.3, February 19, 2026. Owner: Anita Alvarez, Data & Reporting

These apply to everything new in the warehouse. Tables built before 2019 stay as they are unless we have another reason to open them; fact_payroll_hours is the main one.

#### 1. Layout

| **Schema** | **Holds**                                      | **Who uses it**                                               |
|------------|------------------------------------------------|---------------------------------------------------------------|
| stg        | Landing tables, truncated and reloaded nightly | kedw_etl                                                      |
| dw         | Dimensions and facts                           | kedw_etl                                                      |
| rpt        | Views                                          | kedw_reader (Power BI service account). It sees nothing else. |
| etl        | Batches and deployed versions                  | kedw_etl                                                      |

#### 2. Names

- Lower case with underscores, singular: dim_building, fact_invoice_line. Full words unless the short form is in daily use here (PM, GL, PO).

- Surrogate keys end in \_key. Source numbers and codes keep the name the business uses: contract_no, unit_id.

- A key used in more than one role takes the role in front: invoice_date_key, due_date_key.

- Measures end in their unit: \_amt, \_qty, \_hours, \_minutes, \_count. Plain hours is allowed where the table is about hours. Yes/no columns are boolean and start with is\_ or has\_.

- Constraints and indexes are named: pk\_, fk\_, uq\_, ck\_, ix\_, then the table, then the column or role.

#### 3. Dimensions

- Integer identity surrogate key as primary key. The source key is kept and is never the primary key.

- Type 1 tables are unique on the source key. Type 2 tables carry valid_from, valid_to (9999-12-31 when open), is_current and row_hash, are unique on source key plus valid_from, and have a partial unique index that allows one current row per source key.

- Every dimension has two fixed rows, put in by the deploy script: -1 Unknown (there should be a value and the source did not give one) and -2 Not applicable (there is no value to give, or the event has not happened yet).

- If a dimension already exists, use it. Do not build a second one for the same thing.

- Where a source code has a description, the dimension holds both, so nobody has to decode anything in Power BI.

- Short codes and yes/no flags that describe a transaction go together in one profile dimension. They do not go on the fact one by one, and they do not each get a table. The load adds combinations as they turn up.

- Free text longer than 100 characters stays off fact tables. Put it in a dimension of its own.

- Tables with fixed contents, such as a calendar or a clock, are filled by the deploy script. All others are filled by the load.

#### 4. Facts

- One grain per table, stated in the table comment and enforced with a unique constraint on the columns that define it.

- bigint identity primary key. Every dimension key is NOT NULL with an enforced foreign key. Use -1 and -2 in place of nulls.

- Document numbers stay on the fact.

- Store the parts of a ratio, not the ratio. A measure that is not known is null, not zero.

- Where someone will want the exact time of an event, keep the timestamp on the fact as well as the keys.

#### 5. Audit columns

load_batch_id (foreign key to etl.load_batch) and loaded_at on every dimension and fact. Add updated_at where the load updates rows in place. Rows put in by a deploy script use batch 0. dim_date has none, and other fixed tables do not need them.

#### 6. Size and indexes

- Index the foreign keys people filter or join on. Do not index every column.

- Range partition a fact by month only if we expect more than 20 million rows in five years. Nothing in KEDW is there today; fact_invoice_line is the largest at 2.4 million.

#### 7. Views

- Every dimension and fact gets a view in rpt with the same name less the prefix. List the columns; leave out audit columns and row_hash.

- Each date or time role gets its own view, with the role in front of the column names. See rpt.invoice_date and rpt.due_date. If a role view already exists, use it.

#### 8. Comments

COMMENT ON TABLE for every table. Facts: the grain. Dimensions: type 1 or type 2, which columns are tracked, and the natural key. Comment a column when the name does not settle what is in it, and always when it holds a business rule.

#### 9. Deployment

- Each change has a number, KEDW-nnnn, and two plain SQL files: KEDW-nnnn_short_name_deploy.sql and KEDW-nnnn_short_name_rollback.sql.

- They are run with psql -v ON_ERROR_STOP=1 -f. Each is one transaction.

- The deploy script checks etl.schema_version first and stops with a clear message if the change is already in or the one before it is missing. It adds its own row at the end.

- The rollback script removes what the change added, and its version row, and nothing else.

- Grants for new objects are in the deploy script: kedw_etl gets select, insert, update and delete on new dw tables and use of their sequences; kedw_reader gets select on new rpt views.

## kedw\_baseline.sql

[Open the file](inputs/kedw_baseline.sql) · SQL code, 26 KB

```
-- =====================================================================
-- KEDW  Kinzie Elevator Company data warehouse
-- Baseline script: structure as deployed in production through KEDW-0041
-- PostgreSQL 16
-- Cut 2026-07-13 from the kedw repository. Builds an empty copy.
--
--   createdb kedw_dev
--   psql -v ON_ERROR_STOP=1 -d kedw_dev -f kedw_baseline.sql
-- =====================================================================

BEGIN;

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kedw_etl') THEN
        CREATE ROLE kedw_etl NOLOGIN;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kedw_reader') THEN
        CREATE ROLE kedw_reader NOLOGIN;
    END IF;
END $$;

CREATE SCHEMA stg;
CREATE SCHEMA dw;
CREATE SCHEMA rpt;
CREATE SCHEMA etl;

COMMENT ON SCHEMA stg IS 'Landing tables. Truncated and reloaded each night.';
COMMENT ON SCHEMA dw  IS 'Dimensions and facts.';
COMMENT ON SCHEMA rpt IS 'Views for Power BI.';
COMMENT ON SCHEMA etl IS 'Load control.';

GRANT USAGE ON SCHEMA stg, dw, etl TO kedw_etl;
GRANT USAGE ON SCHEMA rpt TO kedw_reader;

-- ---------------------------------------------------------------------
-- etl
-- ---------------------------------------------------------------------
CREATE TABLE etl.schema_version (
    change_no     varchar(12)  NOT NULL,
    description   varchar(200) NOT NULL,
    deployed_at   timestamptz  NOT NULL DEFAULT now(),
    deployed_by   varchar(60)  NOT NULL DEFAULT current_user,
    CONSTRAINT pk_schema_version PRIMARY KEY (change_no)
);

CREATE TABLE etl.load_batch (
    load_batch_id  integer GENERATED ALWAYS AS IDENTITY,
    job_name       varchar(60) NOT NULL,
    started_at     timestamptz NOT NULL DEFAULT now(),
    finished_at    timestamptz,
    status         varchar(10) NOT NULL DEFAULT 'RUNNING',
    rows_in        integer,
    rows_out       integer,
    CONSTRAINT pk_load_batch PRIMARY KEY (load_batch_id),
    CONSTRAINT ck_load_batch_status CHECK (status IN ('RUNNING','OK','FAILED'))
);

-- batch 0 is used for rows put in by deploy scripts
INSERT INTO etl.load_batch (load_batch_id, job_name, finished_at, status)
OVERRIDING SYSTEM VALUE VALUES (0, 'deploy script', now(), 'OK');

-- ---------------------------------------------------------------------
-- dw dimensions
-- ---------------------------------------------------------------------
CREATE TABLE dw.dim_date (
    date_key          integer     NOT NULL,          -- yyyymmdd
    calendar_date     date,
    day_name          varchar(14) NOT NULL,
    day_of_week       smallint,                      -- 1 = Monday
    is_weekday        boolean,
    is_holiday        boolean,                       -- union agreement holidays
    holiday_name      varchar(30),
    week_ending_date  date,                          -- payroll week, ends Sunday
    month_number      smallint,
    month_name        varchar(14) NOT NULL,
    month_start_date  date,
    month_end_date    date,
    calendar_quarter  smallint,
    calendar_year     smallint,
    fiscal_period     smallint,                      -- fiscal year starts October 1
    fiscal_year       smallint,
    CONSTRAINT pk_dim_date PRIMARY KEY (date_key),
    CONSTRAINT uq_dim_date_calendar_date UNIQUE (calendar_date)
);
COMMENT ON TABLE dw.dim_date IS 'Fixed. One row per calendar day, 2012 through 2030.';

INSERT INTO dw.dim_date (date_key, day_name, month_name) VALUES
    (-1, 'Unknown', 'Unknown'),
    (-2, 'Not applicable', 'Not applicable');

INSERT INTO dw.dim_date
SELECT to_char(d, 'YYYYMMDD')::integer, d::date, to_char(d, 'FMDay'),
       extract(isodow FROM d), extract(isodow FROM d) < 6, false, NULL,
       (date_trunc('week', d) + interval '6 days')::date,
       extract(month FROM d), to_char(d, 'FMMonth'),
       date_trunc('month', d)::date,
       (date_trunc('month', d) + interval '1 month - 1 day')::date,
       extract(quarter FROM d), extract(year FROM d),
       extract(month FROM d + interval '3 months'),
       extract(year FROM d + interval '3 months')
FROM generate_series(timestamp '2012-01-01', timestamp '2030-12-31', interval '1 day') AS d;

UPDATE dw.dim_date AS t
SET    is_holiday = true, holiday_name = h.holiday_name
FROM  (SELECT date_key,
              CASE
                WHEN month_number = 1  AND extract(day FROM calendar_date) = 1  THEN 'New Year''s Day'
                WHEN month_number = 5  AND day_of_week = 1 AND extract(day FROM calendar_date) > 24 THEN 'Memorial Day'
                WHEN month_number = 7  AND extract(day FROM calendar_date) = 4  THEN 'Independence Day'
                WHEN month_number = 9  AND day_of_week = 1 AND extract(day FROM calendar_date) < 8 THEN 'Labor Day'
                WHEN month_number = 11 AND extract(day FROM calendar_date) = 11 THEN 'Veterans Day'
                WHEN month_number = 11 AND day_of_week = 4 AND extract(day FROM calendar_date) BETWEEN 22 AND 28 THEN 'Thanksgiving'
                WHEN month_number = 11 AND day_of_week = 5 AND extract(day FROM calendar_date) BETWEEN 23 AND 29 THEN 'Day after Thanksgiving'
                WHEN month_number = 12 AND extract(day FROM calendar_date) = 25 THEN 'Christmas Day'
              END AS holiday_name
       FROM dw.dim_date WHERE date_key > 0) AS h
WHERE t.date_key = h.date_key AND h.holiday_name IS NOT NULL;

CREATE TABLE dw.dim_branch (
    branch_key     integer GENERATED BY DEFAULT AS IDENTITY,
    branch_code    varchar(3)  NOT NULL,
    branch_name    varchar(40) NOT NULL,
    state_code     char(2),
    load_batch_id  integer     NOT NULL,
    loaded_at      timestamptz NOT NULL DEFAULT now(),
    updated_at     timestamptz,
    CONSTRAINT pk_dim_branch PRIMARY KEY (branch_key),
    CONSTRAINT uq_dim_branch_branch_code UNIQUE (branch_code),
    CONSTRAINT fk_dim_branch_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
COMMENT ON TABLE dw.dim_branch IS 'Type 1. Natural key branch_code (accounting).';

INSERT INTO dw.dim_branch (branch_key, branch_code, branch_name, state_code, load_batch_id) OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',                  NULL, 0),
    (-2, 'n/a', 'Not applicable',           NULL, 0),
    ( 1, 'CHI', 'Chicago',                  'IL', 0),
    ( 2, 'NWS', 'Northwest Suburbs',        'IL', 0),
    ( 3, 'NWI', 'Northwest Indiana',        'IN', 0);
SELECT setval(pg_get_serial_sequence('dw.dim_branch', 'branch_key'), 3);

CREATE TABLE dw.dim_customer (
    customer_key    integer GENERATED BY DEFAULT AS IDENTITY,
    customer_no     varchar(8)  NOT NULL,
    customer_name   varchar(80) NOT NULL,
    customer_class  varchar(30),                     -- Property manager, Condo assn, Hospital, School ...
    account_rep     varchar(60),
    credit_terms    varchar(20),
    valid_from      date        NOT NULL,
    valid_to        date        NOT NULL DEFAULT DATE '9999-12-31',
    is_current      boolean     NOT NULL DEFAULT true,
    row_hash        char(32),
    load_batch_id   integer     NOT NULL,
    loaded_at       timestamptz NOT NULL DEFAULT now(),
    updated_at      timestamptz,
    CONSTRAINT pk_dim_customer PRIMARY KEY (customer_key),
    CONSTRAINT uq_dim_customer_customer_no_valid_from UNIQUE (customer_no, valid_from),
    CONSTRAINT ck_dim_customer_valid_dates CHECK (valid_to >= valid_from),
    CONSTRAINT fk_dim_customer_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
CREATE UNIQUE INDEX uq_dim_customer_current ON dw.dim_customer (customer_no) WHERE is_current;
COMMENT ON TABLE dw.dim_customer IS 'Type 2 on customer_class and account_rep, otherwise type 1. Natural key customer_no (accounting).';

INSERT INTO dw.dim_customer (customer_key, customer_no, customer_name, valid_from, load_batch_id) OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        DATE '1900-01-01', 0),
    (-2, 'n/a', 'Not applicable', DATE '1900-01-01', 0);

CREATE TABLE dw.dim_building (
    building_key    integer GENERATED BY DEFAULT AS IDENTITY,
    building_no     varchar(8)  NOT NULL,
    building_name   varchar(60) NOT NULL,
    street_address  varchar(80),
    city            varchar(40),
    state_code      char(2),
    zip_code        varchar(10),
    building_use    varchar(30),                     -- Residential, Office, Medical, Parking ...
    customer_no     varchar(8),                      -- owner or manager we contract with
    branch_code     varchar(3),
    valid_from      date        NOT NULL,
    valid_to        date        NOT NULL DEFAULT DATE '9999-12-31',
    is_current      boolean     NOT NULL DEFAULT true,
    row_hash        char(32),
    load_batch_id   integer     NOT NULL,
    loaded_at       timestamptz NOT NULL DEFAULT now(),
    updated_at      timestamptz,
    CONSTRAINT pk_dim_building PRIMARY KEY (building_key),
    CONSTRAINT uq_dim_building_building_no_valid_from UNIQUE (building_no, valid_from),
    CONSTRAINT ck_dim_building_valid_dates CHECK (valid_to >= valid_from),
    CONSTRAINT fk_dim_building_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
CREATE UNIQUE INDEX uq_dim_building_current ON dw.dim_building (building_no) WHERE is_current;
COMMENT ON TABLE dw.dim_building IS 'Type 2 on customer_no, building_use and branch_code, otherwise type 1. Natural key building_no (accounting).';

INSERT INTO dw.dim_building (building_key, building_no, building_name, valid_from, load_batch_id) OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        DATE '1900-01-01', 0),
    (-2, 'n/a', 'Not applicable', DATE '1900-01-01', 0);

CREATE TABLE dw.dim_contract (
    contract_key       integer GENERATED BY DEFAULT AS IDENTITY,
    contract_no        varchar(10) NOT NULL,
    customer_no        varchar(8),
    contract_type      varchar(30) NOT NULL,         -- Full maintenance; Parts, oil and grease; Oil and grease; Exam only
    callback_coverage  varchar(30),                  -- 24 hour; Regular hours
    start_date         date,
    end_date           date,
    monthly_amt        numeric(12,2),
    status             varchar(10),
    valid_from         date        NOT NULL,
    valid_to           date        NOT NULL DEFAULT DATE '9999-12-31',
    is_current         boolean     NOT NULL DEFAULT true,
    row_hash           char(32),
    load_batch_id      integer     NOT NULL,
    loaded_at          timestamptz NOT NULL DEFAULT now(),
    updated_at         timestamptz,
    CONSTRAINT pk_dim_contract PRIMARY KEY (contract_key),
    CONSTRAINT uq_dim_contract_contract_no_valid_from UNIQUE (contract_no, valid_from),
    CONSTRAINT ck_dim_contract_valid_dates CHECK (valid_to >= valid_from),
    CONSTRAINT fk_dim_contract_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
CREATE UNIQUE INDEX uq_dim_contract_current ON dw.dim_contract (contract_no) WHERE is_current;
COMMENT ON TABLE dw.dim_contract IS 'Type 2. Natural key contract_no (accounting).';

INSERT INTO dw.dim_contract (contract_key, contract_no, contract_type, valid_from, load_batch_id) OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        DATE '1900-01-01', 0),
    (-2, 'n/a', 'Not applicable', DATE '1900-01-01', 0);

CREATE TABLE dw.dim_employee (
    employee_key    integer GENERATED BY DEFAULT AS IDENTITY,
    employee_no     varchar(6)  NOT NULL,
    employee_name   varchar(60) NOT NULL,
    classification  varchar(30),                     -- Mechanic, Helper, Apprentice, Superintendent, Office ...
    department      varchar(30),
    branch_code     varchar(3),
    hire_date       date,
    term_date       date,
    valid_from      date        NOT NULL,
    valid_to        date        NOT NULL DEFAULT DATE '9999-12-31',
    is_current      boolean     NOT NULL DEFAULT true,
    row_hash        char(32),
    load_batch_id   integer     NOT NULL,
    loaded_at       timestamptz NOT NULL DEFAULT now(),
    updated_at      timestamptz,
    CONSTRAINT pk_dim_employee PRIMARY KEY (employee_key),
    CONSTRAINT uq_dim_employee_employee_no_valid_from UNIQUE (employee_no, valid_from),
    CONSTRAINT ck_dim_employee_valid_dates CHECK (valid_to >= valid_from),
    CONSTRAINT fk_dim_employee_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
CREATE UNIQUE INDEX uq_dim_employee_current ON dw.dim_employee (employee_no) WHERE is_current;
COMMENT ON TABLE dw.dim_employee IS 'Type 2 on classification, department and branch_code, otherwise type 1. Natural key employee_no (payroll).';

INSERT INTO dw.dim_employee (employee_key, employee_no, employee_name, valid_from, load_batch_id) OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        DATE '1900-01-01', 0),
    (-2, 'n/a', 'Not applicable', DATE '1900-01-01', 0);

CREATE TABLE dw.dim_pay_type (
    pay_type_key    integer GENERATED BY DEFAULT AS IDENTITY,
    pay_type_code   varchar(4)   NOT NULL,
    pay_type_name   varchar(30)  NOT NULL,
    pay_multiplier  numeric(4,2),
    is_worked_time  boolean,
    load_batch_id   integer      NOT NULL,
    loaded_at       timestamptz  NOT NULL DEFAULT now(),
    updated_at      timestamptz,
    CONSTRAINT pk_dim_pay_type PRIMARY KEY (pay_type_key),
    CONSTRAINT uq_dim_pay_type_pay_type_code UNIQUE (pay_type_code),
    CONSTRAINT fk_dim_pay_type_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
COMMENT ON TABLE dw.dim_pay_type IS 'Type 1. Natural key pay_type_code (payroll).';

INSERT INTO dw.dim_pay_type (pay_type_key, pay_type_code, pay_type_name, pay_multiplier, is_worked_time, load_batch_id) OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',          NULL, NULL,  0),
    (-2, 'n/a', 'Not applicable',   NULL, NULL,  0),
    ( 1, 'ST',  'Straight time',    1.00, true,  0),
    ( 2, 'OT',  'Overtime 1.7',     1.70, true,  0),
    ( 3, 'DT',  'Double time',      2.00, true,  0),
    ( 4, 'VAC', 'Vacation',         1.00, false, 0),
    ( 5, 'HOL', 'Holiday',          1.00, false, 0),
    ( 6, 'TRN', 'Training',         1.00, false, 0);
SELECT setval(pg_get_serial_sequence('dw.dim_pay_type', 'pay_type_key'), 6);

CREATE TABLE dw.dim_gl_account (
    gl_account_key   integer GENERATED BY DEFAULT AS IDENTITY,
    gl_account_no    varchar(12) NOT NULL,
    gl_account_name  varchar(60) NOT NULL,
    account_group    varchar(40),                    -- Service revenue, Repair revenue, Modernization revenue ...
    load_batch_id    integer     NOT NULL,
    loaded_at        timestamptz NOT NULL DEFAULT now(),
    updated_at       timestamptz,
    CONSTRAINT pk_dim_gl_account PRIMARY KEY (gl_account_key),
    CONSTRAINT uq_dim_gl_account_gl_account_no UNIQUE (gl_account_no),
    CONSTRAINT fk_dim_gl_account_load_batch FOREIGN KEY (load_batch_id) REFERENCES etl.load_batch (load_batch_id)
);
COMMENT ON TABLE dw.dim_gl_account IS 'Type 1. Natural key gl_account_no (accounting).';

INSERT INTO dw.dim_gl_account (gl_account_key, gl_account_no, gl_account_name, load_batch_id) OVERRIDING SYSTEM VALUE VALUES
    (-1, '?',   'Unknown',        0),
    (-2, 'n/a', 'Not applicable', 0);

-- ---------------------------------------------------------------------
-- dw facts
-- ---------------------------------------------------------------------
CREATE TABLE dw.fact_invoice_line (
    invoice_line_key  bigint GENERATED ALWAYS AS IDENTITY,
    invoice_date_key  integer       NOT NULL,
    due_date_key      integer       NOT NULL,
    customer_key      integer       NOT NULL,
    building_key      integer       NOT NULL,
    contract_key      integer       NOT NULL,
    branch_key        integer       NOT NULL,
    gl_account_key    integer       NOT NULL,
    invoice_no        varchar(12)   NOT NULL,
    line_no           smallint      NOT NULL,
    line_qty          numeric(10,2),
    line_amt          numeric(12,2) NOT NULL,
    tax_amt           numeric(12,2) NOT NULL DEFAULT 0,
    load_batch_id     integer       NOT NULL,
    loaded_at         timestamptz   NOT NULL DEFAULT now(),
    CONSTRAINT pk_fact_invoice_line PRIMARY KEY (invoice_line_key),
    CONSTRAINT uq_fact_invoice_line_invoice_no_line_no UNIQUE (invoice_no, line_no),
    CONSTRAINT fk_fact_invoice_line_invoice_date FOREIGN KEY (invoice_date_key) REFERENCES dw.dim_date (date_key),
    CONSTRAINT fk_fact_invoice_line_due_date     FOREIGN KEY (due_date_key)     REFERENCES dw.dim_date (date_key),
    CONSTRAINT fk_fact_invoice_line_customer     FOREIGN KEY (customer_key)     REFERENCES dw.dim_customer (customer_key),
    CONSTRAINT fk_fact_invoice_line_building     FOREIGN KEY (building_key)     REFERENCES dw.dim_building (building_key),
    CONSTRAINT fk_fact_invoice_line_contract     FOREIGN KEY (contract_key)     REFERENCES dw.dim_contract (contract_key),
    CONSTRAINT fk_fact_invoice_line_branch       FOREIGN KEY (branch_key)       REFERENCES dw.dim_branch (branch_key),
    CONSTRAINT fk_fact_invoice_line_gl_account   FOREIGN KEY (gl_account_key)   REFERENCES dw.dim_gl_account (gl_account_key),
    CONSTRAINT fk_fact_invoice_line_load_batch   FOREIGN KEY (load_batch_id)    REFERENCES etl.load_batch (load_batch_id)
);
CREATE INDEX ix_fact_invoice_line_invoice_date_key ON dw.fact_invoice_line (invoice_date_key);
CREATE INDEX ix_fact_invoice_line_customer_key     ON dw.fact_invoice_line (customer_key);
CREATE INDEX ix_fact_invoice_line_building_key     ON dw.fact_invoice_line (building_key);
CREATE INDEX ix_fact_invoice_line_contract_key     ON dw.fact_invoice_line (contract_key);
CREATE INDEX ix_fact_invoice_line_gl_account_key   ON dw.fact_invoice_line (gl_account_key);
COMMENT ON TABLE dw.fact_invoice_line IS 'Grain: one row per line on a posted invoice or credit memo. Credits are negative.';

-- built 2017, before the conventions document
CREATE TABLE dw.fact_payroll_hours (
    payroll_hours_key  bigserial     PRIMARY KEY,
    work_date_key      integer       NOT NULL REFERENCES dw.dim_date (date_key),
    employee_key       integer       NOT NULL REFERENCES dw.dim_employee (employee_key),
    branch_key         integer       NOT NULL REFERENCES dw.dim_branch (branch_key),
    pay_type_key       integer       NOT NULL REFERENCES dw.dim_pay_type (pay_type_key),
    job_no             varchar(12),
    hours              numeric(6,2)  NOT NULL,
    gross_amt          numeric(12,2) NOT NULL,
    insert_dt          timestamp     DEFAULT now()
);
CREATE INDEX idx_payroll_date ON dw.fact_payroll_hours (work_date_key);
CREATE INDEX idx_payroll_emp  ON dw.fact_payroll_hours (employee_key);
COMMENT ON TABLE dw.fact_payroll_hours IS 'Grain: one row per employee, work date, pay type and job from the weekly payroll.';

-- ---------------------------------------------------------------------
-- rpt views
-- ---------------------------------------------------------------------
CREATE VIEW rpt.branch AS
SELECT branch_key, branch_code, branch_name, state_code
FROM dw.dim_branch;

CREATE VIEW rpt.customer AS
SELECT customer_key, customer_no, customer_name, customer_class, account_rep, credit_terms,
       valid_from, valid_to, is_current
FROM dw.dim_customer;

CREATE VIEW rpt.building AS
SELECT building_key, building_no, building_name, street_address, city, state_code, zip_code,
       building_use, customer_no, branch_code, valid_from, valid_to, is_current
FROM dw.dim_building;

CREATE VIEW rpt.contract AS
SELECT contract_key, contract_no, customer_no, contract_type, callback_coverage, start_date, end_date,
       monthly_amt, status, valid_from, valid_to, is_current
FROM dw.dim_contract;

CREATE VIEW rpt.employee AS
SELECT employee_key, employee_no, employee_name, classification, department, branch_code,
       hire_date, term_date, valid_from, valid_to, is_current
FROM dw.dim_employee;

CREATE VIEW rpt.pay_type AS
SELECT pay_type_key, pay_type_code, pay_type_name, pay_multiplier, is_worked_time
FROM dw.dim_pay_type;

CREATE VIEW rpt.gl_account AS
SELECT gl_account_key, gl_account_no, gl_account_name, account_group

… (the rest is in the original file)
```

## liftlog\_data\_dictionary.xlsx

[Open the file](inputs/liftlog_data_dictionary.xlsx) · Excel workbook, 17 KB

**Sheet: Tables**

| Table | What it holds | Key | Rows today (since Jan 1, 2024) | Rows per month | Sample supplied |
|---|---|---|---|---|---|
| units | One row per elevator, escalator or lift we have or have had on the books | unit\_id | 2090 | 10 to 15 new, 60 to 100 changed (more in April) | liftlog\_units.csv, all units, as of July 1, 2026 |
| tickets | One row per ticket: callbacks, PM visits, repairs, tests | ticket\_no | 78412 | About 2,600 | liftlog\_tickets.csv, every ticket touched in June 2026 (2,851 rows) |
| ticket\_labor | One row per mechanic per visit per pay code on a ticket | labor\_id | 88960 | About 3,000 | liftlog\_ticket\_labor.csv, all lines on those tickets (3,092 rows) |
| ticket\_faults | Faults the mechanic picked on a ticket, up to five, one marked primary. Some tickets have none. | ticket\_no, line\_no | 12730 | About 800 | liftlog\_ticket\_faults.csv, those tickets (828 rows) |
| routes | One row per route | route\_no | 27 | Changes in April, otherwise rare | Routes sheet, complete |
| fault\_codes | Fault list, three levels | fault\_code | 60 | A few a year | Fault codes sheet, complete |

**Sheet: Columns**

| Table | # | Column | Type | Nulls | Description |
|---|---|---|---|---|---|
| units | 1 | unit\_id | integer | no | LiftLog unit number. Never reused. |
| units | 2 | city\_no | varchar(12) | yes | City of Chicago elevator number. Suburban and Indiana units do not have one. |
| units | 3 | serial\_no | varchar(20) | yes | Manufacturer or job serial number off the data plate. |
| units | 4 | building\_no | varchar(8) | no | Building number, same numbers as accounting. |
| units | 5 | building\_name | varchar(60) | no | Building name or street address. Accounting is the master for this. |
| units | 6 | customer\_no | varchar(8) | no | Customer number, same numbers as accounting. |
| units | 7 | contract\_no | varchar(10) | yes | Service contract number, same numbers as accounting. Blank when the unit is not under contract. |
| units | 8 | route\_no | varchar(4) | yes | Route that maintains the unit. Blank on removed units. |
| units | 9 | unit\_name | varchar(20) | no | What the building calls it: Car 3, FRT 1, ESC 2. |
| units | 10 | unit\_type | varchar(2) | no | See Codes. |
| units | 11 | manufacturer | varchar(30) | no | Original equipment manufacturer. |
| units | 12 | controller | varchar(30) | yes | Controller now on the unit. |
| units | 13 | capacity\_lb | integer | yes | Rated load. Blank on escalators. |
| units | 14 | speed\_fpm | integer | yes | Rated speed, feet per minute. |
| units | 15 | landings | smallint | yes | Number of landings served. |
| units | 16 | installed\_year | smallint | yes | Year installed. |
| units | 17 | modernized\_year | smallint | yes | Year of last modernization, if any. |
| units | 18 | pm\_freq | varchar(1) | yes | How often the contract calls for a PM visit. See Codes. Blank when not under contract. |
| units | 19 | status | varchar(1) | no | See Codes. |
| units | 20 | updated\_at | timestamp | no | Last change. LiftLog keeps the current values only. |
| tickets | 1 | ticket\_no | varchar(12) | no | T26-nnnnnn, two-digit year and sequence. Tickets carried over from the old dispatch board start with D-. |
| tickets | 2 | ticket\_type | varchar(2) | no | CB, PM, RP or TS. See Codes. |
| tickets | 3 | priority | smallint | no | 1 to 4. See Codes. |
| tickets | 4 | unit\_id | integer | yes | Unit. Blank when the caller could not say which car; dispatch fills it in later if the mechanic reports it. |
| tickets | 5 | building\_no | varchar(8) | no | Building. |
| tickets | 6 | customer\_no | varchar(8) | no | Customer when the ticket was opened. |
| tickets | 7 | contract\_no | varchar(10) | yes | Contract when the ticket was opened. Blank when the unit was not under contract. |
| tickets | 8 | route\_no | varchar(4) | no | Route when the ticket was opened. |
| tickets | 9 | opened\_by | varchar(30) | no | Who called, or Scheduler / Office for tickets we raise ourselves. |
| tickets | 10 | received\_at | timestamp | no | When the call came in. For PM tickets, when the scheduler created it. |
| tickets | 11 | scheduled\_date | date | yes | Planned date. PM, RP and TS tickets only. PM tickets count in the month of this date. |
| tickets | 12 | dispatched\_at | timestamp | yes | When dispatch gave it to a mechanic. Not used on PM and TS. Not available on D- tickets. |
| tickets | 13 | arrived\_at | timestamp | yes | First mechanic on site. |
| tickets | 14 | back\_in\_service\_at | timestamp | yes | When the unit was turned back over. Filled only where is\_shutdown = Y. |
| tickets | 15 | closed\_at | timestamp | yes | When the ticket was closed or voided. |
| tickets | 16 | response\_target\_min | integer | yes | Response target in minutes, stamped from the target table when a callback is opened. Blank on PM, RP, TS. |
| tickets | 17 | is\_shutdown | varchar(1) | no | Y if the unit was out of service. |
| tickets | 18 | is\_entrapment | varchar(1) | no | Y if passengers were trapped. |
| tickets | 19 | is\_billable | varchar(1) | no | Y if any of the work is billed outside the contract. |
| tickets | 20 | status | varchar(6) | no | See Codes. |
| tickets | 21 | hold\_reason | varchar(5) | yes | Filled only while status = HOLD. See Codes. |
| tickets | 22 | po\_no | varchar(20) | yes | Customer PO on billable work. Free entry. |
| tickets | 23 | problem\_text | varchar(250) | yes | What the caller said. |
| tickets | 24 | resolution\_text | varchar(500) | yes | What the mechanic wrote. |
| tickets | 25 | updated\_at | timestamp | no | Last change to the ticket. |
| ticket\_labor | 1 | labor\_id | integer | no | One line per mechanic per visit per pay code. |
| ticket\_labor | 2 | ticket\_no | varchar(12) | no | Ticket. |
| ticket\_labor | 3 | employee\_no | varchar(6) | no | Payroll employee number. |
| ticket\_labor | 4 | work\_date | date | no | Date the shift is paid to. Work past midnight stays on the date it started. |
| ticket\_labor | 5 | start\_at | timestamp | no | Start on site. |
| ticket\_labor | 6 | end\_at | timestamp | no | End on site. |
| ticket\_labor | 7 | pay\_code | varchar(2) | no | ST, OT, DT. Same codes as payroll. |
| ticket\_labor | 8 | hours | numeric(5,2) | no | Hours on site. Office corrections are a negative line followed by the right one. |
| ticket\_labor | 9 | travel\_hours | numeric(5,2) | no | Travel hours, not included in hours. |
| ticket\_labor | 10 | billable\_hours | numeric(5,2) | no | Part of hours billed outside the contract. |
| ticket\_labor | 11 | line\_note | varchar(60) | yes | Office note on corrections. |
| ticket\_faults | 1 | ticket\_no | varchar(12) | no | Ticket. |
| ticket\_faults | 2 | line\_no | smallint | no | Order the mechanic picked them, 1 to 5. |
| ticket\_faults | 3 | fault\_code | varchar(6) | no | See Fault codes. |

… (12 more rows in the original file)

**Sheet: Codes**

| Column | Code | Meaning | Note |
|---|---|---|---|
| tickets.ticket\_type | CB | Callback | Customer calls with a problem |
| tickets.ticket\_type | PM | Preventive maintenance | Created by the scheduler on the 1st, one per unit per visit due |
| tickets.ticket\_type | RP | Repair | Planned repair work |
| tickets.ticket\_type | TS | Test or inspection |   |
| tickets.priority | 1 | Entrapment |   |
| tickets.priority | 2 | Unit down |   |
| tickets.priority | 3 | Running with a problem |   |
| tickets.priority | 4 | Planned work | All PM, RP and TS tickets |
| tickets.status | OPEN | Open | Not yet given to a mechanic |
| tickets.status | DISP | Dispatched | Mechanic has it |
| tickets.status | HOLD | On hold | Has a hold\_reason |
| tickets.status | CLOSED | Closed |   |
| tickets.status | VOID | Void | Duplicate or entered by mistake. Kept, not deleted |
| tickets.hold\_reason | PARTS | Waiting on parts |   |
| tickets.hold\_reason | CUST | Waiting on customer approval |   |
| tickets.hold\_reason | CITY | Waiting on city or state inspection |   |
| units.unit\_type | TR | Traction, geared |   |
| units.unit\_type | GL | Traction, gearless |   |
| units.unit\_type | MR | Machine room-less |   |
| units.unit\_type | HY | Hydraulic |   |
| units.unit\_type | FR | Freight |   |
| units.unit\_type | ES | Escalator |   |
| units.unit\_type | WL | Wheelchair lift |   |
| units.status | A | Active, under contract |   |
| units.status | O | Out of contract | We may still get calls. Work is billable |
| units.status | R | Removed |   |
| units.pm\_freq | S | Twice a month |   |
| units.pm\_freq | M | Monthly |   |
| units.pm\_freq | B | Every two months | February, April, June ... |
| units.pm\_freq | Q | Quarterly | March, June, September, December |
| ticket\_labor.pay\_code | ST | Straight time |   |
| ticket\_labor.pay\_code | OT | Overtime | 1.7 times |
| ticket\_labor.pay\_code | DT | Double time | Sundays and holidays |
| routes.status | A | Active |   |
| routes.status | I | Closed |   |

**Sheet: Routes**

| route\_no | route\_name | branch\_code | mechanic\_employee\_no | superintendent\_employee\_no | status |
|---|---|---|---|---|---|
| 101 | Loop North | CHI | 106133 | 103018 | A |
| 102 | Loop South | CHI | 103523 | 103018 | A |
| 103 | River North | CHI | 106506 | 103018 | A |
| 104 | Streeterville | CHI | 106068 | 103018 | A |
| 105 | Gold Coast | CHI | 105999 | 103018 | A |
| 106 | West Loop | CHI | 105654 | 103018 | A |
| 107 | South Loop | CHI | 105201 | 103018 | A |
| 108 | Hyde Park | CHI | 106453 | 103044 | A |
| 109 | Lincoln Park | CHI | 104860 | 103044 | A |
| 110 | Lake View | CHI | 105532 | 103044 | A |
| 111 | Uptown | CHI | 105320 | 103044 | A |
| 112 | Medical District | CHI | 104820 | 103044 | A |
| 113 | Near West | CHI | 104300 | 103044 | A |
| 114 | Far South | CHI | 104419 | 103044 | A |
| 201 | Elk Grove | NWS | 104235 | 103127 | A |
| 202 | Schaumburg | NWS | 105626 | 103127 | A |
| 203 | Rosemont | NWS | 105517 | 103127 | A |
| 204 | Evanston | NWS | 106672 | 103127 | A |
| 205 | Skokie | NWS | 103864 | 103127 | A |
| 206 | Des Plaines | NWS | 103557 | 103127 | A |
| 207 | Arlington Hts | NWS | 104525 | 103127 | A |
| 301 | Hammond | NWI | 103909 | 103090 | A |
| 302 | Gary | NWI | 105643 | 103090 | A |
| 303 | Merrillville | NWI | 106181 | 103090 | A |
| 304 | Calumet City | NWI | 105602 | 103090 | A |
| 305 | Michigan City | NWI | 104717 | 103090 | A |
| 115 | Midway (closed 4/26) | CHI |   | 103044 | I |

**Sheet: Fault codes**

| fault\_code | system\_name | component\_name | fault\_name | is\_active |
|---|---|---|---|---|
| DR-110 | Doors | Door operator | Operator belt worn or broken | Y |
| DR-120 | Doors | Door operator | Operator motor failed | Y |
| DR-130 | Doors | Door operator | Operator out of adjustment | Y |
| DR-210 | Doors | Door edge | Light curtain failed | Y |
| DR-220 | Doors | Door edge | Light curtain dirty or misaligned | Y |
| DR-190 | Doors | Door edge | Mechanical safety edge (retired code) | N |
| DR-310 | Doors | Car door | Gibs worn | Y |
| DR-320 | Doors | Car door | Car door contact | Y |
| DR-410 | Doors | Hoistway door | Interlock dirty or burned | Y |
| DR-420 | Doors | Hoistway door | Interlock failed | Y |
| DR-430 | Doors | Hoistway door | Rollers or track | Y |
| DR-440 | Doors | Hoistway door | Closer broken | Y |
| DR-450 | Doors | Hoistway door | Debris in sill | Y |
| CT-110 | Controller | Processor | Board failed | Y |
| CT-120 | Controller | Processor | Fault logged, reset | Y |
| CT-210 | Controller | Relays | Relay contact burned | Y |
| CT-220 | Controller | Relays | Relay coil open | Y |
| CT-290 | Controller | Relays | Selector (retired code) | N |
| CT-310 | Controller | Drive | Drive fault | Y |
| CT-320 | Controller | Drive | Drive failed | Y |
| CT-410 | Controller | Position system | Tape or encoder | Y |
| HY-110 | Hydraulic | Pump unit | Low oil | Y |
| HY-120 | Hydraulic | Pump unit | Pump motor failed | Y |
| HY-210 | Hydraulic | Valve | Valve out of adjustment | Y |
| HY-220 | Hydraulic | Valve | Solenoid failed | Y |
| HY-310 | Hydraulic | Jack | Packing leaking | Y |
| HY-410 | Hydraulic | Oil temperature | Overheated | Y |
| MC-110 | Machine | Hoist motor | Motor overheated | Y |
| MC-120 | Machine | Hoist motor | Motor failed | Y |
| MC-210 | Machine | Generator | Brushes worn | Y |
| MC-310 | Machine | Gear | Oil leak | Y |
| BR-110 | Brake | Brake | Out of adjustment | Y |
| BR-120 | Brake | Brake | Brake switch | Y |
| RP-110 | Hoistway | Ropes | Uneven tension | Y |
| RP-120 | Hoistway | Ropes | Rouging or worn | Y |
| GW-110 | Hoistway | Guides | Roller guides worn | Y |
| GW-120 | Hoistway | Guides | Rails dry | Y |
| GW-210 | Hoistway | Traveling cable | Conductor open | Y |
| GW-310 | Hoistway | Limit switches | Limit switch | Y |
| CB-110 | Cab and fixtures | Car station | Button failed | Y |
| CB-120 | Cab and fixtures | Hall station | Button failed | Y |
| CB-210 | Cab and fixtures | Position indicator | Display out | Y |
| CB-310 | Cab and fixtures | Cab lighting and fan | Lamp or fan | Y |
| CB-410 | Cab and fixtures | Car phone | No dial tone or no answer | Y |
| SF-110 | Safety circuit | Stop switch | Stop switch pulled | Y |
| SF-120 | Safety circuit | Pit switch | Pit switch | Y |
| SF-210 | Safety circuit | Governor | Governor tripped | Y |
| SF-310 | Safety circuit | Fire service | Fire recall active | Y |
| ES-110 | Escalator | Comb plate | Comb teeth broken | Y |
| ES-120 | Escalator | Handrail | Handrail slipping | Y |
| ES-130 | Escalator | Step | Step damaged | Y |
| ES-140 | Escalator | Drive chain | Chain loose | Y |
| ES-210 | Escalator | Safety devices | Skirt switch | Y |
| PW-110 | Power | Building power | Breaker or fuse | Y |
| PW-120 | Power | Building power | Utility outage or brownout | Y |
| EX-110 | External cause | Misuse | Vandalism | Y |
| EX-120 | External cause | Misuse | Overloaded or doors held | Y |
| EX-210 | External cause | Water | Water in pit or hoistway | Y |
| EX-220 | External cause | Temperature | Machine room too hot | Y |

… (1 more rows in the original file)

## liftlog\_ticket\_faults.csv

[Open the file](inputs/liftlog_ticket_faults.csv) · CSV table, 19 KB

| ticket\_no | line\_no | fault\_code | is\_primary |
|---|---|---|---|
| T26-011409 | 1 | CB-210 | Y |
| T26-011432 | 1 | RP-110 | Y |
| T26-011472 | 1 | CT-120 | Y |
| T26-011486 | 1 | MC-120 | Y |
| T26-011558 | 1 | CB-120 | Y |
| T26-011567 | 1 | CT-220 | Y |
| T26-011620 | 1 | GW-120 | Y |
| T26-011647 | 1 | HY-210 | Y |
| T26-011666 | 1 | CB-110 | Y |
| T26-011743 | 1 | MC-110 | Y |
| T26-011755 | 1 | DR-420 | Y |
| T26-011802 | 1 | CT-320 | Y |
| T26-011810 | 1 | CB-310 | Y |
| T26-011818 | 1 | MC-210 | Y |
| T26-011829 | 1 | PW-110 | Y |
| T26-011875 | 1 | MC-310 | Y |
| T26-011890 | 1 | CT-410 | Y |
| T26-011909 | 1 | SF-210 | Y |
| T26-011978 | 1 | DR-110 | Y |
| T26-012119 | 1 | CB-110 | Y |
| T26-012128 | 1 | GW-210 | Y |
| T26-012209 | 1 | CB-110 | Y |
| T26-012242 | 1 | DR-310 | Y |
| T26-012264 | 1 | CB-410 | Y |
| T26-012325 | 1 | CB-120 | Y |
| T26-012341 | 1 | CB-120 | Y |
| T26-012356 | 1 | HY-210 | Y |
| T26-012373 | 1 | GW-110 | Y |
| T26-012416 | 1 | CT-310 | Y |
| T26-012450 | 1 | DR-410 | Y |
| T26-012504 | 1 | CB-410 | Y |
| T26-012512 | 1 | DR-310 | Y |
| T26-012528 | 1 | PW-110 | Y |
| T26-012566 | 1 | SF-310 | Y |
| T26-012599 | 1 | DR-110 | Y |
| T26-012647 | 1 | CT-310 | Y |
| T26-012666 | 1 | HY-310 | Y |
| T26-012749 | 1 | SF-310 | Y |
| T26-012777 | 1 | DR-410 | Y |
| T26-012859 | 1 | GW-110 | Y |
| T26-012881 | 1 | PW-110 | Y |
| T26-012897 | 1 | HY-310 | Y |
| T26-012919 | 1 | DR-120 | Y |
| T26-012999 | 1 | SF-120 | Y |
| T26-013045 | 1 | HY-110 | Y |
| T26-013055 | 1 | HY-310 | Y |
| T26-013088 | 1 | CT-310 | Y |
| T26-013116 | 1 | CB-310 | Y |
| T26-013157 | 1 | DR-120 | Y |
| T26-013174 | 1 | MC-120 | Y |
| T26-013261 | 1 | DR-220 | Y |
| T26-013290 | 1 | DR-220 | Y |
| T26-013301 | 1 | CT-320 | Y |
| T26-013341 | 1 | DR-110 | Y |
| T26-013360 | 1 | HY-410 | Y |
| T26-013371 | 1 | GW-120 | Y |
| T26-013395 | 1 | CB-310 | Y |
| T26-013407 | 1 | MC-110 | Y |
| T26-013424 | 1 | ES-140 | Y |

… (769 more rows in the original file)

## liftlog\_ticket\_labor.csv

[Open the file](inputs/liftlog_ticket_labor.csv) · CSV table, 272 KB

| labor\_id | ticket\_no | employee\_no | work\_date | start\_at | end\_at | pay\_code | hours | travel\_hours | billable\_hours | line\_note |
|---|---|---|---|---|---|---|---|---|---|---|
| 418821 | T26-013290 | 103877 | 2026-05-27 | 2026-05-27 13:01 | 2026-05-27 14:16 | ST | 1.25 | 0.00 | 0.00 |   |
| 418822 | T26-013407 | 106086 | 2026-05-29 | 2026-05-29 01:06 | 2026-05-29 02:06 | OT | 1.00 | 0.50 | 0.00 |   |
| 418823 | T26-013519 | 106395 | 2026-05-29 | 2026-05-29 17:35 | 2026-05-29 19:05 | OT | 1.50 | 0.50 | 0.00 |   |
| 418824 | T26-013538 | 104100 | 2026-05-30 | 2026-05-30 01:19 | 2026-05-30 03:04 | OT | 1.75 | 0.25 | 1.75 |   |
| 418825 | T26-013407 | 106086 | 2026-05-30 | 2026-05-30 08:27 | 2026-05-30 14:12 | OT | 5.75 | 0.25 | 0.00 |   |
| 418826 | T26-013600 | 106508 | 2026-05-30 | 2026-05-30 13:57 | 2026-05-30 14:27 | OT | 0.50 | 0.50 | 0.00 |   |
| 418827 | T26-013589 | 104100 | 2026-05-30 | 2026-05-30 15:01 | 2026-05-30 16:01 | OT | 1.00 | 0.50 | 1.00 |   |
| 418828 | T26-013609 | 103767 | 2026-05-30 | 2026-05-30 17:23 | 2026-05-30 18:53 | OT | 1.50 | 0.00 | 0.00 |   |
| 418829 | T26-013627 | 103698 | 2026-05-31 | 2026-05-31 08:42 | 2026-05-31 10:12 | DT | 1.50 | 0.50 | 0.00 |   |
| 418830 | T26-013680 | 104163 | 2026-05-31 | 2026-05-31 15:33 | 2026-05-31 17:03 | DT | 1.50 | 0.00 | 1.50 |   |
| 418831 | T26-013698 | 105799 | 2026-05-31 | 2026-05-31 22:09 | 2026-06-01 00:39 | DT | 2.50 | 0.50 | 0.00 |   |
| 418832 | T26-013715 | 105750 | 2026-05-31 | 2026-05-31 22:20 | 2026-06-01 00:20 | DT | 2.00 | 0.00 | 0.00 |   |
| 418833 | T26-013715 | 105776 | 2026-05-31 | 2026-05-31 22:59 | 2026-06-01 00:29 | DT | 1.50 | 0.25 | 0.00 |   |
| 418834 | T26-013717 | 105334 | 2026-06-01 | 2026-06-01 06:08 | 2026-06-01 08:38 | OT | 2.50 | 0.00 | 0.00 |   |
| 418835 | T26-015773 | 106931 | 2026-06-01 | 2026-06-01 07:09 | 2026-06-01 07:54 | OT | 0.75 | 0.50 | 0.75 |   |
| 418836 | T26-015775 | 104163 | 2026-06-01 | 2026-06-01 07:29 | 2026-06-01 10:29 | OT | 3.00 | 0.75 | 0.00 |   |
| 418837 | T26-013740 | 106068 | 2026-06-01 | 2026-06-01 07:30 | 2026-06-01 08:00 | ST | 0.50 | 0.00 | 0.00 |   |
| 418838 | T26-013750 | 105999 | 2026-06-01 | 2026-06-01 07:31 | 2026-06-01 08:31 | ST | 1.00 | 0.00 | 0.00 |   |
| 418839 | T26-013728 | 106453 | 2026-06-01 | 2026-06-01 07:33 | 2026-06-01 08:03 | ST | 0.50 | 0.00 | 0.00 |   |
| 418840 | T26-013789 | 105532 | 2026-06-01 | 2026-06-01 07:33 | 2026-06-01 08:03 | ST | 0.50 | 0.25 | 0.00 |   |
| 418841 | T26-013763 | 104419 | 2026-06-01 | 2026-06-01 07:33 | 2026-06-01 08:03 | ST | 0.50 | 0.00 | 0.00 |   |
| 418842 | T26-015775 | 104983 | 2026-06-01 | 2026-06-01 07:33 | 2026-06-01 10:03 | OT | 2.50 | 0.25 | 0.00 |   |
| 418843 | T26-013723 | 105626 | 2026-06-01 | 2026-06-01 07:34 | 2026-06-01 08:34 | ST | 1.00 | 0.00 | 0.00 |   |
| 418844 | T26-013802 | 103523 | 2026-06-01 | 2026-06-01 07:35 | 2026-06-01 08:20 | ST | 0.75 | 0.00 | 0.00 |   |
| 418845 | T26-013793 | 105602 | 2026-06-01 | 2026-06-01 07:35 | 2026-06-01 08:20 | ST | 0.75 | 0.25 | 0.00 |   |
| 418846 | T26-013841 | 104860 | 2026-06-01 | 2026-06-01 07:36 | 2026-06-01 08:36 | ST | 1.00 | 0.00 | 0.00 |   |
| 418847 | T26-013795 | 105201 | 2026-06-01 | 2026-06-01 07:37 | 2026-06-01 08:22 | ST | 0.75 | 0.00 | 0.00 |   |
| 418848 | T26-013733 | 103909 | 2026-06-01 | 2026-06-01 07:37 | 2026-06-01 08:52 | ST | 1.25 | 0.25 | 0.00 |   |
| 418849 | T26-013759 | 103557 | 2026-06-01 | 2026-06-01 07:40 | 2026-06-01 08:25 | ST | 0.75 | 0.25 | 0.00 |   |
| 418850 | T26-013742 | 106181 | 2026-06-01 | 2026-06-01 07:40 | 2026-06-01 08:10 | ST | 0.50 | 0.25 | 0.00 |   |
| 418851 | T26-013737 | 105320 | 2026-06-01 | 2026-06-01 07:41 | 2026-06-01 08:56 | ST | 1.25 | 0.25 | 0.00 |   |
| 418852 | T26-013999 | 104235 | 2026-06-01 | 2026-06-01 07:41 | 2026-06-01 08:11 | ST | 0.50 | 0.25 | 0.00 |   |
| 418853 | T26-013745 | 105654 | 2026-06-01 | 2026-06-01 07:42 | 2026-06-01 08:42 | ST | 1.00 | 0.00 | 0.00 |   |
| 418854 | T26-013732 | 104300 | 2026-06-01 | 2026-06-01 07:44 | 2026-06-01 08:59 | ST | 1.25 | 0.00 | 0.00 |   |
| 418855 | T26-013744 | 104525 | 2026-06-01 | 2026-06-01 07:45 | 2026-06-01 08:30 | ST | 0.75 | 0.00 | 0.00 |   |
| 418856 | T26-013755 | 106506 | 2026-06-01 | 2026-06-01 07:46 | 2026-06-01 09:01 | ST | 1.25 | 0.00 | 0.00 |   |
| 418857 | T26-013776 | 105517 | 2026-06-01 | 2026-06-01 07:46 | 2026-06-01 08:16 | ST | 0.50 | 0.00 | 0.00 |   |
| 418858 | T26-013748 | 104717 | 2026-06-01 | 2026-06-01 07:46 | 2026-06-01 08:31 | ST | 0.75 | 0.00 | 0.00 |   |
| 418859 | T26-013822 | 106672 | 2026-06-01 | 2026-06-01 07:47 | 2026-06-01 08:32 | ST | 0.75 | 0.00 | 0.00 |   |
| 418860 | T26-013884 | 106196 | 2026-06-01 | 2026-06-01 07:47 | 2026-06-01 09:02 | ST | 1.25 | 0.00 | 0.00 |   |
| 418861 | T26-013718 | 104820 | 2026-06-01 | 2026-06-01 07:51 | 2026-06-01 08:51 | ST | 1.00 | 0.00 | 0.00 |   |
| 418862 | T26-013774 | 106133 | 2026-06-01 | 2026-06-01 07:53 | 2026-06-01 08:53 | ST | 1.00 | 0.00 | 0.00 |   |
| 418863 | T26-013796 | 103864 | 2026-06-01 | 2026-06-01 07:54 | 2026-06-01 09:09 | ST | 1.25 | 0.25 | 0.00 |   |
| 418864 | T26-011432 | 103605 | 2026-06-01 | 2026-06-01 08:03 | 2026-06-01 14:03 | ST | 6.00 | 0.50 | 6.00 |   |
| 418865 | T26-011432 | 105774 | 2026-06-01 | 2026-06-01 08:03 | 2026-06-01 14:03 | ST | 6.00 | 0.00 | 6.00 |   |
| 418866 | T26-012325 | 103605 | 2026-06-01 | 2026-06-01 08:07 | 2026-06-01 16:07 | ST | 8.00 | 0.00 | 0.00 |   |
| 418867 | T26-012325 | 104474 | 2026-06-01 | 2026-06-01 08:07 | 2026-06-01 16:07 | ST | 8.00 | 0.00 | 0.00 |   |
| 418868 | T26-013764 | 104419 | 2026-06-01 | 2026-06-01 08:10 | 2026-06-01 08:40 | ST | 0.50 | 0.25 | 0.00 |   |
| 418869 | T26-013741 | 106068 | 2026-06-01 | 2026-06-01 08:13 | 2026-06-01 09:13 | ST | 1.00 | 0.00 | 0.00 |   |
| 418870 | T26-013729 | 106453 | 2026-06-01 | 2026-06-01 08:18 | 2026-06-01 08:48 | ST | 0.50 | 0.25 | 0.00 |   |
| 418871 | T26-014000 | 104235 | 2026-06-01 | 2026-06-01 08:19 | 2026-06-01 09:04 | ST | 0.75 | 0.00 | 0.00 |   |
| 418872 | T26-013817 | 105532 | 2026-06-01 | 2026-06-01 08:23 | 2026-06-01 09:08 | ST | 0.75 | 0.00 | 0.00 |   |
| 418873 | T26-013794 | 105602 | 2026-06-01 | 2026-06-01 08:25 | 2026-06-01 09:10 | ST | 0.75 | 0.00 | 0.00 |   |
| 418874 | T26-013743 | 106181 | 2026-06-01 | 2026-06-01 08:30 | 2026-06-01 09:45 | ST | 1.25 | 0.25 | 0.00 |   |
| 418875 | T26-013834 | 105201 | 2026-06-01 | 2026-06-01 08:31 | 2026-06-01 09:16 | ST | 0.75 | 0.25 | 0.00 |   |
| 418876 | T26-013760 | 103557 | 2026-06-01 | 2026-06-01 08:33 | 2026-06-01 09:48 | ST | 1.25 | 0.00 | 0.00 |   |
| 418877 | T26-013751 | 105999 | 2026-06-01 | 2026-06-01 08:36 | 2026-06-01 09:06 | ST | 0.50 | 0.00 | 0.00 |   |
| 418878 | T26-013777 | 105517 | 2026-06-01 | 2026-06-01 08:37 | 2026-06-01 09:22 | ST | 0.75 | 0.00 | 0.00 |   |
| 418879 | T26-013749 | 104717 | 2026-06-01 | 2026-06-01 08:38 | 2026-06-01 09:08 | ST | 0.50 | 0.25 | 0.00 |   |

… (3,033 more rows in the original file)

## liftlog\_tickets.csv

[Open the file](inputs/liftlog_tickets.csv) · CSV table, 564 KB

| ticket\_no | ticket\_type | priority | unit\_id | building\_no | customer\_no | contract\_no | route\_no | opened\_by | received\_at | scheduled\_date | dispatched\_at | arrived\_at | back\_in\_service\_at | closed\_at | response\_target\_min |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D-091774 | RP | 4 | 20048 | B02620 | C02491 | SM-20334 | 101 | Office | 2024-10-17 09:00 |   |   | 2026-06-23 07:30 |   | 2026-06-23 15:42 |   |
| D-092210 | RP | 4 | 20791 | B01877 | C03767 | SM-26441 | 107 | Office | 2025-01-22 14:00 |   |   | 2026-06-15 07:30 |   | 2026-06-15 15:42 |   |
| D-092386 | RP | 4 | 20299 | B04852 | C03082 | SM-26555 | 103 | Office | 2025-02-19 11:00 |   |   | 2026-06-24 07:30 |   | 2026-06-24 15:42 |   |
| T26-011223 | TS | 4 | 20793 | B04961 | C01232 | SM-25379 | 107 | Office | 2026-04-13 12:00 | 2026-06-02 |   | 2026-06-02 12:00 |   | 2026-06-02 16:06 |   |
| T26-011235 | TS | 4 | 21779 | B03309 | C01782 | SM-27795 | 201 | Office | 2026-04-17 10:30 | 2026-06-04 |   | 2026-06-04 10:30 |   | 2026-06-04 13:58 |   |
| T26-011246 | TS | 4 | 23169 | B01799 | C02986 | SM-21351 | 305 | Office | 2026-04-18 12:00 | 2026-06-05 |   | 2026-06-05 12:00 |   | 2026-06-05 14:15 |   |
| T26-011261 | TS | 4 | 21324 | B09373 | C03687 | SM-27913 | 111 | Office | 2026-04-19 08:00 | 2026-06-02 |   | 2026-06-02 08:00 |   | 2026-06-02 09:39 |   |
| T26-011271 | TS | 4 | 21821 | B09452 | C01482 | SM-21350 | 201 | Office | 2026-04-21 09:30 | 2026-06-09 |   | 2026-06-09 09:30 |   | 2026-06-09 10:40 |   |
| T26-011282 | RP | 4 | 20632 | B05621 | C01913 | SM-24498 | 105 | Office | 2026-04-21 11:06 | 2026-06-08 |   |   |   |   |   |
| T26-011300 | RP | 4 | 22917 | B02257 | C03047 | SM-23198 | 303 | Superintendent | 2026-04-21 12:43 | 2026-06-01 |   |   |   |   |   |
| T26-011308 | TS | 4 | 22150 | B09675 | C03642 | SM-25357 | 204 | Office | 2026-04-23 08:30 | 2026-06-04 |   | 2026-06-04 08:30 |   | 2026-06-04 10:45 |   |
| T26-011324 | TS | 4 | 20285 | B01871 | C01967 | SM-23658 | 103 | Office | 2026-04-24 09:00 | 2026-06-08 |   | 2026-06-08 09:00 |   | 2026-06-08 12:14 |   |
| T26-011340 | TS | 4 | 20613 | B05253 | C03504 | SM-27950 | 105 | Office | 2026-04-24 10:30 | 2026-06-05 |   |   |   |   |   |
| T26-011357 | TS | 4 | 20161 | B01355 | C02305 | SM-21116 | 102 | Office | 2026-04-25 12:30 | 2026-06-04 |   | 2026-06-04 12:30 |   | 2026-06-04 13:33 |   |
| T26-011366 | TS | 4 | 23067 | B08682 | C02867 | SM-20843 | 304 | Office | 2026-04-25 12:30 | 2026-06-12 |   | 2026-06-12 12:30 |   | 2026-06-12 15:36 |   |
| T26-011376 | RP | 4 | 22210 | B09498 | C03565 | SM-24645 | 204 | Superintendent | 2026-04-26 12:02 | 2026-06-08 |   |   |   |   |   |
| T26-011393 | TS | 4 | 22500 | B06394 | C02854 | SM-25358 | 207 | Office | 2026-04-27 08:00 | 2026-06-02 |   | 2026-06-02 08:00 |   | 2026-06-02 11:17 |   |
| T26-011409 | RP | 4 | 20263 | B01933 | C02465 | SM-26368 | 102 | Office | 2026-04-27 10:35 | 2026-06-12 | 2026-06-12 02:31 | 2026-06-12 08:01 | 2026-06-15 14:01 | 2026-06-15 14:20 |   |
| T26-011422 | RP | 4 | 20283 | B01871 | C01967 | SM-23658 | 103 | Superintendent | 2026-04-27 12:32 | 2026-06-03 |   |   |   |   |   |
| T26-011432 | RP | 4 | 22733 | B06377 | C01272 | SM-21865 | 301 | Office | 2026-04-28 08:27 | 2026-06-01 | 2026-05-31 21:54 | 2026-06-01 08:03 |   | 2026-06-01 14:19 |   |
| T26-011447 | RP | 4 | 21920 | B06164 | C03498 | SM-26882 | 202 | Office | 2026-04-28 12:52 | 2026-06-05 |   |   |   |   |   |
| T26-011459 | TS | 4 | 20047 | B02620 | C02491 | SM-20334 | 101 | Office | 2026-04-29 09:30 | 2026-06-11 |   | 2026-06-11 09:30 |   | 2026-06-11 11:34 |   |
| T26-011472 | RP | 4 | 22672 | B06907 | C03944 | SM-24347 | 301 | Office | 2026-04-29 10:36 | 2026-06-05 | 2026-06-05 03:17 | 2026-06-05 08:16 |   | 2026-06-05 12:34 |   |
| T26-011486 | RP | 4 | 21105 | B04863 | C01956 | SM-20787 | 109 | Superintendent | 2026-04-30 06:00 | 2026-06-16 | 2026-06-15 19:46 | 2026-06-16 08:24 |   | 2026-06-17 16:38 |   |
| T26-011501 | TS | 4 | 21607 | B06586 | C03128 | SM-26428 | 114 | Office | 2026-04-30 08:30 | 2026-06-15 |   | 2026-06-15 08:30 |   | 2026-06-15 10:56 |   |
| T26-011518 | TS | 4 | 22304 | B01352 | C02424 | SM-22390 | 205 | Office | 2026-04-30 09:30 | 2026-06-11 |   | 2026-06-11 09:30 |   | 2026-06-11 11:55 |   |
| T26-011537 | TS | 4 | 22626 | B01613 | C03041 | SM-21077 | 301 | Office | 2026-04-30 09:30 | 2026-06-10 |   |   |   |   |   |
| T26-011548 | TS | 4 | 20285 | B01871 | C01967 | SM-23658 | 103 | Office | 2026-04-30 10:00 | 2026-06-09 |   | 2026-06-09 10:00 |   | 2026-06-09 14:06 |   |
| T26-011558 | RP | 4 | 20208 | B01701 | C02459 | SM-26799 | 102 | Office | 2026-04-30 10:19 | 2026-06-11 | 2026-06-10 22:44 | 2026-06-11 08:09 |   | 2026-06-11 16:25 |   |
| T26-011567 | RP | 4 | 22924 | B01988 | C01862 | SM-25538 | 303 | Office | 2026-04-30 12:00 | 2026-06-17 | 2026-06-16 20:55 | 2026-06-17 08:22 |   | 2026-06-17 12:39 |   |
| T26-011584 | TS | 4 | 20897 | B05681 | C03358 | SM-27363 | 107 | Office | 2026-04-30 12:00 | 2026-06-15 |   | 2026-06-15 12:00 |   | 2026-06-15 13:46 |   |
| T26-011603 | TS | 4 | 21691 | B04883 | C03358 | SM-26377 | 114 | Office | 2026-05-01 10:30 | 2026-06-11 |   | 2026-06-11 10:30 |   | 2026-06-11 12:52 |   |
| T26-011611 | TS | 4 | 21522 | B08898 | C03485 | SM-21943 | 113 | Office | 2026-05-01 12:30 | 2026-06-11 |   | 2026-06-11 12:30 |   | 2026-06-11 13:49 |   |
| T26-011620 | RP | 4 | 21156 | B02830 | C03032 | SM-24722 | 110 | Superintendent | 2026-05-02 09:49 | 2026-06-03 | 2026-06-02 20:08 | 2026-06-03 07:33 |   | 2026-06-05 12:02 |   |
| T26-011636 | RP | 4 | 22723 | B07981 | C03907 | SM-23135 | 301 | Superintendent | 2026-05-02 10:48 | 2026-06-19 |   |   |   |   |   |
| T26-011647 | RP | 4 | 21191 | B01754 | C03954 | SM-27670 | 110 | Superintendent | 2026-05-02 11:38 | 2026-06-04 | 2026-06-03 20:53 | 2026-06-04 07:30 | 2026-06-08 15:30 | 2026-06-08 16:16 |   |
| T26-011666 | RP | 4 | 21258 | B06961 | C03395 | SM-23155 | 111 | Superintendent | 2026-05-03 07:35 | 2026-06-05 | 2026-06-04 21:29 | 2026-06-05 07:42 | 2026-06-05 13:42 | 2026-06-05 13:51 |   |
| T26-011675 | RP | 4 | 20092 | B06854 | C02980 | SM-27679 | 101 | Superintendent | 2026-05-03 11:42 | 2026-06-10 |   |   |   |   |   |
| T26-011691 | TS | 4 | 20544 | B09203 | C02805 | SM-20435 | 105 | Office | 2026-05-03 12:30 | 2026-06-12 |   | 2026-06-12 12:30 |   | 2026-06-12 13:41 |   |
| T26-011702 | TS | 4 | 22603 | B01939 | C01321 | SM-25937 | 301 | Office | 2026-05-04 09:00 | 2026-06-17 |   |   |   |   |   |
| T26-011717 | TS | 4 | 21094 | B05571 | C02304 | SM-25624 | 109 | Office | 2026-05-04 09:30 | 2026-06-10 |   | 2026-06-10 09:30 |   | 2026-06-10 11:47 |   |
| T26-011734 | TS | 4 | 22892 | B03168 | C02304 | SM-26099 | 303 | Office | 2026-05-04 13:00 | 2026-06-04 |   | 2026-06-04 13:00 |   | 2026-06-04 16:24 |   |
| T26-011743 | RP | 4 | 20094 | B06854 | C02980 | SM-27679 | 101 | Superintendent | 2026-05-05 05:09 | 2026-06-19 | 2026-06-19 05:11 | 2026-06-19 08:15 |   | 2026-06-19 14:56 |   |
| T26-011755 | RP | 4 | 22918 | B02257 | C03047 | SM-23198 | 303 | Superintendent | 2026-05-05 10:40 | 2026-06-11 | 2026-06-11 06:35 | 2026-06-11 07:34 | 2026-06-11 11:34 | 2026-06-11 12:10 |   |
| T26-011763 | TS | 4 | 21628 | B04784 | C02916 | SM-21837 | 114 | Office | 2026-05-05 11:00 | 2026-06-08 |   | 2026-06-08 11:00 |   | 2026-06-08 12:10 |   |
| T26-011778 | TS | 4 | 22276 | B09667 | C02137 | SM-21433 | 205 | Office | 2026-05-06 09:00 | 2026-06-23 |   | 2026-06-23 09:00 |   | 2026-06-23 10:23 |   |
| T26-011793 | TS | 4 | 21343 | B05818 | C03560 | SM-21636 | 111 | Office | 2026-05-06 09:30 | 2026-06-11 |   | 2026-06-11 09:30 |   | 2026-06-11 11:27 |   |
| T26-011802 | RP | 4 | 22217 | B09498 | C03565 | SM-24645 | 204 | Office | 2026-05-06 09:39 | 2026-06-05 | 2026-06-05 04:12 | 2026-06-05 07:36 | 2026-06-09 15:36 | 2026-06-09 15:51 |   |
| T26-011810 | RP | 4 | 23155 | B05684 | C02902 | SM-23590 | 305 | Superintendent | 2026-05-06 11:53 | 2026-06-04 | 2026-06-04 04:29 | 2026-06-04 07:42 |   | 2026-06-08 16:28 |   |
| T26-011818 | RP | 4 | 22920 | B01988 | C01862 | SM-25538 | 303 | Office | 2026-05-08 05:29 | 2026-06-17 | 2026-06-16 19:59 | 2026-06-17 07:40 |   | 2026-06-19 16:16 |   |
| T26-011829 | RP | 4 | 22214 | B09498 | C03565 | SM-24645 | 204 | Superintendent | 2026-05-08 10:13 | 2026-06-19 | 2026-06-19 01:46 | 2026-06-19 08:19 |   | 2026-06-22 16:46 |   |
| T26-011843 | TS | 4 | 22170 | B07106 | C02440 | SM-24182 | 204 | Office | 2026-05-08 10:30 | 2026-06-12 |   | 2026-06-12 10:30 |   | 2026-06-12 12:46 |   |
| T26-011858 | TS | 4 | 20256 | B08548 | C01407 | SM-21326 | 102 | Office | 2026-05-08 10:30 | 2026-06-25 |   | 2026-06-25 10:30 |   | 2026-06-25 11:36 |   |
| T26-011875 | RP | 4 | 21805 | B07970 | C01613 | SM-27920 | 201 | Superintendent | 2026-05-09 04:55 | 2026-06-22 | 2026-06-22 07:15 | 2026-06-22 07:48 |   | 2026-06-24 16:18 |   |
| T26-011890 | RP | 4 | 22838 | B09081 | C01155 | SM-27593 | 302 | Superintendent | 2026-05-09 05:10 | 2026-06-02 | 2026-06-01 18:20 | 2026-06-02 07:44 | 2026-06-02 11:44 | 2026-06-02 12:21 |   |
| T26-011909 | RP | 4 | 23020 | B07920 | C02387 | SM-21089 | 304 | Superintendent | 2026-05-09 06:53 | 2026-06-09 | 2026-06-08 19:22 | 2026-06-09 07:51 |   | 2026-06-09 14:33 |   |
| T26-011928 | TS | 4 | 22921 | B01988 | C01862 | SM-25538 | 303 | Office | 2026-05-09 08:30 | 2026-06-18 |   | 2026-06-18 08:30 |   | 2026-06-18 11:40 |   |
| T26-011937 | TS | 4 | 20393 | B09175 | C03517 | SM-24694 | 104 | Office | 2026-05-09 10:00 | 2026-06-02 |   | 2026-06-02 10:00 |   | 2026-06-02 11:28 |   |
| T26-011955 | TS | 4 | 21071 | B08795 | C02711 | SM-24859 | 109 | Office | 2026-05-09 10:30 | 2026-06-17 |   | 2026-06-17 10:30 |   | 2026-06-17 13:50 |   |

… (2,792 more rows and more columns in the original file)

## liftlog\_units.csv

[Open the file](inputs/liftlog_units.csv) · CSV table, 278 KB

| unit\_id | city\_no | serial\_no | building\_no | building\_name | customer\_no | contract\_no | route\_no | unit\_name | unit\_type | manufacturer | controller | capacity\_lb | speed\_fpm | landings | installed\_year |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20015 | E147636 | 33772 | B05130 | Garfield Lofts | C02211 | SM-24122 | 101 | Car 1 | HY | KONE | MCE HMC-1000 | 3000 | 125 | 4 | 1980 |
| 20016 | E102522 | KO932868 | B05130 | Garfield Lofts | C02211 |   | 101 | Car 2 | HY | KONE | MCE HMC-1000 | 4000 | 150 | 4 | 1980 |
| 20017 | E024299 | 68469 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 1 | GL | Schindler | Schindler orig | 2500 | 700 | 41 | 1997 |
| 20020 | E023032 | SC489960 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 2 | GL | Schindler | Schindler orig | 3500 | 800 | 41 | 1997 |
| 20021 | E014510 | 77799 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 3 | GL | Schindler | Schindler orig | 2500 | 800 | 41 | 1997 |
| 20023 | E108260 | 31622 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 4 | GL | Schindler | Schindler orig | 3500 | 500 | 41 | 1997 |
| 20025 | E027569 | C-29839-5 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 5 | GL | Schindler | Schindler orig | 2500 | 500 | 41 | 1997 |
| 20026 | E065919 | C-62479-6 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 6 | GL | Schindler | Schindler orig | 4000 | 500 | 41 | 1997 |
| 20027 | E077672 | SC122502 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 7 | GL | Schindler | Schindler orig | 2500 | 1000 | 41 | 1997 |
| 20029 | E111433 | SC384202 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 8 | GL | Schindler | Schindler orig | 4000 | 700 | 41 | 1997 |
| 20030 | E085093 | C-13873-9 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | Car 9 | GL | Schindler | Schindler orig | 2100 | 1000 | 41 | 1997 |
| 20031 | E119130 | SC691188 | B03899 | 783 S Dearborn St | C02491 | SM-27226 | 101 | #10 | GL | Schindler | Schindler orig | 3500 | 1000 | 41 | 1997 |
| 20032 | E096573 | 33433 | B09205 | Wolf Point Condominium Assn | C02202 | SM-27870 | 101 | Car 1 | GL | ThyssenKrupp | ThyssenKrupp orig | 2500 | 500 | 31 | 1986 |
| 20033 | E067074 | 40327 | B09205 | Wolf Point Condominium Assn | C02202 | SM-27870 | 101 | Car 2 | GL | ThyssenKrupp | ThyssenKrupp orig | 3000 | 800 | 31 | 1986 |
| 20034 | E018032 | 95479 | B09205 | Wolf Point Condominium Assn | C02202 | SM-27870 | 101 | Car 3 | GL | ThyssenKrupp | ThyssenKrupp orig | 4000 | 1000 | 31 | 1986 |
| 20035 | E123258 | 18133 | B09205 | Wolf Point Condominium Assn | C02202 | SM-27870 | 101 | SVC | GL | ThyssenKrupp | ThyssenKrupp orig | 2500 | 800 | 31 | 1986 |
| 20036 | E140829 | 36890 | B03564 | Astor School | C02360 | SM-21234 | 101 | LIFT 1 | WL | ThyssenKrupp |   | 750 | 20 | 2 | 2003 |
| 20037 | E146871 | 58288 | B07060 | 2268 W Harrison St | C01979 | SM-21097 | 101 | Car 1 | HY | Schindler | Schindler orig | 4000 | 125 | 3 | 1988 |
| 20039 | E140477 | C-22806-1 | B03594 | 1952 N Clark St | C01802 | SM-23797 | 101 | Car 1 | MR | Otis | Otis orig | 2100 | 200 | 6 | 2000 |
| 20041 | E141825 | OT499299 | B03594 | 1952 N Clark St | C01802 | SM-23797 | 101 | Car 2 | MR | Otis | Otis orig | 2100 | 200 | 6 | 2000 |
| 20044 | E043375 | C-36022-3 | B03594 | 1952 N Clark St | C01802 | SM-23797 | 101 | SVC | MR | Otis | Otis orig | 3500 | 200 | 6 | 2000 |
| 20045 | E143611 | AR622941 | B04854 | Surf Hotel | C02012 | SM-26792 | 101 | Car 1 | MR | Armor | Armor orig | 2100 | 200 | 8 | 2015 |
| 20046 | E090671 | C-92033-2 | B04854 | Surf Hotel | C02012 | SM-26792 | 101 | Car 2 | MR | Armor | Armor orig | 3500 | 350 | 8 | 2015 |
| 20047 | E028751 | C-81400-1 | B02620 | Columbia Medical Office Bldg | C02491 | SM-20334 | 101 | Car 1 | HY | Otis | Otis orig | 2100 | 100 | 2 | 2013 |
| 20048 |   | 98316 | B02620 | Columbia Medical Office Bldg | C02491 | SM-20334 | 101 | Car 2 | HY | Otis | Otis orig | 2500 | 125 | 2 | 2013 |
| 20049 | E038117 | DO876353 | B09559 | Kingsbury Apts | C01479 | SM-27209 | 101 | Car 1 | HY | Dover | Dover orig | 2500 | 125 | 8 | 1999 |
| 20051 | E057849 | SC431074 | B03624 | 1036 W Randolph St | C02403 | SM-27151 | 101 | Car 1 | GL | Schindler | MCE Motion 4000 | 2000 | 700 | 37 | 1965 |
| 20053 | E015553 | C-22207-2 | B03624 | 1036 W Randolph St | C02403 | SM-27151 | 101 | Car 2 | GL | Schindler | GAL GALaxy | 2500 | 800 | 37 | 1965 |
| 20054 | E050536 | 20884 | B03624 | 1036 W Randolph St | C02403 | SM-27151 | 101 | Car 3 | GL | Schindler | MCE Motion 2000 | 2500 | 700 | 37 | 1965 |
| 20055 | E019394 | 78547 | B03624 | 1036 W Randolph St | C02403 | SM-27151 | 101 | Car 4 | GL | Schindler | Elevator Controls V900 | 2100 | 800 | 37 | 1965 |
| 20058 | E018467 | C-20071-1 | B08245 | Dearborn Park Center | C03128 | SM-25172 | 101 | #1 | HY | Dover | Dover orig | 4000 | 100 | 5 | 1966 |
| 20059 | E037739 | 31274 | B08245 | Dearborn Park Center | C03128 | SM-25172 | 101 | Car 2 | HY | Dover | Dover orig | 2500 | 125 | 5 | 1966 |
| 20060 | E087336 | C-21090-1 | B05654 | Surf Court Bldg | C01249 | SM-23333 | 101 | Car 1 | HY | Armor | Armor orig | 2100 | 100 | 2 | 2002 |
| 20061 | E049412 | C-29862-2 | B05654 | Surf Court Bldg | C01249 | SM-23333 | 101 | Car 2 | HY | Armor | Armor orig | 2000 | 125 | 2 | 2002 |
| 20062 | E037298 | DO310125 | B08581 | Astor Plaza | C01690 | SM-26728 | 101 | ESC 1 | ES | Dover | Dover orig |   | 100 | 2 | 1978 |
| 20063 | E059803 | DO214126 | B08581 | Astor Plaza | C01690 | SM-26728 | 101 | Car 2 | HY | Dover | GAL GALaxy | 4000 | 100 | 8 | 1978 |
| 20064 | E110187 | 21528 | B05661 | Larrabee Senior Residences | C02072 | SM-26644 | 101 | Car 1 | GL | KONE | KONE orig | 2000 | 500 | 20 | 2016 |
| 20065 | E145788 | 29143 | B05661 | Larrabee Senior Residences | C02072 | SM-26644 | 101 | Car 2 | GL | KONE | KONE orig | 2000 | 1000 | 20 | 2016 |
| 20068 | E120412 | C-43453-3 | B05661 | Larrabee Senior Residences | C02072 | SM-26644 | 101 | Car 3 | GL | KONE | KONE orig | 2000 | 700 | 20 | 2016 |
| 20069 | E144452 | KO197453 | B05661 | Larrabee Senior Residences | C02072 | SM-26644 | 101 | Car 4 | GL | KONE | KONE orig | 2100 | 500 | 20 | 2016 |
| 20072 | E036493 | 29148 | B05661 | Larrabee Senior Residences | C02072 | SM-26644 | 101 | Car 5 | GL | KONE | KONE orig | 2100 | 1000 | 20 | 2016 |
| 20073 | E058993 | C-56300-6 | B05661 | Larrabee Senior Residences | C02072 |   |   | Car 6 | GL | KONE | KONE orig | 3500 | 700 | 20 | 2016 |
| 20076 | E032864 | KO844957 | B05661 | Larrabee Senior Residences | C02072 | SM-26644 | 101 | Car 7 | GL | KONE | KONE orig | 2500 | 700 | 20 | 2016 |
| 20078 | E015295 | C-44255-8 | B05661 | Larrabee Senior Residences | C02072 | SM-26644 | 101 | Car 8 | GL | KONE | KONE orig | 2500 | 500 | 20 | 2016 |
| 20079 | E146544 | OT988233 | B03095 | 190 N LaSalle St | C03979 | SM-23692 | 101 | Car 1 | TR | Otis | MCE Motion 2000 | 2500 | 350 | 4 | 1975 |
| 20080 | E068457 | C-59586-2 | B03095 | 190 N LaSalle St | C03979 | SM-23692 | 101 | Car 2 | HY | Otis | Elevator Controls V900 | 3500 | 150 | 4 | 1975 |
| 20081 | E032879 | C-49307-1 | B01253 | 2698 S Cottage Grove Ave | C03284 | SM-27067 | 101 | ESC 1 | ES | Dover | Dover orig |   | 100 | 2 | 1962 |
| 20082 | E058680 | DO501116 | B01253 | 2698 S Cottage Grove Ave | C03284 | SM-27067 | 101 | Car 2 | HY | Dover | MCE HMC-1000 | 2000 | 100 | 6 | 1962 |
| 20085 |   | 69566 | B08797 | 2350 W Wacker Dr | C02878 | SM-26463 | 101 | Car 1 | TR | Dover | GAL GALaxy | 2500 | 200 | 16 | 1969 |
| 20086 | E088451 | C-15587-2 | B08797 | 2350 W Wacker Dr | C02878 | SM-26463 | 101 | Car 2 | TR | Dover | GAL GALaxy | 2500 | 350 | 16 | 1969 |
| 20089 | E079696 | 46068 | B08797 | 2350 W Wacker Dr | C02878 | SM-26463 | 101 | Car 3 | TR | Dover | MCE HMC-1000 | 2000 | 350 | 16 | 1969 |
| 20090 | E107433 | DO581776 | B08797 | 2350 W Wacker Dr | C02878 | SM-26463 | 101 | Car 4 | TR | Dover | GAL GALaxy | 4000 | 200 | 16 | 1969 |
| 20091 | E140068 | 12718 | B06854 | 2679 W Harrison St | C02980 | SM-27679 | 101 | Car 1 | TR | Schindler | Schindler orig | 3000 | 350 | 16 | 2006 |
| 20092 | E066401 | SC396737 | B06854 | 2679 W Harrison St | C02980 | SM-27679 | 101 | Car 2 | TR | Schindler | Schindler orig | 3000 | 500 | 16 | 2006 |
| 20093 | E039834 | 39276 | B06854 | 2679 W Harrison St | C02980 | SM-27679 | 101 | Car 3 | TR | Schindler | Schindler orig | 2500 | 200 | 16 | 2006 |
| 20094 | E085088 | C-10713-4 | B06854 | 2679 W Harrison St | C02980 | SM-27679 | 101 | Car 4 | TR | Schindler | Schindler orig | 2500 | 500 | 16 | 2006 |
| 20095 | E134717 | DO779950 | B03953 | 4200 W Belmont Ave | C03241 | SM-21140 | 101 | LIFT 1 | WL | Dover |   | 750 | 20 | 2 | 2007 |
| 20097 | E081598 | DO340436 | B03953 | 4200 W Belmont Ave | C03241 | SM-21140 | 101 | Car 2 | MR | Dover | Dover orig | 4000 | 150 | 6 | 2007 |
| 20098 | E027385 | DO264699 | B03953 | 4200 W Belmont Ave | C03241 | SM-21140 | 101 | Car 3 | HY | Dover | Dover orig | 4000 | 125 | 6 | 2007 |

… (2,031 more rows and more columns in the original file)

## service\_reporting\_requirements.docx

[Open the file](inputs/service_reporting_requirements.docx) · Word document, 39 KB

**Service reporting: what we need out of LiftLog**

Samuel Kowalski, VP Service, with Aisha Burton, Dispatch. June 30, 2026. Revised July 8 after the meeting with Anita Alvarez

We run 26 routes out of three branches and look after about 2,000 units. LiftLog replaced the dispatch board in March 2025. It is good for dispatching and poor for looking back, and every month we rebuild the same spreadsheets by hand. This is the list of what we look at, how we slice it, and what we mean by the words.

#### Reports

| **\#** | **Report**                                                                                         | **When and who**                       | **Sliced by**                                                                                         |
|--------|----------------------------------------------------------------------------------------------------|----------------------------------------|-------------------------------------------------------------------------------------------------------|
| 1      | Callback rate. Callbacks per unit under contract, rolling 12 months                                | Monthly. Kowalski, superintendents     | Branch, route, superintendent, building, customer, contract type, unit type, manufacturer, controller |
| 2      | Response time. Average minutes, and percent inside target                                          | Weekly. Burton                         | Priority, branch, hour of day, shift band, weekday or weekend, holiday                                |
| 3      | Entrapment log. Every entrapment, with the times, what the caller said and what the mechanic wrote | Weekly. Kowalski                       | Building, unit, month                                                                                 |
| 4      | Repeat callbacks                                                                                   | Monthly. Superintendents               | Route, route mechanic, unit, fault                                                                    |
| 5      | Fault ranking. Callbacks by main cause, and also by any fault listed on the ticket                 | Monthly. Kowalski                      | System, component, fault, unit type, manufacturer, controller                                         |
| 6      | Time out of service                                                                                | Monthly, and on request from customers | Unit, building, customer, month, main cause                                                           |
| 7      | Service hours. On site, travel and billable                                                        | Weekly. Superintendents                | Employee, classification, pay type, ticket type, route, building, contract                            |
| 8      | PM completion. Visits done against visits due                                                      | Monthly. Superintendents               | Branch, route, superintendent, PM frequency, month                                                    |
| 9      | Open ticket list, with age and hold reason                                                         | Every morning. Burton                  | Ticket type, priority, status, hold reason, route                                                     |
| 10     | Contract review. Callbacks, hours and time out of service next to what we invoiced                 | At renewal. Kowalski                   | Contract, customer, building, year                                                                    |

#### What we mean

- Callback: a ticket of type CB that was not voided. Running on arrival still counts.

- Units under contract: units with status A on the last day of the month. The rate in report 1 is callbacks in the 12 months divided by the average of the 12 month-end unit counts.

- Response time: from when the call was received to the first mechanic on site. Callbacks only. Whole minutes.

- Target: LiftLog stamps the target on each ticket. Targets were reset in January 2026 and will change again. Judge every call by the target it was stamped with.

- Shift bands, by the clock when the call came in: Day 7:30 am to 3:59 pm, Evening 4:00 pm to 11:59 pm, Overnight midnight to 7:29 am. Weekends and holidays are looked at separately.

- Repeat callback: a callback received within 30 days after the last callback on the same unit was closed.

- Time out of service: for callbacks marked shutdown, from received to back in service. Planned repairs are not counted. All of it goes in the month the call was received, even if it runs over.

- PM visits due: the PM tickets with a scheduled date in the month. Done: those closed, whenever that was. A May visit done in June counts for May.

- Open ticket: anything not closed or void. Age runs from received.

#### Keeping history straight

- Routes are rebalanced every April and superintendents and route mechanics move. A call stays with the route, mechanic and superintendent that had the unit when the call came in.

- Contracts change. A unit that goes from full maintenance to oil and grease keeps its old calls under full maintenance. The same goes when a building changes hands.

- When a unit is modernized, calls from before stay with the old equipment. That means anything about the machine itself: unit type, manufacturer, controller, load, speed, landings, modernization year. Changes to PM frequency and unit status should be kept as well.

- City number, serial number, install year and what the building calls the car only ever change because somebody had them wrong. Just correct those everywhere.

- Fault codes get reworded now and then. Use the current wording throughout.

#### How far back, how fresh

Tickets and hours from January 1, 2024. Everything before March 10, 2025 came off the old board, has no dispatch time and no fault codes. Month-end unit counts from July 2025, from the route lists we keep. Refreshed overnight is fine. Tickets change after they are opened, and a closed one is sometimes reopened or corrected, so last month can move a little.
