-- 22_swap.sql - run by 22_swap.sh. The parent table, its rights, its view and its number sequence all stay as they are.
BEGIN;
LOCK TABLE geno.geno_call, geno.geno_call_2023, geno.geno_call_2024, geno.geno_call_2025, geno.geno_call_2026 IN ACCESS EXCLUSIVE MODE;
DO $$
DECLARE y int; s text; BEGIN
  IF EXISTS (SELECT 1 FROM ops.call_change_log) THEN RAISE EXCEPTION 'calls changed since the comparison: run step 20 again'; END IF;
  IF EXISTS (SELECT 1 FROM pg_prepared_xacts) THEN RAISE EXCEPTION 'a load is half finished'; END IF;
  IF EXISTS (SELECT 1 FROM geno.geno_call_2027) THEN RAISE EXCEPTION 'geno_call_2027 was expected to be empty'; END IF;
  FOREACH y IN ARRAY ARRAY[2023,2024,2025,2026] LOOP
    EXECUTE format('DROP TRIGGER IF EXISTS note_call_change ON geno.geno_call_%s', y);
    EXECUTE format('ALTER TABLE geno.geno_call DETACH PARTITION geno.geno_call_%s', y);
  END LOOP;
  ALTER TABLE geno.geno_call          ALTER COLUMN call_id      TYPE bigint;  -- only the empty 2027 table is attached now
  ALTER TABLE geno.geno_call_override ALTER COLUMN call_id      TYPE bigint;
  ALTER TABLE ops.export_state        ALTER COLUMN last_call_id TYPE bigint;
  FOREACH y IN ARRAY ARRAY[2023,2024,2025,2026] LOOP
    EXECUTE format('ALTER TABLE geno.geno_call_%s RENAME TO geno_call_%s_old', y, y);
    EXECUTE format('ALTER TABLE geno.geno_call_%s_new RENAME TO geno_call_%s', y, y);
    FOREACH s IN ARRAY ARRAY['pkey','sample_marker_key','family_marker_ix','batch_ix','called_at_brin'] LOOP
      CONTINUE WHEN s='called_at_brin' AND y<>2026;
      EXECUTE format('ALTER INDEX geno.geno_call_%s_%s RENAME TO geno_call_%s_old_%s', y, s, y, s);
      EXECUTE format('ALTER INDEX geno.geno_call_%s_new_%s RENAME TO geno_call_%s_%s', y, s, y, s);
    END LOOP;
    EXECUTE format('ALTER TABLE geno.geno_call ATTACH PARTITION geno.geno_call_%s FOR VALUES IN (%s)', y, y);
  END LOOP;
END $$;
COMMIT;
