# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## backup\_hangman.conf

[Open the file](output/backup_hangman.conf) · CONF file, 1 KB

```
# /etc/backup_hangman.conf - read by /usr/local/sbin/backup_hangman.sh
# The rules behind these settings are in IT-014 rev 3.

# backup NAS (palouse). Nothing is written unless NAS_MOUNT is mounted
NAS_MOUNT=/mnt/palouse_backup
DEST=/mnt/palouse_backup/hangman

# what to back up (section 2). Every folder a sequencer writes to must be here:
# runs is the NextSeq 550, runs_ns2k the NextSeq 2000
SOURCES="/data/runs /data/runs_ns2k /data/projects /data/reference /home /etc /srv/pipelines"
EXCLUDES=/etc/backup_hangman.exclude

# LIMS database. Must be the version of the server, see /usr/pgsql-*
PGBIN=/usr/pgsql-16/bin
PGDB=genolims

# how many complete snapshots to keep (section 4)
KEEP_DAILY=14
KEEP_WEEKLY=8
KEEP_MONTHLY=12

# percent of the NAS that is free: no backup below MIN, WARNING mails below WARN
MIN_FREE_PCT=10
WARN_FREE_PCT=15

# hangman patches and reboots on Sunday at 02:00, allow until 03:00.
# PATCH_DAY: 0 = Sunday. A backup still running at PATCH_STOP stops itself
PATCH_DAY=0
PATCH_STOP=01:45
PATCH_END=03:00

MAILTO=genomics-ops@peoneprairieseed.com
```

## backup\_hangman.exclude

[Open the file](output/backup_hangman.exclude) · EXCLUDE file, 1 KB

```
# /etc/backup_hangman.exclude
# what we don't want on the NAS: IT-014 rev 3, section 3, and nothing else
# Give full paths from /. A pattern ending in / only matches folders.
/data/scratch/

# Nextflow, only at the top of each project folder
/data/projects/*/work/
/data/projects/*/.nextflow/

# caches in home folders: miniconda3, anaconda3, .conda, miniforge3, mambaforge, micromamba
/home/*/.cache/
/home/*/*conda*/pkgs/
/home/*/miniforge*/pkgs/
/home/*/*mamba*/pkgs/

# files ending in .tmp. The + line keeps folders that happen to end in .tmp
+ *.tmp/
*.tmp
```

## backup\_hangman.logrotate

[Open the file](output/backup_hangman.logrotate) · LOGROTATE file, 1 KB

```
# IT-014 rev 3: logs are kept for at least 90 days.
# delaycompress because the backup is running at midnight, when this rotates
/var/log/backup_hangman.log {
    monthly
    rotate 6
    compress
    delaycompress
    missingok
}
```

## backup\_hangman.sh

[Open the file](output/backup_hangman.sh) · shell script, 15 KB

```
#!/bin/bash
# backup_hangman.sh - nightly snapshot of hangman to the backup NAS
# 2021-03-09 cowens  first version
# 2022-11-14 cowens  add genolims dump, LIMS is on postgres now
# 2024-02-06 aray    exclude file, keep 30 days instead of 60
# 2026-08-12         rewritten for IT-014 rev 3, Rocky 9, postgres 16 and palouse
#
# runs from root's crontab. Settings are in /etc/backup_hangman.conf
#
#   backup_hangman.sh           take tonight's snapshot
#   backup_hangman.sh --check   test the set-up. Takes no snapshot, sends no mail
#
# On the NAS:
#   2026-08-13              complete snapshot, named for the day it started
#   2026-08-13.incomplete   something failed. Never counted, removed after the
#                           next complete night
#
# restore = just copy the file back out of the dated folder
# (restore_test_hangman.sh does the restore test in IT-014 section 6)

set -u -o pipefail
export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin
export LC_ALL=C
umask 022
cd /

CONF=/etc/backup_hangman.conf
LOCK=/run/lock/backup_hangman.lock
MAILTO=genomics-ops@peoneprairieseed.com      # used if the config can't be read

TODAY=$(date +%F)
STARTED=$(date '+%a %F %H:%M')
FAILS=(); WARNS=(); REPORT=()
DONE=no                                       # yes once the run got to the end
SNAP=""                                       # tonight's folder while it is being filled
TMP=""

log()  { echo "$(date '+%F %T') $*"; }
fail() { FAILS+=("$*"); log "FAILED: $*"; }
warn() { WARNS+=("$*"); log "WARNING: $*"; }

# ---------------------------------------------------------------- the one mail
finish() {
    local rc=$? status=OK
    trap - EXIT; trap '' INT TERM HUP
    [ $DONE = yes ] || [ ${#FAILS[@]} -gt 0 ] || fail "the script stopped early (exit code $rc)"
    [ ${#WARNS[@]} -gt 0 ] && status=WARNING
    [ ${#FAILS[@]} -gt 0 ] && status=FAILED
    {
        echo "hangman backup $TODAY: $status"
        echo "started $STARTED, ended $(date '+%a %F %H:%M')"
        [ ${#FAILS[@]} -gt 0 ] && { echo; echo "Failed:";   printf '  %s\n' "${FAILS[@]}"; }
        [ ${#WARNS[@]} -gt 0 ] && { echo; echo "Warnings:"; printf '  %s\n' "${WARNS[@]}"; }
        [ ${#REPORT[@]} -gt 0 ] && { echo; printf '%s\n' "${REPORT[@]}"; }
        [ $status = FAILED ] && [ -n "$SNAP" ] && { echo; echo "Tonight's copy is not usable as a backup: $SNAP"; }
        echo
        echo "Log: /var/log/backup_hangman.log"
    } | mail -s "hangman backup $TODAY: $status" "$MAILTO" 9>&- || log "could not send the mail to $MAILTO"
    [ -n "$TMP" ] && rm -f "$TMP"
    log "==== finished: $status"
    [ $status = FAILED ] && exit 1
    exit 0
}

# ------------------------------------------------------------------- helpers
# Run a command, but stop it when the time is up (STOP_AT). Exit code 124 = stopped.
limited() {
    local left=$(( STOP_AT - $(date +%s) ))
    [ $left -gt 0 ] || return 124
    timeout --foreground -k 60 $left "$@"
}

read_config() {
    local v
    [ -r "$CONF" ] || { fail "cannot read $CONF"; return 1; }
    . "$CONF"
    for v in NAS_MOUNT DEST SOURCES EXCLUDES PGBIN PGDB MIN_FREE_PCT WARN_FREE_PCT \
             KEEP_DAILY KEEP_WEEKLY KEEP_MONTHLY PATCH_DAY PATCH_STOP PATCH_END MAILTO; do
        [ -n "${!v:-}" ] || { fail "$v is not set in $CONF"; return 1; }
    done
    for v in MIN_FREE_PCT WARN_FREE_PCT KEEP_DAILY KEEP_WEEKLY KEEP_MONTHLY; do
        [[ ${!v} =~ ^[1-9][0-9]*$ ]] || { fail "$v in $CONF must be a whole number above 0"; return 1; }
    done
    [ -r "$EXCLUDES" ] || { fail "cannot read $EXCLUDES"; return 1; }
}

# The NAS must really be mounted. If it is not, $DEST would be a folder on /.
# A dead NFS server makes these commands hang, so they get one minute.
nas_ready() {
    timeout -k 10 60 mountpoint -q "$NAS_MOUNT" || { fail "$NAS_MOUNT is not mounted. Nothing was written"; return 1; }
    case $DEST/ in "$NAS_MOUNT"/*) ;; *) fail "$DEST is not under $NAS_MOUNT. Nothing was written"; return 1;; esac
    [ -d "$DEST" ] || { fail "$DEST is missing on the NAS. Nothing was written"; return 1; }
    read_space
    [ "$SIZE_KB" -gt 0 ] || { fail "cannot read the free space on $NAS_MOUNT"; return 1; }
}

read_space() {
    read -r SIZE_KB FREE_KB < <(timeout -k 10 60 df -k --output=size,avail "$NAS_MOUNT" | tail -1)
    SIZE_KB=${SIZE_KB:-0}; FREE_KB=${FREE_KB:-0}
    [ "$SIZE_KB" -gt 0 ] && SPACE="$(( FREE_KB / 1048576 )) GB of $(( SIZE_KB / 1048576 )) GB free ($(( FREE_KB * 100 / SIZE_KB ))%)"
}
below_pct() { [ $(( FREE_KB * 100 )) -lt $(( SIZE_KB * $1 )) ]; }

# The job stops itself before the weekly patching reboot (PATCH_STOP) and will
# not start again until that is over (PATCH_END).
set_stop_time() {
    local now day ahead
    now=$(date +%s)
    ahead=$(( (PATCH_DAY - $(date +%w) + 7) % 7 ))
    day=$(date -d "$TODAY +$ahead days" +%F)
    if [ "$now" -ge "$(date -d "$day $PATCH_END" +%s)" ]; then
        day=$(date -d "$day +7 days" +%F)
    fi
    STOP_AT=$(date -d "$day $PATCH_STOP" +%s)
    [ "$now" -lt "$STOP_AT" ] || { fail "not started, it is the server's patching window"; return 1; }
}

# Dates of the complete snapshots, oldest first. Nothing else in $DEST counts.
complete_snapshots() {
    local p d
    for p in "$DEST"/20[0-9][0-9]-[0-9][0-9]-[0-9][0-9]; do
        d=${p##*/}
        [ -d "$p" ] && date -d "$d" >/dev/null 2>&1 && echo "$d"
    done
}

# IT-014 section 4. Reads the dates of all complete snapshots, oldest first, and
# prints the ones to keep: the newest KEEP_DAILY, the first of each Sunday-to-
# Saturday week for KEEP_WEEKLY weeks, the first of each month for KEEP_MONTHLY.
snapshots_to_keep() {
    local d week month lastweek="" lastmonth="" all=() weekly=() monthly=()
    while read -r d; do
        all+=("$d")
        week=$(date -d "$d -$(date -d "$d" +%w) days" +%F)
        month=${d%-*}
        [ "$week"  = "$lastweek"  ] || weekly+=("$d")
        [ "$month" = "$lastmonth" ] || monthly+=("$d")
        lastweek=$week; lastmonth=$month
    done
    [ ${#all[@]} -gt 0 ] || return 0
    {
        printf '%s\n' "${all[@]}"     | tail -n "$KEEP_DAILY"
        printf '%s\n' "${weekly[@]}"  | tail -n "$KEEP_WEEKLY"
        printf '%s\n' "${monthly[@]}" | tail -n "$KEEP_MONTHLY"
    } | sort -u
}

# ------------------------------------------------------------- database dump
# Custom format, so that pg_restore can list it and restore single tables.
dump_database() {
    local dump=$SNAP/db/${PGDB}_$TODAY.dump roles=$SNAP/db/${PGDB}_roles_$TODAY.sql tables
    log "-- $PGDB"
    umask 077                                  # the roles file holds password hashes
    mkdir "$SNAP/db" || { fail "$PGDB: cannot make $SNAP/db"; umask 022; return 1; }
    if ! limited sudo -u postgres "$PGBIN/pg_dump" -Fc "$PGDB" > "$dump"; then
        fail "$PGDB: pg_dump failed"; umask 022; return 1
    fi
    if ! limited sudo -u postgres "$PGBIN/pg_dumpall" --roles-only > "$roles" ||
       ! grep -q '^CREATE ROLE' "$roles" || ! grep -q 'dump complete' "$roles"; then
        fail "$PGDB: the dump of the database roles failed"; umask 022; return 1
    fi
    umask 022
    # read it back from the NAS: first the table of contents, then every row
    tables=$("$PGBIN/pg_restore" -l "$dump" | grep -c ' TABLE DATA ')
    if [ "${tables:-0}" -eq 0 ] || ! limited "$PGBIN/pg_restore" -f /dev/null "$dump"; then
        fail "$PGDB: the dump could not be read back"; return 1
    fi
    REPORT+=("$(printf '  %-18s ok, read back: %s tables, %s MB, and the roles' \
        "$PGDB" "$tables" $(( $(stat -c %s "$dump") / 1048576 )))")
    log "   ok, $tables tables read back"
}

# ------------------------------------------------------------------ one area
# -R keeps the full path, so the snapshot holds data/runs, home and so on, and
# the full paths in the exclude file match. Files that have not changed since an
# earlier snapshot are hard linked to it, not copied.
copy_area() {
    local src=${1%/} rc files bytes gone note=""
    log "-- $src"
    if [ ! -d "$src" ] || [ -z "$(ls -A "$src" | head -1)" ]; then
        fail "$src is missing or empty"; return 1
    fi
    limited rsync -aHR --stats --exclude-from="$EXCLUDES" "${LINKS[@]}" "$src/" "$SNAP/" 2>&1 | tee "$TMP"
    rc=${PIPESTATUS[0]}
    files=$(sed -n 's/^Number of regular files transferred: //p' "$TMP")
    bytes=$(sed -n 's/^Total transferred file size: \([0-9,]*\).*/\1/p' "$TMP" | tr -d ,)
    case $rc in
        0)  ;;
        24) gone=$(grep -c 'has vanished' "$TMP")
            note=" ($gone vanished)"
            warn "$src: $gone files disappeared while being copied, e.g. $(grep -m1 'has vanished' "$TMP" | cut -d'"' -f2)" ;;
        124|137) fail "$src: stopped, out of time before the patching window"; return 1 ;;
        *)  fail "$src: rsync error $rc. $(grep -m1 -E '^rsync: ' "$TMP" | cut -c1-200)"; return 1 ;;
    esac
    REPORT+=("$(printf '  %-18s ok, %s new or changed files, %s GB%s' \
        "$src" "${files:-0}" $(( ${bytes:-0} / 1073741824 )) "$note")")
}

# --------------------------------------------------------------- old snapshots
# Only called once tonight's snapshot is complete. An expired snapshot is renamed
# first, so a removal that gets cut off can't leave half a snapshot that looks whole.
remove_old() {
    local d p n=0 all keep
    all=$(complete_snapshots)
    keep=$(snapshots_to_keep <<< "$all")
    if ! grep -qx "$TODAY" <<< "$keep"; then
        warn "no old snapshots removed, the list of what to keep looked wrong"; return
    fi
    for d in $all; do
        grep -qx "$d" <<< "$keep" && continue
        log "-- $d has expired"
        mv -T "$DEST/$d" "$DEST/$d.incomplete.expired" || warn "could not rename the expired snapshot $d"
    done
    for p in "$DEST"/20[0-9][0-9]-[0-9][0-9]-[0-9][0-9].incomplete*; do
        [ -d "$p" ] || continue
        log "-- removing ${p##*/}"
        if limited rm -rf --one-file-system "$p"; then n=$((n + 1))
        else warn "could not finish removing ${p##*/}, will try again next time"; fi
    done
    REPORT+=("" "$(wc -l <<< "$keep") complete snapshots kept, $n old or incomplete ones removed")
}

# -------------------------------------------------------------------- --check
check() {
    local src last t list
    say() { printf '%-5s %s\n' "$1" "$2"; [ "$1" = FAIL ] && BAD=1; return 0; }
    BAD=0
    read_config && nas_ready || exit 1
    say ok "$NAS_MOUNT is mounted, $SPACE"
    below_pct "$MIN_FREE_PCT" && say FAIL "less than $MIN_FREE_PCT% free, the job would not start"
    for src in $SOURCES; do
        if [ -d "$src" ] && [ -n "$(ls -A "$src" | head -1)" ]; then say ok "$src"; else say FAIL "$src is missing or empty"; fi
    done
    if sudo -u postgres "$PGBIN/pg_dump" --schema-only "$PGDB" > /dev/null; then
        say ok "$PGBIN/pg_dump can dump $PGDB"; else say FAIL "pg_dump cannot dump $PGDB"; fi
    command -v mail > /dev/null && say ok "mail goes to $MAILTO" || say FAIL "there is no mail command"

    t=$(mktemp -d "$DEST/check.XXXXXX") || { say FAIL "cannot write to $DEST"; exit 1; }
    # list the top levels of projects and home the way the job would see them
    list=$(rsync -aHRn --out-format=%n --exclude-from="$EXCLUDES" \
        --exclude='/data/projects/*/*/*' --exclude='/home/*/*/*/*' /data/projects/ /home/ "$t/")
    if ! grep -q 'data/projects/.' <<< "$list" || ! grep -q 'home/.' <<< "$list"; then
        say FAIL "could not list /data/projects and /home with rsync"
    else
        # a pkgs folder only counts if it really is a conda cache
        grep -E '^/?(data/projects/[^/]+/(work|\.nextflow)|home/[^/]+/(\.cache|[^/]+/pkgs))/$' <<< "$list" |
        while read -r src; do
            src=/${src#/}; src=${src%/}
            [[ $src != */pkgs ]] || [ -e "$src/urls.txt" ] || [ -d "${src%pkgs}conda-meta" ] || continue
            echo "$src"
        done > "$t.list"
        if [ -s "$t.list" ]; then
            cat "$t.list"; say FAIL "the folders listed above would be backed up, see $EXCLUDES"
        else
            say ok "work, .nextflow, conda pkgs and .cache are left out"
        fi
        rm -f "$t.list"
    fi
    # the reference files hardly change, so nearly all must link to the last snapshot
    last=$(complete_snapshots | tail -1)
    list=$(rsync -aHRn --stats --exclude-from="$EXCLUDES" --link-dest="$DEST/$last" /data/reference/ "$t/" |
        tr -d , | sed -n -E 's/^Number of (files: .*reg: |regular files transferred: )([0-9]+).*/\2/p' | xargs)
    rmdir "$t"
    if [ -n "$last" ] && [[ $list =~ ^([0-9]+)\ ([0-9]+)$ ]] &&
       [ $(( BASH_REMATCH[2] * 20 )) -le "${BASH_REMATCH[1]}" ]; then
        say ok "links to $last: ${BASH_REMATCH[2]} of ${BASH_REMATCH[1]} reference files would be copied again"
    else
        say FAIL "unchanged files would not link to the last snapshot ($last): $list"
    fi
    [ $BAD = 0 ] && echo "All good." || echo "NOT READY. Fix the FAIL lines first."
    exit $BAD
}

# ====================================================================== start
case "${1:-}" in
    "") ;;
    --check) check ;;
    *) echo "usage: backup_hangman.sh [--check]" >&2; exit 2 ;;
esac

log "==== starting backup"
trap finish EXIT
trap 'fail "the job was stopped from outside (signal)"; exit 1' INT TERM HUP

read_config || exit 1
exec 9> "$LOCK" || { fail "cannot open $LOCK"; exit 1; }
flock -n 9 || { fail "the previous backup is still running, so tonight's was not started"; exit 1; }
set_stop_time || exit 1
nas_ready     || exit 1
log "NAS: $SPACE"
below_pct "$MIN_FREE_PCT" && { fail "not started, the NAS has less than $MIN_FREE_PCT% free: $SPACE"; exit 1; }
if [ -e "$DEST/$TODAY" ]; then
    warn "there already is a complete snapshot for today, nothing done"; DONE=yes; exit 0
fi
TMP=$(mktemp /var/tmp/backup_hangman.XXXXXX) || { fail "cannot write to /var/tmp"; exit 1; }

# Link to the newest complete snapshot, and to a newer incomplete one if there is
# one, so that a bad week does not copy the same files again every night.
LINKS=()
LAST=$(complete_snapshots | tail -1)
[ -n "$LAST" ] && LINKS+=("--link-dest=$DEST/$LAST") || warn "no earlier snapshot to link to, everything gets copied"
SNAP=$DEST/$TODAY.incomplete
[ -e "$SNAP" ] && mv -T "$SNAP" "$SNAP.$(date +%H%M%S)"      # an earlier try today
for p in "$DEST"/20[0-9][0-9]-[0-9][0-9]-[0-9][0-9].incomplete*; do
    case $p in *.expired) continue;; esac
    [ -d "$p" ] && [[ ${p##*/} > $LAST ]] && RETRY=$p
done
[ -n "${RETRY:-}" ] && LINKS+=("--link-dest=$RETRY")
mkdir "$SNAP" || { fail "cannot make $SNAP"; SNAP=""; exit 1; }
log "to $SNAP, linking to ${LAST:-nothing}${RETRY:+ and ${RETRY##*/}}"

REPORT+=("Copied to the NAS:")
dump_database
for SRC in $SOURCES; do copy_area "$SRC"; done

if [ ${#FAILS[@]} -eq 0 ]; then
    if mv -T "$SNAP" "$DEST/$TODAY"; then
        SNAP=""
        log "-- $TODAY is complete"
        remove_old
    else
        fail "could not rename $SNAP to $TODAY"
    fi
fi
[ ${#FAILS[@]} -gt 0 ] && REPORT+=("" "The newest complete snapshot is ${LAST:-none}. No old snapshots were removed")

read_space
REPORT+=("NAS: ${SPACE:-free space unknown}")
below_pct "$WARN_FREE_PCT" && warn "the NAS is filling up: $SPACE. Below $MIN_FREE_PCT% the backup stops"
DONE=yes
```

## crontab\_root.txt

[Open the file](output/crontab_root.txt) · text, 1 KB

```
# root's crontab on hangman
MAILTO=genomics-ops@peoneprairieseed.com
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin

# nightly backup to NAS (IT-014 rev 3), after the genotyping pipeline.
# Early on Saturday, because the server patches and reboots on Sunday at 02:00
45 23 * * 0-5  /usr/local/sbin/backup_hangman.sh >> /var/log/backup_hangman.log 2>&1
0 20 * * 6     /usr/local/sbin/backup_hangman.sh >> /var/log/backup_hangman.log 2>&1

# RAID scrub, first Saturday
0 6 1-7 * *    [ "$(date +\%u)" = 6 ] && echo check > /sys/block/md0/md/sync_action

# genotyping pipeline on whatever came off the sequencers (usually done by 23:30)
0 22 * * 1-5   su - pipeline -c '/srv/pipelines/ampgeno/run_nightly.sh' >> /var/log/ampgeno_nightly.log 2>&1

# plate reader export from the seed lab PC
*/15 6-19 * * 1-5   /usr/local/bin/pull_plates.sh > /dev/null

# clear scratch over 45 days
15 4 * * 6     find /data/scratch -type f -mtime +45 -delete
```

## hangman\_backup\_install\_note.docx

[Open the file](output/hangman_backup_install_note.docx) · Word document, 40 KB

For Marvin West, Thursday 13 August 2026, 17:00. Backup to palouse under IT-014 rev 3.

#### What was broken

The only good snapshot is the one you copied over, 24 July. There is no usable backup of anything after that:

- **Wrong place.** The job still wrote to /mnt/backup, where latah used to be mounted. That is now a plain folder on /. It holds 57 GB of unfinished copies, and it is why / is 100% full.

- **No LIMS dump.** It called the version 12 pg_dump, which refuses a version 16 server. The dumps are empty files.

- **Folders missed.** /data/runs_ns2k was never on the list, so no NextSeq 2000 run has a backup. It still looked for /opt/pipelines, which is now /srv/pipelines.

- **No alert.** The mail said “OK” whatever happened, and it went to the deleted bioinf-admin list.

- **Older fault:** the exclude patterns for project and home folders never matched, so Nextflow work folders and caches were backed up too.

The new job starts at 23:45, after the genotyping pipeline, and at 20:00 on Saturday to stay clear of your Sunday 02:00 reboot. If it is still running at 01:45 on a Sunday, it stops itself and reports FAILED.

#### Thursday, in this order

Put the other six files in /root/hangman_new and work as root. Finish before 01:30, when the old job would start again. Do not start a backup by hand. Cron takes the first one at 23:45.

> **1.** **Check what is there.** The first command prints nothing. The second must say “is not a mountpoint”; if not, stop. The third shows only dated folders, 2026-07-27 to 2026-08-13.
>
> pgrep -af backup_hangman.sh  
> mountpoint /mnt/backup  
> ls /mnt/backup/hangman
>
> **2.** **Clear up the failed nights.** They hold only partial copies of files that are still on hangman. / should end up with about 57 GB free. Leave /mnt/palouse_backup/hangman/2026-07-24 alone: the new job links to it.
>
> mountpoint -q /mnt/backup \|\| rm -rf --one-file-system /mnt/backup/hangman  
> rmdir /mnt/backup  
> df -h /
>
> **3.** **Keep the old files, then install the new ones.**
>
> cd /root/hangman_new && mkdir old  
> cp -p /usr/local/sbin/backup_hangman.sh /etc/backup_hangman.\* old/  
> cp -p /etc/logrotate.d/backup_hangman old/backup_hangman.logrotate  
> crontab -l \> old/crontab_root.txt  
> install -m 755 backup_hangman.sh restore_test_hangman.sh /usr/local/sbin/  
> install -m 644 backup_hangman.conf backup_hangman.exclude /etc/  
> install -m 644 backup_hangman.logrotate /etc/logrotate.d/backup_hangman
>
> **4.** **Test the set-up.** This takes no snapshot and sends no mail, and should take minutes at most. Don’t skip it: the job has been tried on dummy folders and a real PostgreSQL 16, but not yet with the real rsync or on palouse. It checks the mount, the folders and pg_dump, that the excludes work, and that unchanged files will link to 24 July instead of being copied again. The last line must be “All good.”
>
> /usr/local/sbin/backup_hangman.sh --check
>
> If it says NOT READY, skip step 5, put a \# in front of the old backup line with crontab -e so that / does not fill up again, and send Heather the output.
>
> **5.** **Install the crontab.** The diff should show only the first comment, MAILTO and the backup lines. If it shows anything else, someone has changed the crontab since Tuesday: keep their change. The new MAILTO also sends the other jobs’ cron mail to genomics-ops.
>
> diff old/crontab_root.txt crontab_root.txt  
> crontab crontab_root.txt  
> crontab -l \| grep backup_hangman.sh \# two lines: 23:45 and 20:00

#### Friday: check the first night

The first night copies about 1.3 TB, which would take about 4½ hours at latah’s speed, so expect it to end around 04:30. After that, 1 to 1½ hours is normal.

- **Mail** to genomics-ops: “hangman backup 2026-08-13: OK”. WARNING also means a complete snapshot, with something to read. FAILED means no usable backup that night. The reason is at the top, the detail in /var/log/backup_hangman.log, and the job tries again by itself the next night. **No mail at all is a failure too.**

- **Folder:** ls /mnt/palouse_backup/hangman shows 2026-07-24 and 2026-08-13. A name ending in .incomplete is a failed night. Leave it: the job clears it after the next good one.

- **Space:** df -h /mnt/palouse_backup shows about 24T used. If it is much more, tell Heather before 23:45.

#### Friday: restore test

Run this once the first snapshot is complete. It restores one file from each backed-up folder to /data/scratch, compares it with the original, lists the LIMS dump with pg_restore, and cleans up after itself.

> /usr/local/sbin/restore_test_hangman.sh 2026-08-13

It must end with “RESULT: PASSED”. Record the date and result in the IT change log (IT-014 section 6). If it says FAILED, it names the file and keeps the restored copies; tell Heather. Run it again every quarter, next by mid-November, without the date to test the newest snapshot.

#### For Julie: does it fit on palouse?

**Yes, for about six months. It gets down to 10% free in early February 2027.** At that point the job stops taking snapshots, as IT-014 section 5 requires, so more space has to be in place by January.

| Used on palouse now (the 24 July snapshot)                                    | 22.5 TB                           |
|-------------------------------------------------------------------------------|-----------------------------------|
| First night adds (0.9 TB is NextSeq 2000 runs, never backed up before)        | 1.3 TB                            |
| Used after the first night, of 40 TB                                          | 23.8 TB                           |
| Room left before 10% free (36 TB used)                                        | 12.2 TB                           |
| Growth: two NextSeq 2000 runs at 174 GB each, plus 150 GB for everything else | about 500 GB a week               |
| **Time to 10% free**                                                          | **25 weeks: early February 2027** |

Based on Tuesday’s disk figures and Emeka’s growth figures, with TB and GB as df and du show them. The 174 GB is the average of the four finished NextSeq 2000 runs. The nightly mail turns to WARNING at 15% free, about four weeks ahead.

**One decision for Julie:** the 24 July snapshot counts as the July monthly, so it stays until July 2027. It holds 4.7 TB of Nextflow work folders that rev 3 says not to keep. Deleting only those would move the date to about mid-April 2027. It is not part of Thursday’s work.

## restore\_test\_hangman.sh

[Open the file](output/restore_test_hangman.sh) · shell script, 2 KB

```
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
```
