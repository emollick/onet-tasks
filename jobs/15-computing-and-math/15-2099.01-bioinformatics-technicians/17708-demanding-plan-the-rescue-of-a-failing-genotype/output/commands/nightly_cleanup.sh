#!/bin/bash
# Nightly cleanup of this year's calls, 20:30 HST, as postgres, from /etc/cron.d (installed by step 12). ~25 min
# Without it, calls loaded today read slowly tomorrow. INDEX_CLEANUP ON is needed: left to itself PostgreSQL skips
# the index step when few pages changed, and those pages stay slow.
set -euo pipefail
exec >> "${LOGDIR:-/var/log/pfg_maint}/nightly_cleanup_$(date +%Y%m).log" 2>&1
echo "== $(date '+%F %T') start"
PGOPTIONS="-c statement_timeout=0 -c maintenance_work_mem=1GB" psql -X -v ON_ERROR_STOP=1 -d pfg_geno \
  -c "VACUUM (INDEX_CLEANUP ON, TRUNCATE OFF, ANALYZE) geno.geno_call_2026" \
  -c "VACUUM (ANALYZE) geno.sample" -c "VACUUM (ANALYZE) geno.plate" -c "VACUUM (ANALYZE) geno.batch" -c "VACUUM (ANALYZE) ops.recall_queue"
echo "== $(date '+%F %T') done"
