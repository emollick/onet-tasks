# convert_lib.sh - used by steps 16, 18, 20, 22 and 24. Not run on its own.
# New copies of the yearly tables, geno_call_YYYY_new, carry a 64-bit call_id. While a copy exists, a trigger on the
# original notes the number of every call that is added or changed, and sync_year brings those across.
COLS="sample_id, marker_id, family_id, batch_id, gt, gq, dp, load_year, called_at"
setup_log() { db -q <<'SQL'
SET client_min_messages=warning;
CREATE TABLE IF NOT EXISTS ops.call_change_log (load_year smallint NOT NULL, call_id integer NOT NULL);
CREATE TABLE IF NOT EXISTS ops.call_compare (load_year smallint NOT NULL, checked_at timestamptz NOT NULL DEFAULT now(), same boolean NOT NULL, n bigint NOT NULL);
CREATE OR REPLACE FUNCTION ops.note_call_change() RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
BEGIN
  IF TG_OP <> 'INSERT' THEN INSERT INTO ops.call_change_log VALUES (OLD.load_year, OLD.call_id); END IF;
  IF TG_OP = 'INSERT' OR (TG_OP = 'UPDATE' AND NEW.call_id <> OLD.call_id) THEN INSERT INTO ops.call_change_log VALUES (NEW.load_year, NEW.call_id); END IF;
  RETURN NULL;
END $$;
SQL
}
build_year() { # YEAR
  local Y=$1 N=geno_call_$1_new O=geno_call_$1 T0 i
  T0=$(date +%s)
  local NEED; NEED=$(q "SELECT (greatest(reltuples,0)*180*1.15/1073741824)::int + ${HEADROOM:-60} FROM pg_class WHERE oid='geno.$O'::regclass")
  [ "$(free_gib "${PGDATA_MNT:-/pgdata}")" -ge "$NEED" ] || die "$Y needs $NEED GiB free on /pgdata, there are $(free_gib "${PGDATA_MNT:-/pgdata}")"
  say "$Y: switching on the change log, then making the empty copy"
  for i in $(seq 1 "${TRIES:-2880}"); do
    if PGX="-c lock_timeout=3s" db -q 2>/dev/null <<SQL
BEGIN;
DROP TRIGGER IF EXISTS note_call_change ON geno.$O;
CREATE TRIGGER note_call_change AFTER INSERT OR UPDATE OR DELETE ON geno.$O FOR EACH ROW EXECUTE FUNCTION ops.note_call_change();
COMMIT;
SQL
    then break; fi
    [ $i = "${TRIES:-2880}" ] && die "geno.$O stayed busy for four hours"
    [ $((i % 12)) = 1 ] && say "$O is busy (a batch is loading); trying again every few seconds"; sleep 2
  done
  db -q <<SQL
DROP TABLE IF EXISTS geno.$N;
CREATE TABLE geno.$N (LIKE geno.$O INCLUDING DEFAULTS INCLUDING CONSTRAINTS INCLUDING STORAGE);
ALTER TABLE geno.$N ALTER call_id TYPE bigint;
ALTER TABLE geno.$N ADD CONSTRAINT ${N}_year CHECK (load_year IS NOT NULL AND load_year = '$Y'::smallint);
ALTER TABLE geno.$N OWNER TO geno_owner;
DELETE FROM ops.call_compare WHERE load_year=$Y;
SQL
  say "$Y: copying rows"
  # FREEZE writes the rows already clean, so the report is fast from the first minute
  PGX="-c synchronize_seqscans=off" db -qc "COPY (SELECT call_id::bigint, $COLS FROM geno.$O) TO STDOUT (FORMAT binary)" \
   | db -q -1 -c "TRUNCATE geno.$N" -c "COPY geno.$N (call_id, $COLS) FROM STDIN (FORMAT binary, FREEZE)"
  say "$Y: rows copied after $(( ($(date +%s)-T0)/60 )) min; building four indexes"
  PGX="-c maintenance_work_mem=${MWM:-4GB} -c max_parallel_maintenance_workers=4" db -q <<SQL
\timing on
ALTER TABLE geno.$N ADD CONSTRAINT ${N}_pkey PRIMARY KEY (call_id, load_year);
ALTER TABLE geno.$N ADD CONSTRAINT ${N}_sample_marker_key UNIQUE (sample_id, marker_id, load_year);
CREATE INDEX ${N}_family_marker_ix ON geno.$N (family_id, marker_id) INCLUDE (sample_id, gt, load_year);
CREATE INDEX ${N}_batch_ix ON geno.$N (batch_id);
SQL
  [ "$Y" = 2026 ] && db -q <<SQL
CREATE INDEX ${N}_called_at_brin ON geno.$N USING brin (called_at);
ALTER TABLE geno.$N SET (autovacuum_vacuum_scale_factor=0.02, autovacuum_vacuum_insert_scale_factor=0.02, autovacuum_analyze_scale_factor=0.02);
SQL
  db -q <<SQL
DO \$\$ DECLARE r record; BEGIN   -- same read rights as the original
  FOR r IN SELECT a.privilege_type p, CASE WHEN a.grantee=0 THEN 'PUBLIC' ELSE quote_ident(pg_get_userbyid(a.grantee)) END g
             FROM pg_class c, aclexplode(c.relacl) a WHERE c.oid='geno.$O'::regclass AND a.grantee<>c.relowner
  LOOP EXECUTE format('GRANT %s ON geno.$N TO %s', r.p, r.g); END LOOP; END \$\$;
ANALYZE geno.$N;
SQL
  ok "$Y copy built in $(( ($(date +%s)-T0)/60 )) min. /pgdata free: $(free_gib "${PGDATA_MNT:-/pgdata}") GiB"
}
sync_year() { # YEAR
  db -q <<SQL
BEGIN;
CREATE TEMP TABLE ids ON COMMIT DROP AS WITH d AS (DELETE FROM ops.call_change_log WHERE load_year=$1 RETURNING call_id) SELECT DISTINCT call_id FROM d;
ALTER TABLE ids ADD PRIMARY KEY (call_id); ANALYZE ids;
DELETE FROM geno.geno_call_$1_new n USING ids WHERE n.call_id=ids.call_id AND n.load_year=$1;
INSERT INTO geno.geno_call_$1_new (call_id, $COLS) SELECT o.call_id, $(sed 's/\([a-z_]*\)\(,\|$\)/o.\1\2/g;s/ o\.\([a-z]\)/ o.\1/g' <<<"$COLS") FROM geno.geno_call_$1 o JOIN ids USING (call_id) WHERE o.load_year=$1;
\echo     calls brought across for $1:
SELECT count(*) FROM ids;
COMMIT;
SQL
}
fingerprint() { # TABLE -> count and a fingerprint of every value in every row
  PGX="-c max_parallel_workers_per_gather=6 -c max_parallel_workers=12" q \
  "SELECT count(*)||':'||bit_xor(hash_record_extended(ROW(call_id::bigint,sample_id,marker_id,family_id,batch_id,gt,gq,dp,load_year,called_at),0)) FROM geno.$1"
}
compare_year() { # YEAR
  local a b t; t=$(mktemp); fingerprint geno_call_$1 > "$t" & local p=$!
  b=$(fingerprint geno_call_$1_new); wait $p; a=$(cat "$t"); rm -f "$t"
  say "$1  original $a"; say "$1  new copy $b"
  if [ "$a" = "$b" ]; then q "INSERT INTO ops.call_compare(load_year,same,n) VALUES ($1,true,${a%%:*})"; ok "$1 identical"
  else q "INSERT INTO ops.call_compare(load_year,same,n) VALUES ($1,false,${a%%:*})"; die "$1 differs: do not swap"; fi
}
