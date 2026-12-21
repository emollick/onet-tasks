-- ============================================================================
-- 16_OUT_invoice_backout.sql
-- ============================================================================
-- Purpose      : Put back the former types, the former function and the two
--                views.
-- Objects      : As script 16.
-- Rules        : DT-01, DT-02, AU-01, PR-03
-- Run          : Only in the outage. Run the back-out of script 18 first if 18
--                has been run.
-- Expected time: about 5 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 16_OUT_invoice.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 16_OUT_invoice_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW portal.v_invoice;
DROP VIEW sales.v_invoice_margin;
DROP FUNCTION ref.fn_to_usd(numeric, text, date);
ALTER TABLE sales.invoice
  ALTER COLUMN total_amount   TYPE double precision,
  ALTER COLUMN freight_amount TYPE double precision,
  ALTER COLUMN posted_at      TYPE timestamp USING posted_at AT TIME ZONE 'UTC',
  ALTER COLUMN created_at     DROP DEFAULT,
  ALTER COLUMN created_at     TYPE timestamp USING created_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN created_at     SET DEFAULT now();
CREATE FUNCTION ref.fn_to_usd(p_amount double precision, p_currency text, p_date date) RETURNS double precision
    LANGUAGE sql IMMUTABLE
    AS $$
  SELECT CASE WHEN p_currency = 'USD' THEN p_amount
              ELSE p_amount * (SELECT r.rate_to_usd FROM ref.fx_rate r WHERE r.currency_code = p_currency AND r.rate_date <= p_date ORDER BY r.rate_date DESC LIMIT 1) END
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
ANALYZE sales.invoice;
COMMIT;
