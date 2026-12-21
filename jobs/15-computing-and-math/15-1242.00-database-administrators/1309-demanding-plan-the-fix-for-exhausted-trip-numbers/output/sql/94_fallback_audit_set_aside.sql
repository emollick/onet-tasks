-- 94  tollprod  FALLBACK, window 2 only: if audit.trip_change cannot be rewritten in the time left, start a fresh one.
-- CHG0051877.  Seconds. History stays readable in audit.trip_change_to_nov26; new changes go to the new table.
-- The audit-trim job must be pointed at both tables until the old one is empty (about 11 April 2027).
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL lock_timeout = '15s';
DO $$ BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'only inside window 2'; END IF;
  IF (SELECT atttypid FROM pg_attribute WHERE attrelid = 'audit.trip_change'::regclass AND attname = 'trip_id') <> 'integer'::regtype THEN RAISE EXCEPTION 'audit.trip_change is already widened'; END IF;
END $$;
ALTER SEQUENCE audit.trip_change_change_id_seq OWNED BY NONE;
ALTER TABLE audit.trip_change RENAME TO trip_change_to_nov26;
ALTER INDEX audit.trip_change_pkey RENAME TO trip_change_to_nov26_pkey;
ALTER INDEX audit.trip_change_trip_idx RENAME TO trip_change_to_nov26_trip_idx;
CREATE TABLE audit.trip_change (
    change_id bigint DEFAULT nextval('audit.trip_change_change_id_seq'::regclass) NOT NULL,
    trip_id bigint NOT NULL,
    trip_date date NOT NULL,
    changed_at timestamp with time zone DEFAULT now() NOT NULL,
    changed_by name DEFAULT CURRENT_USER NOT NULL,
    before_row jsonb,
    after_row jsonb,
    CONSTRAINT trip_change_pkey PRIMARY KEY (change_id)
);
CREATE INDEX trip_change_trip_idx ON audit.trip_change USING btree (trip_id);
ALTER TABLE audit.trip_change OWNER TO tollprod_owner;
GRANT SELECT ON audit.trip_change TO ro_support;
ALTER SEQUENCE audit.trip_change_change_id_seq OWNED BY audit.trip_change.change_id;
COMMIT;
\echo '== now script 25'
