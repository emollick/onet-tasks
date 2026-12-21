-- ============================================================================
-- 16_OUT_invoice.sql
-- ============================================================================
-- Purpose      : Store invoice amounts as exact decimals and invoice times as
--                instants, and declare the dollar conversion function
--                truthfully.
-- Objects      : sales.invoice, ref.fn_to_usd, sales.v_invoice_margin,
--                portal.v_invoice
-- Rules        : DT-01, DT-02, AU-01, PR-03
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: about 6 minutes: rewrite 3.1 GB at 0.85 = 3.7; indexes 1.2 GB
--                at 1.5 = 0.8; totals before and after 2 x 0.5
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/16_OUT_invoice_backout.sql
-- Note         : The two times in this table were written on different clocks.
--                created_at is stamped by the application in Eastern time.
--                posted_at is stamped by J-05 as etl_loader, whose sessions
--                run in UTC (in the UAT copy every one falls at 23:30
--                Eastern). Each is converted from its own clock. invoice_line
--                is not touched: see the register.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 16_OUT_invoice.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows',    count(*)::text, true) AS invoices_before,
       set_config('chg.total',   sum(total_amount::numeric)::text, true) AS total_before,
       set_config('chg.freight', sum(freight_amount::numeric)::text, true) AS freight_before
  FROM sales.invoice;

DROP VIEW portal.v_invoice;
DROP VIEW sales.v_invoice_margin;
DROP FUNCTION ref.fn_to_usd(double precision, text, date);

ALTER TABLE sales.invoice
  ALTER COLUMN total_amount   TYPE numeric(14,2),
  ALTER COLUMN freight_amount TYPE numeric(14,2),
  ALTER COLUMN freight_amount SET DEFAULT 0,
  ALTER COLUMN posted_at      TYPE timestamptz USING posted_at AT TIME ZONE 'UTC',
  ALTER COLUMN created_at     DROP DEFAULT,
  ALTER COLUMN created_at     TYPE timestamptz USING created_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN created_at     SET DEFAULT now();
ANALYZE sales.invoice;

-- PR-03: the function reads ref.fx_rate, so it is STABLE. It now works in exact decimals.
CREATE FUNCTION ref.fn_to_usd(p_amount numeric, p_currency text, p_date date) RETURNS numeric
    LANGUAGE sql STABLE
    AS $$
  SELECT CASE WHEN p_currency = 'USD' THEN p_amount
              ELSE p_amount * (SELECT r.rate_to_usd::numeric FROM ref.fx_rate r WHERE r.currency_code = p_currency AND r.rate_date <= p_date ORDER BY r.rate_date DESC LIMIT 1) END
$$;

CREATE VIEW sales.v_invoice_margin AS
 SELECT i.invoice_id, i.invoice_no, i.customer_id, i.invoice_date, i.currency_code,
        sum(l.line_amount) AS net_amount,
        sum(l.discount_amount) AS discount_amount,
        i.freight_amount, i.total_amount,
        ref.fn_to_usd(i.total_amount, i.currency_code::text, i.invoice_date) AS total_usd
   FROM sales.invoice i
   JOIN sales.invoice_line l USING (invoice_id)
  GROUP BY i.invoice_id;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE sales.v_invoice_margin TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE sales.v_invoice_margin TO etl_rw;
GRANT SELECT ON TABLE sales.v_invoice_margin TO bi_ro;

CREATE VIEW portal.v_invoice AS
 SELECT i.invoice_id, i.invoice_no, i.customer_id, o.customer_po, i.invoice_date, i.currency_code, i.total_amount, i.invoice_status
   FROM sales.invoice i
   JOIN sales.sales_order o USING (sales_order_id);
GRANT SELECT ON TABLE portal.v_invoice TO portal_ro;

DO $$
DECLARE n bigint; t numeric; f numeric;
BEGIN
  SELECT count(*), sum(total_amount), sum(freight_amount) INTO n, t, f FROM sales.invoice;
  RAISE NOTICE 'invoices after: %, total %, freight %', n, t, f;
  IF n <> current_setting('chg.rows')::bigint OR t IS DISTINCT FROM nullif(current_setting('chg.total'), '')::numeric OR f IS DISTINCT FROM nullif(current_setting('chg.freight'), '')::numeric THEN
    RAISE EXCEPTION 'The invoice count or an invoice total changed';
  END IF;
END $$;

COMMIT;
