-- ======================================================================
-- 2026-07_wms_backout.sql      undoes 2026-07_wms_change.sql, last step first
-- Run only the steps you need. Each one stands alone.
-- Run as:   psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms
-- ======================================================================
SET search_path = wh, pg_temp;
SET lock_timeout = '5s';

-- STEP 3   CR 26-026
SET lock_timeout = 0;
DROP INDEX CONCURRENTLY IF EXISTS wh.ix_appointment_door_scheduled_at;
SET lock_timeout = '5s';

-- STEP 2   CR 26-025   puts the blanks back from the before-image
BEGIN;
UPDATE wh.appointment a SET carrier = b.carrier
  FROM archive.bk_26_025_appointment b
 WHERE b.appt_id = a.appt_id AND a.carrier IS NULL;
COMMIT;

-- STEP 1   CR 26-024   loses any reefer temps keyed since the change
BEGIN;
ALTER TABLE wh.appointment DROP COLUMN reefer_temp_f;
COMMIT;
