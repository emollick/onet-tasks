#!/bin/bash
# STEP 10  Time the breeders' family report on db03 and restart the loader and recaller.   Host: kr-bio-db02   ~15 min
# Same families and panel as the 19 March baseline (2.95 s) and the 12 November run (369.7 s).
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
say "Is db03 up to date?"
for i in $(seq 1 60); do
  L=$(q "SELECT coalesce(max(pg_wal_lsn_diff(pg_current_wal_lsn(),replay_lsn)),-1)::bigint FROM pg_stat_replication WHERE application_name='kr-bio-db03'")
  [ "$L" = -1 ] && die "db03 is not connected"; [ "$L" -lt 50000000 ] && break; say "$L bytes behind"; sleep "${NAP:-30}"
done
R=$(ssh kr-bio-db03 "sudo -u postgres psql -X -At -v ON_ERROR_STOP=1 -d pfg_geno" < "$HERE/report_test.sql"); echo "$R"
MS=$(grep -oP 'Execution Time: \K[0-9]+' <<<"$R" | tail -1); HF=$(grep -oP 'Heap Fetches: \K[0-9]+' <<<"$R" | tail -1)
say "report took $MS ms, heap fetches ${HF:-none} (12 Nov: 369702 ms, 1727904)"
[ "${1:-}" = --report-only ] || { ssh kr-bio-app09 sudo systemctl start krslims-loader; ssh kr-bio-app10 sudo systemctl start gq-recaller
  ssh kr-bio-app09 systemctl is-active krslims-loader; ssh kr-bio-app10 systemctl is-active gq-recaller; ok "loader and recaller started; loading begins 06:00"; }
[ "$MS" -lt 10000 ] || die "over the 10 s target. Loader and recaller are fine to leave running. See runbook step 10"
ok "report is inside the 10-second target"
