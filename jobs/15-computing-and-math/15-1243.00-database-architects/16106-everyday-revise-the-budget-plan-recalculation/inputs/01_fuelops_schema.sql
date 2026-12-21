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
