#!/bin/bash
# weekly_tape.sh [--full] [--tapes "BARCODE BARCODE ..."] [--force]    finley root crontab, Sat 05:00
# First Saturday of the month is a full, other Saturdays incremental. closed/ is on the archive tapes.
# 2026-07-20  CORRECTED. Four faults put right, each marked CHANGED:
#   1. After a failed run the "last run" date was moved on anyway, so the files that had not
#      been written were never picked up again.
#   2. A failed run told nobody. The 4 July full stopped part way and only the log knew.
#   3. A cartridge could be overwritten while it held the only tape copy. GL0411L7 was reused
#      on 18 July although the full that should have replaced it had failed.
#   4. Files copied in with their old dates (rsync -a, as with KVSU batch 1) were never
#      written to an incremental, because it looked at the file date, not the arrival date.
#
# BEFORE FIRST USE, once only, as root:   echo 2026-06-06 > /var/lib/genlab/last_full_ok
#   That is the date of the last full that finished. The script keeps it up to date from then on.
# --force skips the cartridge check. By hand only, after checking the tape register.

SRC=/data
TAPE=/dev/nst0
LIB=/var/lib/genlab
LOG=/var/log/genlab/weekly_tape.log
ALERT=genomics-sys@sacriverproducers.coop    # CHANGED (2)
INCR_KEEP_DAYS=28                            # CHANGED (3): SOP GSL-IT-007 sec 3, four weeks
FULL_KEEP_DAYS=56                            # CHANGED (3): two months, first Saturday to first Saturday
START=$(date '+%F %T'); DAY=$(date +%F)
MODE=INCR; [ "$(date +%-d)" -le 7 ] && MODE=FULL
VOLS=""
FORCE=0
while [ $# -gt 0 ]; do
    case "$1" in
        --full)  MODE=FULL ;;
        --tapes) VOLS="$2"; shift ;;
        --force) FORCE=1 ;;
        *)       echo "unknown option $1" >&2; exit 2 ;;
    esac
    shift
done
SET=$MODE-$DAY
LIST=$LIB/$SET.list

# CHANGED (2): every problem is logged AND mailed.
alert() {
    echo "$(date '+%F %T') $SET ALERT $1" >> "$LOG"
    echo "weekly_tape $SET: $1" >&2
    echo "$1 See $LOG" | mail -s "tape backup PROBLEM on $(hostname -s): $SET" "$ALERT" \
        || logger -p user.err "weekly_tape $SET: $1"
}

# CHANGED: only one tape job at a time. A full waiting for its next cartridge must not have
# the Saturday job rewind the drive underneath it.
exec 9> /var/lock/weekly_tape.lock
flock -n 9 || { alert "Another tape job is still running. This one was not started."; exit 1; }

cd $SRC || { alert "Cannot cd to $SRC. Nothing written."; exit 1; }

if [ $MODE = FULL ]; then
    [ -z "$VOLS" ] && VOLS=$(cat $LIB/full_next)
else
    [ -z "$VOLS" ] && VOLS=$(head -1 $LIB/incr_pool)
fi
[ -n "$VOLS" ] || { alert "No cartridge named for this run. Nothing written."; exit 1; }

# CHANGED (3): look each cartridge up in the catalog before writing over it. It may be reused only if
#   - it has never been used, or
#   - what it holds is old enough (SOP) AND a full backup has finished since it was written.
# Archive tapes (ARCH-) are never reused.
LAST_FULL=$(cat $LIB/last_full_ok 2>/dev/null)
may_overwrite() {
    local vol=$1 old olddate keep age
    old=$(awk -F, -v v="$vol" '{n=split($2,a,"+"); for(i=1;i<=n;i++) if(a[i]==v) s=$1} END{print s}' \
          $LIB/tape_catalog.csv)
    [ -z "$old" ] && return 0
    case "$old" in
        INCR-*) keep=$INCR_KEEP_DAYS ;;
        FULL-*) keep=$FULL_KEEP_DAYS ;;
        *)      WHY="$vol holds $old, which is never overwritten."; return 1 ;;
    esac
    olddate=${old#*-}
    age=$(( ( $(date -d "$DAY 12:00" +%s) - $(date -d "$olddate 12:00" +%s) + 43200 ) / 86400 ))
    if [ "$age" -lt "$keep" ]; then
        WHY="$vol holds $old, only $age days old. It is kept for $keep days."; return 1
    fi
    if [ -z "$LAST_FULL" ] || [[ ! "$LAST_FULL" > "$olddate" ]]; then
        WHY="$vol holds $old and no full backup has finished since (last good full: ${LAST_FULL:-not recorded})."
        return 1
    fi
    echo "$(date '+%F %T') $SET overwriting $vol, was $old" >> "$LOG"
    return 0
}
if [ ! -r $LIB/tape_catalog.csv ] && [ $FORCE -eq 0 ]; then
    alert "Tape catalog is missing, cannot check the cartridges. Nothing written."; exit 1
fi
for v in $VOLS; do
    [ $FORCE -eq 1 ] && break
    may_overwrite "$v" || { alert "NOT WRITTEN. $WHY Load another cartridge and name it with --tapes."; exit 1; }
done

if [ $MODE = FULL ]; then
    find . -path ./closed -prune -o -type f -print | LC_ALL=C sort > $LIST
else
    [ -e $LIB/last_tape_run ] || { alert "$LIB/last_tape_run is missing. Run a full instead."; exit 1; }
    # CHANGED (4): -cnewer, not -newer. Picks up anything that ARRIVED since the last good run,
    # whatever date the file itself carries.
    find . -path ./closed -prune -o -type f -cnewer $LIB/last_tape_run -print | LC_ALL=C sort > $LIST
fi

echo "$START $SET start, vols $VOLS" >> $LOG
mt -f $TAPE rewind || { alert "Tape drive did not respond to rewind. Nothing written."; exit 1; }   # CHANGED (2)
export VOLS SET LOG
tar -c -v -R -b 1024 -M -F /opt/genlab/bin/next_vol.sh -f $TAPE -T $LIST > $LIB/$SET.done 2>> $LOG
rc=$?
/opt/genlab/bin/catalog_add.py --set $SET --vols "$VOLS" $LIB/$SET.done >> $LIB/tape_catalog.csv
word=done; [ $rc -ne 0 ] && word="ended early"
echo "$(date '+%F %T') $SET $word, $(/opt/genlab/bin/settotal.py $LIB/$SET.done), rc=$rc" >> $LOG

# CHANGED (1)(2): the date moves on, and the cartridge goes to the back of the pool, only
# if the run finished. Otherwise the next run starts again from the last good date.
if [ $rc -ne 0 ]; then
    alert "Backup did NOT finish (tar rc=$rc): $(wc -l < $LIB/$SET.done) of $(wc -l < $LIST) files listed as written. The last one listed may be incomplete. Keep the older tapes until this has been re-run."
    exit $rc
fi
touch -d "$START" $LIB/last_tape_run
[ $MODE = FULL ] && echo "$DAY" > $LIB/last_full_ok
if [ $MODE = INCR ] && [ "$VOLS" = "$(head -1 $LIB/incr_pool)" ]; then
    # used cartridge goes to the back of the pool
    { tail -n +2 $LIB/incr_pool; echo $VOLS; } > $LIB/incr_pool.new && mv $LIB/incr_pool.new $LIB/incr_pool
fi
exit 0
