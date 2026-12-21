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
