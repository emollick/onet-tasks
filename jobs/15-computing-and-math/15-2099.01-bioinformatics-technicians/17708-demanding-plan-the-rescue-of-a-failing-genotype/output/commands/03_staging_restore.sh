#!/bin/bash
# STEP 03  Restore the newest full backup plus logs to staging.  Host: kr-bio-stg01   ~8 h unattended
# Doubles as the restore test. Overwrites /pgdata on STAGING ONLY.
#   Fri 13 Nov 14:00   ./03_staging_restore.sh 20261101-070004F
#   Mon 23 Nov 20:00   ./03_staging_restore.sh <name of the 22 Nov backup>     (for step 28)
. "$(dirname "$0")/common.sh"
[ "$HOST" = "kr-bio-stg01" ] || die "staging only. You are on $HOST"
need_tmux
SET="${1:?name of the full backup to restore}"
df -h /pgdata
confirm OVERWRITE "Everything in /pgdata/14/data on $HOST will be replaced."
systemctl stop postgresql-14 || true
T0=$(date +%s)
# archive-mode=off matters: without it staging would write its own logs into the production backup area
sudo -u postgres pgbackrest --stanza=pfg --delta --archive-mode=off --type=default --set="$SET" restore
R=$(date +%s); say "files back after $(( (R-T0)/60 )) min; replaying logs"
timeout 43200 systemctl start postgresql-14 || true
until [ "$(sudo -u postgres psql -XAtc 'SELECT pg_is_in_recovery()' 2>/dev/null)" = "f" ]; do sleep 60; done
say "open for use after $(( ($(date +%s)-T0)/60 )) min in all. Promised recovery time is 720 min"
q "SELECT 'archive_mode='||current_setting('archive_mode')||'  newest call '||max(call_id) FROM geno.geno_call WHERE load_year=2026"
[ "$(q 'SHOW archive_mode')" = "off" ] || die "archive_mode is not off on staging: stop PostgreSQL here at once"
ok "restore test passed; write the minutes into the runbook"
