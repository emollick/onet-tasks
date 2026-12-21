-- ============================================================================
-- 04_PRE_posting_and_extract_functions.sql
-- ============================================================================
-- Purpose      : Make the ledger posting function report its errors, and make
--                the extract count function safe against injected SQL.
-- Objects      : sales.fn_post_invoice, util.fn_run_extract
-- Rules        : PR-02, PR-04
-- Run          : Monday 19 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; definitions only
-- Locks        : None that blocks reads or writes of a table.
-- Back out     : backout/04_PRE_posting_and_extract_functions_backout.sql
-- Note         : J-05: an invoice that cannot be posted now stops the posting
--                statement with its number. Nothing is posted until the cause
--                is removed and the job is run again. Before, it was skipped
--                without a word. J-07: the function now counts by the Eastern
--                day whatever the time zone of the login. etl_loader works in
--                UTC, and without this the claim count would shift by four or
--                five hours once opened_at becomes timestamptz in script 13.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 04_PRE_posting_and_extract_functions.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

CREATE OR REPLACE FUNCTION sales.fn_post_invoice(p_invoice_id bigint) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  UPDATE sales.invoice SET invoice_status = 'POSTED', posted_at = now() WHERE invoice_id = p_invoice_id AND invoice_status = 'OPEN';
EXCEPTION WHEN OTHERS THEN
  RAISE EXCEPTION 'invoice % could not be posted: %', p_invoice_id, SQLERRM USING ERRCODE = SQLSTATE;
END $$;

CREATE OR REPLACE FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) RETURNS bigint
    LANGUAGE plpgsql
    SET "TimeZone" TO 'America/New_York'
    AS $$
DECLARE
  v_rows bigint;
BEGIN
  -- Row count for the extract manifest. The cast to regclass accepts only the name of an
  -- existing table, %I quotes the column, and the dates are bound. Days are Eastern days.
  EXECUTE format('SELECT count(*) FROM %s WHERE %I >= $1 AND %I < $2', p_table::regclass, p_column, p_column)
     INTO v_rows USING p_from, p_to;
  RETURN v_rows;
END $$;

-- The three counts J-07 asks for must run.
SELECT util.fn_run_extract('sales.invoice', 'invoice_date', current_date - 1, current_date)         AS invoices,
       util.fn_run_extract('sales.claim', 'opened_at', current_date - 1, current_date)              AS claims,
       util.fn_run_extract('inbound.customs_entry', 'entry_date', current_date - 1, current_date)   AS customs_entries;

COMMIT;
