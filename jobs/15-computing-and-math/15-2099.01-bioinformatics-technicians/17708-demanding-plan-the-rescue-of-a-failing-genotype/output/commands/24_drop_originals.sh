#!/bin/bash
# STEP 24  Remove the old copies of the tables. No way back to them after this.   Host: kr-bio-db02   Sun 22 Nov 11:00, ~5 min
# Every call stays, in the new tables. Only the second copy goes.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(q "SELECT count(*) FROM pg_attribute WHERE attname='call_id' AND atttypid='bigint'::regtype AND attrelid IN (SELECT inhrelid FROM pg_inherits WHERE inhparent='geno.geno_call'::regclass)")" = 5 ] || die "the new tables are not all in place"
[ "$(q "SELECT count(*) FROM pg_inherits WHERE inhrelid::regclass::text LIKE '%\_old'")" = 0 ] || die "an old table is still in use"
db -c "SELECT relname, pg_size_pretty(pg_total_relation_size(oid)) FROM pg_class WHERE relname ~ '^geno_call_202[3-6]_old\$' ORDER BY 1"
confirm DROP "Stephanie has approved removing these four?"
db -q <<'SQL'
BEGIN;
SET LOCAL lock_timeout='10s';
DROP TABLE geno.geno_call_2023_old, geno.geno_call_2024_old, geno.geno_call_2025_old, geno.geno_call_2026_old;
ALTER TABLE geno.geno_call_2023 DROP CONSTRAINT geno_call_2023_new_year;
ALTER TABLE geno.geno_call_2024 DROP CONSTRAINT geno_call_2024_new_year;
ALTER TABLE geno.geno_call_2025 DROP CONSTRAINT geno_call_2025_new_year;
ALTER TABLE geno.geno_call_2026 DROP CONSTRAINT geno_call_2026_new_year;
DROP TABLE ops.call_change_log; DROP TABLE ops.call_compare; DROP FUNCTION ops.note_call_change();
COMMIT;
SQL
[ -f "$HERE/pfg_nightly_cleanup.held" ] && mv "$HERE/pfg_nightly_cleanup.held" "${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}" && say "nightly cleanup is back in the schedule"
db -c CHECKPOINT; df -h /pgdata
[ "$(q "SELECT pg_get_serial_sequence('geno.geno_call','call_id')")" = geno.geno_call_call_id_seq ] || die "the number sequence is gone: call Aisha before loading starts"
[ "$(q "SELECT count(*) FROM geno.geno_call WHERE load_year=2026 AND batch_id=42227")" = "${APR_ROWS:-921600}" ] || die "April batch is not complete: call Aisha"
ok "done. Put the Saturday backup back in the schedule, run 25_full_backup.sh, then 10_check_report.sh to start the loader and recaller"
