-- =====================================================================
-- PAYPROD - payroll schema as it stands in production
-- Extracted 2026-07-13 06:12 by E.McDonald  (PostgreSQL 15.12)
-- Tables and indexes used by the weekly night batch only.
-- Batch programs sign on as PAYBATCH. DDL is run as PAY_DDL.
-- Database time zone setting: America/New_York. Isolation: default.
-- =====================================================================

CREATE TABLE employee (
    emp_id      integer PRIMARY KEY,          -- badge number
    last_name   varchar(30) NOT NULL,
    first_name  varchar(20) NOT NULL,
    home_dist   smallint NOT NULL,
    job_code    char(3) NOT NULL,             -- CLN cleaner, GRD guard, ENG engineer, POR porter
    hire_dt     date NOT NULL,
    term_dt     date
);

CREATE TABLE site (
    site_id     integer PRIMARY KEY,          -- building
    site_name   varchar(60) NOT NULL,
    district_no smallint NOT NULL,
    meal_min    smallint NOT NULL DEFAULT 30  -- unpaid meal, minutes
);

CREATE TABLE assign (                         -- an employee may hold several
    emp_id      integer NOT NULL REFERENCES employee,
    site_id     integer NOT NULL REFERENCES site,
    eff_dt      date NOT NULL,
    rate        numeric(8,4) NOT NULL,
    PRIMARY KEY (emp_id, site_id, eff_dt)
);

CREATE SEQUENCE load_batch_seq START 41200;

CREATE TABLE punch (
    punch_id    bigserial PRIMARY KEY,
    clock_id    integer NOT NULL,
    site_id     integer NOT NULL REFERENCES site,
    emp_id      integer NOT NULL REFERENCES employee,
    punch_ts    timestamp NOT NULL,           -- wall clock at the building
    io          char(1) NOT NULL CHECK (io IN ('I','O')),
    work_date   date NOT NULL,                -- date the shift started
    load_batch  integer NOT NULL,
    calc_flag   char(1) NOT NULL DEFAULT 'N'  -- 'Y' once PAY420 has used it
);
CREATE INDEX ix_punch_workdate ON punch (work_date);
CREATE INDEX ix_punch_emp      ON punch (emp_id, work_date);

CREATE TABLE late_punch (                     -- worked by hand in Payroll
    run_id      integer NOT NULL,
    punch_id    bigint NOT NULL,
    reason      varchar(10) NOT NULL,
    cleared_by  varchar(30),
    cleared_at  timestamp
);

CREATE TABLE gross (
    run_id      integer NOT NULL,
    emp_id      integer NOT NULL REFERENCES employee,
    week_ending date NOT NULL,
    paid_hrs    numeric(6,2) NOT NULL,
    ot_hrs      numeric(6,2) NOT NULL,
    nd_hrs      numeric(6,2) NOT NULL,
    st_amt      numeric(10,2) NOT NULL,
    nd_amt      numeric(10,2) NOT NULL,
    ot_prem_amt numeric(10,2) NOT NULL,
    gross_amt   numeric(10,2) NOT NULL,
    PRIMARY KEY (run_id, emp_id)
);

CREATE TABLE emp_bank (                       -- one account per employee
    emp_id      integer PRIMARY KEY REFERENCES employee,
    rtn         char(9) NOT NULL,
    acct        varchar(17) NOT NULL,
    acct_type   char(1) NOT NULL CHECK (acct_type IN ('C','S')),
    changed_at  timestamp NOT NULL
);

CREATE TABLE payment (                        -- written by PAY500
    pay_id      bigserial PRIMARY KEY,
    run_id      integer NOT NULL,
    emp_id      integer NOT NULL REFERENCES employee,
    method      char(2) NOT NULL CHECK (method IN ('DD','CK')),
    net_amt     numeric(10,2) NOT NULL,
    pay_date    date NOT NULL,
    status      char(1) NOT NULL DEFAULT 'R'  -- R ready, S sent/printed, V void
                CHECK (status IN ('R','S','V')),
    UNIQUE (run_id, emp_id)
);
