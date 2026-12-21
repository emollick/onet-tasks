-- ============================================================================
-- 21_OUT_outbox_jsonb.sql
-- ============================================================================
-- Purpose      : Store the body of customer e-mails as jsonb.
-- Objects      : notify.outbox, sales.fn_claim_notify
-- Rules        : DT-04
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: about 5 minutes: rewrite 2.9 GB at 0.85 = 3.4; indexes 0.3 GB
--                at 1.5 = 0.2; counts before and after 2 x 0.4
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/21_OUT_outbox_jsonb_backout.sql
-- Note         : J-08 reads the same keys and values. The order of the keys
--                and the spacing in the text may differ. etl.edi_message stays
--                json on purpose: its signed digest is worked out over the
--                exact text, which jsonb does not keep. In the UAT copy all 60
--                messages would fail the digest check.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 21_OUT_outbox_jsonb.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS mails_before, set_config('chg.unsent', count(*) FILTER (WHERE sent_at IS NULL)::text, true) AS unsent_before FROM notify.outbox;

ALTER TABLE notify.outbox ALTER COLUMN body TYPE jsonb;
ANALYZE notify.outbox;
CREATE OR REPLACE FUNCTION sales.fn_claim_notify() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO notify.outbox (template_code, customer_id, body)
  VALUES ('CLAIM_UPDATE', NEW.customer_id, jsonb_build_object('claim_no', NEW.claim_no, 'status', NEW.claim_status));
  RETURN NULL;
END $$;

DO $$
DECLARE n bigint; u bigint;
BEGIN
  SELECT count(*), count(*) FILTER (WHERE sent_at IS NULL) INTO n, u FROM notify.outbox;
  RAISE NOTICE 'mails after: %, unsent %', n, u;
  IF n <> current_setting('chg.rows')::bigint OR u <> current_setting('chg.unsent')::bigint THEN RAISE EXCEPTION 'The number of mails changed'; END IF;
END $$;

COMMIT;
