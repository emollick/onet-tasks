#!/bin/bash
# restore_test_hangman.sh - the restore test in IT-014 rev 3, section 6
# 2026-08-12  first version
#
# Run as root after any change to the backup job, and once a quarter otherwise.
# Copies one file from each backed-up folder out of a snapshot into /data/scratch,
# compares it with the original, and lists the database dump with pg_restore.
# Changes nothing in the snapshot or in the originals.
#
#   restore_test_hangman.sh               newest complete snapshot
#   restore_test_hangman.sh 2026-08-13    that snapshot

set -u -o pipefail
export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin
export LC_ALL=C
umask 077
cd /

. /etc/backup_hangman.conf || exit 1
mountpoint -q "$NAS_MOUNT" || { echo "$NAS_MOUNT is not mounted"; exit 1; }

DAY=${1:-$(ls -1 "$DEST" | grep -E '^20[0-9]{2}-[0-9]{2}-[0-9]{2}$' | tail -1)}
SNAP=$DEST/$DAY
[ -n "$DAY" ] && [ -d "$SNAP" ] || { echo "there is no complete snapshot '$DAY' in $DEST"; exit 1; }
OUT=$(mktemp -d /data/scratch/restore_test.XXXXXX) || exit 1
BAD=0
say() { printf '%-5s %s\n' "$1" "$2"; [ "$1" = FAIL ] && BAD=1; return 0; }

echo "Restore test on $(hostname -s), $(date '+%F %H:%M'), snapshot $DAY"

for SRC in $SOURCES; do
    # a random file that has not been touched since the snapshot was taken
    FILE=""
    while read -r f; do
        if [ "$(stat -c '%s %Y' "$SNAP$f")" = "$(stat -c '%s %Y' "$f" 2>/dev/null)" ]; then FILE=$f; break; fi
    done < <(find "$SNAP$SRC" -type f -size +0 -size -500M -printf "$SRC/%P\n" 2>/dev/null | head -5000 | shuf)
    if [ -z "$FILE" ]; then say FAIL "$SRC: found no unchanged file to test"; continue; fi
    mkdir -p "$OUT$(dirname "$FILE")"
    if cp -p "$SNAP$FILE" "$OUT$FILE" && cmp "$OUT$FILE" "$FILE" &&
       [ "$(stat -c '%U:%G %a %Y' "$OUT$FILE")" = "$(stat -c '%U:%G %a %Y' "$FILE")" ]; then
        say ok "$FILE"
    else
        say FAIL "$FILE: the restored copy differs from the original"
    fi
done

DUMP=$SNAP/db/${PGDB}_$DAY.dump
if "$PGBIN/pg_restore" -l "$DUMP" > "$OUT/$PGDB.list" && grep -q ' TABLE DATA ' "$OUT/$PGDB.list"; then
    say ok "$DUMP: pg_restore lists $(grep -c ' TABLE DATA ' "$OUT/$PGDB.list") tables with data"
else
    say FAIL "$DUMP: pg_restore cannot list it"
fi

if [ $BAD = 0 ]; then
    rm -rf "$OUT"
    echo "RESULT: PASSED"
else
    echo "RESULT: FAILED. The restored files are still in $OUT"
fi
exit $BAD
