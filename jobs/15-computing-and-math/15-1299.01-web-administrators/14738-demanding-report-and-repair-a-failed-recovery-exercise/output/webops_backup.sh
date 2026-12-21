#!/bin/bash
# webops_backup.sh - nightly PartsCounter backup: database dump, then media library
#
# Runs on : satdb02 (replica of satdb01)     cron: 0 6 * * *   (UTC; 01:00 Central in summer)
# Install : /opt/webops/bin/webops_backup.sh, owner root, mode 0750, in place of the present file
# Related : /opt/webops/bin/binlog_rotate.sh cron: 3-59/15 * * * *  on both database hosts
#             satdb01 - rotates, encrypts the closed file, uploads it to $BUCKET/binlog/
#             satdb02 - rotates only, nothing uploaded
#           /opt/webops/bin/partsdb_restore.sh on dfwdb01 reads what this script writes
# Log     : /var/log/webops/webops_backup.log, copied to $BUCKET/log/ at the end of each run
# Exit    : 0 = everything done.  1 = something failed; the log ends "finished WITH ERRORS"
#
# Before first use: satdb02 must have satnas01:/export/media01 mounted read-only on /mnt/media
# (runbook RB-WEB-014 rev 8, appendix A4). Without it the media part fails, by design.
#
# 2024-03-11 pmoore   first version, satdb01
# 2025-01-20 pmoore   zstd in place of gzip
# 2026-05-18 pmoore   CHG-43310 run from satdb02 instead of satdb01, dump was slowing late orders
# 2026-07-22 blittle  CHG-44871 media now lives on satnas01:/export/media01, satnas00 retired
# 2026-08-03 blittle  write replica status, heartbeat and dump header to the log
# 2026-09-18 EX-2026-03 follow-up (change number to be entered by Change Management)
#            - dump header now gives the position in satdb01's binary log, not satdb02's.
#              Only satdb01's files are in the bucket. --dump-replica replaces --source-data
#            - --flush-logs removed, it pushed satdb02's file numbers one further ahead each night
#            - schema webops (heartbeat) added, the standing copy at DFW2 needs it
#            - media part stops unless /mnt/media really is the share on satnas01
#            - every failure is logged, sent to syslog and returned; "OK" only if all is well

set -u -o pipefail
export PATH=/usr/local/bin:/usr/bin:/bin
STAMP=$(date -u +%Y%m%dT%H%MZ)
WORK=/backup/work
BUCKET=s3://brs-dr-partscounter
ENDPOINT=https://objects.pecanstor.net
MEDIA_SRC=/mnt/media
MEDIA_NFS=satnas01:/export/media01          # what must be mounted on $MEDIA_SRC
SOURCE=satdb01                              # whose binary logs are in $BUCKET/binlog/
LOG=/var/log/webops/webops_backup.log
SQL="$WORK/partsdb_$STAMP.sql"
ERRORS=0

say()  { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >> "$LOG"; }
fail() { say "ERROR $*"; logger -p user.err -t webops_backup "$*" 2>/dev/null; ERRORS=$((ERRORS+1)); }

# Whatever happens, never leave satdb02 with replication stopped.
resume_replica() {
    mysql -e "START REPLICA SQL_THREAD" 2>> "$LOG" || fail "could not restart replication on $(hostname -s)"
}
trap resume_replica EXIT

# --- database -----------------------------------------------------------------
backup_database() {
    local status file pos hdr want rc

    mysql -e "STOP REPLICA SQL_THREAD" 2>> "$LOG" || { fail "could not stop the SQL thread, no dump taken"; return 1; }
    sleep 4
    status=$(mysql -e "SHOW REPLICA STATUS\G")
    echo "$status" | grep -E 'Source_Host|Relay_Source_Log_File|Exec_Source_Log_Pos|Replica_SQL_Running:|Seconds_Behind' >> "$LOG"
    mysql -NBe "SELECT CONCAT('last applied heartbeat ', MAX(ts)) FROM webops.heartbeat" >> "$LOG"

    echo "$status" | grep -q 'Replica_SQL_Running: No' || { fail "SQL thread still running, no dump taken"; return 1; }
    file=$(echo "$status" | awk '$1=="Relay_Source_Log_File:"{print $2}')
    pos=$(echo "$status"  | awk '$1=="Exec_Source_Log_Pos:"{print $2}')
    { [ -n "$file" ] && [ -n "$pos" ]; } || { fail "no replica position, no dump taken"; return 1; }

    # --dump-replica=2 writes, as a comment in the header, the position reached in the SOURCE's
    # (satdb01's) binary log. --source-data would write satdb02's own position, which is useless
    # for roll-forward because satdb02's files are never uploaded.
    mysqldump --single-transaction --quick --routines --triggers --events \
              --dump-replica=2 --include-source-host-port --databases partsdb webops \
              > "$SQL" 2>> "$LOG"
    rc=$?
    say "mysqldump rc=$rc"
    resume_replica
    [ $rc -eq 0 ] || { fail "mysqldump failed, dump not uploaded"; rm -f "$SQL"; return 1; }
    tail -c 300 "$SQL" | grep -q 'Dump completed' || { fail "dump is cut short, not uploaded"; rm -f "$SQL"; return 1; }

    # Prove that the header carries the position at which replication was stopped.
    hdr=$(head -n 100 "$SQL" | grep -m1 'SOURCE_LOG_FILE')
    echo "$hdr" >> "$LOG"
    want="SOURCE_LOG_FILE='$file', SOURCE_LOG_POS=$pos;"
    case "$hdr" in
        *"SOURCE_HOST='$SOURCE"*"$want"*) say "roll-forward start verified: $SOURCE $file:$pos" ;;
        *) fail "dump header does not match replica position. To restore this dump use --start $file:$pos" ;;
    esac

    zstd -q -T8 --rm "$SQL" || { fail "zstd failed"; rm -f "$SQL" "$SQL.zst"; return 1; }
    gpg --batch --yes --trust-model always -r webops-backup@brasadatruck.com \
        -o "$SQL.zst.gpg" -e "$SQL.zst" 2>> "$LOG" \
        || { fail "encryption failed"; rm -f "$SQL.zst" "$SQL.zst.gpg"; return 1; }
    say "encrypted $(stat -c %s "$SQL.zst.gpg") bytes"
    aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors "$SQL.zst.gpg" "$BUCKET/dump/" >> "$LOG" 2>&1
    rc=$?
    say "dump upload rc=$rc"
    rm -f "$SQL.zst"
    [ $rc -eq 0 ] || { fail "dump upload failed, encrypted file kept in $WORK"; return 1; }
    rm -f "$SQL.zst.gpg"
}

# --- media library ------------------------------------------------------------
backup_media() {
    local src rc n
    # From 22 July to September 2026 nothing was mounted here, and an empty folder was copied every
    # night without complaint. Check what is mounted, not just that the folder exists.
    src=$(findmnt -n -o SOURCE --mountpoint "$MEDIA_SRC" 2>/dev/null)
    df -P "$MEDIA_SRC" 2>/dev/null | tail -1 >> "$LOG"
    if [ "${src%/}" != "$MEDIA_NFS" ]; then
        fail "$MEDIA_SRC is '${src:-not mounted}', expected $MEDIA_NFS. Media NOT backed up"
        return 1
    fi
    [ -n "$(ls -A "$MEDIA_SRC" 2>/dev/null)" ] || { fail "$MEDIA_SRC is empty. Media NOT backed up"; return 1; }

    # No --delete: a file removed or damaged at SAT1 must not be removed from the bucket.
    aws --endpoint-url "$ENDPOINT" s3 sync "$MEDIA_SRC" "$BUCKET/media/" > "$WORK/media_sync.out" 2>&1
    rc=$?
    n=$(grep -c '^upload:' "$WORK/media_sync.out")
    say "media sync uploaded=$n rc=$rc"
    [ $rc -eq 0 ] || { fail "media sync rc=$rc, see $WORK/media_sync.out"; return 1; }
    [ "$n" -gt 0 ] || say "WARNING no new media in the last day, several hundred files is normal"
}

say "=== backup $STAMP start on $(hostname -s)"
# Dumps left behind by an earlier failure, older than two days
find "$WORK" -maxdepth 1 -type f -name 'partsdb_*' -mtime +1 -delete 2>/dev/null
backup_database
backup_media

# Keep a copy of this log away from SAT1.
aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors "$LOG" "$BUCKET/log/" >> "$LOG" 2>&1 \
    || fail "log upload failed"

if [ "$ERRORS" -eq 0 ]; then
    say "=== backup $STAMP finished OK"
    exit 0
fi
say "=== backup $STAMP finished WITH ERRORS ($ERRORS)"
exit 1
