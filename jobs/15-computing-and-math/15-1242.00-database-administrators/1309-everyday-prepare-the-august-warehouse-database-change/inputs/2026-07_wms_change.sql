-- ======================================================================
-- 2026-07_wms_change.sql
-- Window:   Sunday 2026-07-26, 01:30-05:00
-- CRs:      26-024, 26-025, 26-026
-- Run as:   psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -f 2026-07_wms_change.sql
-- Backout:  2026-07_wms_backout.sql
-- ======================================================================
\timing on
\pset pager off
SET search_path = wh, pg_temp;
SET lock_timeout = '5s';

-- ----------------------------------------------------------------------
-- STEP 1   CR 26-024   Reefer temperature at the door
-- ----------------------------------------------------------------------
\echo STEP 1  CR 26-024  appointment.reefer_temp_f
-- before: expect 0
SELECT count(*) AS col_exists FROM information_schema.columns
 WHERE table_schema = 'wh' AND table_name = 'appointment' AND column_name = 'reefer_temp_f';

BEGIN;
ALTER TABLE wh.appointment ADD COLUMN reefer_temp_f numeric(4,1);
COMMENT ON COLUMN wh.appointment.reefer_temp_f IS 'Trailer air temp read at the door on arrival, deg F';
COMMIT;

-- after: expect 1
SELECT count(*) AS col_exists FROM information_schema.columns
 WHERE table_schema = 'wh' AND table_name = 'appointment' AND column_name = 'reefer_temp_f';

-- ----------------------------------------------------------------------
-- STEP 2   CR 26-025   Carrier names that are really blanks
-- ----------------------------------------------------------------------
\echo STEP 2  CR 26-025  blank carriers to NULL
-- before: expect 267 (count on 7/20)
SELECT count(*) AS blank_carriers FROM wh.appointment WHERE btrim(carrier) = '';

BEGIN;
CREATE TABLE archive.bk_26_025_appointment AS
SELECT appt_id, carrier FROM wh.appointment WHERE btrim(carrier) = '';
UPDATE wh.appointment a SET carrier = NULL
  FROM archive.bk_26_025_appointment b WHERE b.appt_id = a.appt_id;
COMMIT;

-- after: expect 0
SELECT count(*) AS blank_carriers FROM wh.appointment WHERE btrim(carrier) = '';

-- ----------------------------------------------------------------------
-- STEP 3   CR 26-026   Door board index
-- Not in a transaction block, so this one stands alone.
-- ----------------------------------------------------------------------
\echo STEP 3  CR 26-026  ix_appointment_door_scheduled_at
SET lock_timeout = 0;
CREATE INDEX CONCURRENTLY ix_appointment_door_scheduled_at
    ON wh.appointment (door, scheduled_at);
SET lock_timeout = '5s';

-- after: expect one row, indisvalid = t
SELECT indexrelid::regclass AS index_name, indisvalid
  FROM pg_index WHERE indexrelid = 'wh.ix_appointment_door_scheduled_at'::regclass;

ANALYZE wh.appointment;
\echo DONE  2026-07
