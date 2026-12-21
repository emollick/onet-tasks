-- ============================================================================
-- 13_OUT_claim_grower.sql
-- ============================================================================
-- Purpose      : Point claims at growers that exist, keep it so with a foreign
--                key, and store opened_at as an instant.
-- Objects      : sales.claim, new table util.claim_grower_repair, new
--                functions ref.fn_current_grower and
--                sales.fn_claim_resolve_grower
-- Rules        : KY-04, DT-01, DC-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: under 1 minute; 318,440 rows, 0.09 GB
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/13_OUT_claim_grower_backout.sql
-- Note         : Growers folded into another record are followed through
--                ref.grower_merge to the record that exists today (412 goes to
--                518 and on to 733). Grower 0 means "not known" and becomes
--                empty. Programs still send merged numbers: the orphans in the
--                UAT copy were opened after the merge. So a trigger makes the
--                same translation on every new claim; without it the foreign
--                key would refuse those claims. The trigger that e-mails
--                customers and the one that stamps updated_at are off during
--                the repair, so nobody is e-mailed.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 13_OUT_claim_grower.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS claims_before,
       set_config('chg.orphans', count(*) FILTER (WHERE c.grower_id IS NOT NULL AND g.grower_id IS NULL)::text, true) AS without_grower_before,
       set_config('chg.mails', (SELECT last_value::text FROM notify.outbox_outbox_id_seq), true) AS last_mail_before
  FROM sales.claim c LEFT JOIN ref.grower g USING (grower_id);

CREATE FUNCTION ref.fn_current_grower(p_grower_id bigint) RETURNS bigint
    LANGUAGE sql STABLE
    AS $$
  WITH RECURSIVE chain AS (
      SELECT p_grower_id AS id, 0 AS depth
      UNION ALL
      SELECT m.new_grower_id, c.depth + 1 FROM chain c JOIN ref.grower_merge m ON m.old_grower_id = c.id WHERE c.depth < 20)
  SELECT id FROM chain ORDER BY depth DESC LIMIT 1
$$;
COMMENT ON FUNCTION ref.fn_current_grower(bigint) IS 'Follows ref.grower_merge from a grower number to the record that stands for it today.';

-- What was changed, for the auditors and for the back-out.
CREATE TABLE util.claim_grower_repair (
    claim_no          text PRIMARY KEY,
    former_grower_id  bigint NOT NULL,
    repaired_at       timestamptz NOT NULL DEFAULT now()
);
COMMENT ON TABLE util.claim_grower_repair IS 'One row per claim whose grower was corrected on 24 October 2026, with the grower number it held before. That number is no longer in ref.grower.';

INSERT INTO util.claim_grower_repair (claim_no, former_grower_id)
SELECT c.claim_no, c.grower_id FROM sales.claim c
 WHERE c.grower_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM ref.grower g WHERE g.grower_id = c.grower_id);

ALTER TABLE sales.claim DISABLE TRIGGER trg_claim_notify;
ALTER TABLE sales.claim DISABLE TRIGGER trg_claim_touch;
UPDATE sales.claim c
   SET grower_id = CASE WHEN r.former_grower_id = 0 THEN NULL ELSE ref.fn_current_grower(r.former_grower_id) END
  FROM util.claim_grower_repair r
 WHERE r.claim_no = c.claim_no;
ALTER TABLE sales.claim ENABLE TRIGGER trg_claim_notify;
ALTER TABLE sales.claim ENABLE TRIGGER trg_claim_touch;

SELECT former_grower_id, CASE WHEN former_grower_id = 0 THEN NULL ELSE ref.fn_current_grower(former_grower_id) END AS now_grower_id, count(*) AS claims
  FROM util.claim_grower_repair GROUP BY 1, 2 ORDER BY 1;

ALTER TABLE sales.claim ADD CONSTRAINT fk_claim_grower FOREIGN KEY (grower_id) REFERENCES ref.grower (grower_id);
COMMENT ON COLUMN sales.claim.grower_id IS 'Grower charged with the claim. Empty when not known.';

CREATE FUNCTION sales.fn_claim_resolve_grower() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  IF NEW.grower_id = 0 THEN
    NEW.grower_id := NULL;                                  -- 0 is sent for "not known"
  ELSIF NEW.grower_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM ref.grower g WHERE g.grower_id = NEW.grower_id) THEN
    NEW.grower_id := ref.fn_current_grower(NEW.grower_id);  -- merged grower; the foreign key refuses any other
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER trg_claim_resolve_grower BEFORE INSERT OR UPDATE OF grower_id ON sales.claim
  FOR EACH ROW EXECUTE FUNCTION sales.fn_claim_resolve_grower();

-- DT-01. opened_at and created_at were stamped in the same moment in Eastern time. Where they
-- agree, created_at settles which pass of the repeated autumn hour is meant.
ALTER TABLE sales.claim
  ALTER COLUMN opened_at DROP DEFAULT,
  ALTER COLUMN opened_at TYPE timestamptz USING
    CASE WHEN created_at AT TIME ZONE 'America/New_York' = opened_at THEN created_at
         ELSE opened_at AT TIME ZONE 'America/New_York' END,
  ALTER COLUMN opened_at SET DEFAULT now();
ANALYZE sales.claim;

DO $$
DECLARE n bigint; o bigint; r bigint; m bigint;
BEGIN
  SELECT count(*), count(*) FILTER (WHERE c.grower_id IS NOT NULL AND g.grower_id IS NULL) INTO n, o
    FROM sales.claim c LEFT JOIN ref.grower g USING (grower_id);
  SELECT count(*) INTO r FROM util.claim_grower_repair;
  SELECT last_value INTO m FROM notify.outbox_outbox_id_seq;
  RAISE NOTICE 'claims after: %, without a grower record: %, corrected: %', n, o, r;
  IF n <> current_setting('chg.rows')::bigint THEN RAISE EXCEPTION 'claim rows changed from % to %', current_setting('chg.rows'), n; END IF;
  IF o <> 0 THEN RAISE EXCEPTION '% claims still have no grower record', o; END IF;
  IF r <> current_setting('chg.orphans')::bigint THEN RAISE EXCEPTION '% claims to correct, % corrected', current_setting('chg.orphans'), r; END IF;
  IF m <> current_setting('chg.mails')::bigint THEN RAISE EXCEPTION 'customer e-mails were queued by the repair'; END IF;
END $$;

COMMIT;
