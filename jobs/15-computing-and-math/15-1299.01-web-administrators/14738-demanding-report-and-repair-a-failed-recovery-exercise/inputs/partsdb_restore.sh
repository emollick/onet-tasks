#!/bin/bash
# partsdb_restore.sh - load a PartsCounter dump on the DR database server and roll it forward
#
# Runs on : dfwdb01, as root
# Usage   : partsdb_restore.sh /restore/partsdb_YYYYMMDDTHHMMZ.sql.zst.gpg
#
# 2024-03-19 pmoore   first version
# 2025-09-09 pmoore   read the binlog start point from the dump header
# 2026-03-06 blittle  --force on the replay, stops it dying part way through

export PATH=/usr/local/bin:/usr/bin:/bin
DUMP=$1
BUCKET=s3://brs-dr-partscounter
ENDPOINT=https://objects.pecanstor.net
BINLOG_DIR=/restore/binlog
export VAULT_ADDR=https://secrets.brasadatruck.com:8200

echo "$(date -u +%T) fetching backup key"
vault kv get -field=private_key secret/webops/backup-gpg | gpg --batch --import

echo "$(date -u +%T) decrypting $DUMP"
gpg --batch --yes -o "${DUMP%.gpg}" -d "$DUMP"
SQL=${DUMP%.gpg}

HDR=$(zstd -dc "$SQL" | head -60 | grep -m1 'SOURCE_LOG_FILE')
FILE=$(echo "$HDR" | sed "s/.*SOURCE_LOG_FILE='\([^']*\)'.*/\1/")
POS=$(echo "$HDR" | sed "s/.*SOURCE_LOG_POS=\([0-9]*\).*/\1/")
echo "$(date -u +%T) roll-forward will start at $FILE:$POS"

echo "$(date -u +%T) importing"
zstd -dc "$SQL" | pv -i 600 -f | mysql --init-command="SET SESSION sql_log_bin=0"
echo "$(date -u +%T) import finished"

mkdir -p "$BINLOG_DIR"
aws --endpoint-url "$ENDPOINT" s3 ls "$BUCKET/binlog/" | awk '{print $4}' \
  | awk -v s="$FILE" '$0 >= s' | while read -r k; do
      aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors "$BUCKET/binlog/$k" "$BINLOG_DIR/"
      gpg --batch --yes -o "$BINLOG_DIR/${k%.gpg}" -d "$BINLOG_DIR/$k" && rm "$BINLOG_DIR/$k"
    done

for f in "$BINLOG_DIR"/binlog.*; do
    echo "$(date -u +%T) replaying $(basename "$f")"
    mysqlbinlog --start-position="$POS" "$f" | mysql --force 2>> /var/tmp/replay.err
done

echo "$(date -u +%T) restore complete"
