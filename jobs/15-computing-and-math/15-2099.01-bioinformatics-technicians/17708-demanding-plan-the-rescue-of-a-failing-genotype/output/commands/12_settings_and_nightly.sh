#!/bin/bash
# STEP 12  Settings that stop this coming back, and the nightly cleanup.   Host: kr-bio-db02   ~5 min
# No restart needed.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
q "ALTER SYSTEM SET autovacuum_work_mem='1GB'"
q "ALTER SYSTEM SET autovacuum_vacuum_cost_limit=2000"
q "SELECT pg_reload_conf()"
# at the default 20 per cent, cleanup of this table would wait for about 200 million dead rows
q "ALTER TABLE geno.geno_call_2026 SET (autovacuum_vacuum_scale_factor=0.02, autovacuum_vacuum_insert_scale_factor=0.02, autovacuum_analyze_scale_factor=0.02)"
[ "$(date +%Z)" = HST ] || [ "${ANYTZ:-0}" = 1 ] || die "this host is not on Hawaii time: change 20:30 in this script to match, then run again with ANYTZ=1"
D=${INSTALL_DIR:-/srv/maint/pfg}; [ -x "$D/nightly_cleanup.sh" ] || die "$D/nightly_cleanup.sh not found: copy this folder to $D"
install -d -o postgres -g postgres /var/log/pfg_maint
echo "30 20 * * * postgres $D/nightly_cleanup.sh" > "${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}"
chmod 644 "${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}"; cat "${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}"
db -c "SELECT name, setting, unit FROM pg_settings WHERE name IN ('autovacuum_work_mem','autovacuum_vacuum_cost_limit','max_slot_wal_keep_size','wal_compression')"
ok "nightly cleanup runs at 20:30 from tonight"
