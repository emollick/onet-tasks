-- =====================================================================
-- RELEASE 26.07  -  payroll schema changes            CR-2312
-- Author  E.King        Reviewed  E.McDonald 2026-07-02
-- Run as  PAY_DDL       psql -v ON_ERROR_STOP=1 -f schema_26.07_migration.sql
-- Run AFTER PAY900 has completed.
-- One transaction: it all goes in or none of it does.
-- =====================================================================
BEGIN;

-- ---------------------------------------------------------------------
-- SECTION A   Bank transmission                             CR-2310
-- ---------------------------------------------------------------------
-- A1
CREATE TABLE ach_file (
    ach_file_id  bigserial PRIMARY KEY,
    run_id       integer NOT NULL,
    file_date    date NOT NULL,
    modifier     char(1) NOT NULL,
    file_name    varchar(60) NOT NULL,
    entry_count  integer NOT NULL,
    entry_hash   char(10) NOT NULL,
    credit_total numeric(14,2) NOT NULL,
    status       varchar(8) NOT NULL
                 CHECK (status IN ('BUILT','ACKED','NOACK','REJECTED')),
    created_at   timestamptz NOT NULL DEFAULT now(),
    UNIQUE (file_date, modifier)
);

-- A2
ALTER TABLE payment
    ADD COLUMN ach_file_id bigint REFERENCES ach_file,
    ADD COLUMN trace_no    char(15);

-- A3
CREATE INDEX ix_payment_ready ON payment (run_id, method) WHERE status = 'R';

-- ---------------------------------------------------------------------
-- SECTION B   Punch table                          CR-2304, CR-2307
-- ---------------------------------------------------------------------
-- B1  which run used the punch, in place of the Y/N flag
ALTER TABLE punch ADD COLUMN calc_run_id integer;

-- B2  history counts as used by run 0
UPDATE punch SET calc_run_id = 0 WHERE calc_flag = 'Y';

-- B3  TimeGate sends UTC from July. Make the column zone-aware.
ALTER TABLE punch
    ALTER COLUMN punch_ts TYPE timestamptz USING punch_ts AT TIME ZONE 'UTC';

-- B4
ALTER TABLE punch DROP COLUMN calc_flag;

-- B5  lets PAY310 v5 drop repeated punches
CREATE UNIQUE INDEX ux_punch_key ON punch (clock_id, emp_id, punch_ts);

-- B6
CREATE INDEX ix_punch_open ON punch (work_date) WHERE calc_run_id IS NULL;

-- ---------------------------------------------------------------------
-- SECTION C   Calculation streams and views                 CR-2307
-- ---------------------------------------------------------------------
-- C1  D-104: streams were colliding on (run_id, emp_id)
ALTER TABLE gross DROP CONSTRAINT gross_pkey;
ALTER TABLE gross ADD COLUMN stream_no smallint;
UPDATE gross SET stream_no = 0;
ALTER TABLE gross ALTER COLUMN stream_no SET NOT NULL;
ALTER TABLE gross ADD PRIMARY KEY (run_id, stream_no, emp_id);

-- C2  share of the work for each stream
CREATE VIEW v_punch_stream AS
SELECT p.punch_id, p.emp_id, p.site_id, p.punch_ts, p.io, p.work_date,
       p.calc_run_id,
       MOD(p.site_id, 4) + 1 AS stream_no
  FROM punch p;

-- C3
CREATE VIEW v_ach_ready AS
SELECT p.pay_id, p.run_id, p.emp_id,
       e.last_name || ' ' || e.first_name AS emp_name,
       b.rtn, b.acct, b.acct_type, p.net_amt, p.pay_date
  FROM payment  p
  JOIN employee e ON e.emp_id = p.emp_id
  JOIN emp_bank b ON b.emp_id = p.emp_id
 WHERE p.method = 'DD'
   AND p.status = 'R';

-- ---------------------------------------------------------------------
-- SECTION D   Grants
-- ---------------------------------------------------------------------
-- D1
GRANT SELECT, INSERT, UPDATE ON ach_file TO paybatch;
GRANT USAGE ON SEQUENCE ach_file_ach_file_id_seq TO paybatch;
-- D2
GRANT SELECT ON v_punch_stream, v_ach_ready TO paybatch;

COMMIT;
