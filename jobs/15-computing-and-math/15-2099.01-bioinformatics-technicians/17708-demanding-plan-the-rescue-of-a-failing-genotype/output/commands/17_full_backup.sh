#!/bin/bash
# STEP 17  Extra full backup.   Host: kr-bio-db02   Thu 19 Nov 20:15, ~7 h 45   (step 25 calls this too)
# When it completes, the older of the two kept backups and its logs are removed automatically.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
F=$(backup_room); [ "$F" -ge "${MINFREE:-300}" ] || die "only $F GiB free on /backup, ${MINFREE:-300} needed"
time sudo -u postgres pgbackrest --stanza=pfg --type=full backup
sudo -u postgres pgbackrest --stanza=pfg info; df -h /backup
