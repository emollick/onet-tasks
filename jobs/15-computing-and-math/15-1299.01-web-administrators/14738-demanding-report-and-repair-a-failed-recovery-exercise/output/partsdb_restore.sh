#!/bin/bash
# partsdb_restore.sh - load a PartsCounter dump at DFW2 and roll it forward
#
# Runs on : dfwdb01 only, as root
# Install : /opt/webops/bin/partsdb_restore.sh, owner root, mode 0750, in place of the present file
# Usage   : partsdb_restore.sh [options] /restore/partsdb_YYYYMMDDTHHMMZ.sql.zst.gpg
#
#   (no options)        load the dump, then apply every later binary log in the bucket
#   --stop 'YYYY-MM-DD HH:MM:SS'
#                       stop at this moment, UTC. For recovery from damaged data. The dump must
#                       have been taken BEFORE the moment; the script checks this
#   --start FILE:POS    start point in satdb01's binary log. Needed only for dumps made before the
#                       corrected webops_backup.sh. Values: runbook RB-WEB-014 rev 8, appendix B
#   --no-replay         load only. Used to build the standing copy (runbook appendix A1)
#   --socket PATH       load into another MySQL instance on this server
#   --key-file PATH     sealed backup key, default /root/dr-kit/backup-gpg.key.gpg
#   --vault             take the key from the secrets server instead. That server is at SAT1, so
#                       this cannot work when SAT1 is lost
#
# Ends with "RESTORE COMPLETE" and the moment recovered to, or with "STOPPED" and the reason.
# If it stops, the copy is not fit for use. There is no option to skip errors: an error during
# roll-forward means changes are missing. Find out why, drop the copy and start again.
#
# 2024-03-19 pmoore   first version
# 2025-09-09 pmoore   read the binlog start point from the dump header
# 2026-03-06 blittle  --force on the replay, stops it dying part way through
# 2026-09-18 EX-2026-03 follow-up (change number to be entered by Change Management)
#            - --force removed, it hid the ten errors that showed order data was missing
#            - start point accepted only if it is a position in satdb01's binary log
#            - start position applied to the first file only, not to every file
#            - files must run on without a gap; any failed step stops the script
#            - key from the sealed copy at DFW2, removed again at the end
#            - --stop added, the previous version could not restore to a chosen moment

set -u -o pipefail
export PATH=/usr/local/bin:/usr/bin:/bin
export TZ=UTC
BUCKET=s3://brs-dr-partscounter
ENDPOINT=https://objects.pecanstor.net
SOURCE=satdb01
BINLOG_DIR=/restore/binlog
ERRFILE=/var/tmp/replay.err
KEY_FILE=/root/dr-kit/backup-gpg.key.gpg
START="" STOP="" STOP_S=0 REPLAY=1 USE_VAULT=0 DUMP="" SOCKET=""

log() { echo "$(date -u +%T) $*"; }
die() { echo "$(date -u +%T) STOPPED: $*" >&2; exit 1; }

while [ $# -gt 0 ]; do
    case "$1" in
        --start|--stop|--socket|--key-file) [ $# -ge 2 ] || die "$1 needs a value" ;;
    esac
    case "$1" in
        --start)     START=$2; shift 2 ;;
        --stop)      STOP=$2; shift 2 ;;
        --socket)    SOCKET=$2; shift 2 ;;
        --key-file)  KEY_FILE=$2; shift 2 ;;
        --vault)     USE_VAULT=1; shift ;;
        --no-replay) REPLAY=0; shift ;;
        -*)          die "unknown option $1" ;;
        *)           [ -z "$DUMP" ] || die "more than one dump named"; DUMP=$1; shift ;;
    esac
done
MYSQL=(mysql); [ -z "$SOCKET" ] || MYSQL=(mysql "--socket=$SOCKET")

# --- checks, before anything is touched ---------------------------------------
[ "$(hostname -s)" = dfwdb01 ] || die "this script runs on dfwdb01 only"
[ -n "$DUMP" ] || die "name the dump to load"
[ -f "$DUMP" ] || die "$DUMP not found"
case "$DUMP" in *.sql.zst.gpg) ;; *) die "expected a file ending .sql.zst.gpg" ;; esac
[ -z "$START" ] || [[ "$START" =~ ^binlog\.[0-9]{6}:[0-9]+$ ]] || die "--start must look like binlog.007102:48211907"
if [ -n "$STOP" ]; then
    [ "$REPLAY" = 1 ] || die "--stop and --no-replay cannot be used together"
    [[ "$STOP" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}\ [0-9]{2}:[0-9]{2}:[0-9]{2}$ ]] \
        || die "--stop must look like '2026-10-01 15:30:00' (UTC)"
    STOP_S=$(date -u -d "$STOP" +%s 2>/dev/null) || die "--stop is not a valid date and time"
    TAKEN=$(basename "$DUMP" | sed -n 's/^partsdb_\([0-9]\{8\}\)T\([0-9][0-9]\)\([0-9][0-9]\)Z.*/\1 \2:\3/p')
    [ -n "$TAKEN" ] || die "cannot read the time of the dump from its name"
    [ "$STOP_S" -gt "$(date -u -d "$TAKEN" +%s)" ] || die "this dump is later than --stop. Use the one from the night before"
    [ "$STOP_S" -le "$(date -u +%s)" ] || die "--stop is in the future. Remember it is UTC"
fi
N=$("${MYSQL[@]}" -NBe "SELECT COUNT(*) FROM information_schema.schemata WHERE schema_name='partsdb'") \
    || die "MySQL is not answering"
[ "$N" = 0 ] || die "this server already holds partsdb. Make sure it is not wanted, then drop it (runbook 3B.2)"

# --- key ----------------------------------------------------------------------
# The key is held in a temporary keyring, removed when the script ends.
GNUPGHOME=$(mktemp -d /tmp/partsdb_restore.XXXXXX) || die "no temporary folder"
export GNUPGHOME
cleanup() { gpgconf --kill gpg-agent 2>/dev/null; rm -r "$GNUPGHOME"; }
trap cleanup EXIT
if [ "$USE_VAULT" = 1 ]; then
    log "fetching backup key from the secrets server"
    export VAULT_ADDR=https://secrets.brasadatruck.com:8200
    vault kv get -field=private_key secret/webops/backup-gpg | gpg --batch --quiet --import || die "key not obtained"
else
    [ -f "$KEY_FILE" ] || die "$KEY_FILE not found"
    log "opening the sealed backup key, type its passphrase when asked"
    gpg --quiet --pinentry-mode loopback -d "$KEY_FILE" | gpg --batch --quiet --import || die "key not opened"
fi

# --- dump ---------------------------------------------------------------------
SQL=${DUMP%.gpg}
log "decrypting $DUMP"
gpg --batch --yes --quiet -o "$SQL" -d "$DUMP" || die "dump could not be decrypted"

# head closes the pipe early, so pipefail must not judge this line
HDR=$(set +o pipefail; zstd -dc "$SQL" 2>/dev/null | head -n 100 | grep -m1 'SOURCE_LOG_FILE')
if [ -n "$START" ]; then
    log "start point given by hand"
elif [[ "$HDR" == *"SOURCE_HOST='$SOURCE"* ]]; then
    START=$(echo "$HDR" | sed -n "s/.*SOURCE_LOG_FILE='\([^']*\)', *SOURCE_LOG_POS=\([0-9]*\).*/\1:\2/p")
    [ -n "$START" ] || die "start point in the dump header is not readable"
else
    die "the dump header does not give a position in $SOURCE's log. The dump was made by the old backup script. Use --start with the value in runbook appendix B"
fi
FILE=${START%%:*}; POS=${START##*:}
log "roll-forward will start at $SOURCE $FILE:$POS"

if [ "$REPLAY" = 1 ]; then                  # find out now, not after the import
    aws --endpoint-url "$ENDPOINT" s3 ls "$BUCKET/binlog/$FILE.gpg" | grep -q "$FILE" \
        || die "$FILE is not in the bucket, this dump cannot be rolled forward"
fi

log "importing"
METER=(cat); ! command -v pv >/dev/null || METER=(pv -i 600 -f)
zstd -dc "$SQL" | "${METER[@]}" | "${MYSQL[@]}" --init-command="SET SESSION sql_log_bin=0" || die "import failed"
rm -f "$SQL"
log "import finished"

if [ "$REPLAY" = 0 ]; then
    log "RESTORE COMPLETE, no roll-forward asked for. Copy stands at $SOURCE $FILE:$POS"
    exit 0
fi

# --- roll-forward -------------------------------------------------------------
mkdir -p "$BINLOG_DIR" || die "cannot use $BINLOG_DIR"
rm -f "$BINLOG_DIR"/binlog.* "$BINLOG_DIR"/list*
LIST="$BINLOG_DIR/list"
aws --endpoint-url "$ENDPOINT" s3 ls "$BUCKET/binlog/" > "$LIST.all" || die "bucket listing failed"
# With --stop, files uploaded more than two hours after the moment are not needed. The longest
# upload delay seen in September 2026 was 49 minutes.
LIMIT=9999; [ -z "$STOP" ] || LIMIT=$(date -u -d "@$((STOP_S + 7200))" '+%Y-%m-%d %H:%M:%S')
awk -v s="$FILE" -v lim="$LIMIT" \
    '$4 ~ /^binlog\.[0-9]+\.gpg$/ && $4 >= s && ($1 " " $2) <= lim {print $4}' "$LIST.all" | sort > "$LIST"
[ "$(head -n 1 "$LIST")" = "$FILE.gpg" ] || die "$FILE is not in the bucket"

EXPECT=$((10#${FILE#binlog.})); FILES=()
while read -r k; do
    n=${k#binlog.}; n=$((10#${n%.gpg}))
    [ "$n" -eq "$EXPECT" ] || die "gap in the binary logs: expected number $EXPECT, found $n"
    EXPECT=$((n+1)); FILES+=("$BINLOG_DIR/${k%.gpg}")
done < "$LIST"
log "fetching ${#FILES[@]} binary logs, $(basename "${FILES[0]}") to $(basename "${FILES[-1]}")"
while read -r k <&3; do
    aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors "$BUCKET/binlog/$k" "$BINLOG_DIR/" </dev/null || die "could not fetch $k"
    gpg --batch --yes --quiet -o "$BINLOG_DIR/${k%.gpg}" -d "$BINLOG_DIR/$k" </dev/null || die "could not decrypt $k"
    rm -f "$BINLOG_DIR/$k"
done 3< "$LIST"

# Time of the last event in the last file = the moment this copy will reach.
LAST=$(mysqlbinlog "${FILES[-1]}" 2>/dev/null \
       | sed -n 's/^#\([0-9]\{6\} *[0-9]*:[0-9][0-9]:[0-9][0-9]\) server id.*/\1/p' | tail -n 1)
[ -n "$LAST" ] || die "$(basename "${FILES[-1]}") is not readable"
LAST=$(date -u -d "20$LAST" '+%Y-%m-%d %H:%M:%S') || die "cannot read the time of the last change"
STOPARG=()
if [ -n "$STOP" ]; then
    [ "$(date -u -d "$LAST" +%s)" -ge "$STOP_S" ] || die "the binary logs end at $LAST UTC, before the moment asked for"
    STOPARG=(--stop-datetime="$STOP"); LAST=$STOP
fi

# All files go through ONE mysqlbinlog: --start-position then applies to the first file only.
# --database=partsdb: the heartbeat and any other schema are not needed here.
log "replaying ${#FILES[@]} files from $FILE:$POS to $LAST UTC"
: > "$ERRFILE"
mysqlbinlog --disable-log-bin --database=partsdb --start-position="$POS" \
            ${STOPARG[@]+"${STOPARG[@]}"} "${FILES[@]}" 2>> "$ERRFILE" \
    | "${MYSQL[@]}" --binary-mode 2>> "$ERRFILE"
RC=("${PIPESTATUS[@]}")
if [ "${RC[0]}" -ne 0 ] || [ "${RC[1]}" -ne 0 ] || grep -q '^ERROR' "$ERRFILE"; then
    tail -n 3 "$ERRFILE" >&2
    die "roll-forward failed. This copy is incomplete and must not be used. Full text in $ERRFILE"
fi
rm -f "$BINLOG_DIR"/binlog.* "$BINLOG_DIR"/list*

log "replay errors: 0"
log "RESTORE COMPLETE. Copy holds every change on $SOURCE up to $LAST UTC"
