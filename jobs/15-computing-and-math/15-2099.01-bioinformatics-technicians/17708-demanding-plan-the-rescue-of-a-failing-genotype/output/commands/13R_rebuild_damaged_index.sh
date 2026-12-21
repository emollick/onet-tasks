#!/bin/bash
# STEP 13R  ONLY if step 13 said DAMAGED. Rebuild the index without stopping anyone.   Host: kr-bio-db02
# Needs 14.19 first (step 21 on db03, then db02): the fault is in 14.2 itself.
# Usage: ./13R_rebuild_damaged_index.sh geno_call_2026_family_marker_ix      ~30-60 min each
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
I="${1:?name of the damaged index}"
case "$I" in geno_call_2026_family_marker_ix|geno_call_2026_sample_marker_key) ;; *) die "not one of the two";; esac
[ "$(q 'SHOW server_version_num')" -ge 140004 ] || die "still on $(q 'SHOW server_version'). Never use CONCURRENTLY here before 14.19"
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "a load is in progress: it would wait for ever"
[ "$(free_gib /pgdata)" -ge 150 ] || die "needs 150 GiB free on /pgdata"
PGX="-c maintenance_work_mem=4GB -c max_parallel_maintenance_workers=4" db -c "REINDEX INDEX CONCURRENTLY geno.$I"
PGX="-c maintenance_work_mem=2GB" db -c "SELECT bt_index_check('geno.$I'::regclass, true)"
ok "$I rebuilt and complete"
