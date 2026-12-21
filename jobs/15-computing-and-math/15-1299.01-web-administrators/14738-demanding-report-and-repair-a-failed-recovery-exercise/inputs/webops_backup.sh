#!/bin/bash
# webops_backup.sh - nightly PartsCounter backup: database dump, then media library
#
# Runs on : satdb02 (replica of satdb01)     cron: 0 6 * * *   (UTC; 01:00 Central in summer)
# Related : /opt/webops/bin/binlog_rotate.sh cron: 3-59/15 * * * *  on both database hosts
#             satdb01 - rotates, encrypts the closed file, uploads it to $BUCKET/binlog/
#             satdb02 - rotates only, nothing uploaded
# Log     : /var/log/webops/webops_backup.log
#
# 2024-03-11 pmoore   first version, satdb01
# 2025-01-20 pmoore   zstd in place of gzip
# 2026-05-18 pmoore   CHG-43310 run from satdb02 instead of satdb01, dump was slowing late orders
# 2026-07-22 blittle  CHG-44871 media now lives on satnas01:/export/media01, satnas00 retired
# 2026-08-03 blittle  write replica status, heartbeat and dump header to the log

set -u
export PATH=/usr/local/bin:/usr/bin:/bin
STAMP=$(date -u +%Y%m%dT%H%MZ)
WORK=/backup/work
BUCKET=s3://brs-dr-partscounter
ENDPOINT=https://objects.pecanstor.net
MEDIA_SRC=/mnt/media
LOG=/var/log/webops/webops_backup.log
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >> "$LOG"; }

say "=== backup $STAMP start on $(hostname -s)"

# --- database -----------------------------------------------------------------
mysql -e "STOP REPLICA SQL_THREAD"
sleep 4
mysql -e "SHOW REPLICA STATUS\G" \
  | egrep 'Source_Host|Relay_Source_Log_File|Exec_Source_Log_Pos|Replica_SQL_Running:|Seconds_Behind' >> "$LOG"
mysql -NBe "SELECT CONCAT('last applied heartbeat ', MAX(ts)) FROM webops.heartbeat" >> "$LOG"

mysqldump --single-transaction --quick --routines --triggers --events \
          --flush-logs --source-data=2 --databases partsdb \
          > "$WORK/partsdb_$STAMP.sql"
say "mysqldump rc=$?"
grep -m1 'SOURCE_LOG_FILE' "$WORK/partsdb_$STAMP.sql" >> "$LOG"
mysql -e "START REPLICA SQL_THREAD"

zstd -q -T8 --rm "$WORK/partsdb_$STAMP.sql"
gpg --batch --yes --trust-model always -r webops-backup@brasadatruck.com \
    -o "$WORK/partsdb_$STAMP.sql.zst.gpg" -e "$WORK/partsdb_$STAMP.sql.zst"
say "encrypted $(stat -c %s "$WORK/partsdb_$STAMP.sql.zst.gpg") bytes"
aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors \
    "$WORK/partsdb_$STAMP.sql.zst.gpg" "$BUCKET/dump/"
say "dump upload rc=$?"
rm -f "$WORK"/partsdb_"$STAMP".sql.zst*

# --- media library ------------------------------------------------------------
df -P "$MEDIA_SRC" | tail -1 >> "$LOG"
aws --endpoint-url "$ENDPOINT" s3 sync "$MEDIA_SRC" "$BUCKET/media/" > "$WORK/media_sync.out" 2>&1
RC=$?
say "media sync uploaded=$(grep -c '^upload:' "$WORK/media_sync.out") rc=$RC"

say "=== backup $STAMP finished OK"
