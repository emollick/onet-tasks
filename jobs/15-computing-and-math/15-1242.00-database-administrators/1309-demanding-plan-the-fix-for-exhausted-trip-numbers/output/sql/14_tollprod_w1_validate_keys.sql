-- 14  tollprod  Check the old rows against the two foreign keys that were re-added in window 1. Online.
-- CHG0051877.  Run as postgres on tollprod-db1, Sun 25 Oct from 11:30. Planned 2 h 36 min for invoice_line, about 15 min for trip_adjustment.
-- Takes SHARE UPDATE EXCLUSIVE, allowed outside a window. Needed for the early release (manual 5.2, item 2).
\set ON_ERROR_STOP on
\timing on
ALTER TABLE toll.trip_adjustment VALIDATE CONSTRAINT trip_adjustment_trip_fk;
ALTER TABLE billing.invoice_line VALIDATE CONSTRAINT invoice_line_trip_fk;
SELECT conrelid::regclass AS on_table, conname, confrelid::regclass AS points_at, convalidated FROM pg_constraint
 WHERE contype = 'f' AND conparentid = 0 AND (conrelid = 'toll.trip'::regclass OR confrelid = 'toll.trip'::regclass) ORDER BY 1, 2;
