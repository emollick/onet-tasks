# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## service\_2026-03.sql

[Open the file](output/service_2026-03.sql) · SQL code, 7 KB

```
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
```

## tinaja\_2026-03-16\_serviced.db

[Open the file](output/tinaja_2026-03-16_serviced.db) · SQLite database, 9.1 MB

**Table: client** (11 rows)

| client\_id | name | active |
|---|---|---|
| 1 | Lower Basin Water Users Cooperative | 1 |
| 2 | Mead &amp; Mohave Marina Operators Assn. | 1 |
| 3 | Silver State Springs Trust | 1 |
| 4 | Calico Ridge Environmental Consulting | 1 |
| 5 | Moapa Valley Irrigation Partners | 1 |
| 6 | Desert Reach Land Conservancy | 1 |
| 7 | Amargosa Aquatic Habitat Fund | 1 |
| 8 | Pahranagat Ranch Holdings | 1 |
| 9 | Ironwood Permitting Group | 1 |
| 10 | Clearline Raft &amp; Boat Inspection | 1 |
| 11 | Virgin River Aquatics (closed 2025) | 0 |

**Table: project** (34 rows)

| project\_id | client\_id | project\_code | title | opened\_on | closed\_on |
|---|---|---|---|---|---|
| 1 | 4 | P19-01 | Relict leopard frog occupancy 2019 | 2019-03-09 | 2020-02-22 |
| 2 | 5 | P19-02 | Wash outfall bioassessment 2019 | 2019-01-11 | 2020-01-18 |
| 3 | 2 | P19-03 | Razorback spawning survey 2019 | 2019-05-18 | 2020-04-28 |
| 4 | 7 | P20-01 | Marina slip surveillance 2020 | 2020-04-08 | 2021-09-10 |
| 5 | 3 | P20-02 | Boat ramp decon verification 2020 | 2020-03-25 | 2021-06-12 |
| 6 | 3 | P20-03 | Moapa dace recovery monitoring 2020 | 2020-05-19 | 2021-07-28 |
| 7 | 5 | P21-01 | Refugium water checks 2021 | 2021-05-19 | 2022-06-23 |
| 8 | 3 | P21-02 | Mountain spring baseline 2021 | 2021-01-14 | 2022-05-03 |
| 9 | 5 | P21-03 | Wash outfall bioassessment 2021 | 2021-05-09 | 2022-09-25 |
| 10 | 8 | P21-04 | Quagga veliger early detection 2021 | 2021-05-14 | 2022-06-20 |
| 11 | 1 | P22-01 | Boat ramp decon verification 2022 | 2022-01-19 | 2023-06-07 |
| 12 | 9 | P22-02 | Springsnail &amp; NZ mudsnail screen 2022 | 2022-02-09 | 2023-03-20 |
| 13 | 3 | P22-03 | Razorback spawning survey 2022 | 2022-05-07 | 2023-10-28 |
| 14 | 5 | P22-04 | Refugium water checks 2022 | 2022-02-11 | 2023-03-25 |
| 15 | 3 | P22-05 | Bonytail stocking follow-up 2022 | 2022-03-14 | 2023-03-08 |

… (19 more rows in the original file)

**Table: site** (65 rows)

| site\_id | site\_code | name | waterbody | county | state | lat | lon |
|---|---|---|---|---|---|---|---|
| 1 | LM-01 | Boulder Harbor | Lake Mead | Clark | NV | 36.025 | -114.713 |
| 2 | LM-02 | Hemenway Harbor | Lake Mead | Clark | NV | 36.0713 | -114.758 |
| 3 | LM-03 | Callville Bay | Lake Mead | Clark | NV | 36.0096 | -114.786 |
| 4 | LM-04 | Echo Bay | Lake Mead | Clark | NV | 35.9948 | -114.748 |
| 5 | LM-05 | Las Vegas Bay | Lake Mead | Clark | NV | 36.0565 | -114.743 |
| 6 | LM-06 | Overton Arm N | Lake Mead | Clark | NV | 36.0639 | -114.712 |
| 7 | LM-07 | Temple Bar | Lake Mead | Clark | NV | 36.0325 | -114.755 |
| 8 | LM-08 | South Cove | Lake Mead | Clark | NV | 35.9835 | -114.712 |
| 9 | LM-09 | Sentinel Island | Lake Mead | Clark | NV | 35.9938 | -114.74 |
| 10 | LM-10 | Virgin Basin | Lake Mead | Clark | NV | 35.9781 | -114.712 |
| 11 | MH-01 | Cottonwood Cove | Lake Mohave | Clark | NV | 35.4949 | -114.66 |
| 12 | MH-02 | Katherine Landing | Lake Mohave | Clark | NV | 35.4901 | -114.651 |
| 13 | MH-03 | Willow Beach | Lake Mohave | Clark | NV | 35.4415 | -114.661 |
| 14 | MH-04 | Princess Cove | Lake Mohave | Clark | NV | 35.4851 | -114.654 |
| 15 | MH-05 | Arizona Bay | Lake Mohave | Clark | NV | 35.4853 | -114.696 |

… (50 more rows in the original file)

**Table: sample** (7,745 rows)

| sample\_id | sample\_code | field\_label | project\_id | site\_id | collected\_on | collected\_by | volume\_ml | filter\_um | depth\_m | water\_temp\_c | status | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TJ-19-00001 | LW03-LL 012919 a | 2 | 19 | 2019-01-29 | tromero | 1000 | 0.45 | 0.2 | 10 | reported |   |
| 2 | TJ-19-00002 | LW01-Pw 012919 a | 2 | 17 | 2019-01-29 | seasonal | 1000 | 1.5 | 0.5 | 6.2 | reported |   |
| 3 | TJ-19-00003 | LW02-DC 012919 A | 2 | 18 | 2019-01-29 | ajacobs | 2000 | 5 | 3 | 7.6 | reported |   |
| 4 | TJ-19-00004 | LW04-NP 012919 a | 2 | 20 | 2019-01-29 | hnichols | 2000 | 5 | 3 | 8.4 | reported |   |
| 5 | TJ-19-00005 | LW02-DC 012919 b | 2 | 18 | 2019-01-29 | mboyd | 1000 | 5 | 5 | 7.7 | reported |   |
| 6 | TJ-19-00006 | LW05-NP 012919 A | 2 | 21 | 2019-01-29 | seasonal | 1000 | 1.5 | 0.5 | 7.8 | reported |   |
| 7 | TJ-19-00007 | LW06-NR 012919 a | 2 | 22 | 2019-01-29 | mboyd | 1000 | 1.5 | 0.2 | 8.6 | reported |   |
| 8 | TJ-19-00008 | Lw01-Pw 012919 B | 2 | 17 | 2019-01-29 | tromero | 2000 | 0.45 | 1 | 8.5 | reported |   |
| 9 | TJ-19-00009 | Lw01-Pw 012919 C | 2 | 17 | 2019-01-29 | hnichols | 1000 | 1.5 | 0.2 | 7.8 | reported |   |
| 10 | TJ-19-00010 | LW02-DC 012919 C | 2 | 18 | 2019-01-29 | hnichols | 1000 | 1.5 | 0.5 | 6.6 | reported |   |
| 11 | TJ-19-00011 | LW01-PW 012919 D | 2 | 17 | 2019-01-29 | ajacobs | 1500 | 1.5 | 0.2 | 7.9 | reported |   |
| 12 | TJ-19-00012 | LW01-Pw 012919 e | 2 | 17 | 2019-01-29 | tromero | 1000 | 1.5 | 0.2 | 9.3 | reported |   |
| 13 | TJ-19-00013 | LW04-NP 012919 b | 2 | 20 | 2019-01-29 | tromero | 500 | 5 | 0.2 | 7.6 | reported | filter clogged, 2 filters pooled |
| 14 | TJ-19-00014 | LW03-LL 012919 b | 2 | 19 | 2019-01-29 | mboyd | 1000 | 5 | 0.2 | 6.6 | reported |   |
| 15 | TJ-19-00015 | LW02-DC 012919 d | 2 | 18 | 2019-01-29 | mboyd | 1000 | 5 | 0.5 | 8.4 | reported |   |

… (7,730 more rows in the original file)

**Table: extraction** (7,790 rows)

| extraction\_id | sample\_id | extracted\_on | kit\_lot | elution\_ul | conc\_ng\_ul | tech |
|---|---|---|---|---|---|---|
| 1 | 14 | 2019-01-31 | QA191-47 | 100 | 5.78 | smatthews |
| 2 | 4 | 2019-02-01 | QA191-84 | 200 | 13.18 | ajacobs |
| 3 | 2 | 2019-02-04 | QA191-84 | 100 | 5.49 | hnichols |
| 4 | 6 | 2019-02-04 | QA191-84 | 100 | 4.82 | ajacobs |
| 5 | 16 | 2019-02-04 | QA191-84 | 200 | 9.4 | ajacobs |
| 6 | 13 | 2019-02-04 | QA191-84 | 100 | 10.05 | hnichols |
| 7 | 7 | 2019-02-05 | QA191-84 | 100 | 7.22 | ajacobs |
| 8 | 18 | 2019-02-05 | QA191-84 | 100 | 2.51 | ajacobs |
| 9 | 11 | 2019-02-06 | QA191-84 | 100 | 2.51 | smatthews |
| 10 | 25 | 2019-02-06 | QA191-84 | 100 | 11.57 | hnichols |
| 11 | 31 | 2019-02-06 | QA191-84 | 100 | 8.68 | hnichols |
| 12 | 35 | 2019-02-06 | QA191-84 | 100 | 3.61 | ajacobs |
| 13 | 9 | 2019-02-07 | QA191-84 | 100 | 0.4 | ajacobs |
| 14 | 17 | 2019-02-07 | QA191-84 | 100 | 6.14 | hnichols |
| 15 | 19 | 2019-02-08 | QA191-84 | 100 | 5.39 | hnichols |

… (7,775 more rows in the original file)

**Table: extraction\_merge** (37 rows)

| old\_extraction\_id | new\_extraction\_id | merged\_on | merged\_by | reason |
|---|---|---|---|---|
| 7170 | 7670 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7176 | 7671 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7181 | 7672 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7184 | 7673 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7187 | 7674 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7192 | 7675 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7198 | 7676 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7218 | 7677 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7222 | 7678 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7241 | 7679 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7250 | 7680 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7263 | 7681 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7266 | 7682 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7277 | 7683 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |
| 7283 | 7684 | 2026-01-29 | smatthews | VRA tube entered twice, kept relabelled tube |

… (22 more rows in the original file)

**Table: assay** (12 rows)

| assay\_id | assay\_code | target\_taxon | gene | lod\_copies | active |
|---|---|---|---|---|---|
| 1 | QM-COI1 | Dreissena rostriformis bugensis | COI | 1.8 | 1 |
| 2 | ZM-COI2 | Dreissena polymorpha | COI | 2.4 | 1 |
| 3 | RBS-CYB1 | Xyrauchen texanus | cytb | 5.2 | 1 |
| 4 | BTC-CYB1 | Gila elegans | cytb | 1.8 | 1 |
| 5 | MOD-ND2 | Moapa coriacea | ND2 | 1.8 | 1 |
| 6 | RLF-CYB2 | Rana onca | cytb | 2.4 | 1 |
| 7 | BUF-CYB1 | Lithobates catesbeianus | cytb | 1.8 | 1 |
| 8 | NZM-CYB1 | Potamopyrgus antipodarum | cytb | 5.2 | 1 |
| 9 | TIL-CYB3 | Oreochromis aureus | cytb | 5.2 | 1 |
| 10 | CRA-COI1 | Procambarus clarkii | COI | 3.1 | 1 |
| 11 | GZS-CYB1 | Dorosoma cepedianum | cytb | 1.8 | 1 |
| 12 | VRC-ND2 | Gila seminuda | ND2 | 1.8 | 1 |

**Table: qpcr\_run** (663 rows)

| run\_id | run\_code | run\_on | instrument | plate\_barcode | operator | slope | intercept |
|---|---|---|---|---|---|---|---|
| 1 | Q190221-1 | 2019-02-21 | CFX96 | PL653808 | hnichols | -3.264 | 37.93 |
| 2 | Q190221-2 | 2019-02-21 | QS5-A | PL345365 | hnichols | -3.388 | 38.78 |
| 3 | Q190227-1 | 2019-02-27 | QS5-A | PL927816 | hnichols | -3.394 | 38.45 |
| 4 | Q190510-1 | 2019-05-10 | CFX96 | PL132918 | hnichols | -3.305 | 37.76 |
| 5 | Q190513-1 | 2019-05-13 | CFX96 | PL362399 | hnichols | -3.437 | 38.06 |
| 6 | Q190516-1 | 2019-05-16 | QS5-A | PL977455 | ajacobs | -3.379 | 38.23 |
| 7 | Q190620-1 | 2019-06-20 | CFX96 | PL129745 | ajacobs | -3.378 | 38.37 |
| 8 | Q190626-1 | 2019-06-26 | QS5-A | PL489564 | hnichols | -3.323 | 38.33 |
| 9 | Q190626-2 | 2019-06-26 | QS5-A | PL409060 | hnichols | -3.421 | 38.05 |
| 10 | Q190729-1 | 2019-07-29 | CFX96 | PL567212 | hnichols | -3.37 | 38.79 |
| 11 | Q190807-1 | 2019-08-07 | QS5-A | PL292409 | ajacobs | -3.351 | 38.03 |
| 12 | Q190815-1 | 2019-08-15 | QS5-A | PL713109 | ajacobs | -3.425 | 38.66 |
| 13 | Q190819-1 | 2019-08-19 | CFX96 | PL758269 | hnichols | -3.401 | 39.16 |
| 14 | Q190826-1 | 2019-08-26 | QS5-A | PL807516 | hnichols | -3.384 | 38.51 |
| 15 | Q190902-1 | 2019-09-02 | QS5-A | PL105745 | hnichols | -3.419 | 38.03 |

… (648 more rows in the original file)

**Table: load\_batch** (11 rows)

| batch\_id | source\_file | target\_table | staging\_table | started\_at | finished\_at | rows\_loaded | status | loaded\_by | note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | sites\_2019.csv | site |   | 2021-03-04 10:12:00 | 2021-03-04 10:12:03 | 65 | complete | smatthews | moved off spreadsheets |
| 2 | samples\_2019\_2020.csv | sample |   | 2021-03-04 10:31:00 | 2021-03-04 10:31:19 | 746 | complete | smatthews |   |
| 3 | extractions\_2019\_2020.csv | extraction |   | 2021-03-04 11:02:00 | 2021-03-04 11:02:17 | 751 | complete | smatthews |   |
| 4 | plates\_2019\_2020.csv | qpcr\_well |   | 2021-03-05 09:20:00 | 2021-03-05 09:23:41 | 5352 | complete | smatthews |   |
| 5 | freezer\_inventory\_2022.xlsx | storage\_position | stg\_freezer | 2022-06-17 15:08:00 | 2022-06-17 15:08:22 | 549 | complete | ajacobs | staging dropped 2022-07 |
| 6 | taxonomy\_2024a.csv | taxon | stg\_taxonomy | 2024-02-09 13:40:00 | 2024-02-09 13:40:05 | 248 | complete | smatthews | staging dropped 2024-03 |
| 7 | vra\_samples\_2022\_24.csv | sample | stg\_vra\_samples | 2026-01-13 11:05:00 | 2026-01-13 11:05:12 | 520 | complete | smatthews | staging dropped 2026-02 |
| 8 | vra\_extractions\_2022\_24.csv | extraction | stg\_vra\_extractions | 2026-01-13 11:20:00 | 2026-01-13 11:20:09 | 551 | complete | smatthews | staging dropped 2026-02; 37 double entries merged 29 Jan |
| 9 | vra\_plates\_2022\_24.csv | qpcr\_well | stg\_vra\_plates | 2026-02-21 14:12:08 |   | 3500 | failed | smatthews | fast mode (well index off during load). Laptop slept, load stopped part way |
| 10 | vra\_plates\_2022\_24.csv | qpcr\_well | stg\_vra\_plates | 2026-02-21 15:05:41 | 2026-02-21 15:06:30 | 5580 | complete | smatthews | fast mode (well index off during load). Rerun of batch 9 from line 1 |
| 11 | ms\_core\_260311\_asv\_table.csv | asv\_count | stg\_mb\_2603 | 2026-03-12 16:22:10 |   |   | open | smatthews | waiting on 4 sample codes from Hannah before loading |

**Table: qpcr\_well** (60,183 rows)

| well\_id | run\_id | well | well\_type | extraction\_id | assay\_id | cq | copies\_rxn | call | batch\_id | loaded\_at |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | A01 | UNK | 1 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 2 | 1 | A02 | UNK | 1 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 3 | 1 | A03 | UNK | 1 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 4 | 1 | A04 | UNK | 2 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 5 | 1 | A05 | UNK | 2 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 6 | 1 | A06 | UNK | 2 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 7 | 1 | A07 | UNK | 3 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 8 | 1 | A08 | UNK | 3 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 9 | 1 | A09 | UNK | 3 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 10 | 1 | A10 | UNK | 4 | 1 | 33.68 | 20 | DET |   | 2019-02-21 14:43:00 |
| 11 | 1 | A11 | UNK | 4 | 1 | 33.62 | 20.9 | DET |   | 2019-02-21 14:43:00 |
| 12 | 1 | A12 | UNK | 4 | 1 | 34.01 | 15.9 | DET |   | 2019-02-21 14:43:00 |
| 13 | 1 | B01 | UNK | 5 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 14 | 1 | B02 | UNK | 5 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |
| 15 | 1 | B03 | UNK | 5 | 1 |   |   | ND |   | 2019-02-21 14:43:00 |

… (60,168 more rows in the original file)

**Table: qpcr\_well\_hold** (57 rows)

| well\_id | run\_id | well | well\_type | extraction\_id | assay\_id | cq | copies\_rxn | call | batch\_id | loaded\_at | held\_on | reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 49114 | 543 | C04 | UNK | 88123 | 6 |   |   | ND |   | 2025-10-16 17:51:35 | 2025-11-15 | extraction\_id 88123 not in extraction or extraction\_merge (typo on plate map?) |
| 49115 | 543 | C05 | UNK | 88123 | 6 |   |   | ND |   | 2025-10-16 17:51:35 | 2025-11-15 | extraction\_id 88123 not in extraction or extraction\_merge (typo on plate map?) |
| 49116 | 543 | C06 | UNK | 88123 | 6 |   |   | ND |   | 2025-10-16 17:51:35 | 2025-11-15 | extraction\_id 88123 not in extraction or extraction\_merge (typo on plate map?) |
| 54688 | 602 | E04 | UNK | 7221 | 1 | 32.1 | 59.6 | DET | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220829\_07) |
| 54689 | 602 | E05 | UNK | 7221 | 1 | 33 | 32.6 | DET | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220829\_07) |
| 54690 | 602 | E06 | UNK | 7221 | 1 | 32.24 | 54.2 | DET | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220829\_07) |
| 54784 | 603 | E04 | UNK | 7221 | 3 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220913\_08) |
| 54785 | 603 | E05 | UNK | 7221 | 3 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220913\_08) |
| 54786 | 603 | E06 | UNK | 7221 | 3 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220913\_08) |
| 54880 | 604 | E04 | UNK | 7221 | 12 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220928\_09) |
| 54881 | 604 | E05 | UNK | 7221 | 12 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220928\_09) |
| 54882 | 604 | E06 | UNK | 7221 | 12 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7221 not in extraction or extraction\_merge (plate VRA\_220928\_09) |
| 55282 | 608 | F10 | UNK | 7281 | 1 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7281 not in extraction or extraction\_merge (plate VRA\_221128\_13) |
| 55283 | 608 | F11 | UNK | 7281 | 1 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7281 not in extraction or extraction\_merge (plate VRA\_221128\_13) |
| 55284 | 608 | F12 | UNK | 7281 | 1 |   |   | ND | 9 | 2026-02-21 14:12:08 | 2026-03-16 | extraction\_id 7281 not in extraction or extraction\_merge (plate VRA\_221128\_13) |

… (42 more rows in the original file)

**Table: seq\_run** (38 rows)

| seq\_run\_id | run\_code | run\_on | marker | platform | reads\_pf |
|---|---|---|---|---|---|
| 1 | MS210901-12S | 2021-09-01 | 12S | MiSeq v2 2x150 | 6941580 |
| 2 | MS210827-COI | 2021-08-27 | COI | MiSeq v2 2x250 | 6611688 |
| 3 | MS211217-12S | 2021-12-17 | 12S | MiSeq v2 2x150 | 10651934 |
| 4 | MS211227-COI | 2021-12-27 | COI | MiSeq v2 2x250 | 10990607 |
| 5 | MS220509-12S | 2022-05-09 | 12S | MiSeq v2 2x150 | 9827167 |
| 6 | MS220523-COI | 2022-05-23 | COI | MiSeq v2 2x250 | 8152629 |
| 7 | MS220729-12S | 2022-07-29 | 12S | MiSeq v2 2x150 | 9846141 |
| 8 | MS220711-COI | 2022-07-11 | COI | MiSeq v2 2x250 | 6438776 |
| 9 | MS221024-12S | 2022-10-24 | 12S | MiSeq v2 2x150 | 11509899 |
| 10 | MS221024-COI | 2022-10-24 | COI | MiSeq v2 2x250 | 9751069 |
| 11 | MS230103-12S | 2023-01-03 | 12S | MiSeq v2 2x150 | 8744470 |
| 12 | MS230104-COI | 2023-01-04 | COI | MiSeq v2 2x250 | 8419011 |
| 13 | MS230501-12S | 2023-05-01 | 12S | MiSeq v2 2x150 | 11713763 |
| 14 | MS230424-COI | 2023-04-24 | COI | MiSeq v2 2x250 | 11609353 |
| 15 | MS230804-12S | 2023-08-04 | 12S | MiSeq v2 2x150 | 10916661 |

… (23 more rows in the original file)

**Table: taxon** (248 rows)

| taxon\_id | parent\_id | rank | sci\_name |
|---|---|---|---|
| 1 |   | family | Catostomidae |
| 2 | 1 | genus | Xyrauchen |
| 3 | 2 | species | Xyrauchen texanus |
| 4 | 1 | genus | Catostomus |
| 5 | 4 | species | Catostomus latipinnis |
| 6 | 4 | species | Catostomus clarkii |
| 7 | 4 | species | Catostomus insignis |
| 8 |   | family | Cyprinidae |
| 9 | 8 | genus | Gila |
| 10 | 9 | species | Gila elegans |
| 11 | 9 | species | Gila seminuda |
| 12 | 9 | species | Gila robusta |
| 13 | 9 | species | Gila cypha |
| 14 | 8 | genus | Moapa |
| 15 | 14 | species | Moapa coriacea |

… (233 more rows in the original file)

**Table: asv** (1,656 rows)

| asv\_id | marker | taxon\_id | pct\_identity | seq |
|---|---|---|---|---|
| 1 | 12S | 3 | 99.4 | ACCGAAAACGCATAACTTAAGTTTCGACTACAAAGATGTACCCACTCTCGGCAATACAGCTTAAAAGAGATCGAGCCCGAAGTTTAGTGGCAACGACTACCAACGCCTGATTTATTGGGCTTAAACCTTGTTATAGCCTGGCCTCACCGCTGTAAACTCCTGGGGTAGCGT |
| 2 | 12S | 3 | 99.4 | ACCGAAAACGCATAACTTAAGTTTCGACTACAAAGATGTACCCACTCTCGGCAATACAGCTTAAAAGAGATCGAGCCCGAAGTTTAGTGGCAACGACTACCAACGCCTGATTTATTGGCCTTAAACCTTGTTATAGCCTGGCCTCACCGCTGTAAACTCCTGGGGTAGCGT |
| 3 | 12S | 3 | 99.4 | ACCGAAAACGCATAACTTAAGTTTCGACTACAAAGATGTACCCACTCTCGGCAATACAGCTTAAAAGAGATCGAGCCCGAAGTTTAGTGGCAACGACGACCAACGCCTGATTTATTGGGCTTAAACCTTGTTATAGCCTGGCCTCACCGCTGTAAACTCCTGGGGTAGCGT |
| 4 | 12S | 3 | 100 | ACCGAAAACGCATAACTTAAGTTTCGACTACAAAGATGTACCCACTCTCGGCAATACAGCTTAAAAGAGATCGAGCCCGAAGTTTAGTGGCAACGACTACCAACGCCTGATTTATTGGGCTTAAACCTTGTTATAGCCTGGCCTCACCGCTGTAAACTCCTGGGGTAGCGT |
| 5 | 12S | 2 | 98.2 | ACCGAAAACGCATCACTTAATTTTCGACTACAAAGATGTACCCACTCTCGGCAATACAGCTTAAAAGAGATCGAGCCCGAAGTTTAGTGGCAACGACTACCAACGCCTGATTTATTGGGCTTAAACCTTGTTATAGCCTGCCCTCACCGCTGTAAACTCCTGGGGTAGCGT |
| 6 | 12S | 2 | 98.2 | CACGAAAACGCATAACTTAAGTTTCGACTACAAAGATGTACCCACTCTCGGCAATACAGCTTAAAAGAGATCGAGCCCGAAGTTTAGTGGCAACGACTACCAACGCCTGATTTATTGGGCTTAAACCTTGTTATAGCCTGGCCTCACCGCTGTAAACTCCTGGGGTAGCGT |
| 7 | 12S | 3 | 99.1 | ACCGAAAACGCATAACTTAAGTTTCGACTACAAAGATGTACCCACTCTCGGCAATACAGCTTAAAAGAGATCGAGCCCGAAGTTTAGTGGCAACGTCTACCAACGCCTGATTTATTGGGCTTAAACCTTGTTATAGCCTGGCCTCACCGCTGTAAACTCCTGGGGTAGCGT |
| 8 | 12S | 3 | 99.4 | ACCGAAAACGCATAACTTAAGTTTCGACTAAAAAGATGTACCCACTCTCGGCAATACAGCTTAAAAGAGATCGAGCCCGAAGTTTAGTGGCAACGACTACCAACGCCTGATTTATTGGGCTTAAACCTTGTTATAGCCTGGCCTCACCGCTGTAAACTCCTGGGGTAGCGT |
| 9 | 12S | 5 | 99.7 | AACGAAAACGCATGACGTAAGATTCGGCTATTAAGATGTGCCCAATTTCGCGAATAGGTCTTCCAAGAGATCGGGCCGGAAGTATAGGGGCGACGACTACCAATGCCTGATGTATTGGGCTTAAACCGTGGCATGGTCTCGGACCAACAGTCCTAACTCCCCGGGTAGCGT |
| 10 | 12S | 5 | 99.1 | AACGAAAACGCATGACGTAAGATTCGGCTATTAAGATGTGCCCAATTTCGCGAATAGGTCTTCCAAGAGATCGGGCCGGAAGTATAGGGGCGACGACTACCAATGCCTGATGTATTGGGCTTAAACCGTGGCATGGTCTCGGACCAACAGTCCTAACTCCCCGGGTAGCGT |
| 11 | 12S | 5 | 99.4 | AACGAAAACGCATGACGTAAGATTCGGCTATTAAGATGTGCCCAATTTCGCGAATAGGTCTTCCAAGAGATCGCGCCGGAAGTATAGGGGCGACGACTACCAATGCCTGATGTATTGGGCTTAAACCGTGGCATGGTCTCGGACCAACAGTCCTAACTCCCCGGGTAGCGT |
| 12 | 12S | 5 | 99.1 | AACGAAAACGCATGACGTAAGATTCGGCTATTAAGATGTGCCCAATTTCGCGAATAGGTCTTCCAAGAGATCGGGCCGGAAGTATAGGGGCGACGACTACCAATGCCTTATGTATTGGGCTTAAACCGTGGCATGGTCTCGGACCAACAGTCCTAACTCCCCGGGTAGCGT |
| 13 | 12S | 5 | 98.5 | AACGAAAACGCATGACGTAATATTCGGCTATTAAGATGTGCCCAATTTCGCGAATAGGTCTTCCAAGAGATCGGGCCGGAAGTATAGGGGCGACGACTACCAATGCCTGATGTATTGGGCTTAAACCGTGGCATGGTCTCGGACCCACAGTCCTAACTCCCCGGGTAGCGT |
| 14 | 12S | 5 | 99.4 | AACGAAAACGCATGACGTAAGATTCGGCTATTAAGATGTGCCCAATTTCGCGAATAGGTCTTCCAAGAGATCGGGCCGGAAGTATAGGGGCGACGACTACCAATGCCTGATGTATTGCGCTTAAACCGTGGCATGGTCTCGGACCAACAGTCCTAACTCCCCGGGTAGCGT |
| 15 | 12S | 5 | 99.7 | AACGAAAACGCATGACGTAAGATTCGGCTATTAAGATGTGCCCAATTTCGCGAATAGGTCTTCCAAGAGATCGGGCCGGAAGTATAGGGGCGACGACTACCAATGCCTGATGTATTGGGCTTAAACCGTGGCATGGTCTCGGACCAACAGTCCTAACTCCCCGGGTAGCGT |

… (1,641 more rows in the original file)

**Table: asv\_count** (55,811 rows)

| seq\_run\_id | sample\_id | asv\_id | reads |
|---|---|---|---|
| 1 | 747 | 56 | 747 |
| 1 | 747 | 75 | 178 |
| 1 | 747 | 219 | 172 |
| 1 | 747 | 350 | 78 |
| 1 | 747 | 399 | 15 |
| 1 | 747 | 439 | 3242 |
| 1 | 747 | 483 | 135 |
| 1 | 747 | 568 | 98 |
| 1 | 747 | 666 | 19 |
| 1 | 747 | 820 | 5 |
| 1 | 747 | 853 | 132 |
| 1 | 747 | 1009 | 16 |
| 1 | 747 | 1062 | 23 |
| 1 | 747 | 1088 | 1083 |
| 1 | 747 | 1213 | 306 |

… (55,796 more rows in the original file)

**Table: storage\_position** (6,152 rows)

| position\_id | rack | box\_code | pos | label |
|---|---|---|---|---|
| 1 | F1-R1 | BX101 | A1 | LW05-NP 011922 A |
| 2 | F1-R1 | BX101 | A2 | LW02-DC 011922 A |
| 3 | F1-R1 | BX101 | A3 | LW02-DC 011922 B |
| 4 | F1-R1 | BX101 | A4 | LW02-DC 011922 C |
| 5 | F1-R1 | BX101 | A5 | LW05-NP 011922 B |
| 6 | F1-R1 | BX101 | A6 | LW01-PW 011922 A |
| 7 | F1-R1 | BX101 | A7 | LW02-DC 011922 D |
| 8 | F1-R1 | BX101 | A8 | LW05-NP 011922 C |
| 9 | F1-R1 | BX101 | A9 | LW04-NP 011922 A |
| 10 | F1-R1 | BX101 | B1 | LW02-DC 011922 E |
| 11 | F1-R1 | BX101 | B2 | LW04-NP 011922 B |
| 12 | F1-R1 | BX101 | B3 | LW03-LL 011922 A |
| 13 | F1-R1 | BX101 | B4 | LW06-NR 011922 A |
| 14 | F1-R1 | BX101 | B5 | LW04-NP 011922 D |
| 15 | F1-R1 | BX101 | B6 | LW02-DC 011922 F |

… (6,137 more rows in the original file)

**Table: app\_event** (6,744 rows)

| event\_id | at | user\_name | screen | detail |
|---|---|---|---|---|
| 7735 | 2025-10-01 08:08:26 | hnichols | Plate review | run\_id=582 |
| 7736 | 2025-10-01 08:18:09 | ajacobs | Plate review | run\_id=588 |
| 7737 | 2025-10-01 08:19:43 | smatthews | Taxon list |   |
| 7738 | 2025-10-01 08:22:49 | lbennett | Sample detail | sample\_id=6801 |
| 7739 | 2025-10-01 08:52:52 | hnichols | Sample detail | sample\_id=6798 |
| 7740 | 2025-10-01 09:20:59 | ajacobs | Plate review | run\_id=589 |
| 7741 | 2025-10-01 09:29:03 | tromero | Sample list |   |
| 7742 | 2025-10-01 09:45:42 | hnichols | Report builder |   |
| 7743 | 2025-10-01 10:06:50 | mboyd | Sample detail | sample\_id=6458 |
| 7744 | 2025-10-01 10:10:42 | hnichols | Sample detail | sample\_id=7056 |
| 7745 | 2025-10-01 10:11:56 | rmunoz | Sample detail | sample\_id=6979 |
| 7746 | 2025-10-01 10:20:42 | rmunoz | Report builder |   |
| 7747 | 2025-10-01 10:22:43 | hnichols | Sample list |   |
| 7748 | 2025-10-01 10:23:17 | hnichols | Freezer list |   |
| 7749 | 2025-10-01 10:23:33 | mboyd | Sample list |   |

… (6,729 more rows in the original file)

**Table: maintenance\_log** (13 rows)

| log\_id | done\_on | done\_by | size\_before\_mb | size\_after\_mb | notes |
|---|---|---|---|---|---|
| 1 | 2025-03-15 | smatthews | 8.71 | 8.52 | analyze, vacuum |
| 2 | 2025-04-19 | smatthews | 8.66 | 8.55 | analyze, vacuum |
| 3 | 2025-05-17 | smatthews | 8.72 | 8.61 | analyze, vacuum |
| 4 | 2025-06-21 | smatthews | 8.83 | 8.69 | analyze, vacuum |
| 5 | 2025-07-19 | smatthews | 8.84 | 8.77 | analyze, vacuum |
| 6 | 2025-08-16 | smatthews | 8.93 | 8.84 | analyze, vacuum |
| 7 | 2025-09-20 | smatthews | 9.02 | 8.31 | app\_event before 2025-04-01 cleared (14,206 rows); analyze, vacuum |
| 8 | 2025-10-18 | smatthews | 8.46 | 8.39 | analyze, vacuum |
| 9 | 2025-11-15 | smatthews | 8.55 | 8.47 | 3 wells from Q251016-1 put on hold, see qpcr\_well\_hold; analyze, vacuum |
| 10 | 2025-12-20 | smatthews | 8.61 | 8.54 | analyze, vacuum |
| 11 | 2026-01-17 | smatthews | 9.94 | 9.86 | VRA samples and extractions loaded 13 Jan, staging kept until checked; analyze, vacuum |
| 12 | 2026-02-14 | smatthews | 11.63 | 10.79 | stg\_vra\_samples and stg\_vra\_extractions dropped; analyze, vacuum |
| 13 | 2026-03-16 | smatthews | 12.61 | 9.05 | 3,500 double-loaded wells deleted (VRA batches 9 and 10), 333 wells moved to merged extraction, 54 wells put on hold, see qpcr\_well\_hold; ux\_qpcr\_well\_run\_id\_well rebuilt; stg\_vra\_plates dropped; app\_event before 2025-10-01 cleared (7,734 rows); 3 repeat indexes dropped, 3 added for slow screens; … |

**Table: stg\_mb\_2603** (649 rows)

| line\_no | sample\_code | marker | asv\_hash | reads |
|---|---|---|---|---|
| 1 | TJ-25-01301 | 12S | 1b14865013bc3c50 | 305 |
| 2 | TJ-25-01301 | 12S | eabb4fae57a66c47 | 17 |
| 3 | TJ-25-01301 | 12S | 1ba8e7c4f03f14ce | 1120 |
| 4 | TJ-25-01301 | COI | 13b442ededfc4fe5 | 673 |
| 5 | TJ-25-01301 | 12S | 5c2034606ac5de42 | 86 |
| 6 | TJ-25-01301 | COI | a55bb8316dfd0d08 | 4 |
| 7 | TJ-25-01301 | 12S | dfcf152161df3d55 | 227 |
| 8 | TJ-25-01301 | COI | a04d95acc8600e92 | 107 |
| 9 | TJ-25-01301 | 12S | 66bcc64e58ecdec8 | 144 |
| 10 | TJ-25-01301 | COI | 48b209bbcc1be6e3 | 476 |
| 11 | TJ-25-01301 | 12S | 52c185a6f56a3a8d | 9 |
| 12 | TJ-25-01301 | COI | 34da515f7aad4309 | 241 |
| 13 | TJ-25-01301 | COI | afa4b0978d3a8de5 | 719 |
| 14 | TJ-25-01301 | COI | dd9bf0d658ed2d3b | 5702 |
| 15 | TJ-25-01301 | COI | 01e1933c3597325f | 98 |

… (634 more rows in the original file)
