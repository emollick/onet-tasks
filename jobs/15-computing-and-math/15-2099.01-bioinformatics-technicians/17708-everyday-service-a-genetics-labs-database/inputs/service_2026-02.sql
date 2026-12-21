-- service_2026-02.sql
-- Monthly service, Saturday 14 February 2026, S. Matthews
-- Run on the lab box with the app stopped:
--   sqlite3 /srv/tinaja/tinaja.db < service_2026-02.sql
-- Whole file runs start to finish. Stops at the first error.

.bail on
.headers on
PRAGMA foreign_keys = OFF;

-- size before, kept for the maintenance_log row at the end
CREATE TEMP TABLE svc AS
SELECT round(page_count * page_size / 1048576.0, 2) AS before_mb
FROM pragma_page_count(), pragma_page_size();

PRAGMA integrity_check;      -- 14 Feb: ok
PRAGMA foreign_key_check;    -- 14 Feb: no rows

BEGIN;

-- staging: batches 7 and 8 are complete
DROP TABLE stg_vra_samples;
DROP TABLE stg_vra_extractions;

COMMIT;

ANALYZE;
VACUUM;

INSERT INTO maintenance_log (done_on, done_by, size_before_mb, size_after_mb, notes)
SELECT date('now','localtime'), 'smatthews', svc.before_mb,
       (SELECT round(page_count * page_size / 1048576.0, 2)
        FROM pragma_page_count(), pragma_page_size()),
       'stg_vra_samples and stg_vra_extractions dropped; analyze, vacuum'
FROM svc;

PRAGMA integrity_check;      -- must say ok
PRAGMA foreign_key_check;    -- must return nothing
SELECT * FROM maintenance_log ORDER BY log_id DESC LIMIT 1;
