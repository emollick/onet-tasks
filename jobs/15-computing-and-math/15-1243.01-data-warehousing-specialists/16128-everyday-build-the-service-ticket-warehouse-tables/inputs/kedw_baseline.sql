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
FROM dw.dim_gl_account;

CREATE VIEW rpt.invoice_date AS
SELECT date_key         AS invoice_date_key,
       calendar_date    AS invoice_date,
       day_name         AS invoice_day_name,
       is_weekday       AS invoice_is_weekday,
       is_holiday       AS invoice_is_holiday,
       week_ending_date AS invoice_week_ending_date,
       month_name       AS invoice_month_name,
       month_start_date AS invoice_month_start_date,
       calendar_quarter AS invoice_calendar_quarter,
       calendar_year    AS invoice_calendar_year,
       fiscal_period    AS invoice_fiscal_period,
       fiscal_year      AS invoice_fiscal_year
FROM dw.dim_date;

CREATE VIEW rpt.due_date AS
SELECT date_key         AS due_date_key,
       calendar_date    AS due_date,
       week_ending_date AS due_week_ending_date,
       month_name       AS due_month_name,
       month_start_date AS due_month_start_date,
       calendar_year    AS due_calendar_year
FROM dw.dim_date;

CREATE VIEW rpt.work_date AS
SELECT date_key         AS work_date_key,
       calendar_date    AS work_date,
       day_name         AS work_day_name,
       is_weekday       AS work_is_weekday,
       is_holiday       AS work_is_holiday,
       week_ending_date AS work_week_ending_date,
       month_name       AS work_month_name,
       month_start_date AS work_month_start_date,
       calendar_year    AS work_calendar_year,
       fiscal_period    AS work_fiscal_period,
       fiscal_year      AS work_fiscal_year
FROM dw.dim_date;

CREATE VIEW rpt.invoice_line AS
SELECT invoice_line_key, invoice_date_key, due_date_key, customer_key, building_key, contract_key,
       branch_key, gl_account_key, invoice_no, line_no, line_qty, line_amt, tax_amt
FROM dw.fact_invoice_line;

CREATE VIEW rpt.payroll_hours AS
SELECT payroll_hours_key, work_date_key, employee_key, branch_key, pay_type_key, job_no, hours, gross_amt
FROM dw.fact_payroll_hours;

-- ---------------------------------------------------------------------
-- stg  LiftLog landing tables (KEDW-0041, C. Begay)
-- Same columns and types as the LiftLog extract files.
-- ---------------------------------------------------------------------
CREATE TABLE stg.liftlog_units (
    unit_id          integer NOT NULL,
    city_no          varchar(12),
    serial_no        varchar(20),
    building_no      varchar(8) NOT NULL,
    building_name    varchar(60) NOT NULL,
    customer_no      varchar(8) NOT NULL,
    contract_no      varchar(10),
    route_no         varchar(4),
    unit_name        varchar(20) NOT NULL,
    unit_type        varchar(2) NOT NULL,
    manufacturer     varchar(30) NOT NULL,
    controller       varchar(30),
    capacity_lb      integer,
    speed_fpm        integer,
    landings         smallint,
    installed_year   smallint,
    modernized_year  smallint,
    pm_freq          varchar(1),
    status           varchar(1) NOT NULL,
    updated_at       timestamp NOT NULL
);

CREATE TABLE stg.liftlog_tickets (
    ticket_no            varchar(12) NOT NULL,
    ticket_type          varchar(2) NOT NULL,
    priority             smallint NOT NULL,
    unit_id              integer,
    building_no          varchar(8) NOT NULL,
    customer_no          varchar(8) NOT NULL,
    contract_no          varchar(10),
    route_no             varchar(4) NOT NULL,
    opened_by            varchar(30) NOT NULL,
    received_at          timestamp NOT NULL,
    scheduled_date       date,
    dispatched_at        timestamp,
    arrived_at           timestamp,
    back_in_service_at   timestamp,
    closed_at            timestamp,
    response_target_min  integer,
    is_shutdown          varchar(1) NOT NULL,
    is_entrapment        varchar(1) NOT NULL,
    is_billable          varchar(1) NOT NULL,
    status               varchar(6) NOT NULL,
    hold_reason          varchar(5),
    po_no                varchar(20),
    problem_text         varchar(250),
    resolution_text      varchar(500),
    updated_at           timestamp NOT NULL
);

CREATE TABLE stg.liftlog_ticket_labor (
    labor_id        integer NOT NULL,
    ticket_no       varchar(12) NOT NULL,
    employee_no     varchar(6) NOT NULL,
    work_date       date NOT NULL,
    start_at        timestamp NOT NULL,
    end_at          timestamp NOT NULL,
    pay_code        varchar(2) NOT NULL,
    hours           numeric(5,2) NOT NULL,
    travel_hours    numeric(5,2) NOT NULL,
    billable_hours  numeric(5,2) NOT NULL,
    line_note       varchar(60)
);

CREATE TABLE stg.liftlog_ticket_faults (
    ticket_no   varchar(12) NOT NULL,
    line_no     smallint NOT NULL,
    fault_code  varchar(6) NOT NULL,
    is_primary  varchar(1) NOT NULL
);

CREATE TABLE stg.liftlog_routes (
    route_no                    varchar(4) NOT NULL,
    route_name                  varchar(30) NOT NULL,
    branch_code                 varchar(3) NOT NULL,
    mechanic_employee_no        varchar(6),
    superintendent_employee_no  varchar(6),
    status                      varchar(1) NOT NULL
);

CREATE TABLE stg.liftlog_fault_codes (
    fault_code      varchar(6) NOT NULL,
    system_name     varchar(30) NOT NULL,
    component_name  varchar(40) NOT NULL,
    fault_name      varchar(60) NOT NULL,
    is_active       varchar(1) NOT NULL
);

-- ---------------------------------------------------------------------
-- grants
-- ---------------------------------------------------------------------
GRANT SELECT, INSERT, UPDATE, DELETE, TRUNCATE ON ALL TABLES IN SCHEMA stg TO kedw_etl;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA dw, etl TO kedw_etl;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA dw, etl TO kedw_etl;
GRANT SELECT ON ALL TABLES IN SCHEMA rpt TO kedw_reader;

INSERT INTO etl.schema_version (change_no, description, deployed_at, deployed_by) VALUES
    ('KEDW-0036', 'Contract monthly amount and coverage',        '2025-05-21 18:04-05', 'amaldonado'),
    ('KEDW-0037', 'Building use on dim_building',                '2025-08-06 18:11-05', 'amaldonado'),
    ('KEDW-0038', 'Due date on fact_invoice_line',               '2025-11-12 18:02-06', 'amaldonado'),
    ('KEDW-0039', 'Training pay type',                           '2026-01-14 18:06-06', 'cbegay'),
    ('KEDW-0040', 'Extend dim_date to 2030, add holidays',       '2026-02-25 18:09-06', 'amaldonado'),
    ('KEDW-0041', 'LiftLog landing tables',                      '2026-06-24 18:15-05', 'cbegay');

COMMIT;
