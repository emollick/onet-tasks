# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## database\_service\_sheet.docx

[Open the file](inputs/database_service_sheet.docx) · Word document, 37 KB

#### Database service sheet

Tinaja Environmental Genomics, Las Vegas. Kept by Ruth Munoz. Last changed 9 January 2026.

##### The set-up

| **Live database**  | /srv/tinaja/tinaja.db on the lab box. SQLite 3.40.1.                                                                               |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **App**            | tinaja-app, written by Reggie Wong. It holds its own SQL, so table and column names stay as they are.                              |
| **Backups**        | Nightly at 02:00, kept 60 days, copied to the NAS. nightly_check.log has the results.                                              |
| **Service window** | One Saturday a month, after 6 pm, app stopped, fresh copy taken first.                                                             |
| **Service script** | One file a month, service_YYYY-MM.sql, tried on a backup copy before it goes near the live file.                                   |
| **Screen speed**   | Any screen should open in under 500 ms on the lab box. Anything slower lands in slow_query.log. Full export is allowed to be slow. |

##### House rules

1.  **Double-loaded wells.** A plate position has one result. If a load went in twice, keep the first-loaded row (lowest well_id) and delete the later copy.

2.  **Wells with no extraction.** Look in extraction_merge first. If the tube was merged, point the well at the surviving extraction. If it is not there either, move the well to qpcr_well_hold with the date and a reason. We never delete a result because its paperwork is missing, and we never make up an extraction record to fit.

3.  **Staging tables.** A stg\_ table goes at the first service after a load from it shows complete in load_batch. If the batch is still open, leave it.

4.  **app_event.** Cleared twice a year. The March service removes everything before 1 October of the year before. The September service removes everything before 1 April.

5.  **Indexes.** Ours are named ix_table_column, or ux\_ when unique. Every index slows plate uploads, so each one has to earn its place. Where two do the same job, or the primary key already does it, keep ours and drop the other.

6.  **Every month.** ANALYZE and VACUUM, then one new row in maintenance_log with the size before and after.

7.  **Finished means** integrity_check says ok and foreign_key_check returns nothing.

## nightly\_check.log

[Open the file](inputs/nightly_check.log) · log, 9 KB

```
# nightly_check.sh  02:00  copy with .backup, gzip, then check the copy
2026-02-08 02:00:03 backup tinaja_2026-02-08.db.gz 4.86 MB  pages=2958 free=0 size=11.55 MB
2026-02-08 02:00:09 integrity_check ok  foreign_key_check ok
2026-02-09 02:00:03 backup tinaja_2026-02-09.db.gz 4.86 MB  pages=2958 free=0 size=11.55 MB
2026-02-09 02:00:08 integrity_check ok  foreign_key_check ok
2026-02-10 02:00:05 backup tinaja_2026-02-10.db.gz 4.86 MB  pages=2962 free=0 size=11.57 MB
2026-02-10 02:00:09 integrity_check ok  foreign_key_check ok
2026-02-11 02:00:03 backup tinaja_2026-02-11.db.gz 4.87 MB  pages=2966 free=0 size=11.59 MB
2026-02-11 02:00:08 integrity_check ok  foreign_key_check ok
2026-02-12 02:00:04 backup tinaja_2026-02-12.db.gz 4.87 MB  pages=2970 free=0 size=11.60 MB
2026-02-12 02:00:07 integrity_check ok  foreign_key_check ok
2026-02-13 02:00:04 backup tinaja_2026-02-13.db.gz 4.87 MB  pages=2975 free=0 size=11.62 MB
2026-02-13 02:00:07 integrity_check ok  foreign_key_check ok
2026-02-14 02:00:06 backup tinaja_2026-02-14.db.gz 4.88 MB  pages=2977 free=0 size=11.63 MB
2026-02-14 02:00:09 integrity_check ok  foreign_key_check ok
2026-02-15 02:00:05 backup tinaja_2026-02-15.db.gz 4.67 MB  pages=2761 free=0 size=10.79 MB
2026-02-15 02:00:08 integrity_check ok  foreign_key_check ok
2026-02-16 02:00:05 backup tinaja_2026-02-16.db.gz 4.67 MB  pages=2761 free=0 size=10.79 MB
2026-02-16 02:00:07 integrity_check ok  foreign_key_check ok
2026-02-17 02:00:05 backup tinaja_2026-02-17.db.gz 4.67 MB  pages=2766 free=0 size=10.80 MB
2026-02-17 02:00:07 integrity_check ok  foreign_key_check ok
2026-02-18 02:00:05 backup tinaja_2026-02-18.db.gz 4.67 MB  pages=2769 free=0 size=10.82 MB
2026-02-18 02:00:08 integrity_check ok  foreign_key_check ok
2026-02-19 02:00:03 backup tinaja_2026-02-19.db.gz 4.68 MB  pages=2774 free=0 size=10.84 MB
2026-02-19 02:00:08 integrity_check ok  foreign_key_check ok
2026-02-20 02:00:03 backup tinaja_2026-02-20.db.gz 4.68 MB  pages=2779 free=0 size=10.86 MB
2026-02-20 02:00:09 integrity_check ok  foreign_key_check ok
2026-02-21 02:00:06 backup tinaja_2026-02-21.db.gz 4.69 MB  pages=2785 free=0 size=10.88 MB
2026-02-21 02:00:07 integrity_check ok  foreign_key_check ok
2026-02-22 02:00:04 backup tinaja_2026-02-22.db.gz 4.89 MB  pages=2996 free=0 size=11.70 MB
2026-02-22 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-02-22 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-02-23 02:00:03 backup tinaja_2026-02-23.db.gz 4.89 MB  pages=2996 free=0 size=11.70 MB
2026-02-23 02:00:08 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-02-23 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-02-24 02:00:03 backup tinaja_2026-02-24.db.gz 5.10 MB  pages=3208 free=0 size=12.53 MB
2026-02-24 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-02-24 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-02-25 02:00:03 backup tinaja_2026-02-25.db.gz 5.10 MB  pages=3213 free=0 size=12.55 MB
2026-02-25 02:00:07 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-02-25 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-02-26 02:00:03 backup tinaja_2026-02-26.db.gz 5.11 MB  pages=3217 free=0 size=12.57 MB
2026-02-26 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-02-26 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-02-27 02:00:06 backup tinaja_2026-02-27.db.gz 5.11 MB  pages=3222 free=0 size=12.59 MB
2026-02-27 02:00:08 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-02-27 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-02-28 02:00:06 backup tinaja_2026-02-28.db.gz 5.12 MB  pages=3227 free=0 size=12.61 MB
2026-02-28 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-02-28 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-01 02:00:03 backup tinaja_2026-03-01.db.gz 5.12 MB  pages=3227 free=0 size=12.61 MB
2026-03-01 02:00:07 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-01 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-02 02:00:05 backup tinaja_2026-03-02.db.gz 5.12 MB  pages=3227 free=0 size=12.61 MB
2026-03-02 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-02 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-03 02:00:04 backup tinaja_2026-03-03.db.gz 2.43 MB  pages=3229 free=716 size=12.61 MB
2026-03-03 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-03 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-04 02:00:03 backup tinaja_2026-03-04.db.gz 2.43 MB  pages=3229 free=711 size=12.61 MB
2026-03-04 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-04 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-05 02:00:04 backup tinaja_2026-03-05.db.gz 2.44 MB  pages=3229 free=706 size=12.61 MB
2026-03-05 02:00:07 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-05 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-06 02:00:04 backup tinaja_2026-03-06.db.gz 2.44 MB  pages=3229 free=701 size=12.61 MB
2026-03-06 02:00:08 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-06 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-07 02:00:05 backup tinaja_2026-03-07.db.gz 2.44 MB  pages=3229 free=697 size=12.61 MB
2026-03-07 02:00:07 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-07 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-08 02:00:03 backup tinaja_2026-03-08.db.gz 2.44 MB  pages=3229 free=697 size=12.61 MB
2026-03-08 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-08 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-09 02:00:04 backup tinaja_2026-03-09.db.gz 2.44 MB  pages=3229 free=697 size=12.61 MB
2026-03-09 02:00:08 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-09 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-10 02:00:06 backup tinaja_2026-03-10.db.gz 2.45 MB  pages=3229 free=692 size=12.61 MB
2026-03-10 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-10 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-11 02:00:06 backup tinaja_2026-03-11.db.gz 2.45 MB  pages=3229 free=687 size=12.61 MB
2026-03-11 02:00:07 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-11 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-12 02:00:06 backup tinaja_2026-03-12.db.gz 2.46 MB  pages=3229 free=684 size=12.61 MB
2026-03-12 02:00:08 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-12 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-13 02:00:06 backup tinaja_2026-03-13.db.gz 2.46 MB  pages=3229 free=679 size=12.61 MB
2026-03-13 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-13 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-14 02:00:06 backup tinaja_2026-03-14.db.gz 2.47 MB  pages=3229 free=669 size=12.61 MB
2026-03-14 02:00:07 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-14 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-15 02:00:05 backup tinaja_2026-03-15.db.gz 2.47 MB  pages=3229 free=669 size=12.61 MB
2026-03-15 02:00:07 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-15 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
2026-03-16 02:00:03 backup tinaja_2026-03-16.db.gz 2.47 MB  pages=3229 free=669 size=12.61 MB
2026-03-16 02:00:09 integrity_check FAIL 100 lines (stops at 100), first: row 54058 missing from index ux_qpcr_well_run_id_well
2026-03-16 02:00:09 foreign_key_check FAIL 636 rows: qpcr_well -> extraction
```

## service\_2026-02.sql

[Open the file](inputs/service_2026-02.sql) · SQL code, 1 KB

```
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
```

## slow\_query.log

[Open the file](inputs/slow_query.log) · log, 68 KB

```
2026-02-23 11:42:06.118 INFO  tinaja-app 2.6.0 started, db=/srv/tinaja/tinaja.db sqlite=3.40.1 slow_ms=500
2026-02-23 12:00:39.600 SLOW  3354 ms rows=168 user=ajacobs screen="Project board" args=[27] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-23 12:19:06.303 SLOW  5106 ms rows=247 user=hnichols screen="Project board" args=[32] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-23 12:22:24.056 SLOW  1569 ms rows=144 user=ajacobs screen="Site history" args=[10, 51] sql=SELECT s.sample_code, s.collected_on, s.depth_m, s.water_temp_c, e.extraction_id, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id AND w.assay_id = ? AND w.call = 'DET') AS det_wells FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.site_id = ? ORDER BY s.collected_on DESC
2026-02-23 12:27:03.516 SLOW  7945 ms rows=1304 user=hnichols screen="ASV browser" args=["12S"] sql=SELECT a.asv_id, a.marker, t.sci_name, a.pct_identity, LENGTH(a.seq) AS bp, (SELECT COUNT(*) FROM asv_count c WHERE c.asv_id = a.asv_id) AS n_samples FROM asv a LEFT JOIN taxon t ON t.taxon_id = a.taxon_id WHERE a.marker = ? ORDER BY t.sci_name, a.asv_id
2026-02-23 12:59:36.169 SLOW  1600 ms rows=320 user=rmunoz screen="Freezer rack map" args=["F2-R4"] sql=SELECT p.box_code, p.pos, p.label, s.sample_code, s.status FROM storage_position p LEFT JOIN sample s ON UPPER(s.field_label) = UPPER(p.label) WHERE p.rack = ? ORDER BY p.box_code, p.pos
2026-02-23 14:43:23.556 SLOW  2911 ms rows=648 user=rmunoz screen="Freezer rack map" args=["F1-R1"] sql=SELECT p.box_code, p.pos, p.label, s.sample_code, s.status FROM storage_position p LEFT JOIN sample s ON UPPER(s.field_label) = UPPER(p.label) WHERE p.rack = ? ORDER BY p.box_code, p.pos
2026-02-23 15:12:55.495 SLOW  2209 ms rows=352 user=hnichols screen="ASV browser" args=["COI"] sql=SELECT a.asv_id, a.marker, t.sci_name, a.pct_identity, LENGTH(a.seq) AS bp, (SELECT COUNT(*) FROM asv_count c WHERE c.asv_id = a.asv_id) AS n_samples FROM asv a LEFT JOIN taxon t ON t.taxon_id = a.taxon_id WHERE a.marker = ? ORDER BY t.sci_name, a.asv_id
2026-02-23 15:14:08.664 SLOW  5635 ms rows=284 user=ajacobs screen="Project board" args=[28] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-24 09:28:07.780 SLOW  4969 ms rows=247 user=ajacobs screen="Project board" args=[32] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-24 09:58:55.134 SLOW  3302 ms rows=648 user=hnichols screen="Freezer rack map" args=["F1-R2"] sql=SELECT p.box_code, p.pos, p.label, s.sample_code, s.status FROM storage_position p LEFT JOIN sample s ON UPPER(s.field_label) = UPPER(p.label) WHERE p.rack = ? ORDER BY p.box_code, p.pos
2026-02-24 10:11:19.429 SLOW  6032 ms rows=252 user=ajacobs screen="Project board" args=[33] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-24 12:14:28.968 SLOW  7781 ms rows=284 user=ajacobs screen="Project board" args=[28] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-24 12:38:51.583 SLOW  4019 ms rows=199 user=ajacobs screen="Project board" args=[30] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-24 12:49:07.823 SLOW  3026 ms rows=648 user=lbennett screen="Freezer rack map" args=["F1-R3"] sql=SELECT p.box_code, p.pos, p.label, s.sample_code, s.status FROM storage_position p LEFT JOIN sample s ON UPPER(s.field_label) = UPPER(p.label) WHERE p.rack = ? ORDER BY p.box_code, p.pos
2026-02-24 13:35:56.714 SLOW  1483 ms rows=320 user=ajacobs screen="Freezer rack map" args=["F2-R4"] sql=SELECT p.box_code, p.pos, p.label, s.sample_code, s.status FROM storage_position p LEFT JOIN sample s ON UPPER(s.field_label) = UPPER(p.label) WHERE p.rack = ? ORDER BY p.box_code, p.pos
2026-02-24 13:47:00.995 SLOW  1799 ms rows=147 user=hnichols screen="Site history" args=[10, 8] sql=SELECT s.sample_code, s.collected_on, s.depth_m, s.water_temp_c, e.extraction_id, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id AND w.assay_id = ? AND w.call = 'DET') AS det_wells FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.site_id = ? ORDER BY s.collected_on DESC
2026-02-24 17:05:08.146 SLOW  3433 ms rows=648 user=ajacobs screen="Freezer rack map" args=["F1-R6"] sql=SELECT p.box_code, p.pos, p.label, s.sample_code, s.status FROM storage_position p LEFT JOIN sample s ON UPPER(s.field_label) = UPPER(p.label) WHERE p.rack = ? ORDER BY p.box_code, p.pos
2026-02-25 07:33:47.911 SLOW  5190 ms rows=247 user=mboyd screen="Project board" args=[32] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-25 07:42:54.412 SLOW  5861 ms rows=284 user=mboyd screen="Project board" args=[28] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-25 08:13:38.963 SLOW  3239 ms rows=254 user=mboyd screen="Site history" args=[12, 15] sql=SELECT s.sample_code, s.collected_on, s.depth_m, s.water_temp_c, e.extraction_id, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id AND w.assay_id = ? AND w.call = 'DET') AS det_wells FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.site_id = ? ORDER BY s.collected_on DESC
2026-02-25 08:47:43.394 SLOW  637 ms rows=49 user=hnichols screen="Site history" args=[1, 28] sql=SELECT s.sample_code, s.collected_on, s.depth_m, s.water_temp_c, e.extraction_id, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id AND w.assay_id = ? AND w.call = 'DET') AS det_wells FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.site_id = ? ORDER BY s.collected_on DESC
2026-02-25 09:50:32.461 SLOW  5372 ms rows=252 user=hnichols screen="Project board" args=[33] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code
2026-02-25 10:01:09.294 SLOW  3197 ms rows=648 user=ajacobs screen="Freezer rack map" args=["F1-R5"] sql=SELECT p.box_code, p.pos, p.label, s.sample_code, s.status FROM storage_position p LEFT JOIN sample s ON UPPER(s.field_label) = UPPER(p.label) WHERE p.rack = ? ORDER BY p.box_code, p.pos
2026-02-25 10:52:29.654 SLOW  854 ms rows=62 user=ajacobs screen="Site history" args=[4, 23] sql=SELECT s.sample_code, s.collected_on, s.depth_m, s.water_temp_c, e.extraction_id, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id AND w.assay_id = ? AND w.call = 'DET') AS det_wells FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.site_id = ? ORDER BY s.collected_on DESC
2026-02-25 11:46:35.438 SLOW  1635 ms rows=137 user=ajacobs screen="Site history" args=[9, 2] sql=SELECT s.sample_code, s.collected_on, s.depth_m, s.water_temp_c, e.extraction_id, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id AND w.assay_id = ? AND w.call = 'DET') AS det_wells FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.site_id = ? ORDER BY s.collected_on DESC
2026-02-25 12:05:20.018 SLOW  1563 ms rows=137 user=tromero screen="Site history" args=[9, 2] sql=SELECT s.sample_code, s.collected_on, s.depth_m, s.water_temp_c, e.extraction_id, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id AND w.assay_id = ? AND w.call = 'DET') AS det_wells FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.site_id = ? ORDER BY s.collected_on DESC
2026-02-25 13:12:27.871 SLOW  2229 ms rows=352 user=tromero screen="ASV browser" args=["COI"] sql=SELECT a.asv_id, a.marker, t.sci_name, a.pct_identity, LENGTH(a.seq) AS bp, (SELECT COUNT(*) FROM asv_count c WHERE c.asv_id = a.asv_id) AS n_samples FROM asv a LEFT JOIN taxon t ON t.taxon_id = a.taxon_id WHERE a.marker = ? ORDER BY t.sci_name, a.asv_id
2026-02-25 13:25:09.905 SLOW  4781 ms rows=236 user=smatthews screen="Project board" args=[31] sql=SELECT s.sample_id, s.sample_code, s.status, s.collected_on, e.extraction_id, e.extracted_on, (SELECT COUNT(*) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS n_wells, (SELECT MAX(w.loaded_at) FROM qpcr_well w WHERE w.extraction_id = e.extraction_id) AS last_plate FROM sample s LEFT JOIN extraction e ON e.sample_id = s.sample_id WHERE s.project_id = ? ORDER BY s.collected_on DESC, s.sample_code

… (the rest is in the original file)
```

## tinaja\_2026-03-16.db.gz

[Open the file](inputs/tinaja_2026-03-16.db.gz) · GZ file, 2.5 MB

GZ file (2,530 KB).
