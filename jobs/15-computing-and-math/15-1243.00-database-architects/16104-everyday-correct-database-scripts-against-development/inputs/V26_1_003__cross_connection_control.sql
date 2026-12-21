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
