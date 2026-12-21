#!/bin/bash
# kc_weekly_base.sh - physical base backup to the NAS, plus the config dir
# cron: postgres @ kc-db1, Sunday 02:00
# 2026-07 PostgreSQL 17: programs and config dir from 17. Bases up to base_20260712 are 13 and need the
#         13 programs to restore. The pre-upgrade copy is named pre17_* so "keep the last 4" never touches it.
set -euo pipefail

PGBIN=/usr/lib/postgresql/17/bin
CONF=/etc/postgresql/17/main
OUT=/backup/base
LOG=/var/log/kc/weekly_base.log
D=$(date +%Y%m%d)

mountpoint -q /backup || { echo "$(date '+%F %T') NAS not mounted, no base backup" >> "$LOG"; exit 1; }

echo "$(date '+%F %T') start base_$D" >> "$LOG"

$PGBIN/pg_basebackup -p 5432 -D "$OUT/base_$D" -Ft -z -Xs -c fast -l "base_$D"
tar -C "$(dirname "$CONF")" -czf "$OUT/base_$D/etc_postgresql_17_main.tar.gz" main

# keep the last 4
ls -1d "$OUT"/base_2* | sort | head -n -4 | xargs -r rm -rf

echo "$(date '+%F %T') done  base_$D $(du -sh "$OUT/base_$D" | cut -f1)" >> "$LOG"
