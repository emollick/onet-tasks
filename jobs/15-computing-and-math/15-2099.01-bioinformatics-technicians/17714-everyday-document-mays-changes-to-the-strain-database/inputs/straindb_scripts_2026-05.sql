-- StrainDB scripts run against production, May 2026, in the order they were run.
-- One file so they can be read together. Originals are in /srv/straindb/sql/2026-05/.
-- L. Knight


-- =====================================================================
-- file: 4.3.0_taxonomy.sql            SDB-212
-- Thu 7 May 2026, evening window
-- =====================================================================
SET application_name = '4.3.0_taxonomy.sql';
BEGIN;

ALTER TABLE organism ADD COLUMN legacy_name varchar(80);
ALTER TABLE organism ADD COLUMN name_updated_on date;
COMMENT ON COLUMN organism.legacy_name IS 'Genus and species before the last name change; blank if never renamed';
COMMENT ON COLUMN organism.name_updated_on IS 'Date genus/species was last changed in StrainDB';

UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Lactiplantibacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species = 'plantarum';
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Lentilactobacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species IN ('buchneri','hilgardii');
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Levilactobacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species = 'brevis';
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Lacticaseibacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species IN ('casei','paracasei','rhamnosus');
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Limosilactobacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species IN ('fermentum','reuteri');
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Ligilactobacillus', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Lactobacillus' AND species IN ('animalis','salivarius');
UPDATE organism SET legacy_name = genus || ' ' || species,
                    genus = 'Acidipropionibacterium', name_updated_on = DATE '2026-05-07'
 WHERE genus = 'Propionibacterium' AND species = 'acidipropionici';
-- acidophilus and delbrueckii stay in Lactobacillus, freudenreichii stays in Propionibacterium

-- label view: old name goes on the end so nothing that reads by position breaks
CREATE OR REPLACE VIEW v_label_strains AS
 SELECT s.strain_id,
        o.genus || ' ' || o.species || COALESCE(' subsp. ' || o.subspecies, '') AS organism_name,
        s.deposit_no, s.program, o.legacy_name
   FROM strain s JOIN organism o USING (organism_id)
  WHERE s.status = 'active' AND s.deposit_no IS NOT NULL;

INSERT INTO schema_version (version, script) VALUES ('4.3.0', '4.3.0_taxonomy.sql');
COMMIT;


-- =====================================================================
-- file: 4.3.1_mic_precision.sql       SDB-216
-- Thu 14 May 2026, evening window
-- mic_fix_SDB-216.csv = mic_id plus the value from Olga's original bench
-- files, every result under 0.25 ug/mL
-- =====================================================================
SET application_name = '4.3.1_mic_precision.sql';
BEGIN;

ALTER TABLE mic_result ALTER COLUMN mic_ug_ml TYPE numeric(8,3);   -- was numeric(6,2)

CREATE TEMP TABLE mic_fix (mic_id integer PRIMARY KEY, bench_value numeric(8,3) NOT NULL) ON COMMIT DROP;
\copy mic_fix FROM 'mic_fix_SDB-216.csv' WITH (FORMAT csv, HEADER)

UPDATE mic_result m SET mic_ug_ml = f.bench_value
  FROM mic_fix f
 WHERE f.mic_id = m.mic_id AND m.mic_ug_ml <> f.bench_value;

INSERT INTO schema_version (version, script) VALUES ('4.3.1', '4.3.1_mic_precision.sql');
COMMIT;


-- =====================================================================
-- file: 4.3.2_amr_runs.sql            SDB-213
-- Tried Thu 14 May, failed and rolled back. Run again Fri 15 May with
-- the uq_amr_hit swap added.
-- =====================================================================
SET application_name = '4.3.2_amr_runs.sql';
BEGIN;

CREATE TABLE amr_run (
  run_id            integer PRIMARY KEY,
  software_version  varchar(12) NOT NULL,      -- AMRFinderPlus release
  db_version        varchar(14) NOT NULL,      -- AMRFinderPlus reference database release
  run_on            date NOT NULL,
  run_by            varchar(20) NOT NULL,
  assemblies_run    integer NOT NULL           -- number of assemblies given to the run
);
CREATE TRIGGER trg_audit AFTER INSERT OR UPDATE OR DELETE ON amr_run
  FOR EACH ROW EXECUTE FUNCTION fn_audit('run_id');
GRANT SELECT ON amr_run TO lab_ro;

INSERT INTO amr_run VALUES
  (1, '4.0.23', '2025-07-16.1', '2025-08-11', 'lknight', 165),
  (2, '4.2.7',  '2026-03-24.1', '2026-05-13', 'lknight', 206);

ALTER TABLE amr_hit ADD COLUMN run_id integer REFERENCES amr_run;
ALTER TABLE amr_hit ADD COLUMN is_current boolean NOT NULL DEFAULT true;
COMMENT ON COLUMN amr_hit.is_current IS 'true for hits from the latest run only';

-- keep the old calls, just mark them
UPDATE amr_hit SET run_id = 1, is_current = false;
ALTER TABLE amr_hit ALTER COLUMN run_id SET NOT NULL;

-- 15 May: same gene at the same place is expected once per run
ALTER TABLE amr_hit DROP CONSTRAINT uq_amr_hit;
ALTER TABLE amr_hit ADD CONSTRAINT uq_amr_hit UNIQUE (run_id, assembly_id, contig, start_pos, gene_symbol);

-- db_version now lives in amr_run
ALTER TABLE amr_hit DROP COLUMN db_version;

\copy amr_hit (run_id, assembly_id, gene_symbol, subclass, method, pct_coverage, pct_identity, contig, start_pos, stop_pos, strand) FROM 'amrfinder_run2.csv' WITH (FORMAT csv, HEADER)

CREATE VIEW v_amr_current AS
 SELECT a.strain_id, h.gene_symbol, h.subclass, h.method, h.pct_coverage, h.pct_identity, r.db_version
   FROM amr_hit h JOIN assembly a USING (assembly_id) JOIN amr_run r USING (run_id)
  WHERE h.is_current AND a.is_current;
GRANT SELECT ON v_amr_current TO lab_ro;

-- summary view: count current hits only
CREATE OR REPLACE VIEW v_strain_summary AS
 SELECT s.strain_id, o.genus || ' ' || o.species AS organism_name, s.status, s.program, s.freezer_loc,
        a.assembly_version, a.n50_bp,
        (SELECT count(*) FROM amr_hit h WHERE h.assembly_id = a.assembly_id AND h.is_current) AS amr_hits,
        (SELECT count(DISTINCT m.antimicrobial) FROM mic_result m WHERE m.strain_id = s.strain_id) AS mic_drugs
   FROM strain s JOIN organism o USING (organism_id)
   LEFT JOIN assembly a ON a.strain_id = s.strain_id AND a.is_current;

INSERT INTO schema_version (version, script) VALUES ('4.3.2', '4.3.2_amr_runs.sql');
COMMIT;


-- =====================================================================
-- file: 4.3.3_freezer_split.sql       SDB-214
-- Thu 21 May 2026, evening window
-- =====================================================================
SET application_name = '4.3.3_freezer_split.sql';
BEGIN;

ALTER TABLE strain
  ADD COLUMN freezer      varchar(3),    -- F1 to F3, the -80s
  ADD COLUMN rack         varchar(3),    -- R1 to R6
  ADD COLUMN box          varchar(4),    -- B01 to B16
  ADD COLUMN box_pos      varchar(2),    -- A1 to I9, 81-place box
  ADD COLUMN storage_note varchar(80);   -- anything that is not a -80 box position

UPDATE strain
   SET freezer = split_part(freezer_loc, '-', 1), rack    = split_part(freezer_loc, '-', 2),
       box     = split_part(freezer_loc, '-', 3), box_pos = split_part(freezer_loc, '-', 4)
 WHERE freezer_loc ~ '^F[1-3]-R[1-6]-B[0-9]{2}-[A-I][1-9]$';

-- the ones that do not fit the pattern: keep the text as it was
UPDATE strain SET storage_note = freezer_loc
 WHERE freezer_loc IS NOT NULL AND freezer IS NULL;

DROP VIEW v_strain_summary;
ALTER TABLE strain DROP COLUMN freezer_loc;
CREATE VIEW v_strain_summary AS
 SELECT s.strain_id, o.genus || ' ' || o.species AS organism_name, s.status, s.program,
        s.freezer, s.rack, s.box, s.box_pos,
        a.assembly_version, a.n50_bp,
        (SELECT count(*) FROM amr_hit h WHERE h.assembly_id = a.assembly_id AND h.is_current) AS amr_hits,
        (SELECT count(DISTINCT m.antimicrobial) FROM mic_result m WHERE m.strain_id = s.strain_id) AS mic_drugs
   FROM strain s JOIN organism o USING (organism_id)
   LEFT JOIN assembly a ON a.strain_id = s.strain_id AND a.is_current;
GRANT SELECT ON v_strain_summary TO lab_ro;

INSERT INTO schema_version (version, script) VALUES ('4.3.3', '4.3.3_freezer_split.sql');
COMMIT;


-- =====================================================================
-- file: fix_SDB-211_merge.sql         SDB-211
-- Fri 22 May 2026
-- =====================================================================
SET application_name = 'fix_SDB-211_merge.sql';
BEGIN;
UPDATE mic_result SET strain_id = 'TB-0231' WHERE strain_id = 'TB-0288';
UPDATE assembly   SET strain_id = 'TB-0231', assembly_version = 2, is_current = false WHERE strain_id = 'TB-0288';
UPDATE strain     SET status = 'merged', merged_into = 'TB-0231' WHERE strain_id = 'TB-0288';
COMMIT;


-- =====================================================================
-- file: fix_SDB-219_deposit.sql       SDB-219
-- Tue 26 May 2026
-- =====================================================================
SET application_name = 'fix_SDB-219_deposit.sql';
BEGIN;
UPDATE strain SET deposit_no = 'NRRL B-68241' WHERE strain_id = 'TB-0094' AND deposit_no = 'NRRL B-68214';
COMMIT;


-- =====================================================================
-- file: grant_SDB-220_reg_ro.sql      SDB-220
-- Thu 28 May 2026, evening window
-- =====================================================================
SET application_name = 'grant_SDB-220_reg_ro.sql';
CREATE ROLE reg_ro NOLOGIN;
GRANT SELECT ON v_label_strains, v_amr_current, amr_run, mic_result TO reg_ro;
GRANT reg_ro TO mtidwell;
