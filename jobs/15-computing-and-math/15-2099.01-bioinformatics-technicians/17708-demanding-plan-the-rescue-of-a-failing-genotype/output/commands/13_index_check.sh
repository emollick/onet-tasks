#!/bin/bash
# STEP 13  Are the two indexes built "concurrently" on 14.2 complete?   Host: kr-bio-db02   ~1-2 h, read-only
# PostgreSQL 14.0-14.3 could leave rows out of an index built that way while rows were being changed (fixed in 14.4).
# Rebuilt 21 Feb and built 7 Mar with the loader and recaller running. The family report reads the second one.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
q "CREATE EXTENSION IF NOT EXISTS amcheck"
BAD=0; PGX="-c maintenance_work_mem=2GB"
for i in geno_call_2026_family_marker_ix geno_call_2026_sample_marker_key; do
  say "checking $i"
  if db -c "SELECT bt_index_check('geno.$i'::regclass, true)"; then ok "$i is complete"; else echo "*** DAMAGED: $i"; BAD=1; fi
done
# leftover of the cancelled 28 October rebuild: empty, unusable, and it slows loading down
if [ "$(q "SELECT count(*) FROM pg_index WHERE indexrelid=to_regclass('geno.geno_call_2026_sample_marker_key_ccnew') AND NOT indisvalid")" = 1 ]; then
  PGX="-c lock_timeout=5s" db -c "DROP INDEX geno.geno_call_2026_sample_marker_key_ccnew" || say "table busy: run this script again after 20:00"
fi
[ $BAD = 0 ] || die "an index is damaged. Tell Aisha tonight: step 13R is for Sunday 15 November"
ok "both complete: no rebuild needed. Step 13R is not used"
