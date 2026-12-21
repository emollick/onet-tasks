-- 22R_swap_back.sql - run by 22R_swap_back.sh
BEGIN;
LOCK TABLE geno.geno_call IN ACCESS EXCLUSIVE MODE;
DO $$
DECLARE y int; s text; BEGIN
  FOREACH y IN ARRAY ARRAY[2023,2024,2025,2026] LOOP
    EXECUTE format('ALTER TABLE geno.geno_call DETACH PARTITION geno.geno_call_%s', y);
  END LOOP;
  ALTER TABLE geno.geno_call          ALTER COLUMN call_id      TYPE integer;
  ALTER TABLE geno.geno_call_override ALTER COLUMN call_id      TYPE integer;
  ALTER TABLE ops.export_state        ALTER COLUMN last_call_id TYPE integer;
  FOREACH y IN ARRAY ARRAY[2023,2024,2025,2026] LOOP
    EXECUTE format('ALTER TABLE geno.geno_call_%s RENAME TO geno_call_%s_new', y, y);
    EXECUTE format('ALTER TABLE geno.geno_call_%s_old RENAME TO geno_call_%s', y, y);
    FOREACH s IN ARRAY ARRAY['pkey','sample_marker_key','family_marker_ix','batch_ix','called_at_brin'] LOOP
      CONTINUE WHEN s='called_at_brin' AND y<>2026;
      EXECUTE format('ALTER INDEX geno.geno_call_%s_%s RENAME TO geno_call_%s_new_%s', y, s, y, s);
      EXECUTE format('ALTER INDEX geno.geno_call_%s_old_%s RENAME TO geno_call_%s_%s', y, s, y, s);
    END LOOP;
    EXECUTE format('ALTER TABLE geno.geno_call ATTACH PARTITION geno.geno_call_%s FOR VALUES IN (%s)', y, y);
    EXECUTE format('CREATE TRIGGER note_call_change AFTER INSERT OR UPDATE OR DELETE ON geno.geno_call_%s FOR EACH ROW EXECUTE FUNCTION ops.note_call_change()', y);
  END LOOP;
END $$;
COMMIT;
