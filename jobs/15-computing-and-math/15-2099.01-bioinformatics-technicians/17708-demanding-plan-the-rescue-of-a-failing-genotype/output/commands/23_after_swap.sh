#!/bin/bash
# STEP 23  Prove the new tables work.   Host: kr-bio-db02   ~15 min. Leaves the loader and recaller stopped.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
say "Calls by year"; db -c "SELECT load_year, n AS compared_rows, checked_at FROM ops.call_compare ORDER BY 1"
say "A call number above the old limit is accepted (written, read, then undone)"
R=$(db -Atq <<'SQL'
BEGIN;
INSERT INTO geno.geno_call (call_id,sample_id,marker_id,family_id,batch_id,gt,gq,dp,load_year) VALUES (2147483648,-1,-1,-1,-1,0,0,0,2026);
SET LOCAL ROLE recaller;
UPDATE geno.geno_call SET gt=1, gq=9 WHERE call_id=2147483648 AND load_year=2026;
RESET ROLE;
SELECT call_id, gt FROM geno.geno_call WHERE call_id=2147483648 AND load_year=2026;
ROLLBACK;
SQL
); [ "$R" = "2147483648|1" ] || die "got '$R'"; ok "accepted"
say "The nightly file's own two queries, as its own account"
q "SET ROLE pfg_export; SELECT 'last sent '||last_call_id FROM ops.export_state WHERE feed='pfg_delta' ORDER BY run_at DESC LIMIT 1"
q "SET ROLE pfg_export; SELECT 'highest now '||max(call_id) FROM geno.geno_call WHERE load_year >= 2026"
q "SET ROLE pfg_select; SELECT 'app view answers: '||count(*) FROM (SELECT 1 FROM geno.v_family_call LIMIT 5) x"
[ "${REHEARSAL:-0}" = 1 ] || "$HERE/10_check_report.sh" --report-only
ok "new tables work. Keep loader and recaller STOPPED until step 24 is decided on Sunday"
