#!/bin/bash
# mirror_nightly.sh - pull /data from finley. gasconade root crontab, 01:30 nightly
# 2023-11-05 replaces mirror_push.sh on finley
# 2026-07-20  CORRECTED. DO NOT SWITCH BACK ON until every restored file is home on finley.
#   Old behaviour: files missing on finley were deleted here, 350 a night, every night, and
#   hitting the 350 limit (rsync code 25) was reported as "mirror OK" with no mail.
#   Now: more than MAX_DELETE missing files means nothing at all is deleted and a mail goes
#   out, every night until someone has looked. Smaller deletions are moved to /mirror/held
#   for 30 days, not erased.
#   Every change below is marked CHANGED.
#
# Normal use:               mirror_nightly.sh
# See what would be deleted: mirror_nightly.sh --dry-run
# After someone has checked a large, genuine clear-out, once, by hand:
#                           mirror_nightly.sh --allow-deletes 600

CONF=/etc/sysconfig/genlab
LOG=/var/log/genlab/mirror_nightly.log
ALERT=genomics-sys@sacriverproducers.coop   # CHANGED: works even if the settings file is lost
MAX_DELETE=350
MOUNT=/mirror                               # CHANGED: checked below
HELD=/mirror/held                           # CHANGED: deleted and replaced files are kept here
KEEP_HELD_DAYS=30
SSH="ssh -i /root/.ssh/mirror_ed25519"
host=$(hostname -s)

DRYRUN=0
while [ $# -gt 0 ]; do
    case "$1" in
        --dry-run)       DRYRUN=1 ;;
        --allow-deletes) MAX_DELETE="$2"; shift ;;
        *)               echo "unknown option $1" >&2; exit 2 ;;
    esac
    shift
done

say()   { echo "$(date '+%F %T') mirror_nightly: $1" >> "$LOG"; }
alert() { echo "$2" | mail -s "$1 on $host" "$ALERT" || logger -p user.err "$1: $2"; }
fail()  { say "$1"; alert "mirror FAILED" "$1 See $LOG"; echo "$1" >&2; exit 1; }

case "$MAX_DELETE" in ''|*[!0-9]*) fail "Delete limit '$MAX_DELETE' is not a number." ;; esac

# CHANGED: never run two copies at once. A catch-up copy can take longer than a day.
exec 9> /var/lock/mirror_nightly.lock
flock -n 9 || fail "The previous mirror run is still going. This run was skipped."

# CHANGED: settings and the mirror disk must really be there.
[ -r "$CONF" ] || fail "Settings file $CONF is missing or unreadable."
unset MIRROR_SRC MIRROR_DST
. "$CONF"
[ -n "$MIRROR_SRC" ] && [ -n "$MIRROR_DST" ] || fail "MIRROR_SRC or MIRROR_DST is not set in $CONF."
mountpoint -q "$MOUNT" || fail "$MOUNT is not mounted."
case "$MIRROR_DST" in "$MOUNT"/?*) ;; *) fail "MIRROR_DST=$MIRROR_DST is not below $MOUNT/." ;; esac

# CHANGED: practice run first, to count what would be deleted. Nothing is touched here.
plan=$(mktemp) || fail "Cannot make a temporary file."
trap 'rm -f "$plan"' EXIT
rsync -aHn --delete --out-format='%o|%n' -e "$SSH" "$MIRROR_SRC" "$MIRROR_DST" > "$plan" 2>>"$LOG"
rc=$?
[ $rc -eq 0 ] || fail "Could not compare with finley (rsync rc=$rc). Nothing copied or deleted."
ndel=$(grep -c '^del\.|' "$plan")
where=$(grep '^del\.|' "$plan" | cut -d'|' -f2- | cut -d/ -f1-2 | sort | uniq -c | sort -rn | head -30)

if [ "$DRYRUN" -eq 1 ]; then
    echo "$ndel deletions waiting, limit $MAX_DELETE"; echo "$where"; exit 0
fi

# CHANGED: anything deleted or replaced goes to a dated folder, not straight in the bin.
TODAY=$HELD/$(date +%F)
KEEP=(--backup --backup-dir="$TODAY")

if [ "$ndel" -gt "$MAX_DELETE" ]; then
    # CHANGED: over the limit. Copy new files, delete NOTHING, and tell people.
    rsync -aH "${KEEP[@]}" --log-file="$LOG" -e "$SSH" "$MIRROR_SRC" "$MIRROR_DST"
    rc=$?
    state=HELD
    msg="mirror DELETIONS HELD"
    body="$ndel files on the mirror are no longer on finley. The limit is $MAX_DELETE, so none were deleted.
New files were copied (rsync rc=$rc).

Find out why they have gone from finley BEFORE allowing this. By folder:
$where

If it is a genuine clear-out, run once by hand:  mirror_nightly.sh --allow-deletes $ndel"
else
    rsync -aH --delete --max-delete="$MAX_DELETE" "${KEEP[@]}" --log-file="$LOG" \
          -e "$SSH" "$MIRROR_SRC" "$MIRROR_DST"
    rc=$?
    # CHANGED: only 0 is OK. Code 25 (delete limit reached) is no longer treated as OK.
    if [ $rc -eq 0 ]; then
        state=OK;     msg="mirror OK"
    else
        state=FAILED; msg="mirror FAILED"
        body="rc=$rc, see $LOG"
    fi
fi
say "rc=$rc deletions_waiting=$ndel $msg"

if [ "$state" != OK ]; then
    alert "$msg" "$body"
elif [ "$(date +%u)" -eq 1 ]; then
    # CHANGED: one "still working" mail each Monday, so that silence means something is wrong.
    alert "mirror OK, weekly note" "Mirror is running. Last night: $ndel deletions, kept in $HELD for $KEEP_HELD_DAYS days."
fi

# CHANGED: empty held folders after 30 days. Only touches folders named as dates, only on a good night.
if [ "$state" = OK ] && [ -d "$HELD" ]; then
    cutoff=$(date -d "$KEEP_HELD_DAYS days ago" +%F)
    for d in "$HELD"/20[0-9][0-9]-[0-9][0-9]-[0-9][0-9]; do
        [ -d "$d" ] || continue
        if [[ "$(basename "$d")" < "$cutoff" ]]; then
            rm -rf -- "$d" && say "removed held folder $d"
        fi
    done
fi
[ "$state" = OK ]
