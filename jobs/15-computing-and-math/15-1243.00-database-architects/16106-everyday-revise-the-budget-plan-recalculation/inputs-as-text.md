# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_fuelops\_schema.sql

[Open the file](inputs/01_fuelops_schema.sql) · SQL code, 7 KB

```
-- =====================================================================
-- FuelOps database  -  budget billing objects only
-- Sebec Valley Oil & Propane Co.          PostgreSQL 16.4
-- Scripted from fuelops_test 05-Jun-2026  R. Berry
--
-- Load order for a scratch copy:
--     01_fuelops_schema.sql
--     02_budget_plan_recalc_current.sql
--     03_fuelops_test_data.sql
--
-- Columns and tables marked [2026] were added under CR-2026-041 and are
-- already in test and production. No further table changes are planned.
-- =====================================================================

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'fuelops_owner') THEN
        CREATE ROLE fuelops_owner NOLOGIN;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'fuelops_app') THEN
        CREATE ROLE fuelops_app NOLOGIN;      -- Budget Review screen, CSR desktop
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'fuelops_batch') THEN
        CREATE ROLE fuelops_batch NOLOGIN;    -- nightly scheduler
    END IF;
END
$$;

CREATE SCHEMA fuelops AUTHORIZATION fuelops_owner;
GRANT USAGE ON SCHEMA fuelops TO fuelops_app, fuelops_batch;

SET ROLE fuelops_owner;

-- ---------------------------------------------------------------------
CREATE TABLE fuelops.branch (
    branch_code     char(3)      NOT NULL PRIMARY KEY,
    branch_name     varchar(40)  NOT NULL,
    station_code    char(4)      NOT NULL        -- weather station used for degree days
);

CREATE TABLE fuelops.customer (
    customer_id     integer      NOT NULL PRIMARY KEY,
    account_no      varchar(12)  NOT NULL UNIQUE,
    cust_name       varchar(60)  NOT NULL,       -- masked in test
    branch_code     char(3)      NOT NULL REFERENCES fuelops.branch,
    status          char(1)      NOT NULL        -- A active, I inactive (moved / closed)
                    CHECK (status IN ('A','I'))
);

CREATE TABLE fuelops.tank (
    tank_id         integer      NOT NULL PRIMARY KEY,
    customer_id     integer      NOT NULL REFERENCES fuelops.customer,
    product_code    varchar(4)   NOT NULL        -- OIL2 no. 2 heating oil, K1 kerosene, LP propane
                    CHECK (product_code IN ('OIL2','K1','LP')),
    capacity_gal    integer      NOT NULL,
    delivery_type   char(1)      NOT NULL        -- A automatic, W will-call
                    CHECK (delivery_type IN ('A','W')),
    in_service_date date         NOT NULL,
    status          char(1)      NOT NULL        -- A in service, R removed
                    CHECK (status IN ('A','R')),
    base_load_pct   smallint     NOT NULL        -- share of use not driven by weather
                    CHECK (base_load_pct BETWEEN 0 AND 100),
    est_annual_gal  numeric(8,1) NOT NULL        -- estimator's figure at set-up
);
CREATE INDEX ix_tank_customer ON fuelops.tank (customer_id);

CREATE TABLE fuelops.delivery_ticket (
    ticket_no       integer      NOT NULL PRIMARY KEY,
    tank_id         integer      NOT NULL REFERENCES fuelops.tank,
    delivered_at    timestamp    NOT NULL,       -- from truck meter, local time
    gallons         numeric(7,1) NOT NULL,       -- negative on a correction ticket
    price_per_gal   numeric(6,3) NOT NULL,
    void_flag       char(1)      NOT NULL DEFAULT 'N'
                    CHECK (void_flag IN ('Y','N')),
    ref_ticket_no   integer                      -- ticket being corrected
);
CREATE INDEX ix_ticket_tank_date ON fuelops.delivery_ticket (tank_id, delivered_at);

CREATE TABLE fuelops.degree_day (
    station_code    char(4)      NOT NULL,
    month_start     date         NOT NULL,
    normal_hdd      integer      NOT NULL,
    actual_hdd      integer      NOT NULL,
    PRIMARY KEY (station_code, month_start)
);

CREATE TABLE fuelops.service_plan (
    service_plan_id integer      NOT NULL PRIMARY KEY,
    customer_id     integer      NOT NULL REFERENCES fuelops.customer,
    plan_code       varchar(6)   NOT NULL,       -- OILBAS, OILPRE, LPSAF
    annual_fee      numeric(8,2) NOT NULL,
    bill_to         char(1)      NOT NULL        -- B on the budget, I invoiced separately
                    CHECK (bill_to IN ('B','I')),
    status          char(1)      NOT NULL        -- A active, X cancelled
                    CHECK (status IN ('A','X'))
);
CREATE INDEX ix_service_plan_customer ON fuelops.service_plan (customer_id);

CREATE TABLE fuelops.ar_month_end (
    customer_id     integer       NOT NULL REFERENCES fuelops.customer,
    period_end      date          NOT NULL,
    balance         numeric(10,2) NOT NULL,      -- positive = customer owes us
    PRIMARY KEY (customer_id, period_end)        -- no row when the balance is zero
);

CREATE TABLE fuelops.budget_plan (
    plan_year       smallint     NOT NULL,       -- year the season opens
    customer_id     integer      NOT NULL REFERENCES fuelops.customer,
    monthly_payment numeric(8,2) NOT NULL,
    num_payments    smallint     NOT NULL,       -- 12, fewer for customers who joined late
    status          char(1)      NOT NULL        -- A active, C cancelled, D dropped for non-payment
                    CHECK (status IN ('A','C','D')),
    PRIMARY KEY (plan_year, customer_id)
);

-- [2026] one row per season
CREATE TABLE fuelops.budget_season (
    plan_year       smallint     NOT NULL PRIMARY KEY,
    usage_start     date         NOT NULL,       -- first day of the usage year
    usage_end       date         NOT NULL,       -- last day of the usage year, also the balance date
    num_payments    smallint     NOT NULL,
    first_due_date  date         NOT NULL,
    round_up_to     numeric(5,2) NOT NULL,
    min_payment     numeric(8,2) NOT NULL,
    hold_debit_over numeric(8,2) NOT NULL,
    hold_change_pct numeric(5,1) NOT NULL
);

-- [2026] replaces the prices written into the function
CREATE TABLE fuelops.budget_price (
    plan_year       smallint     NOT NULL,
    product_code    varchar(4)   NOT NULL,
    min_gallons     numeric(8,1) NOT NULL,       -- tier applies from this many gallons up
    price_per_gal   numeric(6,3) NOT NULL,
    PRIMARY KEY (plan_year, product_code, min_gallons)
);

-- [2026]
CREATE TABLE fuelops.price_protection (
    plan_year       smallint     NOT NULL,
    customer_id     integer      NOT NULL REFERENCES fuelops.customer,
    product_code    varchar(4)   NOT NULL,
    cap_price       numeric(6,3) NOT NULL,
    contract_gal    numeric(8,1) NOT NULL,
    PRIMARY KEY (plan_year, customer_id, product_code)
);

CREATE TABLE fuelops.budget_review (
    plan_year        smallint      NOT NULL,
    customer_id      integer       NOT NULL REFERENCES fuelops.customer,
    est_gallons      numeric(8,1)  NOT NULL,
    fuel_cost        numeric(10,2) NOT NULL,
    opening_balance  numeric(10,2) NOT NULL,
    new_payment      numeric(8,2)  NOT NULL,
    current_payment  numeric(8,2)  NOT NULL,
    pct_change       numeric(6,1)  NOT NULL,
    review_status    char(1)       NOT NULL      -- P pending, H hold for branch, A approved
                     CHECK (review_status IN ('P','H','A')),
    service_plan_amt numeric(8,2),               -- [2026]
    projected_total  numeric(10,2),              -- [2026]
    num_payments     smallint,                   -- [2026]
    reason_code      char(3),                    -- [2026] set only when status is H
    calc_at          timestamp     NOT NULL DEFAULT now(),
    calc_by          varchar(30)   NOT NULL,
    approved_by      varchar(30),
    approved_at      timestamp,
    PRIMARY KEY (plan_year, customer_id)
);

RESET ROLE;
```

## 02\_budget\_plan\_recalc\_current.sql

[Open the file](inputs/02_budget_plan_recalc_current.sql) · SQL code, 4 KB

```
-- =====================================================================
-- Function : fuelops.budget_plan_recalc
-- Purpose  : Annual recalculation of budget plan payments. Fills
--            fuelops.budget_review and returns the list to the
--            Budget Review screen.
-- Called by: Budget Review screen (role fuelops_app)
--            nightly job BUDGET_RECALC, June only (role fuelops_batch)
--
-- History
--   2019-05-28  B. Phillips   Original
--   2021-06-03  B. Phillips   Kerosene added
--   2023-06-06  B. Phillips   New prices; hold at 15 percent
--   2024-06-10  R. Berry      New prices
--   2025-06-09  R. Berry      New prices
-- =====================================================================

CREATE OR REPLACE FUNCTION fuelops.budget_plan_recalc(
    p_plan_year    integer,
    p_branch_code  text,
    p_user_id      text
)
RETURNS TABLE (
    account_no      varchar,
    cust_name       varchar,
    branch_code     char(3),
    est_gallons     numeric,
    fuel_cost       numeric,
    opening_balance numeric,
    new_payment     numeric,
    current_payment numeric,
    pct_change      numeric,
    review_status   char(1)
)
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = fuelops, pg_temp
AS $$
#variable_conflict use_column
DECLARE
    c        record;
    t        record;
    v_gal    double precision;
    v_tot    double precision;
    v_cost   double precision;
    v_price  double precision;
    v_bal    double precision;
    v_pay    double precision;
    v_pct    double precision;
    v_stat   char(1);
BEGIN
    -- start clean
    DELETE FROM budget_review r
     USING customer cu
     WHERE cu.customer_id = r.customer_id
       AND r.plan_year = p_plan_year
       AND (p_branch_code IS NULL OR cu.branch_code = p_branch_code);

    FOR c IN
        SELECT cu.customer_id, bp.monthly_payment
          FROM customer cu
          JOIN budget_plan bp ON bp.customer_id = cu.customer_id
         WHERE bp.plan_year = p_plan_year - 1
           AND bp.status = 'A'
           AND cu.status = 'A'
           AND (p_branch_code IS NULL OR cu.branch_code = p_branch_code)
    LOOP
        v_tot := 0;
        v_cost := 0;

        FOR t IN SELECT * FROM tank WHERE customer_id = c.customer_id AND status = 'A'
        LOOP
            -- last 365 days
            SELECT COALESCE(SUM(gallons), 0) INTO v_gal
              FROM delivery_ticket
             WHERE tank_id = t.tank_id
               AND void_flag = 'N'
               AND CAST(delivered_at AS date) > current_date - 365;

            IF v_gal = 0 THEN
                v_gal := t.est_annual_gal;
            END IF;

            -- 2025-26 budget prices
            IF t.product_code = 'OIL2' THEN
                v_price := 3.499;
            ELSIF t.product_code = 'K1' THEN
                v_price := 4.199;
            ELSE
                v_price := 3.259;
            END IF;

            v_tot  := v_tot + v_gal;
            v_cost := v_cost + v_gal * v_price;
        END LOOP;

        -- balance at last month end
        SELECT balance INTO v_bal
          FROM ar_month_end
         WHERE customer_id = c.customer_id
           AND period_end = date_trunc('month', current_date)::date - 1;
        v_bal := COALESCE(v_bal, 0);

        v_pay := CEIL((v_cost + v_bal) / 12);
        v_pct := (v_pay - c.monthly_payment) / c.monthly_payment * 100;

        IF ABS(v_pct) > 15 THEN
            v_stat := 'H';
        ELSE
            v_stat := 'P';
        END IF;

        INSERT INTO budget_review
              (plan_year, customer_id, est_gallons, fuel_cost, opening_balance,
               new_payment, current_payment, pct_change, review_status, calc_by)
        VALUES (p_plan_year, c.customer_id, v_tot, v_cost, v_bal,
               v_pay, c.monthly_payment, v_pct, v_stat, p_user_id);
    END LOOP;

    RETURN QUERY
        SELECT cu.account_no, cu.cust_name, cu.branch_code,
               r.est_gallons, r.fuel_cost, r.opening_balance,
               r.new_payment, r.current_payment, r.pct_change, r.review_status
          FROM budget_review r
          JOIN customer cu ON cu.customer_id = r.customer_id
         WHERE r.plan_year = p_plan_year
           AND (p_branch_code IS NULL OR cu.branch_code = p_branch_code)
         ORDER BY cu.branch_code, cu.account_no;
END;
$$;

ALTER FUNCTION fuelops.budget_plan_recalc(integer, text, text) OWNER TO fuelops_owner;
REVOKE ALL ON FUNCTION fuelops.budget_plan_recalc(integer, text, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION fuelops.budget_plan_recalc(integer, text, text) TO fuelops_app, fuelops_batch;
```

## 03\_fuelops\_test\_data.sql

[Open the file](inputs/03_fuelops_test_data.sql) · SQL code, 43 KB

```
-- =====================================================================
-- FuelOps test copy - budget billing extract
-- Pulled from production 05-Jun-2026 after the May month-end close. R. Berry
-- Customer names are masked. Account numbers, tanks and tickets are as in
-- production. Tickets run 20-Mar-2025 through 04-Jun-2026.
-- =====================================================================
BEGIN;

-- branch: 3 rows
INSERT INTO fuelops.branch
    (branch_code, branch_name, station_code)
VALUES
    ('BGR', 'Bangor', 'KBGR'),
    ('DFX', 'Dover-Foxcroft', 'DFXM'),
    ('MLK', 'Millinocket', 'KMLT');

-- customer: 61 rows
INSERT INTO fuelops.customer
    (customer_id, account_no, cust_name, branch_code, status)
VALUES
    (20513, 'B3-020513', 'CUSTOMER 20513', 'BGR', 'A'),
    (20621, 'B9-020621', 'CUSTOMER 20621', 'BGR', 'A'),
    (20766, 'B2-020766', 'CUSTOMER 20766', 'BGR', 'A'),
    (20774, 'B1-020774', 'CUSTOMER 20774', 'BGR', 'A'),
    (20861, 'B9-020861', 'CUSTOMER 20861', 'BGR', 'A'),
    (20888, 'B5-020888', 'CUSTOMER 20888', 'BGR', 'A'),
    (20933, 'B1-020933', 'CUSTOMER 20933', 'BGR', 'A'),
    (21009, 'B8-021009', 'CUSTOMER 21009', 'BGR', 'A'),
    (21047, 'B5-021047', 'CUSTOMER 21047', 'BGR', 'A'),
    (21067, 'B2-021067', 'CUSTOMER 21067', 'BGR', 'A'),
    (21212, 'B5-021212', 'CUSTOMER 21212', 'BGR', 'A'),
    (21291, 'B1-021291', 'CUSTOMER 21291', 'BGR', 'A'),
    (21300, 'B6-021300', 'CUSTOMER 21300', 'BGR', 'A'),
    (21413, 'B7-021413', 'CUSTOMER 21413', 'BGR', 'A'),
    (21518, 'B5-021518', 'CUSTOMER 21518', 'BGR', 'A'),
    (21539, 'B6-021539', 'CUSTOMER 21539', 'BGR', 'A'),
    (21646, 'B9-021646', 'CUSTOMER 21646', 'BGR', 'A'),
    (21763, 'D1-021763', 'CUSTOMER 21763', 'DFX', 'A'),
    (21782, 'D6-021782', 'CUSTOMER 21782', 'DFX', 'A'),
    (21806, 'D2-021806', 'CUSTOMER 21806', 'DFX', 'A'),
    (21883, 'D5-021883', 'CUSTOMER 21883', 'DFX', 'A'),
    (22028, 'D4-022028', 'CUSTOMER 22028', 'DFX', 'A'),
    (22168, 'D7-022168', 'CUSTOMER 22168', 'DFX', 'A'),
    (22247, 'D5-022247', 'CUSTOMER 22247', 'DFX', 'A'),
    (22382, 'D9-022382', 'CUSTOMER 22382', 'DFX', 'A'),
    (22489, 'D5-022489', 'CUSTOMER 22489', 'DFX', 'A'),
    (22624, 'D5-022624', 'CUSTOMER 22624', 'DFX', 'A'),
    (22780, 'D6-022780', 'CUSTOMER 22780', 'DFX', 'A'),
    (22921, 'M4-022921', 'CUSTOMER 22921', 'MLK', 'A'),
    (22967, 'M7-022967', 'CUSTOMER 22967', 'MLK', 'A'),
    (23017, 'M3-023017', 'CUSTOMER 23017', 'MLK', 'A'),
    (23150, 'M6-023150', 'CUSTOMER 23150', 'MLK', 'A'),
    (23307, 'M6-023307', 'CUSTOMER 23307', 'MLK', 'A'),
    (23430, 'M3-023430', 'CUSTOMER 23430', 'MLK', 'A'),
    (23511, 'M3-023511', 'CUSTOMER 23511', 'MLK', 'A'),
    (23530, 'M6-023530', 'CUSTOMER 23530', 'MLK', 'A'),
    (23637, 'B7-023637', 'CUSTOMER 23637', 'BGR', 'A'),
    (23759, 'D1-023759', 'CUSTOMER 23759', 'DFX', 'A'),
    (23907, 'B6-023907', 'CUSTOMER 23907', 'BGR', 'A'),
    (23995, 'M6-023995', 'CUSTOMER 23995', 'MLK', 'A'),
    (24115, 'M7-024115', 'CUSTOMER 24115', 'MLK', 'A'),
    (24242, 'D4-024242', 'CUSTOMER 24242', 'DFX', 'A'),
    (24370, 'D2-024370', 'CUSTOMER 24370', 'DFX', 'A'),
    (24489, 'B4-024489', 'CUSTOMER 24489', 'BGR', 'A'),
    (24552, 'M7-024552', 'CUSTOMER 24552', 'MLK', 'A'),
    (24596, 'B5-024596', 'CUSTOMER 24596', 'BGR', 'A'),
    (24632, 'D8-024632', 'CUSTOMER 24632', 'DFX', 'A'),
    (24702, 'B1-024702', 'CUSTOMER 24702', 'BGR', 'A'),
    (24731, 'M7-024731', 'CUSTOMER 24731', 'MLK', 'A'),
    (24876, 'B3-024876', 'CUSTOMER 24876', 'BGR', 'A'),
    (24931, 'D7-024931', 'CUSTOMER 24931', 'DFX', 'A'),
    (25057, 'B4-025057', 'CUSTOMER 25057', 'BGR', 'A'),
    (25197, 'B2-025197', 'CUSTOMER 25197', 'BGR', 'A'),
    (25250, 'M3-025250', 'CUSTOMER 25250', 'MLK', 'A'),
    (25384, 'D5-025384', 'CUSTOMER 25384', 'DFX', 'A'),
    (25433, 'B1-025433', 'CUSTOMER 25433', 'BGR', 'A'),
    (25464, 'M6-025464', 'CUSTOMER 25464', 'MLK', 'A'),
    (25545, 'D3-025545', 'CUSTOMER 25545', 'DFX', 'A'),
    (25667, 'B3-025667', 'CUSTOMER 25667', 'BGR', 'I'),
    (25781, 'B2-025781', 'CUSTOMER 25781', 'BGR', 'A'),
    (25864, 'D7-025864', 'CUSTOMER 25864', 'DFX', 'A');

-- tank: 65 rows
INSERT INTO fuelops.tank
    (tank_id, customer_id, product_code, capacity_gal, delivery_type, in_service_date, status, base_load_pct, est_annual_gal)
VALUES
    (61153, 20513, 'OIL2', 275, 'A', '2020-05-27', 'A', 15, 860),
    (61163, 20621, 'OIL2', 275, 'A', '2008-11-24', 'A', 10, 620),
    (61193, 20766, 'OIL2', 275, 'A', '2013-08-10', 'A', 10, 930),
    (61197, 20774, 'LP', 120, 'A', '2007-07-11', 'A', 55, 480),
    (61202, 20861, 'OIL2', 275, 'A', '2021-10-07', 'A', 25, 700),
    (61228, 20888, 'LP', 120, 'A', '2008-08-10', 'A', 35, 260),
    (61265, 20933, 'K1', 275, 'A', '2005-07-17', 'A', 10, 340),
    (61296, 21009, 'OIL2', 275, 'A', '2018-01-26', 'A', 10, 1100),
    (61326, 21047, 'OIL2', 275, 'A', '2007-06-16', 'A', 10, 950),
    (61337, 21067, 'OIL2', 275, 'A', '2012-06-02', 'A', 15, 510),
    (61342, 21212, 'K1', 275, 'A', '2018-06-22', 'A', 5, 470),
    (61356, 21291, 'OIL2', 275, 'A', '2017-08-07', 'A', 20, 1150),
    (61377, 21300, 'LP', 240, 'A', '2015-10-26', 'A', 55, 230),
    (61399, 21413, 'OIL2', 275, 'A', '2004-07-08', 'A', 25, 790),
    (61401, 21518, 'OIL2', 275, 'A', '2011-07-28', 'A', 15, 570),
    (61433, 21539, 'OIL2', 275, 'A', '2006-12-16', 'A', 15, 1000),
    (61460, 21646, 'OIL2', 275, 'A', '2022-04-18', 'A', 15, 1020),
    (61463, 21763, 'LP', 120, 'A', '2013-05-27', 'A', 30, 340),
    (61473, 21782, 'LP', 330, 'A', '2022-02-09', 'A', 45, 660),
    (61509, 21806, 'OIL2', 275, 'A', '2015-06-09', 'A', 25, 1190),
    (61540, 21883, 'OIL2', 275, 'A', '2019-09-06', 'A', 10, 1050),
    (61576, 22028, 'K1', 275, 'A', '2010-11-11', 'A', 10, 610),
    (61598, 22168, 'OIL2', 275, 'A', '2015-02-03', 'A', 25, 860),
    (61624, 22247, 'OIL2', 275, 'A', '2010-12-14', 'A', 25, 750),
    (61634, 22382, 'K1', 275, 'A', '2014-03-03', 'A', 10, 610),
    (61656, 22489, 'K1', 275, 'A', '2019-01-06', 'A', 5, 650),
    (61685, 22624, 'LP', 120, 'A', '2011-03-16', 'A', 30, 390),
    (61691, 22780, 'OIL2', 275, 'A', '2018-06-02', 'A', 20, 790),
    (61710, 22921, 'K1', 275, 'A', '2022-04-03', 'A', 10, 520),
    (61735, 22967, 'LP', 120, 'A', '2012-03-08', 'A', 20, 520),
    (61740, 23017, 'LP', 330, 'A', '2017-10-13', 'A', 50, 380),
    (61772, 23150, 'LP', 330, 'A', '2015-06-19', 'A', 35, 930),
    (61784, 23307, 'OIL2', 275, 'A', '2011-11-26', 'A', 15, 920),
    (61802, 23430, 'OIL2', 275, 'A', '2015-06-22', 'A', 10, 890),
    (61825, 23511, 'OIL2', 275, 'A', '2017-10-21', 'A', 20, 920),
    (61839, 23530, 'OIL2', 275, 'A', '2020-01-05', 'A', 15, 1030),
    (61848, 23637, 'OIL2', 275, 'A', '2009-12-23', 'A', 20, 660),
    (61880, 23637, 'LP', 120, 'A', '2008-06-08', 'A', 100, 90),
    (61889, 23759, 'LP', 240, 'A', '2011-01-18', 'A', 40, 380),
    (61904, 23759, 'LP', 240, 'A', '2014-03-24', 'A', 35, 340),
    (61937, 23907, 'OIL2', 275, 'A', '2005-02-01', 'R', 10, 740),
    (61938, 23907, 'OIL2', 275, 'A', '2025-10-14', 'A', 20, 780),
    (61952, 23995, 'OIL2', 275, 'A', '2025-09-22', 'A', 20, 650),
    (61962, 24115, 'OIL2', 275, 'A', '2006-02-28', 'A', 20, 850),
    (61990, 24115, 'K1', 275, 'W', '2023-10-05', 'A', 5, 210),
    (62029, 24242, 'OIL2', 275, 'W', '2012-11-19', 'A', 15, 390),
    (62035, 24370, 'LP', 330, 'A', '2023-03-04', 'A', 40, 260),
    (62055, 24489, 'OIL2', 275, 'A', '2016-04-23', 'A', 20, 940),
    (62057, 24552, 'K1', 275, 'A', '2025-11-05', 'A', 5, 560),
    (62075, 24596, 'LP', 120, 'A', '2006-07-16', 'A', 100, 70),
    (62101, 24632, 'LP', 120, 'A', '2007-08-07', 'A', 100, 100),
    (62107, 24702, 'OIL2', 275, 'A', '2020-05-08', 'A', 20, 1020),
    (62115, 24731, 'OIL2', 275, 'A', '2013-01-27', 'A', 10, 560),
    (62135, 24876, 'K1', 275, 'A', '2007-10-21', 'A', 15, 560),
    (62171, 24931, 'OIL2', 275, 'A', '2005-11-12', 'A', 20, 720),
    (62181, 25057, 'LP', 330, 'A', '2019-11-04', 'A', 30, 610),
    (62219, 25197, 'OIL2', 275, 'A', '2011-12-05', 'A', 25, 730),
    (62246, 25250, 'OIL2', 275, 'A', '2017-08-24', 'A', 25, 630),
    (62279, 25384, 'OIL2', 275, 'A', '2017-09-17', 'A', 10, 730),
    (62287, 25433, 'OIL2', 275, 'A', '2023-02-16', 'A', 10, 540),
    (62301, 25464, 'LP', 240, 'A', '2016-10-27', 'A', 30, 480),
    (62335, 25545, 'OIL2', 275, 'A', '2011-03-24', 'A', 10, 760),
    (62373, 25667, 'OIL2', 275, 'A', '2005-10-23', 'A', 15, 710),
    (62378, 25781, 'OIL2', 275, 'W', '2022-09-25', 'A', 20, 550),
    (62382, 25864, 'OIL2', 275, 'W', '2011-01-04', 'A', 15, 550);

-- delivery_ticket: 324 rows
INSERT INTO fuelops.delivery_ticket
    (ticket_no, tank_id, delivered_at, gallons, price_per_gal, void_flag, ref_ticket_no)
VALUES
    (884217, 61509, '2025-04-07 13:22:26', 158.3, 3.472, 'N', NULL),
    (884221, 61784, '2025-04-15 15:49:34', 159.9, 3.472, 'N', NULL),
    (884228, 61735, '2025-04-16 07:13:55', 66.1, 3.172, 'N', NULL),
    (884234, 61193, '2025-04-17 11:14:21', 147.0, 3.472, 'N', NULL),
    (884241, 61839, '2025-04-17 12:57:59', 167.3, 3.472, 'N', NULL),
    (884250, 61802, '2025-04-18 08:52:36', 161.4, 3.472, 'N', NULL),
    (884253, 61401, '2025-04-18 09:20:41', 153.7, 3.472, 'N', NULL),
    (884259, 61153, '2025-04-18 12:38:25', 154.0, 3.472, 'N', NULL),
    (884262, 61433, '2025-04-21 12:56:00', 166.6, 3.472, 'N', NULL),
    (884265, 62335, '2025-04-22 10:08:02', 148.3, 3.472, 'N', NULL),
    (884267, 61634, '2025-04-22 14:17:11', 151.4, 4.172, 'N', NULL),
    (884274, 61296, '2025-04-23 14:11:47', 157.3, 3.472, 'N', NULL),
    (884282, 61463, '2025-04-25 09:19:06', 63.9, 3.172, 'N', NULL),
    (884283, 62055, '2025-04-25 11:02:42', 157.8, 3.472, 'N', NULL),
    (884289, 61356, '2025-04-25 11:15:33', 161.2, 3.472, 'N', NULL),
    (884291, 62107, '2025-04-26 12:06:42', 165.9, 3.472, 'N', NULL),
    (884300, 61228, '2025-04-28 11:10:38', 68.7, 3.172, 'N', NULL),
    (884309, 61598, '2025-04-29 10:11:45', 165.3, 3.472, 'N', NULL),
    (884311, 61197, '2025-04-29 13:39:06', 74.2, 3.172, 'N', NULL),
    (884315, 62115, '2025-04-29 13:57:42', 146.1, 3.472, 'N', NULL),
    (884319, 61937, '2025-05-01 07:53:17', 145.4, 3.494, 'N', NULL),
    (884327, 61772, '2025-05-01 16:22:10', 206.4, 3.194, 'N', NULL),
    (884335, 61848, '2025-05-05 11:23:53', 160.0, 3.494, 'N', NULL),
    (884336, 62287, '2025-05-05 13:39:59', 158.8, 3.494, 'N', NULL),
    (884339, 62246, '2025-05-05 14:04:00', 167.6, 3.494, 'N', NULL),
    (884346, 62181, '2025-05-08 11:45:09', 179.5, 3.194, 'N', NULL),
    (884352, 61326, '2025-05-08 14:33:28', 155.9, 3.494, 'N', NULL),
    (884355, 61540, '2025-05-12 08:52:49', 170.7, 3.494, 'N', NULL),
    (884357, 61685, '2025-05-15 14:04:30', 73.0, 3.194, 'N', NULL),
    (884362, 62279, '2025-05-16 12:23:41', 157.2, 3.494, 'N', NULL),
    (884368, 61460, '2025-05-16 15:52:08', 154.8, 3.494, 'N', NULL),
    (884369, 61202, '2025-05-19 10:02:01', 169.7, 3.494, 'N', NULL),
    (884377, 61656, '2025-05-23 08:52:02', 152.6, 4.194, 'N', NULL),
    (884382, 61904, '2025-05-24 08:01:05', 134.4, 3.194, 'N', NULL),
    (884390, 61962, '2025-05-26 08:44:12', 151.8, 3.494, 'N', NULL),
    (884395, 61691, '2025-05-26 11:33:16', 151.6, 3.494, 'N', NULL),
    (884396, 61399, '2025-05-27 07:28:22', 160.8, 3.494, 'N', NULL),
    (884405, 61825, '2025-05-29 07:52:53', 157.0, 3.494, 'N', NULL),
    (884413, 62219, '2025-06-02 10:27:43', 158.5, 3.516, 'N', NULL),
    (884417, 61624, '2025-06-13 08:20:44', 160.2, 3.516, 'N', NULL),
    (884418, 62301, '2025-06-19 09:48:57', 139.9, 3.216, 'N', NULL),
    (884421, 61473, '2025-06-19 15:37:50', 204.4, 3.216, 'N', NULL),
    (884426, 61509, '2025-06-30 15:14:29', 157.8, 3.516, 'N', NULL),
    (884430, 62171, '2025-07-08 11:28:21', 171.1, 3.538, 'N', NULL),
    (884437, 62135, '2025-07-09 08:52:12', 147.7, 4.238, 'N', NULL),
    (884445, 61197, '2025-07-23 08:46:27', 72.5, 3.238, 'N', NULL),
    (884446, 61740, '2025-08-04 14:46:18', 185.7, 3.260, 'N', NULL),
    (884447, 61735, '2025-08-07 08:32:26', 66.9, 3.260, 'N', NULL),
    (884449, 62378, '2025-08-26 16:02:43', 186.4, 3.560, 'N', NULL),
    (884452, 62373, '2025-08-30 09:38:24', 165.0, 3.560, 'N', NULL),
    (884460, 61889, '2025-09-09 14:52:49', 128.1, 3.282, 'N', NULL),
    (884464, 61784, '2025-09-18 16:44:35', 160.8, 3.582, 'N', NULL),
    (884468, 61839, '2025-09-22 12:04:49', 165.1, 3.582, 'N', NULL),
    (884476, 61952, '2025-09-22 16:11:04', 202.2, 3.582, 'N', NULL),
    (884482, 61356, '2025-09-25 08:43:13', 159.3, 3.582, 'N', NULL),
    (884488, 61463, '2025-09-29 16:46:49', 63.3, 3.282, 'N', NULL),
    (884494, 62029, '2025-09-30 08:23:18', 187.8, 3.582, 'N', NULL),
    (884498, 62075, '2025-09-30 12:27:40', 73.6, 3.282, 'N', NULL),
    (884506, 61193, '2025-10-01 08:37:47', 148.7, 3.604, 'N', NULL),
    (884514, 61153, '2025-10-02 07:44:43', 157.5, 3.604, 'N', NULL),
    (884515, 61576, '2025-10-02 14:33:30', 153.5, 4.304, 'N', NULL),
    (884522, 61163, '2025-10-03 09:21:45', 162.4, 3.604, 'N', NULL),
    (884524, 61296, '2025-10-06 08:36:56', 155.1, 3.604, 'N', NULL),
    (884532, 62107, '2025-10-06 15:08:52', 172.6, 3.604, 'N', NULL),
    (884536, 62055, '2025-10-06 16:21:51', 158.0, 3.604, 'N', NULL),
    (884539, 61433, '2025-10-10 07:03:19', 163.6, 3.604, 'N', NULL),
    (884542, 61598, '2025-10-11 11:44:52', 166.7, 3.604, 'N', NULL),
    (884544, 61685, '2025-10-11 12:26:28', 172.1, 3.304, 'Y', NULL),
    (884547, 61685, '2025-10-11 12:32:29', 72.1, 3.304, 'N', NULL),
    (884551, 61710, '2025-10-13 13:14:15', 167.7, 4.304, 'N', NULL),
    (884556, 62382, '2025-10-13 16:59:10', 199.8, 3.604, 'N', NULL),
    (884561, 61938, '2025-10-14 07:42:11', 200.4, 3.604, 'N', NULL),
    (884565, 61197, '2025-10-15 08:06:53', 71.8, 3.304, 'N', NULL),
    (884566, 61228, '2025-10-16 11:01:30', 68.9, 3.304, 'N', NULL),
    (884575, 61337, '2025-10-17 07:53:15', 158.5, 3.604, 'N', NULL),
    (884579, 61265, '2025-10-17 16:39:44', 150.3, 4.304, 'N', NULL),
    (884587, 61772, '2025-10-17 16:40:41', 207.8, 3.304, 'N', NULL),
    (884591, 62335, '2025-10-17 16:54:19', 144.6, 3.604, 'N', NULL),
    (884599, 61802, '2025-10-22 09:15:29', 159.7, 3.604, 'N', NULL),
    (884602, 61460, '2025-10-27 07:43:34', 154.3, 3.604, 'N', NULL),
    (884603, 61509, '2025-10-27 13:31:46', 160.1, 3.604, 'N', NULL),
    (884607, 61825, '2025-10-30 14:57:52', 155.5, 3.604, 'N', NULL),
    (884608, 61962, '2025-10-31 13:46:25', 147.9, 3.604, 'N', NULL),
    (884609, 61326, '2025-11-03 07:05:16', 158.7, 3.626, 'N', NULL),
    (884611, 61691, '2025-11-03 08:49:24', 153.9, 3.626, 'N', NULL),
    (884615, 61540, '2025-11-03 13:46:48', 172.6, 3.626, 'N', NULL),
    (884617, 61401, '2025-11-04 07:05:46', 153.3, 3.626, 'N', NULL),
    (884618, 61377, '2025-11-04 14:17:09', 134.8, 3.326, 'N', NULL),
    (884626, 61848, '2025-11-04 14:29:23', 162.2, 3.626, 'N', NULL),
    (884633, 62246, '2025-11-04 16:07:05', 171.3, 3.626, 'N', NULL),
    (884638, 61735, '2025-11-04 16:59:50', 67.0, 3.326, 'N', NULL),
    (884641, 62057, '2025-11-05 09:22:11', 206.5, 4.326, 'N', NULL),
    (884649, 61399, '2025-11-07 16:45:37', 157.9, 3.626, 'N', NULL),
    (884655, 61202, '2025-11-10 12:31:35', 170.4, 3.626, 'N', NULL),
    (884661, 61342, '2025-11-11 15:58:59', 157.2, 4.326, 'N', NULL),
    (884670, 62057, '2025-11-14 09:22:11', -18.4, 4.326, 'N', 884641),
    (884679, 61634, '2025-11-14 13:22:43', 157.1, 4.326, 'N', NULL),
    (884681, 62279, '2025-11-15 09:52:41', 159.3, 3.626, 'N', NULL),
    (884683, 61880, '2025-11-15 10:33:27', 65.6, 3.326, 'N', NULL),
    (884686, 62219, '2025-11-17 08:42:52', 157.0, 3.626, 'N', NULL);
INSERT INTO fuelops.delivery_ticket
    (ticket_no, tank_id, delivered_at, gallons, price_per_gal, void_flag, ref_ticket_no)
VALUES
    (884691, 61624, '2025-11-18 12:46:36', 158.1, 3.626, 'N', NULL),
    (884699, 62115, '2025-11-19 11:14:19', 151.0, 3.626, 'N', NULL),
    (884706, 61356, '2025-11-21 16:47:38', 163.2, 3.626, 'N', NULL),
    (884709, 62101, '2025-11-22 11:14:43', 70.4, 3.326, 'N', NULL),
    (884711, 61839, '2025-11-24 07:37:13', 165.1, 3.626, 'N', NULL),
    (884720, 61193, '2025-11-24 12:21:48', 150.3, 3.626, 'N', NULL),
    (884721, 62181, '2025-11-24 15:01:42', 180.1, 3.326, 'N', NULL),
    (884728, 61296, '2025-11-24 15:13:38', 154.3, 3.626, 'N', NULL),
    (884729, 61784, '2025-11-24 16:10:08', 161.7, 3.626, 'N', NULL),
    (884735, 61473, '2025-11-24 16:54:39', 203.6, 3.326, 'N', NULL),
    (884738, 62287, '2025-11-25 07:52:24', 158.2, 3.626, 'N', NULL),
    (884747, 61153, '2025-11-28 15:25:53', 156.0, 3.626, 'N', NULL),
    (884752, 62171, '2025-11-29 07:13:54', 170.0, 3.626, 'N', NULL),
    (884756, 61656, '2025-12-01 07:01:54', 157.3, 4.398, 'N', NULL),
    (884763, 62107, '2025-12-01 07:38:47', 173.0, 3.698, 'N', NULL),
    (884768, 62055, '2025-12-01 14:30:20', 153.1, 3.698, 'N', NULL),
    (884773, 62301, '2025-12-01 15:39:07', 143.9, 3.398, 'N', NULL),
    (884776, 62135, '2025-12-02 12:48:19', 153.1, 4.398, 'N', NULL),
    (884784, 61197, '2025-12-03 07:26:36', 72.4, 3.398, 'N', NULL),
    (884786, 61433, '2025-12-03 11:54:41', 161.6, 3.698, 'N', NULL),
    (884792, 61463, '2025-12-03 15:21:00', 64.6, 3.398, 'N', NULL),
    (884798, 62373, '2025-12-04 09:16:25', 169.6, 3.698, 'N', NULL),
    (884807, 62335, '2025-12-06 11:40:58', 146.1, 3.698, 'N', NULL),
    (884812, 61685, '2025-12-06 13:45:34', 74.0, 3.398, 'N', NULL),
    (884815, 61509, '2025-12-06 15:55:04', 161.7, 3.698, 'N', NULL),
    (884821, 61460, '2025-12-08 07:22:25', 155.2, 3.698, 'N', NULL),
    (884828, 61735, '2025-12-10 07:25:21', 67.9, 3.398, 'N', NULL),
    (884833, 61598, '2025-12-10 10:26:21', 165.2, 3.698, 'N', NULL),
    (884841, 61938, '2025-12-12 08:45:22', 164.4, 3.698, 'N', NULL),
    (884843, 61825, '2025-12-13 10:54:53', 158.2, 3.698, 'N', NULL),
    (884847, 61326, '2025-12-15 07:52:54', 158.4, 3.698, 'N', NULL),
    (884853, 61802, '2025-12-15 08:24:00', 164.4, 3.698, 'N', NULL),
    (884859, 61540, '2025-12-15 09:09:09', 172.6, 3.698, 'N', NULL),
    (884862, 61962, '2025-12-15 12:28:44', 148.5, 3.698, 'N', NULL),
    (884871, 61952, '2025-12-16 07:38:24', 173.7, 3.698, 'N', NULL),
    (884879, 61904, '2025-12-16 12:07:07', 136.5, 3.398, 'N', NULL),
    (884886, 61576, '2025-12-17 07:50:38', 154.4, 4.398, 'N', NULL),
    (884889, 62378, '2025-12-18 09:15:30', 189.2, 3.698, 'N', NULL),
    (884895, 61691, '2025-12-18 11:13:56', 149.1, 3.698, 'N', NULL),
    (884904, 61163, '2025-12-20 13:34:07', 164.6, 3.698, 'N', NULL),
    (884907, 61228, '2025-12-22 07:42:47', 69.8, 3.398, 'N', NULL),
    (884916, 61296, '2025-12-22 16:18:00', 152.4, 3.698, 'N', NULL),
    (884924, 61193, '2025-12-23 10:27:17', 148.8, 3.698, 'N', NULL),
    (884933, 61356, '2025-12-24 15:52:56', 158.2, 3.698, 'N', NULL),
    (884939, 61772, '2025-12-25 09:40:26', 209.7, 3.398, 'N', NULL),
    (884947, 61848, '2025-12-25 11:55:45', 158.2, 3.698, 'N', NULL),
    (884952, 61399, '2025-12-25 14:50:19', 161.6, 3.698, 'N', NULL),
    (884955, 61889, '2025-12-27 14:38:48', 131.8, 3.398, 'N', NULL),
    (884960, 61401, '2025-12-29 09:31:21', 154.3, 3.698, 'N', NULL),
    (884961, 61784, '2025-12-29 12:47:55', 166.7, 3.698, 'N', NULL),
    (884965, 61839, '2025-12-29 13:38:34', 170.4, 3.698, 'N', NULL),
    (884972, 61153, '2025-12-31 15:06:32', 158.3, 3.698, 'N', NULL),
    (884974, 61337, '2026-01-01 08:46:24', 161.8, 3.720, 'N', NULL),
    (884980, 62279, '2026-01-01 14:48:56', 258.6, 3.720, 'Y', NULL),
    (884983, 62279, '2026-01-01 14:53:29', 158.6, 3.720, 'N', NULL),
    (884988, 61202, '2026-01-02 13:17:27', 167.5, 3.720, 'N', NULL),
    (884993, 62246, '2026-01-03 07:10:40', 167.6, 3.720, 'N', NULL),
    (884995, 62055, '2026-01-03 07:56:12', 155.9, 3.720, 'N', NULL),
    (885004, 61433, '2026-01-05 08:31:46', 165.6, 3.720, 'N', NULL),
    (885007, 62107, '2026-01-05 10:35:51', 178.4, 3.720, 'N', NULL),
    (885016, 62382, '2026-01-05 15:18:50', 206.0, 3.720, 'N', NULL),
    (885017, 61509, '2026-01-06 15:47:00', 168.2, 3.720, 'N', NULL),
    (885022, 62219, '2026-01-06 16:49:02', 154.6, 3.720, 'N', NULL),
    (885027, 62057, '2026-01-07 11:38:18', 159.2, 4.420, 'N', NULL),
    (885030, 61460, '2026-01-07 15:39:35', 153.6, 3.720, 'N', NULL),
    (885031, 61710, '2026-01-08 07:49:43', 169.0, 4.420, 'N', NULL),
    (885033, 61624, '2026-01-08 11:47:59', 161.1, 3.720, 'N', NULL),
    (885040, 62335, '2026-01-08 12:24:36', 151.5, 3.720, 'N', NULL),
    (885049, 61735, '2026-01-08 13:25:59', 69.0, 3.420, 'N', NULL),
    (885058, 61197, '2026-01-08 14:54:43', 164.3, 3.420, 'Y', NULL),
    (885063, 61197, '2026-01-08 14:57:35', 74.3, 3.420, 'N', NULL),
    (885069, 61634, '2026-01-09 11:14:25', 153.9, 4.420, 'N', NULL),
    (885072, 62115, '2026-01-12 13:21:51', 145.8, 3.720, 'N', NULL),
    (885078, 62287, '2026-01-13 09:19:08', 160.1, 3.720, 'N', NULL),
    (885086, 61685, '2026-01-13 09:43:44', 73.6, 3.420, 'N', NULL),
    (885089, 61463, '2026-01-13 16:32:12', 63.0, 3.420, 'N', NULL),
    (885091, 61326, '2026-01-14 11:55:53', 155.7, 3.720, 'N', NULL),
    (885097, 61296, '2026-01-15 12:48:10', 158.0, 3.720, 'N', NULL),
    (885102, 61656, '2026-01-16 10:47:17', 157.1, 4.420, 'N', NULL),
    (885109, 61825, '2026-01-16 11:05:41', 155.4, 3.720, 'N', NULL),
    (885115, 62057, '2026-01-16 11:38:18', -12.7, 4.420, 'N', 885027),
    (885116, 61990, '2026-01-16 15:24:39', 177.5, 4.420, 'N', NULL),
    (885120, 62171, '2026-01-16 16:08:37', 171.1, 3.720, 'N', NULL),
    (885127, 62373, '2026-01-17 10:04:32', 166.5, 3.720, 'N', NULL),
    (885136, 61540, '2026-01-17 14:16:58', 170.0, 3.720, 'N', NULL),
    (885144, 62135, '2026-01-17 15:51:21', 153.5, 4.420, 'N', NULL),
    (885150, 61962, '2026-01-19 08:44:44', 151.2, 3.720, 'N', NULL),
    (885158, 61342, '2026-01-19 09:04:07', 159.8, 4.420, 'N', NULL),
    (885159, 61265, '2026-01-19 12:15:44', 153.6, 4.420, 'N', NULL),
    (885165, 61740, '2026-01-19 14:02:54', 185.1, 3.420, 'N', NULL),
    (885168, 61193, '2026-01-19 14:09:58', 154.2, 3.720, 'N', NULL),
    (885177, 62029, '2026-01-19 14:32:37', 186.4, 3.720, 'N', NULL),
    (885182, 61598, '2026-01-19 14:41:13', 173.0, 3.720, 'N', NULL),
    (885187, 61938, '2026-01-20 07:25:29', 168.3, 3.720, 'N', NULL),
    (885193, 61356, '2026-01-20 09:00:03', 162.8, 3.720, 'N', NULL),
    (885195, 61802, '2026-01-20 15:01:36', 162.7, 3.720, 'N', NULL),
    (885200, 61691, '2026-01-22 13:49:42', 148.8, 3.720, 'N', NULL),
    (885208, 61839, '2026-01-27 09:56:20', 163.8, 3.720, 'N', NULL),
    (885211, 62181, '2026-01-27 10:12:56', 179.3, 3.420, 'N', NULL),
    (885217, 61153, '2026-01-28 09:58:31', 156.7, 3.720, 'N', NULL);
INSERT INTO fuelops.delivery_ticket
    (ticket_no, tank_id, delivered_at, gallons, price_per_gal, void_flag, ref_ticket_no)
VALUES
    (885218, 61784, '2026-01-28 13:21:36', 157.8, 3.720, 'N', NULL),
    (885223, 61473, '2026-01-31 16:13:55', 205.9, 3.420, 'N', NULL),
    (885232, 62301, '2026-02-02 07:40:15', 142.6, 3.442, 'N', NULL),
    (885237, 61576, '2026-02-02 07:57:23', 158.3, 4.442, 'N', NULL),
    (885246, 61848, '2026-02-02 08:36:36', 165.4, 3.742, 'N', NULL),
    (885248, 62055, '2026-02-02 09:43:51', 161.2, 3.742, 'N', NULL),
    (885253, 61399, '2026-02-02 14:31:58', 162.9, 3.742, 'N', NULL),
    (885262, 61509, '2026-02-03 09:15:07', 159.8, 3.742, 'N', NULL),
    (885271, 61735, '2026-02-03 12:19:12', 69.7, 3.442, 'N', NULL),
    (885277, 61460, '2026-02-03 13:30:49', 246.4, 3.742, 'Y', NULL),
    (885278, 61460, '2026-02-03 13:39:18', 156.4, 3.742, 'N', NULL),
    (885285, 62107, '2026-02-04 07:52:46', 156.6, 3.742, 'Y', NULL),
    (885291, 62107, '2026-02-04 08:01:08', 165.6, 3.742, 'N', NULL),
    (885300, 61433, '2026-02-04 10:24:02', 170.2, 3.742, 'N', NULL),
    (885303, 61163, '2026-02-06 09:56:42', 161.8, 3.742, 'N', NULL),
    (885312, 61952, '2026-02-06 10:30:35', 172.1, 3.742, 'N', NULL),
    (885317, 61401, '2026-02-07 14:27:40', 153.3, 3.742, 'N', NULL),
    (885324, 62335, '2026-02-09 08:02:50', 154.4, 3.742, 'N', NULL),
    (885327, 62279, '2026-02-09 11:58:43', 162.7, 3.742, 'N', NULL),
    (885328, 61228, '2026-02-09 12:19:04', 72.9, 3.442, 'N', NULL),
    (885333, 61296, '2026-02-09 14:57:15', 162.6, 3.742, 'N', NULL),
    (885334, 61197, '2026-02-12 14:11:31', 72.9, 3.442, 'N', NULL),
    (885340, 61193, '2026-02-13 13:51:09', 146.3, 3.742, 'N', NULL),
    (885341, 61326, '2026-02-13 13:59:11', 156.3, 3.742, 'N', NULL),
    (885342, 62378, '2026-02-13 14:38:41', 189.5, 3.742, 'N', NULL),
    (885348, 61202, '2026-02-13 16:18:31', 168.2, 3.742, 'N', NULL),
    (885355, 61772, '2026-02-14 15:47:36', 203.2, 3.442, 'N', NULL),
    (885362, 61356, '2026-02-17 08:59:22', 158.6, 3.742, 'N', NULL),
    (885366, 61540, '2026-02-17 10:08:47', 172.7, 3.742, 'N', NULL),
    (885371, 61825, '2026-02-18 09:43:36', 157.8, 3.742, 'N', NULL),
    (885377, 62219, '2026-02-18 16:14:31', 156.8, 3.742, 'N', NULL),
    (885379, 61685, '2026-02-19 09:16:33', 73.4, 3.442, 'N', NULL),
    (885387, 62246, '2026-02-20 08:45:31', 168.4, 3.742, 'N', NULL),
    (885394, 61463, '2026-02-21 16:24:46', 65.7, 3.442, 'N', NULL),
    (885402, 61624, '2026-02-23 10:31:45', 161.6, 3.742, 'N', NULL),
    (885408, 61962, '2026-02-23 11:24:37', 149.2, 3.742, 'N', NULL),
    (885416, 61634, '2026-02-24 07:04:56', 155.8, 4.442, 'N', NULL),
    (885422, 61337, '2026-02-24 11:44:40', 156.8, 3.742, 'N', NULL),
    (885430, 61802, '2026-02-26 11:43:14', 159.6, 3.742, 'N', NULL),
    (885431, 61691, '2026-02-26 13:52:13', 152.2, 3.742, 'N', NULL),
    (885439, 61839, '2026-02-27 13:11:36', 166.3, 3.742, 'N', NULL),
    (885448, 62373, '2026-02-27 13:32:30', 167.1, 3.742, 'N', NULL),
    (885454, 62057, '2026-02-27 14:15:39', 156.7, 4.442, 'N', NULL),
    (885458, 61598, '2026-02-27 15:21:32', 164.3, 3.742, 'N', NULL),
    (885461, 61153, '2026-02-28 07:00:55', 158.8, 3.742, 'N', NULL),
    (885466, 62115, '2026-02-28 07:35:39', 145.0, 3.742, 'N', NULL),
    (885474, 61784, '2026-02-28 07:49:23', 161.2, 3.742, 'N', NULL),
    (885476, 62287, '2026-02-28 10:46:26', 157.0, 3.742, 'N', NULL),
    (885479, 61153, '2026-03-02 07:00:55', 22.5, 3.742, 'N', 885461),
    (885484, 61656, '2026-03-02 13:18:38', 155.2, 4.414, 'N', NULL),
    (885488, 61938, '2026-03-02 16:29:43', 163.0, 3.714, 'N', NULL),
    (885489, 62135, '2026-03-03 14:23:49', 152.4, 4.414, 'N', NULL),
    (885491, 62171, '2026-03-04 15:00:32', 170.2, 3.714, 'N', NULL),
    (885497, 61735, '2026-03-04 15:50:19', 68.3, 3.414, 'N', NULL),
    (885505, 61509, '2026-03-06 12:52:50', 160.0, 3.714, 'N', NULL),
    (885512, 61460, '2026-03-07 16:50:17', 155.6, 3.714, 'N', NULL),
    (885517, 62382, '2026-03-09 08:58:32', 203.0, 3.714, 'N', NULL),
    (885525, 62055, '2026-03-09 11:14:32', 158.5, 3.714, 'N', NULL),
    (885529, 61296, '2026-03-09 11:24:15', 157.3, 3.714, 'N', NULL),
    (885534, 61889, '2026-03-10 08:55:06', 132.0, 3.414, 'N', NULL),
    (885542, 62107, '2026-03-10 16:02:16', 167.3, 3.714, 'N', NULL),
    (885551, 61433, '2026-03-12 12:44:37', 168.8, 3.714, 'N', NULL),
    (885552, 62055, '2026-03-14 11:14:32', 22.5, 3.714, 'N', 885525),
    (885561, 61904, '2026-03-14 12:00:37', 136.5, 3.414, 'N', NULL),
    (885564, 61710, '2026-03-16 08:37:33', 166.6, 4.414, 'N', NULL),
    (885568, 61193, '2026-03-16 09:28:25', 151.3, 3.714, 'N', NULL),
    (885572, 61399, '2026-03-18 12:44:33', 162.7, 3.714, 'N', NULL),
    (885577, 62335, '2026-03-18 14:44:17', 149.0, 3.714, 'N', NULL),
    (885581, 61848, '2026-03-20 12:18:20', 156.1, 3.714, 'N', NULL),
    (885585, 61326, '2026-03-21 15:27:42', 156.1, 3.714, 'N', NULL),
    (885587, 61356, '2026-03-23 15:19:28', 156.4, 3.714, 'Y', NULL),
    (885594, 61356, '2026-03-23 15:24:27', 165.4, 3.714, 'N', NULL),
    (885598, 61197, '2026-03-24 14:57:50', 72.3, 3.414, 'N', NULL),
    (885602, 61342, '2026-03-27 11:03:57', 157.1, 4.414, 'N', NULL),
    (885609, 62279, '2026-03-27 15:13:32', 155.4, 3.714, 'N', NULL),
    (885616, 61540, '2026-03-28 09:50:10', 170.8, 3.714, 'N', NULL),
    (885618, 61576, '2026-03-30 10:56:04', 159.0, 4.414, 'N', NULL),
    (885622, 61401, '2026-03-31 11:40:40', 150.6, 3.714, 'N', NULL),
    (885627, 61825, '2026-03-31 16:19:33', 155.2, 3.714, 'N', NULL),
    (885632, 61685, '2026-04-06 14:07:38', 73.4, 3.436, 'N', NULL),
    (885636, 61163, '2026-04-08 14:28:54', 158.7, 3.736, 'N', NULL),
    (885638, 61202, '2026-04-10 13:26:51', 170.8, 3.736, 'N', NULL),
    (885641, 61839, '2026-04-11 07:20:05', 163.1, 3.736, 'N', NULL),
    (885649, 62181, '2026-04-11 08:09:49', 175.5, 3.436, 'N', NULL),
    (885650, 61962, '2026-04-11 10:10:54', 152.2, 3.736, 'N', NULL),
    (885653, 61952, '2026-04-11 10:13:27', 170.1, 3.736, 'N', NULL),
    (885655, 61377, '2026-04-13 09:29:00', 134.9, 3.436, 'N', NULL),
    (885658, 61228, '2026-04-13 11:50:05', 69.9, 3.436, 'N', NULL),
    (885660, 61735, '2026-04-13 13:16:18', 68.9, 3.436, 'N', NULL),
    (885666, 61153, '2026-04-14 08:50:21', 159.9, 3.736, 'N', NULL),
    (885669, 61784, '2026-04-14 15:54:10', 163.1, 3.736, 'N', NULL),
    (885675, 61509, '2026-04-15 12:51:49', 161.9, 3.736, 'N', NULL),
    (885676, 61463, '2026-04-16 09:33:08', 64.4, 3.436, 'N', NULL),
    (885684, 61691, '2026-04-17 10:17:46', 151.2, 3.736, 'N', NULL),
    (885691, 61296, '2026-04-17 15:38:18', 156.5, 3.736, 'N', NULL),
    (885693, 62301, '2026-04-18 15:56:06', 142.3, 3.436, 'N', NULL),
    (885701, 62219, '2026-04-20 07:53:30', 157.8, 3.736, 'N', NULL),
    (885703, 61772, '2026-04-21 12:58:37', 204.5, 3.436, 'N', NULL),
    (885709, 61460, '2026-04-21 12:59:11', 157.2, 3.736, 'N', NULL),
    (885710, 61802, '2026-04-21 13:45:27', 162.3, 3.736, 'N', NULL);
INSERT INTO fuelops.delivery_ticket
    (ticket_no, tank_id, delivered_at, gallons, price_per_gal, void_flag, ref_ticket_no)
VALUES
    (885718, 61265, '2026-04-21 15:45:11', 152.7, 4.436, 'N', NULL),
    (885722, 61598, '2026-04-23 11:55:17', 165.3, 3.736, 'N', NULL),
    (885728, 61473, '2026-04-23 15:56:04', 199.7, 3.436, 'N', NULL),
    (885732, 62055, '2026-04-27 09:46:16', 153.2, 3.736, 'N', NULL),
    (885741, 62107, '2026-04-28 15:29:16', 166.9, 3.736, 'N', NULL),
    (885749, 61624, '2026-04-29 16:04:54', 161.3, 3.736, 'N', NULL),
    (885757, 61193, '2026-04-29 16:29:39', 147.7, 3.736, 'N', NULL),
    (885763, 62246, '2026-04-30 15:19:48', 167.7, 3.736, 'N', NULL),
    (885769, 62029, '2026-04-30 16:36:09', 187.6, 3.736, 'N', NULL),
    (885778, 61938, '2026-05-02 14:15:19', 164.0, 3.758, 'N', NULL),
    (885785, 61433, '2026-05-07 14:32:58', 163.0, 3.758, 'N', NULL),
    (885793, 62373, '2026-05-08 11:28:21', 165.7, 3.758, 'N', NULL),
    (885801, 62378, '2026-05-09 10:42:23', 189.8, 3.758, 'N', NULL),
    (885805, 61634, '2026-05-18 07:05:02', 152.8, 4.458, 'N', NULL),
    (885810, 61197, '2026-05-19 10:38:59', 74.1, 3.458, 'N', NULL),
    (885811, 61356, '2026-05-21 14:29:26', 156.7, 3.758, 'N', NULL),
    (885816, 62335, '2026-05-25 07:58:12', 146.3, 3.758, 'N', NULL),
    (885818, 62287, '2026-05-27 08:46:35', 159.0, 3.758, 'N', NULL),
    (885823, 62171, '2026-05-28 07:09:47', 168.5, 3.758, 'N', NULL),
    (885828, 61656, '2026-05-29 10:32:53', 153.5, 4.458, 'N', NULL),
    (885835, 62135, '2026-05-30 15:44:24', 152.0, 4.458, 'N', NULL),
    (885836, 62181, '2026-05-31 13:52:08', 148.6, 3.458, 'N', NULL),
    (885843, 61326, '2026-06-01 11:49:48', 154.0, 3.780, 'N', NULL),
    (885845, 62115, '2026-06-02 15:49:36', 146.5, 3.780, 'N', NULL);

-- degree_day: 51 rows
INSERT INTO fuelops.degree_day
    (station_code, month_start, normal_hdd, actual_hdd)
VALUES
    ('KBGR', '2025-01-01', 1395, 1450),
    ('KBGR', '2025-02-01', 1190, 1252),
    ('KBGR', '2025-03-01', 1025, 974),
    ('KBGR', '2025-04-01', 625, 608),
    ('KBGR', '2025-05-01', 305, 328),
    ('KBGR', '2025-06-01', 60, 54),
    ('KBGR', '2025-07-01', 9, 7),
    ('KBGR', '2025-08-01', 21, 23),
    ('KBGR', '2025-09-01', 168, 160),
    ('KBGR', '2025-10-01', 505, 487),
    ('KBGR', '2025-11-01', 815, 882),
    ('KBGR', '2025-12-01', 1185, 1287),
    ('KBGR', '2026-01-01', 1395, 1519),
    ('KBGR', '2026-02-01', 1190, 1221),
    ('KBGR', '2026-03-01', 1025, 1034),
    ('KBGR', '2026-04-01', 625, 650),
    ('KBGR', '2026-05-01', 305, 289),
    ('DFXM', '2025-01-01', 1490, 1508),
    ('DFXM', '2025-02-01', 1280, 1312),
    ('DFXM', '2025-03-01', 1105, 1016),
    ('DFXM', '2025-04-01', 690, 665),
    ('DFXM', '2025-05-01', 345, 359),
    ('DFXM', '2025-06-01', 85, 76),
    ('DFXM', '2025-07-01', 18, 14),
    ('DFXM', '2025-08-01', 38, 41),
    ('DFXM', '2025-09-01', 215, 203),
    ('DFXM', '2025-10-01', 570, 541),
    ('DFXM', '2025-11-01', 890, 945),
    ('DFXM', '2025-12-01', 1285, 1366),
    ('DFXM', '2026-01-01', 1490, 1598),
    ('DFXM', '2026-02-01', 1280, 1300),
    ('DFXM', '2026-03-01', 1105, 1111),
    ('DFXM', '2026-04-01', 690, 724),
    ('DFXM', '2026-05-01', 345, 324),
    ('KMLT', '2025-01-01', 1560, 1522),
    ('KMLT', '2025-02-01', 1345, 1356),
    ('KMLT', '2025-03-01', 1160, 1046),
    ('KMLT', '2025-04-01', 735, 680),
    ('KMLT', '2025-05-01', 375, 375),
    ('KMLT', '2025-06-01', 98, 85),
    ('KMLT', '2025-07-01', 24, 18),
    ('KMLT', '2025-08-01', 47, 49),
    ('KMLT', '2025-09-01', 241, 221),
    ('KMLT', '2025-10-01', 612, 572),
    ('KMLT', '2025-11-01', 945, 955),
    ('KMLT', '2025-12-01', 1352, 1407),
    ('KMLT', '2026-01-01', 1560, 1615),
    ('KMLT', '2026-02-01', 1345, 1351),
    ('KMLT', '2026-03-01', 1160, 1116),
    ('KMLT', '2026-04-01', 735, 729),
    ('KMLT', '2026-05-01', 375, 342);

-- service_plan: 32 rows
INSERT INTO fuelops.service_plan
    (service_plan_id, customer_id, plan_code, annual_fee, bill_to, status)
VALUES
    (3310, 20513, 'OILBAS', 189.95, 'B', 'A'),
    (3327, 20621, 'OILPRE', 279.95, 'B', 'A'),
    (3339, 20766, 'OILPRE', 279.95, 'B', 'A'),
    (3368, 20774, 'LPSAF', 94.50, 'B', 'A'),
    (3389, 20888, 'LPSAF', 94.50, 'B', 'A'),
    (3411, 20933, 'OILBAS', 189.95, 'B', 'A'),
    (3433, 21047, 'OILPRE', 279.95, 'B', 'A'),
    (3450, 21413, 'OILPRE', 279.95, 'B', 'A'),
    (3477, 21646, 'OILPRE', 279.95, 'B', 'A'),
    (3483, 21763, 'LPSAF', 94.50, 'B', 'A'),
    (3490, 21782, 'LPSAF', 94.50, 'B', 'A'),
    (3504, 22028, 'OILBAS', 189.95, 'B', 'A'),
    (3523, 22168, 'OILPRE', 279.95, 'B', 'A'),
    (3552, 22382, 'OILBAS', 189.95, 'B', 'A'),
    (3575, 22489, 'OILBAS', 189.95, 'B', 'A'),
    (3580, 22780, 'OILPRE', 279.95, 'B', 'A'),
    (3588, 22921, 'OILBAS', 189.95, 'B', 'A'),
    (3602, 22967, 'LPSAF', 94.50, 'B', 'A'),
    (3629, 23017, 'LPSAF', 94.50, 'B', 'A'),
    (3651, 23150, 'LPSAF', 94.50, 'B', 'A'),
    (3662, 23511, 'OILPRE', 279.95, 'B', 'A'),
    (3683, 23530, 'OILBAS', 189.95, 'B', 'A'),
    (3689, 23637, 'OILPRE', 279.95, 'B', 'A'),
    (3691, 23637, 'LPSAF', 94.50, 'B', 'A'),
    (3720, 23759, 'LPSAF', 94.50, 'B', 'A'),
    (3730, 23907, 'OILBAS', 189.95, 'B', 'A'),
    (3732, 24115, 'OILBAS', 189.95, 'B', 'A'),
    (3755, 24489, 'OILBAS', 189.95, 'B', 'A'),
    (3779, 24931, 'OILPRE', 279.95, 'I', 'A'),
    (3782, 24931, 'OILBAS', 189.95, 'B', 'X'),
    (3786, 25197, 'OILBAS', 189.95, 'B', 'A'),
    (3815, 25250, 'OILBAS', 189.95, 'B', 'A');

-- ar_month_end: 89 rows
INSERT INTO fuelops.ar_month_end
    (customer_id, period_end, balance)
VALUES
    (20621, '2026-04-30', 232.89),
    (20861, '2026-04-30', -6.27),
    (21009, '2026-04-30', -215.28),
    (21067, '2026-04-30', 227.35),
    (21212, '2026-04-30', 443.95),
    (21291, '2026-04-30', 242.22),
    (21518, '2026-04-30', 141.43),
    (21763, '2026-04-30', -306.45),
    (21883, '2026-04-30', 498.64),
    (22168, '2026-04-30', -7.33),
    (22247, '2026-04-30', -312.76),
    (22382, '2026-04-30', -14.43),
    (22489, '2026-04-30', -214.09),
    (22921, '2026-04-30', -272.27),
    (22967, '2026-04-30', -6.48),
    (23150, '2026-04-30', -193.51),
    (23307, '2026-04-30', 183.04),
    (23430, '2026-04-30', -16.52),
    (23637, '2026-04-30', -308.52),
    (23759, '2026-04-30', 199.86),
    (23907, '2026-04-30', 151.15),
    (24242, '2026-04-30', 36.55),
    (24489, '2026-04-30', 1024.59),
    (24552, '2026-04-30', 647.62),
    (24596, '2026-04-30', -717.07),
    (24632, '2026-04-30', -114.12),
    (24702, '2026-04-30', 535.26),
    (24731, '2026-04-30', -646.32),
    (24876, '2026-04-30', 117.11),
    (24931, '2026-04-30', -136.87),
    (25057, '2026-04-30', 128.83),
    (25197, '2026-04-30', -432.90),
    (25250, '2026-04-30', 271.80),
    (25384, '2026-04-30', 131.47),
    (25545, '2026-04-30', 1495.41),
    (25667, '2026-04-30', -392.58),
    (25781, '2026-04-30', 220.16),
    (25864, '2026-04-30', 98.19),
    (20621, '2026-05-31', 160.07),
    (20766, '2026-05-31', 77.64),
    (20861, '2026-05-31', -86.36),
    (20933, '2026-05-31', -277.92),
    (21009, '2026-05-31', -317.47),
    (21047, '2026-05-31', 235.35),
    (21067, '2026-05-31', 69.27),
    (21212, '2026-05-31', 301.04),
    (21291, '2026-05-31', 229.61),
    (21300, '2026-05-31', 78.29),
    (21518, '2026-05-31', 110.33),
    (21646, '2026-05-31', -311.75),
    (21763, '2026-05-31', -178.08),
    (21782, '2026-05-31', -191.4),
    (21883, '2026-05-31', 357.22),
    (22168, '2026-05-31', 118.38),
    (22247, '2026-05-31', -200.1),
    (22382, '2026-05-31', -34.4),
    (22489, '2026-05-31', -163.68),
    (22624, '2026-05-31', 293.18),
    (22780, '2026-05-31', 192.32),
    (22921, '2026-05-31', -167.67),
    (22967, '2026-05-31', 80.76),
    (23150, '2026-05-31', -189.0),
    (23307, '2026-05-31', 122.6),
    (23430, '2026-05-31', -55.25),
    (23511, '2026-05-31', 153.83),
    (23530, '2026-05-31', 118.79),
    (23637, '2026-05-31', -212.4),
    (23759, '2026-05-31', 64.15),
    (23907, '2026-05-31', 118.02),
    (23995, '2026-05-31', -88.75),
    (24115, '2026-05-31', 48.6),
    (24242, '2026-05-31', -61.2),
    (24489, '2026-05-31', 1184.37),
    (24552, '2026-05-31', 803.1),
    (24596, '2026-05-31', -611.9),
    (24632, '2026-05-31', -22.1),
    (24702, '2026-05-31', 402.66),
    (24731, '2026-05-31', -515.08),
    (24876, '2026-05-31', 12.75),
    (24931, '2026-05-31', -140.33),
    (25057, '2026-05-31', 91.2),
    (25197, '2026-05-31', -348.09),
    (25250, '2026-05-31', 361.75),
    (25384, '2026-05-31', 55.18),
    (25464, '2026-05-31', -30.11),
    (25545, '2026-05-31', 1466.02),
    (25667, '2026-05-31', -340.0),
    (25781, '2026-05-31', 103.79),
    (25864, '2026-05-31', 127.92);

-- budget_plan: 98 rows
INSERT INTO fuelops.budget_plan
    (plan_year, customer_id, monthly_payment, num_payments, status)
VALUES
    (2024, 20621, 182, 12, 'A'),
    (2024, 20774, 143, 12, 'A'),
    (2024, 20861, 201, 12, 'A'),
    (2024, 20888, 73, 12, 'A'),
    (2024, 21009, 329, 12, 'A'),
    (2024, 21047, 244, 12, 'A'),
    (2024, 21067, 150, 12, 'A'),
    (2024, 21212, 135, 12, 'A'),
    (2024, 21291, 285, 12, 'A'),
    (2024, 21300, 64, 12, 'A'),
    (2024, 21413, 215, 12, 'A'),
    (2024, 21518, 182, 12, 'A'),
    (2024, 21539, 292, 12, 'A'),
    (2024, 21883, 287, 12, 'A'),
    (2024, 22028, 180, 12, 'A'),
    (2024, 22382, 181, 12, 'A'),
    (2024, 22624, 105, 12, 'A'),
    (2024, 22780, 213, 12, 'A'),
    (2024, 22921, 184, 12, 'A'),
    (2024, 22967, 140, 12, 'A'),
    (2024, 23150, 254, 12, 'A'),
    (2024, 23307, 342, 12, 'A'),
    (2024, 23430, 200, 12, 'A'),
    (2024, 23637, 265, 12, 'A'),
    (2024, 23759, 182, 12, 'A'),
    (2024, 23907, 258, 12, 'A'),
    (2024, 24115, 270, 12, 'A'),
    (2024, 24242, 111, 12, 'A'),
    (2024, 24489, 272, 12, 'A'),
    (2024, 24596, 46, 12, 'A'),
    (2024, 24632, 37, 12, 'A'),
    (2024, 24702, 187, 12, 'A'),
    (2024, 24731, 254, 12, 'A'),
    (2024, 24876, 229, 12, 'A'),
    (2024, 25057, 136, 12, 'A'),
    (2024, 25384, 204, 12, 'A'),
    (2024, 25433, 196, 12, 'A'),
    (2024, 25464, 130, 12, 'A'),
    (2024, 25667, 215, 12, 'A'),
    (2025, 20513, 261, 12, 'A'),
    (2025, 20621, 184, 12, 'A'),
    (2025, 20766, 271, 12, 'A'),
    (2025, 20774, 146, 12, 'A'),
    (2025, 20861, 197, 12, 'A'),
    (2025, 20888, 76, 12, 'A'),

… (the rest is in the original file)
```

## 04\_Budget\_Plan\_Rules\_2026-27.pdf

[Open the file](inputs/04_Budget_Plan_Rules_2026-27.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Sebec Valley Oil & Propane Co. - Budget Plan Rules 2026-27
Page 1
Budget Plan Rules, 2026-27 Season
Sebec Valley Oil & Propane Co.  |  Approved 21 May 2026  |  Replaces the rules dated 2 June 2023
These rules set the monthly budget payment for renewing budget customers at all three branches. New
enrollments are quoted separately by the branch and are not covered here.
1. Who is recalculated
1.1  Every active customer whose 2025-26 budget plan is still active. Cancelled plans and plans dropped for
non-payment do not renew.
1.2  The budget covers automatic-delivery tanks that are in service. Will-call tanks and removed tanks, and
the gallons delivered to them, are left out.
2. Gallons
2.1  The usage year is 1 June 2025 through 31 May 2026, both days included. Voided tickets are ignored.
Correction tickets count, on their own date.
2.2  Gallons for each tank are adjusted to a normal winter. The weather factor for a branch is the normal
degree days for the usage year divided by the actual degree days for the usage year, at the branch's
weather station, rounded to four decimals. The factor applies only to the share of the tank's use that is
driven by weather; the base load is not adjusted. The result for each tank is rounded to a tenth of a
gallon.
2.3  A tank put in service after 1 June 2025 does not have a full year of history. Use the estimated annual
gallons on the tank record as they stand, with no weather adjustment. Do the same for a tank with no
gallons delivered in the usage year.
3. Fuel cost
3.1  Add the customer's tanks together by product, then price each product at the 2026-27 budget price.
Product
Annual gallons of that product
Budget price per gallon
No. 2 heating oil
All
$3.799
Kerosene (K-1)
All
$4.599
Propane
Under 250
$4.199
Propane
250 to under 600
$3.499
Propane
600 and over
$3.099
3.2  The propane price for the customer's total applies to all of the gallons, not only those above the break.
3.3  Customers who bought price protection for 2026-27 pay the cap price on gallons up to the contract
amount and the budget price on the rest. If the budget price is lower than the cap, they pay the budget
price throughout.
3.4  The cost of each product is rounded to the cent.
4. Projected total and payment
4.1  Projected total = fuel cost + service plan fees + account balance on 31 May 2026.
4.2  Service plan fees are the annual fees of the customer's active service plans that are billed to the budget.
Plans invoiced separately are not included.
4.3  A balance the customer owes is added. A credit is subtracted.
4.4  The season has 11 payments, July 2026 through May 2027, due on the 15th. June is now the settlement
month. (Prior seasons had 12.)

--- page 2 of 2 ---
Sebec Valley Oil & Propane Co. - Budget Plan Rules 2026-27
Page 2
4.5  The payment is the projected total divided by the number of payments, rounded up to the next $5. An
amount already on a multiple of $5 stays there. The minimum payment is $50.
4.6  If the projected total is zero or a credit, the payment is $0.
5. Comparison with the current season
5.1  Because the number of payments has changed, compare the season amounts and not the monthly ones:
new payment times its number of payments, against current payment times its number of payments.
Show the change as a percent of the current season amount, to one decimal.
6. Branch review
6.1  A review is held for the branch manager for any of the reasons below. Where more than one applies,
show the first in this order. All others are pending and go out with the June letters unless the branch
objects.
Code
Reason
NOT
No automatic-delivery tank in service. Gallons, fuel cost and payment are zero; service plan fees,
balance and projected total are still shown.
CRD
Projected total is zero or a credit.
BAL
Customer owes more than $750.00 on 31 May 2026.
CHG
Season amount is up or down by more than 25.0 percent.
EST
Any tank figured on estimated gallons.
6.2  Once a branch has approved a review, the figures have been given to the customer. An approved review
is never recalculated, changed or removed.
7. Example
Oil tank with a full year of history, 812.4 gallons delivered, base load 20 percent, weather factor 0.9500.
Price protection of 600 gallons at $3.599. One service plan on the budget at $219.95. Credit balance of
$145.20. Current plan 12 payments of $240.
Step
Working
Result
Adjusted gallons
812.4 x (0.20 + 0.80 x 0.9500)
779.9
Fuel cost
600.0 x 3.599 + 179.9 x 3.799
$2,842.84
Projected total
2,842.84 + 219.95 - 145.20
$2,917.59
Payment
2,917.59 / 11 = 265.24, up to the next $5
$270.00
Change
(270 x 11 - 240 x 12) / (240 x 12)
+3.1%
Review
No hold reason applies
Pending
Approved: Patricia Perkins, Vice President, Customer Operations, 21 May 2026
Copies: Jeffrey Morrison (Bangor), Kimberly Roberts (Dover-Foxcroft), Clyde Harrison (Millinocket),
Kavita Li, Richard Berry
```

## 05\_Budget\_Review\_interface\_note.docx

[Open the file](inputs/05_Budget_Review_interface_note.docx) · Word document, 38 KB

#### Budget Review screen: interface to budget_plan_recalc

CR-2026-041 \| Richard Berry, Applications Manager \| 5 June 2026

##### How it is called

The screen, the account view and the nightly job all call the one function. Arguments are passed by position.

> -- branch or company run (screen)  
> SELECT \* FROM fuelops.budget_plan_recalc(2026, 'DFX', 'kroberts');  
>   
> -- nightly job, not being changed  
> SELECT count(\*) FROM fuelops.budget_plan_recalc(2026, NULL, 'nightly');  
>   
> -- one account, figures only (new)  
> SELECT \* FROM fuelops.budget_plan_recalc(2026, NULL, 'jmorrison', 20513, true);

##### Arguments

| **\#** | **Name**       | **Type** | **Notes**                                                                                 |
|--------|----------------|----------|-------------------------------------------------------------------------------------------|
| 1      | p_plan_year    | integer  | Year the season opens. 2026 for 2026-27.                                                  |
| 2      | p_branch_code  | text     | NULL for all branches.                                                                    |
| 3      | p_user_id      | text     | Goes to calc_by.                                                                          |
| 4      | p_customer_id  | integer  | New. NULL or left off for everyone in the branch. With a branch as well, both must match. |
| 5      | p_preview_only | boolean  | New. True returns the figures and writes nothing. False or left off saves them.           |

##### Columns returned

The screen reads columns by position, so 1 to 10 stay exactly as they are and the new ones follow. Money to two decimals, gallons and percent to one. Order by branch code, then account number.

| **\#** | **Column**       | **Notes**                           |
|--------|------------------|-------------------------------------|
| 1      | account_no       |                                     |
| 2      | cust_name        |                                     |
| 3      | branch_code      |                                     |
| 4      | est_gallons      | All products together               |
| 5      | fuel_cost        |                                     |
| 6      | opening_balance  | Positive when the customer owes us  |
| 7      | new_payment      |                                     |
| 8      | current_payment  | Monthly payment on the 2025-26 plan |
| 9      | pct_change       |                                     |
| 10     | review_status    | P pending, H hold, A approved       |
| 11     | service_plan_amt | New. Zero when there is none        |
| 12     | projected_total  | New                                 |
| 13     | num_payments     | New. Payments in the new season     |
| 14     | reason_code      | New. NULL unless the status is H    |

##### What is saved

- One row in budget_review for each customer in the run. The run can be repeated as often as a branch likes. Each time, rows that are not approved are replaced with fresh figures.

- Approved rows are left alone and come back in the list as they were saved, both in a normal run and in a preview.

- If a customer no longer qualifies (plan cancelled since the last run, for example), an unapproved row left from before is removed. This applies only to customers within the branch or account being run.

- Branches can key a review by hand before the run. There are four in the test copy, two of them approved.

- An account number that is not up for renewal returns no rows. It is not an error.

##### Errors

The screen shows the message text to the user as it stands. Nothing is saved when an error is raised.

| **SQLSTATE** | **Raise when**                                                                            |
|--------------|-------------------------------------------------------------------------------------------|
| SV001        | There is no budget_season row for the plan year                                           |
| SV002        | The branch code does not exist                                                            |
| SV003        | A month of degree days is missing from the usage year for a weather station the run needs |
| SV004        | There is no budget price for a product the run needs                                      |

##### Season settings

The 2026 rows in budget_season, budget_price and price_protection have been loaded and checked against the approved rules. We will load next season's rows ourselves and expect the function to follow them without a code change.

##### Run time

Production has 9,412 active budget accounts. The full run took 38 minutes last June and the screen timed out for Bangor. The screen gives up after 60 seconds.

## 06\_SVO-IT-07\_Database\_Change\_Standard.pdf

[Open the file](inputs/06_SVO-IT-07_Database_Change_Standard.pdf) · PDF, 3 KB

```
SVO-IT-07 rev. 4
Page 1
Database Change Standard
SVO-IT-07, revision 4, January 2026  |  Owner: Richard Berry, Applications Manager
Applies to all functions, procedures and views in the FuelOps database, whoever writes them.
Scripts
1  One script per change request, named with the request number and the object, for example
CR-2025-017_ticket_post.sql. It is run with psql, with ON_ERROR_STOP set.
2  The script runs in a single transaction and can be run a second time without error.
3  Only one version of a function may exist after the script has run. Remove the old signature when the
arguments or the returned columns change.
4  The script touches only the objects named in the change request.
Security
5  Functions are owned by fuelops_owner. Functions that write for the application are SECURITY
DEFINER with a fixed search_path.
6  No execute right for PUBLIC. Grant execute to the roles that held it before the change. The application
roles have no rights on the tables and none are to be added.
Code
7  Keep the header block and its history. Add a line with the date, your name and the request number. The
current version stays in the archive, so do not leave old code commented out.
8  Arguments start with p_ and variables with v_.
9  Money, gallons and percentages are numeric. No floating point.
10  Prices, dates, limits and counts that change by season are read from tables. They are not written into the
code.
11  Work on sets of rows. No row-by-row loops where a set statement will do the job.
12  List the columns in every INSERT and in every result that goes to an application.
13  Write conditions on large tables so that the existing indexes can be used. delivery_ticket holds about 4.1
million rows in production.
14  Errors meant for a user are raised with an SQLSTATE from the SV range and a message a branch clerk
can read.
15  Comment the reason for a step where the code does not make it plain.
```
