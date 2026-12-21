-- service_2026-03.sql
-- Monthly service, Saturday 21 March 2026, S. Matthews
-- Run on the lab box with the app stopped, after taking a fresh copy:
--   sqlite3 /srv/tinaja/tinaja.db < service_2026-03.sql
-- Whole file runs start to finish. Stops at the first error.
-- If it stops before "Repair committed", nothing in the live file has changed.
-- Tried on last night's backup (tinaja_2026-03-16.db). "16 Mar" notes below are
-- what that run gave. Counts can be higher on Saturday if more plates have gone in.

.bail on
.headers on
PRAGMA foreign_keys = OFF;

-- size before, kept for the maintenance_log row at the end
CREATE TEMP TABLE svc AS
SELECT round(page_count * page_size / 1048576.0, 2) AS before_mb,
       0 AS n_double, 0 AS n_merged, 0 AS n_held, 0 AS n_event
FROM pragma_page_count(), pragma_page_size();

-- a check that fails puts a 0 in here, which stops the run
CREATE TEMP TABLE must_be_true (ok INTEGER NOT NULL CHECK (ok = 1));

.print
.print == Before. Failures are expected here: the well index is missing the Virgin River wells
PRAGMA integrity_check(3);   -- 16 Mar: rows missing from ux_qpcr_well_run_id_well
SELECT "table", parent, count(*) AS n_rows
FROM pragma_foreign_key_check GROUP BY 1, 2;   -- 16 Mar: 636, qpcr_well -> extraction

BEGIN IMMEDIATE;

-- 1. Well index
-- The 21 Feb load ran with this index off, so its 9,080 wells never went in.
-- It has to come off before any well is changed, and it can only be built again
-- as unique once the double load is gone.
DROP INDEX ux_qpcr_well_run_id_well;

-- 2. Double-loaded wells (house rule 1): keep the lowest well_id
-- Batch 9 stopped part way and batch 10 started again from line 1.
CREATE TEMP TABLE double_well AS
SELECT w.well_id
FROM qpcr_well w
JOIN (SELECT run_id, well, min(well_id) AS keep_id
      FROM qpcr_well GROUP BY run_id, well HAVING count(*) > 1) k
  ON k.run_id = w.run_id AND k.well = w.well
WHERE w.well_id > k.keep_id;

DELETE FROM qpcr_well WHERE well_id IN (SELECT well_id FROM double_well);
UPDATE svc SET n_double = (SELECT count(*) FROM double_well);      -- 16 Mar: 3,500

-- 3. Wells with no extraction (house rule 2)
-- 3a. tube was merged: point the well at the surviving extraction
CREATE TEMP TABLE merged_well AS
SELECT w.well_id, m.new_extraction_id
FROM qpcr_well w
JOIN extraction_merge m ON m.old_extraction_id = w.extraction_id
JOIN extraction n ON n.extraction_id = m.new_extraction_id
WHERE NOT EXISTS (SELECT 1 FROM extraction e WHERE e.extraction_id = w.extraction_id);

UPDATE qpcr_well
SET extraction_id = (SELECT m.new_extraction_id FROM merged_well m
                     WHERE m.well_id = qpcr_well.well_id)
WHERE well_id IN (SELECT well_id FROM merged_well);
UPDATE svc SET n_merged = (SELECT count(*) FROM merged_well);      -- 16 Mar: 333

-- 3b. not in extraction_merge either: move the well to qpcr_well_hold
CREATE TEMP TABLE lost_well AS
SELECT w.well_id
FROM qpcr_well w
WHERE w.extraction_id IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM extraction e WHERE e.extraction_id = w.extraction_id);

INSERT INTO qpcr_well_hold (well_id, run_id, well, well_type, extraction_id, assay_id,
                            cq, copies_rxn, call, batch_id, loaded_at, held_on, reason)
SELECT w.well_id, w.run_id, w.well, w.well_type, w.extraction_id, w.assay_id,
       w.cq, w.copies_rxn, w.call, w.batch_id, w.loaded_at, date('now','localtime'),
       'extraction_id ' || w.extraction_id || ' not in extraction or extraction_merge (plate '
         || coalesce(r.run_code, 'run_id ' || w.run_id) || ')'
FROM qpcr_well w
LEFT JOIN qpcr_run r ON r.run_id = w.run_id
WHERE w.well_id IN (SELECT well_id FROM lost_well);

DELETE FROM qpcr_well WHERE well_id IN (SELECT well_id FROM lost_well);
UPDATE svc SET n_held = (SELECT count(*) FROM lost_well);          -- 16 Mar: 54

-- 4. Well index back on. Fails, and stops the run, if any plate position is still double.
CREATE UNIQUE INDEX ux_qpcr_well_run_id_well ON qpcr_well (run_id, well);

-- 5. Staging (house rule 3)
-- stg_vra_plates: batch 10 is complete. Check that every line has a well, live or on
-- hold, and then drop it.
-- stg_mb_2603 stays: batch 11 is still open.
INSERT INTO must_be_true
SELECT count(*) = 1 FROM load_batch
WHERE batch_id = 10 AND staging_table = 'stg_vra_plates' AND status = 'complete';

INSERT INTO must_be_true
SELECT count(*) = 0
FROM stg_vra_plates s
LEFT JOIN qpcr_run r ON r.run_code || '.csv' = s.plate_file
WHERE NOT EXISTS (SELECT 1 FROM qpcr_well w WHERE w.run_id = r.run_id AND w.well = s.well)
  AND NOT EXISTS (SELECT 1 FROM qpcr_well_hold h WHERE h.run_id = r.run_id AND h.well = s.well);

DROP TABLE stg_vra_plates;

-- 6. app_event (house rule 4): March clears everything before 1 October of last year
UPDATE svc SET n_event = (SELECT count(*) FROM app_event WHERE at < '2025-10-01');
DELETE FROM app_event WHERE at < '2025-10-01';                     -- 16 Mar: 7,734

-- 7. Indexes (house rule 5)
-- Three that came in with app 2.6.0 and repeat what we already had
DROP INDEX IF EXISTS sample_project_id_6f1c2a_idx;     -- same as ix_sample_project_id
DROP INDEX IF EXISTS app_event_user_name_04d8aa_idx;   -- covered by ix_app_event_user_name_at
DROP INDEX IF EXISTS asv_count_seq_run_id_b30e97_idx;  -- covered by the primary key

-- Three for the slow screens
CREATE INDEX ix_qpcr_well_extraction_id ON qpcr_well (extraction_id);    -- Project board, Site history
CREATE INDEX ix_asv_count_asv_id ON asv_count (asv_id);                  -- ASV browser
-- Freezer rack map matches labels in upper case, so a plain index would not be used
CREATE INDEX ix_sample_field_label ON sample (UPPER(field_label));

-- 8. Both checks have to pass before any of this is kept (house rule 7)
INSERT INTO must_be_true SELECT count(*) = 0 FROM pragma_foreign_key_check;
INSERT INTO must_be_true
SELECT count(*) = 1 AND max(integrity_check) = 'ok' FROM pragma_integrity_check;

COMMIT;
.print
.print == Repair committed

ANALYZE;
VACUUM;

INSERT INTO maintenance_log (done_on, done_by, size_before_mb, size_after_mb, notes)
SELECT date('now','localtime'), 'smatthews', svc.before_mb,
       (SELECT round(page_count * page_size / 1048576.0, 2)
        FROM pragma_page_count(), pragma_page_size()),
       printf('%,d double-loaded wells deleted (VRA batches 9 and 10), %,d wells moved to merged extraction, '
              || '%,d wells put on hold, see qpcr_well_hold; ux_qpcr_well_run_id_well rebuilt; '
              || 'stg_vra_plates dropped; app_event before 2025-10-01 cleared (%,d rows); '
              || '3 repeat indexes dropped, 3 added for slow screens; analyze, vacuum',
              svc.n_double, svc.n_merged, svc.n_held, svc.n_event)
FROM svc;

.print
.print == After
PRAGMA integrity_check;      -- must say ok
PRAGMA foreign_key_check;    -- must return nothing
SELECT * FROM maintenance_log ORDER BY log_id DESC LIMIT 1;

.print
.print == Wells put on hold today
SELECT r.run_code AS plate, group_concat(h.well, ' ') AS wells, h.extraction_id
FROM (SELECT * FROM qpcr_well_hold WHERE held_on = date('now','localtime') ORDER BY well_id) h
LEFT JOIN qpcr_run r ON r.run_id = h.run_id
GROUP BY h.run_id, h.extraction_id
ORDER BY r.run_on, r.run_code;
