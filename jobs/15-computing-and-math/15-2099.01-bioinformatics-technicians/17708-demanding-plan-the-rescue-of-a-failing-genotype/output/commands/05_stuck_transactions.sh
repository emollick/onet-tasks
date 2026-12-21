#!/bin/bash
# STEP 05  Finish the April batch, discard the cancelled September batch.   Host: kr-bio-db02   ~10 min
#   krslims:260417:03  batch 26-0417-03 (42227): LIMS logged COMMIT, 18 Apr 00:37:49 UTC  ->  COMMIT PREPARED
#   krslims:260903:02  batch 26-0903-02 (42708): LIMS logged ROLLBACK, 3 Sep 21:33:06 UTC ->  ROLLBACK PREPARED
# NEVER swap these two. Rolling back the April one destroys 921,600 genotype calls.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
APR=krslims:260417:03; SEP=krslims:260903:02
rows() { q "SELECT count(*) FROM geno.geno_call WHERE load_year=2026 AND batch_id=$1"; }
has()  { q "SELECT count(*) FROM pg_prepared_xacts WHERE gid='$1' AND database='pfg_geno' AND owner='krslims_loader'"; }

db -c "SELECT transaction, gid, prepared, owner, database FROM pg_prepared_xacts ORDER BY prepared"
[ "$(q "SELECT count(*) FROM pg_prepared_xacts WHERE gid NOT IN ('$APR','$SEP')")" = 0 ] || die "there is a third one. It may be tonight's load. Call Natalie"

if [ "$(has $APR)" = 1 ]; then
  [ "$(rows 42227)" = 0 ] || die "batch 42227 already has visible rows: call Aisha"
  confirm COMMIT "Natalie has read you the LIMS log line 'DECISION gid=$APR outcome=COMMIT'?"
  db -c "COMMIT PREPARED '$APR'"
fi
n=$(rows 42227); [ "$n" = "${APR_ROWS:-921600}" ] || die "batch 42227 has $n rows, expected ${APR_ROWS:-921600}: call Aisha and Natalie"
ok "April batch is in: $n calls"

if [ "$(has $SEP)" = 1 ]; then
  confirm ROLLBACK "Natalie has read you the LIMS log line 'DECISION gid=$SEP outcome=ROLLBACK'?"
  db -c "ROLLBACK PREPARED '$SEP'"
fi
[ "$(rows 42708)" = 0 ] || die "batch 42708 has rows and should have none: call Natalie"
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "a stuck transaction is still listed"
ok "September batch discarded (its re-punch 26-0904-04R was loaded on 4 Sep). Nothing is stuck"
