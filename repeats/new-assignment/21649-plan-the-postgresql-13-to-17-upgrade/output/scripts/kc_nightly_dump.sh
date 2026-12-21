#!/bin/bash
# kc_nightly_dump.sh - logical dump of flowdata to the NAS
# cron: postgres @ kc-db1, 22:30 every night
# RM 2019-04 / VM 2023-11 moved to new NAS path
# 2026-07 PostgreSQL 17: client programs from 17 (the 13 pg_dump refuses to dump a 17 server)
set -euo pipefail

PGBIN=/usr/lib/postgresql/17/bin
OUT=/backup/nightly
LOG=/var/log/kc/nightly_dump.log
D=$(date +%Y%m%d)
KEEP=14

mountpoint -q /backup || { echo "$(date '+%F %T') NAS not mounted, no dump" >> "$LOG"; exit 1; }

echo "$(date '+%F %T') start flowdata $D" >> "$LOG"

$PGBIN/pg_dumpall -p 5432 --globals-only > "$OUT/globals_$D.sql"
$PGBIN/pg_dump -p 5432 -Fc -Z 5 -f "$OUT/flowdata_$D.dump.part" flowdata
mv "$OUT/flowdata_$D.dump.part" "$OUT/flowdata_$D.dump"

# make sure it at least lists
$PGBIN/pg_restore -l "$OUT/flowdata_$D.dump" > /dev/null

find "$OUT" -name 'flowdata_*.dump' -mtime +$KEEP -delete
find "$OUT" -name 'globals_*.sql'   -mtime +$KEEP -delete

echo "$(date '+%F %T') done  flowdata $D $(du -h "$OUT/flowdata_$D.dump" | cut -f1)" >> "$LOG"
