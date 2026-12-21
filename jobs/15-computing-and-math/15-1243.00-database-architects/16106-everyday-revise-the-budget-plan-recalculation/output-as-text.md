# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2026-041\_budget\_plan\_recalc.sql

[Open the file](output/CR-2026-041_budget_plan_recalc.sql) · SQL code, 21 KB

```
-- =====================================================================
-- Script   : CR-2026-041_budget_plan_recalc.sql
-- Change   : CR-2026-041, budget plan recalculation for 2026-27
-- Database : FuelOps, PostgreSQL 16
-- Run with : psql -v ON_ERROR_STOP=1 -d <database> -f CR-2026-041_budget_plan_recalc.sql
--            as a superuser or a member of fuelops_owner
--
-- Replaces fuelops.budget_plan_recalc and nothing else. It does not run
-- the function. One transaction; safe to run again.
--
-- To back out: drop the five-argument function first, then run the
-- archived version. If both exist, three-argument calls fail as ambiguous.
--     DROP FUNCTION fuelops.budget_plan_recalc(integer, text, text, integer, boolean);
-- =====================================================================
\set ON_ERROR_STOP on

BEGIN;

-- The arguments and the returned columns both change, so the old version
-- has to be dropped. CREATE OR REPLACE would leave it beside the new one.
DROP FUNCTION IF EXISTS fuelops.budget_plan_recalc(integer, text, text);

-- =====================================================================
-- Function : fuelops.budget_plan_recalc
-- Purpose  : Annual recalculation of budget plan payments. Fills
--            fuelops.budget_review and returns the list to the
--            Budget Review screen. Approved reviews are never changed.
-- Called by: Budget Review screen (role fuelops_app)
--            nightly job BUDGET_RECALC, June only (role fuelops_batch)
--
-- Arguments
--   p_plan_year     year the season opens, 2026 for 2026-27
--   p_branch_code   NULL for all branches
--   p_user_id       saved in calc_by
--   p_customer_id   NULL or left off for everyone in the branch
--   p_preview_only  true returns the figures and writes nothing
--
-- Errors (nothing is saved)
--   SV001  no budget_season row for the plan year
--   SV002  branch code does not exist
--   SV003  degree days missing for a weather station the run needs
--   SV004  no budget price for a product the run needs
--
-- Rules    : Budget Plan Rules, approved 21 May 2026. Rule numbers are
--            given in the comments below. Prices, dates, limits and the
--            number of payments come from budget_season, budget_price and
--            price_protection.
--
-- History
--   2019-05-28  B. Phillips   Original
--   2021-06-03  B. Phillips   Kerosene added
--   2023-06-06  B. Phillips   New prices; hold at 15 percent
--   2024-06-10  R. Berry      New prices
--   2025-06-09  R. Berry      New prices
--   2026-06-12  Norumbega     CR-2026-041: 2026-27 rules; season settings
--                             read from tables; approved reviews kept;
--                             single account and preview options; set-based
-- =====================================================================

CREATE OR REPLACE FUNCTION fuelops.budget_plan_recalc(
    p_plan_year     integer,
    p_branch_code   text,
    p_user_id       text,
    p_customer_id   integer DEFAULT NULL,
    p_preview_only  boolean DEFAULT false
)
RETURNS TABLE (
    account_no       varchar,
    cust_name        varchar,
    branch_code      char(3),
    est_gallons      numeric,
    fuel_cost        numeric,
    opening_balance  numeric,
    new_payment      numeric,
    current_payment  numeric,
    pct_change       numeric,
    review_status    char(1),
    service_plan_amt numeric,
    projected_total  numeric,
    num_payments     smallint,
    reason_code      char(3)
)
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = fuelops, pg_temp
-- One call may be for a single account and the next for the whole company.
-- Plan each call for its own arguments: the shared plan PostgreSQL would
-- switch to after five calls on a connection is many times slower on a full run.
SET plan_cache_mode = force_custom_plan
AS $$
#variable_conflict use_column
DECLARE
    v_season      budget_season%ROWTYPE;
    v_preview     boolean := COALESCE(p_preview_only, false);
    v_first_month date;
    v_months      integer;
    v_reviews     jsonb;
    v_stations    text[];
    v_products    text[];
    v_missing     text;
BEGIN
    SELECT s.*
      INTO v_season
      FROM budget_season s
     WHERE s.plan_year = p_plan_year;

    IF NOT FOUND THEN
        RAISE EXCEPTION USING
            ERRCODE = 'SV001',
            MESSAGE = format('The budget season settings for plan year %s have not been loaded. Nothing was saved.',
                             COALESCE(p_plan_year::text, '(blank)'));
    END IF;

    IF p_branch_code IS NOT NULL
       AND NOT EXISTS (SELECT 1 FROM branch b WHERE b.branch_code = p_branch_code)
    THEN
        RAISE EXCEPTION USING
            ERRCODE = 'SV002',
            MESSAGE = format('There is no branch with the code "%s". Nothing was saved.', p_branch_code);
    END IF;

    v_first_month := date_trunc('month', v_season.usage_start)::date;

    SELECT count(*)
      INTO v_months
      FROM generate_series(v_first_month::timestamp, v_season.usage_end::timestamp, interval '1 month');

    -- Work out every review in the run in one statement. The result is held
    -- in a variable so that a preview and a saved run use the same figures
    -- and a preview has nothing to write. A missing weather factor or price
    -- is collected here and raised below, before anything is saved, so only
    -- stations and products this run really uses can stop it.
    WITH renewing AS (
        -- Rule 1.1. Approved reviews are final (6.2), so they are left out here.
        SELECT cu.customer_id,
               br.station_code,
               bp.monthly_payment,
               bp.monthly_payment * bp.num_payments AS current_season
          FROM budget_plan bp
          JOIN customer cu ON cu.customer_id = bp.customer_id
          JOIN branch br   ON br.branch_code = cu.branch_code
         WHERE bp.plan_year = p_plan_year - 1
           AND bp.status = 'A'
           AND cu.status = 'A'
           AND (p_branch_code IS NULL OR cu.branch_code = p_branch_code)
           AND (p_customer_id IS NULL OR cu.customer_id = p_customer_id)
           AND NOT EXISTS (SELECT 1
                             FROM budget_review a
                            WHERE a.plan_year = p_plan_year
                              AND a.customer_id = cu.customer_id
                              AND a.review_status = 'A')
    ),
    weather AS (
        -- Rule 2.2. A station with a month missing gets no factor at all.
        SELECT dd.station_code,
               ROUND(SUM(dd.normal_hdd)::numeric / SUM(dd.actual_hdd), 4) AS factor
          FROM degree_day dd
         WHERE dd.month_start BETWEEN v_first_month AND v_season.usage_end
         GROUP BY dd.station_code
        HAVING COUNT(*) = v_months
    ),
    tank_history AS (
        -- Rules 1.2, 2.1 and 2.3. delivered_at carries a time, so the upper
        -- limit is the start of the day after the usage year. The column is
        -- left bare and the join is LATERAL so that each tank is read through
        -- ix_ticket_tank_date.
        SELECT rn.customer_id,
               rn.station_code,
               tk.product_code,
               tk.base_load_pct,
               tk.est_annual_gal,
               dl.gallons AS delivered_gal,
               (tk.in_service_date > v_season.usage_start OR dl.gallons <= 0) AS is_estimated
          FROM renewing rn
          JOIN tank tk ON tk.customer_id = rn.customer_id
                      AND tk.delivery_type = 'A'
                      AND tk.status = 'A'
         CROSS JOIN LATERAL (
               SELECT COALESCE(SUM(dt.gallons), 0) AS gallons
                 FROM delivery_ticket dt
                WHERE dt.tank_id = tk.tank_id
                  AND dt.void_flag = 'N'
                  AND dt.delivered_at >= v_season.usage_start::timestamp
                  AND dt.delivered_at <  (v_season.usage_end + 1)::timestamp
               ) dl
    ),
    tank_gallons AS (
        -- Rule 2.2: only the share of use above the base load follows the weather.
        SELECT th.customer_id,
               th.product_code,
               th.is_estimated,
               CASE WHEN th.is_estimated THEN th.est_annual_gal
                    ELSE ROUND(th.delivered_gal
                               * (th.base_load_pct + (100 - th.base_load_pct) * w.factor) * 0.01, 1)
               END AS gallons,
               CASE WHEN NOT th.is_estimated AND w.factor IS NULL THEN th.station_code
               END AS station_missing
          FROM tank_history th
          LEFT JOIN weather w ON w.station_code = th.station_code
    ),
    product_gallons AS (
        -- Rule 3.1: the price tier goes by the customer's total, not by tank.
        SELECT tg.customer_id,
               tg.product_code,
               SUM(tg.gallons)         AS gallons,
               BOOL_OR(tg.is_estimated) AS is_estimated,
               MIN(tg.station_missing) AS station_missing
          FROM tank_gallons tg
         GROUP BY tg.customer_id, tg.product_code
    ),
    product_cost AS (
        -- Rules 3.1 to 3.4. Without price protection cap_price is NULL, and
        -- LEAST ignores a NULL, so all gallons go at the budget price.
        SELECT pg.customer_id,
               pg.gallons,
               pg.is_estimated,
               pg.station_missing,
               CASE WHEN pr.price_per_gal IS NULL THEN pg.product_code END AS product_missing,
               ROUND(LEAST(pg.gallons, COALESCE(pp.contract_gal, 0)) * LEAST(pp.cap_price, pr.price_per_gal)
                     + GREATEST(pg.gallons - COALESCE(pp.contract_gal, 0), 0) * pr.price_per_gal, 2) AS cost
          FROM product_gallons pg
          LEFT JOIN price_protection pp ON pp.plan_year = p_plan_year
                                       AND pp.customer_id = pg.customer_id
                                       AND pp.product_code = pg.product_code
          LEFT JOIN LATERAL (
               SELECT bpr.price_per_gal
                 FROM budget_price bpr
                WHERE bpr.plan_year = p_plan_year
                  AND bpr.product_code = pg.product_code
                  AND bpr.min_gallons <= pg.gallons
                ORDER BY bpr.min_gallons DESC
                LIMIT 1
               ) pr ON true
    ),
    customer_fuel AS (
        SELECT pc.customer_id,
               SUM(pc.gallons)         AS gallons,
               SUM(pc.cost)            AS cost,
               BOOL_OR(pc.is_estimated) AS is_estimated
          FROM product_cost pc
         GROUP BY pc.customer_id
    ),
    totals AS (
        -- Rules 4.1 to 4.3. Service fees are totalled on their own: joined to
        -- tanks, they would count once for each tank. ar_month_end has no row
        -- for a zero balance.
        SELECT rn.customer_id,
               rn.monthly_payment,
               rn.current_season,
               (cf.customer_id IS NOT NULL)     AS has_auto_tank,
               COALESCE(cf.is_estimated, false) AS is_estimated,
               COALESCE(cf.gallons, 0)          AS est_gallons,
               COALESCE(cf.cost, 0)             AS fuel_cost,
               sf.amount                        AS service_plan_amt,
               COALESCE(ar.balance, 0)          AS opening_balance,
               COALESCE(cf.cost, 0) + sf.amount + COALESCE(ar.balance, 0) AS projected_total
          FROM renewing rn
          LEFT JOIN customer_fuel cf ON cf.customer_id = rn.customer_id
          LEFT JOIN ar_month_end ar  ON ar.customer_id = rn.customer_id
                                    AND ar.period_end = v_season.usage_end
         CROSS JOIN LATERAL (
               SELECT COALESCE(SUM(sp.annual_fee), 0) AS amount
                 FROM service_plan sp
                WHERE sp.customer_id = rn.customer_id
                  AND sp.status = 'A'
                  AND sp.bill_to = 'B'
               ) sf
    ),
    payments AS (
        -- Rules 4.5, 4.6 and the zero payment for reason NOT in 6.1.
        SELECT tt.customer_id,
               tt.monthly_payment,
               tt.current_season,
               tt.has_auto_tank,
               tt.is_estimated,
               tt.est_gallons,
               tt.fuel_cost,
               tt.service_plan_amt,
               tt.opening_balance,
               tt.projected_total,
               CASE WHEN NOT tt.has_auto_tank OR tt.projected_total <= 0 THEN 0
                    ELSE GREATEST(CEIL(tt.projected_total / (v_season.num_payments * v_season.round_up_to))
                                  * v_season.round_up_to,
                                  v_season.min_payment)
               END AS new_payment
          FROM totals tt
    ),
    changes AS (
        -- Rule 5.1. A customer whose current payment is zero (rule 4.6) has no
        -- season amount to divide by; any new payment is shown as 100 percent.
        SELECT pm.customer_id,
               pm.monthly_payment,
               pm.current_season,
               pm.has_auto_tank,
               pm.is_estimated,
               pm.est_gallons,
               pm.fuel_cost,
               pm.service_plan_amt,
               pm.opening_balance,
               pm.projected_total,
               pm.new_payment,
               CASE WHEN pm.current_season > 0
                    THEN ROUND((pm.new_payment * v_season.num_payments - pm.current_season)
                               * 100 / pm.current_season, 1)
                    WHEN pm.new_payment > 0 THEN 100.0
                    ELSE 0.0
               END AS pct_change
          FROM payments pm
    ),
    reasons AS (
        -- Rule 6.1. The order of the tests is the order in the rules.
        SELECT ch.customer_id,
               ch.est_gallons,
               ch.fuel_cost,
               ch.opening_balance,
               ch.new_payment,
               ch.monthly_payment AS current_payment,
               ch.pct_change,
               ch.service_plan_amt,
               ch.projected_total,
               CASE WHEN NOT ch.has_auto_tank                          THEN 'NOT'
                    WHEN ch.projected_total <= 0                       THEN 'CRD'
                    WHEN ch.opening_balance > v_season.hold_debit_over THEN 'BAL'
                    WHEN ABS(ch.pct_change) > v_season.hold_change_pct
                      OR (ch.current_season = 0 AND ch.new_payment > 0) THEN 'CHG'
                    WHEN ch.is_estimated                               THEN 'EST'
               END AS reason_code
          FROM changes ch
    )
    SELECT (SELECT jsonb_agg(to_jsonb(rs)) FROM reasons rs),
           (SELECT array_agg(DISTINCT pc.station_missing)
              FROM product_cost pc WHERE pc.station_missing IS NOT NULL),
           (SELECT array_agg(DISTINCT pc.product_missing)
              FROM product_cost pc WHERE pc.product_missing IS NOT NULL)
      INTO v_reviews, v_stations, v_products;

    IF v_stations IS NOT NULL THEN
        SELECT string_agg(format('%s (%s)', ms.station_code, ms.months), '; ' ORDER BY ms.station_code)
          INTO v_missing
          FROM (SELECT st.station_code,
                       string_agg(to_char(mo.month_start, 'Mon YYYY'), ', ' ORDER BY mo.month_start) AS months
                  FROM unnest(v_stations) AS st (station_code)
                 CROSS JOIN generate_series(v_first_month::timestamp, v_season.usage_end::timestamp,
                                            interval '1 month') AS mo (month_start)
                 WHERE NOT EXISTS (SELECT 1
                                     FROM degree_day dd
                                    WHERE dd.station_code = st.station_code
                                      AND dd.month_start = mo.month_start::date)
                 GROUP BY st.station_code) ms;

        RAISE EXCEPTION USING
            ERRCODE = 'SV003',
            MESSAGE = format('Degree days are missing for weather station %s. Nothing was saved.', v_missing);
    END IF;

    IF v_products IS NOT NULL THEN
        RAISE EXCEPTION USING
            ERRCODE = 'SV004',
            MESSAGE = format('There is no budget price for product %s in plan year %s. Nothing was saved.',
                             array_to_string(v_products, ', '), p_plan_year);
    END IF;

    IF NOT v_preview THEN
        -- Clear unapproved reviews for customers who no longer qualify. The
        -- others are overwritten below.
        DELETE FROM budget_review r
         USING customer cu
         WHERE cu.customer_id = r.customer_id
           AND r.plan_year = p_plan_year
           AND r.review_status <> 'A'
           AND (p_branch_code IS NULL OR cu.branch_code = p_branch_code)
           AND (p_customer_id IS NULL OR cu.customer_id = p_customer_id)
           AND NOT EXISTS (SELECT 1
                             FROM jsonb_populate_recordset(NULL::budget_review, v_reviews) n
                            WHERE n.customer_id = r.customer_id);

        -- The status test on the update protects a review that a branch
        -- approves while this run is under way. Writing in customer order
        -- keeps two runs at the same time from deadlocking.
        INSERT INTO budget_review AS r
              (plan_year, customer_id, est_gallons, fuel_cost, opening_balance,
               new_payment, current_payment, pct_change, review_status,
               service_plan_amt, projected_total, num_payments, reason_code,
               calc_at, calc_by, approved_by, approved_at)
        SELECT p_plan_year, n.customer_id, n.est_gallons, n.fuel_cost, n.opening_balance,
               n.new_payment, n.current_payment, n.pct_change,
               CASE WHEN n.reason_code IS NULL THEN 'P' ELSE 'H' END,
               n.service_plan_amt, n.projected_total, v_season.num_payments, n.reason_code,
               now(), p_user_id, NULL, NULL
          FROM jsonb_populate_recordset(NULL::budget_review, v_reviews) n
         ORDER BY n.customer_id
            ON CONFLICT (plan_year, customer_id) DO UPDATE
           SET est_gallons      = EXCLUDED.est_gallons,
               fuel_cost        = EXCLUDED.fuel_cost,
               opening_balance  = EXCLUDED.opening_balance,
               new_payment      = EXCLUDED.new_payment,
               current_payment  = EXCLUDED.current_payment,
               pct_change       = EXCLUDED.pct_change,
               review_status    = EXCLUDED.review_status,
               service_plan_amt = EXCLUDED.service_plan_amt,
               projected_total  = EXCLUDED.projected_total,
               num_payments     = EXCLUDED.num_payments,
               reason_code      = EXCLUDED.reason_code,
               calc_at          = EXCLUDED.calc_at,
               calc_by          = EXCLUDED.calc_by,
               approved_by      = EXCLUDED.approved_by,
               approved_at      = EXCLUDED.approved_at
         WHERE r.review_status <> 'A';
    END IF;

    -- A saved run is read back from the table. A preview takes its fresh
    -- figures from the variable and only the approved reviews from the table.
    RETURN QUERY
        SELECT cu.account_no, cu.cust_name, cu.branch_code,
               f.est_gallons, f.fuel_cost, f.opening_balance,
               f.new_payment, f.current_payment, f.pct_change, f.review_status,
               f.service_plan_amt, f.projected_total, f.num_payments, f.reason_code
          FROM (SELECT r.customer_id, r.est_gallons, r.fuel_cost, r.opening_balance,
                       r.new_payment, r.current_payment, r.pct_change, r.review_status,
                       r.service_plan_amt, r.projected_total, r.num_payments,
                       -- An approved review may still carry the reason it was held for.
                       CASE WHEN r.review_status = 'H' THEN r.reason_code END AS reason_code
                  FROM budget_review r
                 WHERE r.plan_year = p_plan_year
                   AND (NOT v_preview OR r.review_status = 'A')
                UNION ALL
                SELECT n.customer_id, n.est_gallons, n.fuel_cost, n.opening_balance,
                       n.new_payment, n.current_payment, n.pct_change,
                       (CASE WHEN n.reason_code IS NULL THEN 'P' ELSE 'H' END)::char(1),
                       n.service_plan_amt, n.projected_total, v_season.num_payments, n.reason_code
                  FROM jsonb_populate_recordset(NULL::budget_review, v_reviews) n
                 WHERE v_preview) f
          JOIN customer cu ON cu.customer_id = f.customer_id
         WHERE (p_branch_code IS NULL OR cu.branch_code = p_branch_code)
           AND (p_customer_id IS NULL OR cu.customer_id = p_customer_id)
         ORDER BY cu.branch_code, cu.account_no;
END;
$$;

ALTER FUNCTION fuelops.budget_plan_recalc(integer, text, text, integer, boolean) OWNER TO fuelops_owner;
REVOKE ALL ON FUNCTION fuelops.budget_plan_recalc(integer, text, text, integer, boolean) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION fuelops.budget_plan_recalc(integer, text, text, integer, boolean) TO fuelops_app, fuelops_batch;

-- Stop and undo everything if some other version is still in the database.
DO $$
BEGIN
    IF (SELECT count(*)
          FROM pg_proc p
          JOIN pg_namespace n ON n.oid = p.pronamespace
         WHERE n.nspname = 'fuelops'
           AND p.proname = 'budget_plan_recalc') <> 1
    THEN
        RAISE EXCEPTION 'More than one version of fuelops.budget_plan_recalc exists. Nothing was changed.';
    END IF;
END;
$$;

COMMIT;
```

## CR-2026-041\_test\_results.csv

[Open the file](output/CR-2026-041_test_results.csv) · CSV table, 5 KB

| account\_no | cust\_name | branch\_code | est\_gallons | fuel\_cost | opening\_balance | new\_payment | current\_payment | pct\_change | review\_status | service\_plan\_amt | projected\_total | num\_payments | reason\_code |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1-020774 | CUSTOMER 20774 | BGR | 501.0 | 1753.00 | 0.00 | 170.00 | 146.00 | 6.7 | P | 94.50 | 1847.50 | 11 |   |
| B1-020933 | CUSTOMER 20933 | BGR | 439.9 | 2023.10 | -277.92 | 180.00 | 135.00 | 22.2 | P | 189.95 | 1935.13 | 11 |   |
| B1-021291 | CUSTOMER 21291 | BGR | 1087.6 | 4131.79 | 229.61 | 400.00 | 284.00 | 29.1 | H | 0.00 | 4361.40 | 11 | CHG |
| B1-024702 | CUSTOMER 24702 | BGR | 990.5 | 3762.91 | 402.66 | 380.00 | 200.00 | 74.2 | H | 0.00 | 4165.57 | 11 | CHG |
| B2-020766 | CUSTOMER 20766 | BGR | 1008.9 | 3832.81 | 77.64 | 385.00 | 271.00 | 30.2 | H | 279.95 | 4190.40 | 11 | CHG |
| B2-021067 | CUSTOMER 21067 | BGR | 460.6 | 1657.70 | 69.27 | 160.00 | 161.00 | -8.9 | P | 0.00 | 1726.97 | 11 |   |
| B2-025197 | CUSTOMER 25197 | BGR | 745.0 | 2830.26 | -432.90 | 240.00 | 206.00 | 6.8 | A | 189.95 | 2587.31 | 11 |   |
| B3-020513 | CUSTOMER 20513 | BGR | 936.2 | 3396.62 | 0.00 | 330.00 | 261.00 | 15.9 | P | 189.95 | 3586.57 | 11 |   |
| B3-024876 | CUSTOMER 24876 | BGR | 732.5 | 3368.77 | 12.75 | 310.00 | 225.00 | 26.3 | H | 0.00 | 3381.52 | 11 | CHG |
| B4-024489 | CUSTOMER 24489 | BGR | 931.1 | 3537.25 | 1184.37 | 450.00 | 256.00 | 61.1 | H | 189.95 | 4911.57 | 11 | BAL |
| B4-025057 | CUSTOMER 25057 | BGR | 664.0 | 2057.74 | 91.20 | 200.00 | 144.00 | 27.3 | H | 0.00 | 2148.94 | 11 | CHG |
| B5-020888 | CUSTOMER 20888 | BGR | 274.1 | 959.08 | 0.00 | 100.00 | 76.00 | 20.6 | P | 94.50 | 1053.58 | 11 |   |
| B5-021047 | CUSTOMER 21047 | BGR | 756.4 | 2733.56 | 235.35 | 300.00 | 245.00 | 12.2 | P | 279.95 | 3248.86 | 11 |   |
| B5-021212 | CUSTOMER 21212 | BGR | 455.8 | 2096.22 | 301.04 | 220.00 | 143.00 | 41.0 | H | 0.00 | 2397.26 | 11 | CHG |
| B5-021518 | CUSTOMER 21518 | BGR | 590.3 | 2242.55 | 110.33 | 215.00 | 184.00 | 7.1 | P | 0.00 | 2352.88 | 11 |   |
| B5-024596 | CUSTOMER 24596 | BGR | 73.6 | 309.05 | -611.90 | 0.00 | 44.00 | -100.0 | H | 0.00 | -302.85 | 11 | CRD |
| B6-021300 | CUSTOMER 21300 | BGR | 264.8 | 926.54 | 78.29 | 95.00 | 64.00 | 36.1 | H | 0.00 | 1004.83 | 11 | CHG |
| B6-021539 | CUSTOMER 21539 | BGR | 958.5 | 3641.34 | 0.00 | 335.00 | 287.00 | 7.0 | P | 0.00 | 3641.34 | 11 |   |
| B6-023907 | CUSTOMER 23907 | BGR | 780.0 | 2963.22 | 118.02 | 300.00 | 243.00 | 13.2 | H | 189.95 | 3271.19 | 11 | EST |
| B7-021413 | CUSTOMER 21413 | BGR | 625.4 | 2375.89 | 0.00 | 245.00 | 218.00 | 3.0 | P | 279.95 | 2655.84 | 11 |   |
| B7-023637 | CUSTOMER 23637 | BGR | 686.6 | 2514.63 | -212.40 | 245.00 | 256.00 | -12.3 | P | 374.45 | 2676.68 | 11 |   |
| B8-021009 | CUSTOMER 21009 | BGR | 1056.0 | 4011.74 | -317.47 | 340.00 | 311.00 | 0.2 | P | 0.00 | 3694.27 | 11 |   |
| B9-020621 | CUSTOMER 20621 | BGR | 623.8 | 2249.82 | 160.07 | 245.00 | 184.00 | 22.1 | P | 279.95 | 2689.84 | 11 |   |
| B9-020861 | CUSTOMER 20861 | BGR | 656.2 | 2492.90 | -86.36 | 220.00 | 197.00 | 2.4 | P | 0.00 | 2406.54 | 11 |   |
| B9-021646 | CUSTOMER 21646 | BGR | 900.0 | 3419.10 | -311.75 | 310.00 | 301.00 | -5.6 | P | 279.95 | 3387.30 | 11 |   |
| D1-021763 | CUSTOMER 21763 | DFX | 314.7 | 928.05 | -178.08 | 80.00 | 88.00 | -16.7 | P | 94.50 | 844.47 | 11 |   |
| D1-023759 | CUSTOMER 23759 | DFX | 653.3 | 2024.58 | 64.15 | 200.00 | 180.00 | 1.9 | P | 94.50 | 2183.23 | 11 |   |
| D2-021806 | CUSTOMER 21806 | DFX | 1105.7 | 4200.55 | 0.00 | 385.00 | 340.00 | 3.8 | P | 0.00 | 4200.55 | 11 |   |
| D2-024370 | CUSTOMER 24370 | DFX | 260.0 | 909.74 | 0.00 | 85.00 | 72.00 | 8.2 | H | 0.00 | 909.74 | 11 | EST |
| D4-022028 | CUSTOMER 22028 | DFX | 609.4 | 2802.63 | 0.00 | 275.00 | 188.00 | 34.1 | H | 189.95 | 2992.58 | 11 | CHG |
| D4-024242 | CUSTOMER 24242 | DFX | 0.0 | 0.00 | -61.20 | 0.00 | 118.00 | -100.0 | H | 0.00 | -61.20 | 11 | NOT |
| D5-021883 | CUSTOMER 21883 | DFX | 837.0 | 3179.76 | 357.22 | 325.00 | 271.00 | 9.9 | P | 0.00 | 3536.98 | 11 |   |
| D5-022247 | CUSTOMER 22247 | DFX | 785.4 | 2883.73 | -200.10 | 245.00 | 216.00 | 4.0 | P | 0.00 | 2683.63 | 11 |   |
| D5-022489 | CUSTOMER 22489 | DFX | 606.5 | 2789.29 | -163.68 | 260.00 | 217.00 | 9.8 | P | 189.95 | 2815.56 | 11 |   |
| D5-022624 | CUSTOMER 22624 | DFX | 359.3 | 1257.19 | 293.18 | 145.00 | 113.00 | 17.6 | P | 0.00 | 1550.37 | 11 |   |
| D5-025384 | CUSTOMER 25384 | DFX | 619.9 | 2355.00 | 55.18 | 220.00 | 205.00 | -1.6 | P | 0.00 | 2410.18 | 11 |   |
| D6-021782 | CUSTOMER 21782 | DFX | 801.0 | 2482.30 | -191.40 | 220.00 | 199.00 | 1.3 | P | 94.50 | 2385.40 | 11 |   |
| D6-022780 | CUSTOMER 22780 | DFX | 738.2 | 2664.42 | 192.32 | 290.00 | 230.00 | 15.6 | P | 279.95 | 3136.69 | 11 |   |
| D7-022168 | CUSTOMER 22168 | DFX | 816.9 | 2983.40 | 118.38 | 310.00 | 232.00 | 22.5 | P | 279.95 | 3381.73 | 11 |   |
| D7-024931 | CUSTOMER 24931 | DFX | 831.8 | 3160.01 | -140.33 | 275.00 | 205.00 | 23.0 | P | 0.00 | 3019.68 | 11 |   |
| D8-024632 | CUSTOMER 24632 | DFX | 70.4 | 295.61 | -22.10 | 50.00 | 36.00 | 27.3 | H | 0.00 | 273.51 | 11 | CHG |
| D9-022382 | CUSTOMER 22382 | DFX | 603.9 | 2777.34 | -34.40 | 270.00 | 197.00 | 25.6 | H | 189.95 | 2932.89 | 11 | CHG |
| M3-023017 | CUSTOMER 23017 | MLK | 371.5 | 1299.88 | 0.00 | 130.00 | 116.00 | 2.7 | P | 94.50 | 1394.38 | 11 |   |
| M3-023430 | CUSTOMER 23430 | MLK | 811.6 | 3083.27 | -55.25 | 280.00 | 219.00 | 17.2 | P | 0.00 | 3028.02 | 11 |   |
| M3-023511 | CUSTOMER 23511 | MLK | 784.6 | 2880.70 | 153.83 | 305.00 | 251.00 | 11.4 | P | 279.95 | 3314.48 | 11 |   |
| M3-025250 | CUSTOMER 25250 | MLK | 690.0 | 2621.31 | 271.80 | 285.00 | 190.00 | 37.5 | A | 189.95 | 3083.06 | 11 |   |
| M4-022921 | CUSTOMER 22921 | MLK | 505.1 | 2322.95 | -167.67 | 215.00 | 182.00 | 8.3 | P | 189.95 | 2345.23 | 11 |   |
| M6-023150 | CUSTOMER 23150 | MLK | 827.3 | 2563.80 | -189.00 | 225.00 | 247.00 | -16.5 | P | 94.50 | 2469.30 | 11 |   |
| M6-023307 | CUSTOMER 23307 | MLK | 974.6 | 3702.51 | 122.60 | 350.00 | 318.00 | 0.9 | P | 0.00 | 3825.11 | 11 |   |
| M6-023530 | CUSTOMER 23530 | MLK | 997.2 | 3788.36 | 118.79 | 375.00 | 277.00 | 24.1 | P | 189.95 | 4097.10 | 11 |   |
| M6-023995 | CUSTOMER 23995 | MLK | 650.0 | 2469.35 | -88.75 | 220.00 | 255.00 | 5.4 | H | 0.00 | 2380.60 | 11 | EST |
| M7-022967 | CUSTOMER 22967 | MLK | 479.2 | 1676.72 | 80.76 | 170.00 | 142.00 | 9.7 | P | 94.50 | 1851.98 | 11 |   |
| M7-024115 | CUSTOMER 24115 | MLK | 751.4 | 2854.57 | 48.60 | 285.00 | 252.00 | 3.7 | P | 189.95 | 3093.12 | 11 |   |
| M7-024552 | CUSTOMER 24552 | MLK | 560.0 | 2575.44 | 803.10 | 310.00 | 205.00 | 107.9 | H | 0.00 | 3378.54 | 11 | BAL |
| M7-024731 | CUSTOMER 24731 | MLK | 443.4 | 1684.48 | -515.08 | 110.00 | 237.00 | -57.5 | H | 0.00 | 1169.40 | 11 | CHG |
