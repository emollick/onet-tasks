#!/bin/bash
# scratch_clean.sh - weekly tidy of pipeline scratch. genpipe crontab, Sun 03:15
# sguzman 2023-02-20  first version
# sguzman 2024-03-06  settings moved to /etc/sysconfig/genlab
# 2026-07-20  CORRECTED after files were removed from /data on 12 and 19 July.
#   Old behaviour: /etc/sysconfig/genlab was missing after the rebuild and the error was
#   hidden, so SCRATCH_DIR was empty. A bare "cd" goes to the home folder, which for
#   genpipe is /data, and the find then deleted from there.
#   Every change below is marked CHANGED. If any check fails, nothing is deleted.
#
# Normal use:   scratch_clean.sh
# Look only:    scratch_clean.sh --dry-run
# Bigger tidy:  scratch_clean.sh --max 3000     (by hand, after a --dry-run)

CONF=/etc/sysconfig/genlab
LOG=/var/log/genlab/scratch_clean.log

# CHANGED: address is written here as well, so an alert still goes out if the settings file is lost.
ALERT=genomics-sys@sacriverproducers.coop

# CHANGED: upper limit on one run. A normal week is 97 to 211 files.
MAX_REMOVE=1000
DRYRUN=0
while [ $# -gt 0 ]; do
    case "$1" in
        --dry-run) DRYRUN=1 ;;
        --max)     MAX_REMOVE="$2"; shift ;;
        *)         echo "unknown option $1" >&2; exit 2 ;;
    esac
    shift
done

# CHANGED: one way out when something is wrong. Log it, mail it, delete nothing.
stop() {
    echo "$(date '+%F %T') scratch_clean: STOPPED, nothing removed. $1" >> "$LOG"
    echo "scratch_clean on $(hostname -s) stopped and removed nothing: $1" >&2
    echo "$1 Nothing was removed. See $LOG" | mail -s "scratch_clean STOPPED on $(hostname -s)" "$ALERT" \
        || logger -p user.err "scratch_clean STOPPED: $1"
    exit 1
}

# CHANGED: the settings file must be there. The old line hid the error with 2>/dev/null.
[ -r "$CONF" ] || stop "Settings file $CONF is missing or unreadable."
unset SCRATCH_DIR SCRATCH_DAYS
. "$CONF"

# CHANGED: the folder must be named, must exist, and must be below /scratch/.
[ -n "$SCRATCH_DIR" ] || stop "SCRATCH_DIR is not set in $CONF."
DIR=$(realpath -e -- "$SCRATCH_DIR" 2>/dev/null) || stop "SCRATCH_DIR=$SCRATCH_DIR does not exist."
case "$DIR" in
    /scratch/?*) ;;
    *) stop "SCRATCH_DIR=$SCRATCH_DIR is really $DIR, which is not below /scratch/." ;;
esac

# CHANGED: the day count and the limit must be plain numbers.
DAYS=${SCRATCH_DAYS:-21}
case "$DAYS" in ''|*[!0-9]*) stop "SCRATCH_DAYS='$DAYS' is not a number." ;; esac
case "$MAX_REMOVE" in ''|*[!0-9]*) stop "--max '$MAX_REMOVE' is not a number." ;; esac

# CHANGED: stop if the cd fails. The old script carried on wherever it happened to be.
cd -- "$DIR" || stop "Cannot cd to $DIR."

# CHANGED: count first. If it is far more than usual, leave it for a person to look at.
would=$(find "$DIR" -xdev -type f -mtime +"$DAYS" -print 2>/dev/null | wc -l)
[ "$would" -le "$MAX_REMOVE" ] || stop "$would files are due for removal in $DIR, limit is $MAX_REMOVE."

if [ "$DRYRUN" -eq 1 ]; then
    find "$DIR" -xdev -type f -mtime +"$DAYS" -print
    echo "dry run: $would files in $DIR would be removed"
    exit 0
fi

# CHANGED: find is given the folder by name, not ".", and -xdev keeps it on the scratch disk.
n=$(find "$DIR" -xdev -type f -mtime +"$DAYS" -delete -print 2>>"$LOG" | wc -l)
echo "$(date '+%F %T') scratch_clean: dir=$DIR removed=$n" >> "$LOG"
