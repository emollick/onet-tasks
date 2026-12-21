-- ============================================================================
-- 04_PRE_posting_and_extract_functions_backout.sql
-- ============================================================================
-- Purpose      : Put back the two functions as they were on 9 October.
-- Objects      : sales.fn_post_invoice, util.fn_run_extract
-- Rules        : PR-02, PR-04
-- Run          : Only if script 04 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : None.
-- Back out     : Run 04_PRE_posting_and_extract_functions.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 04_PRE_posting_and_extract_functions_backout.sql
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
  NULL;
END $$;
CREATE OR REPLACE FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_rows bigint;
BEGIN
  -- row count for the extract manifest
  EXECUTE 'SELECT count(*) FROM ' || p_table || ' WHERE ' || p_column || ' >= ''' || p_from || ''' AND ' || p_column || ' < ''' || p_to || '''' INTO v_rows;
  RETURN v_rows;
END $$;
COMMIT;
