# common.sh - shared by every numbered script. Not run on its own.
# Stops on the first error, logs everything to /var/log/pfg_maint, refuses to run on the wrong host.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOGDIR="${LOGDIR:-/var/log/pfg_maint}"
HOST="$(hostname -s)"

mkdir -p "$LOGDIR" 2>/dev/null || true; [ -w "$LOGDIR" ] || { LOGDIR="$HOME/pfg_maint_logs"; mkdir -p "$LOGDIR"; }
LOG="$LOGDIR/$(basename "$0" .sh)_$(date +%Y%m%d_%H%M%S).log"
exec > >(tee -a "$LOG") 2>&1
trap 'rc=$?; [ $rc -eq 0 ] || echo "*** STOPPED (exit $rc). Do not go on. Log: $LOG"; sleep 0.2' EXIT

say()  { echo "[$(TZ=Pacific/Honolulu date '+%a %H:%M:%S HST')] $*"; }
die()  { echo "*** STOP: $*"; exit 1; }
ok()   { echo "    OK: $*"; }

# need_host NAME - refuses to run elsewhere. REHEARSAL=1 also allows the staging box.
need_host() {
  [ "$HOST" = "$1" ] && return 0
  [ "${REHEARSAL:-0}" = "1" ] && [ "$HOST" = "kr-bio-stg01" ] && { say "REHEARSAL on $HOST"; return 0; }
  die "this script runs on $1, you are on $HOST"
}
# need_tmux - a dropped SSH connection must not kill a long step
need_tmux() { [ -n "${TMUX:-}" ] || die "start 'tmux new -s pfg' first, then run this again"; }

# confirm WORD "question" - you must type the word exactly
confirm() { local a; read -r -p ">>> $2  Type $1 to go on: " a; [ "$a" = "$1" ] || die "not confirmed"; }

# The postgres OS account is the database superuser. It does not carry the 4-hour limit that ops_maint has.
db()   { sudo -u postgres env PGOPTIONS="-c statement_timeout=0 ${PGX:-}" psql -X -v ON_ERROR_STOP=1 -d "${DB:-pfg_geno}" "$@"; }
q()    { db -Atqc "$1"; }
# db03 is read over ssh, the way the ops desk already does it
q3()   { ssh kr-bio-db03 "sudo -u postgres psql -X -At -v ON_ERROR_STOP=1 -d pfg_geno" <<<"$1"; }

# room left on /backup once the log files still waiting (16 MiB each) have been written there
backup_room() { echo $(( $(free_gib "${BR_REPO:-/backup}") - $(q "SELECT count(*)/64 FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'") )); }
free_gib() { df -BG --output=avail "$1" | tail -1 | tr -dc '0-9'; }
# transaction numbers left before the database refuses writes (PostgreSQL stops 3,000,000 short of 2^31)
xid_left() { q "SELECT 2147483647 - 3000000 - max(age(datfrozenxid)) FROM pg_database"; }
writers()  { q "SELECT count(*) FROM pg_stat_activity WHERE usename IN ('krslims_loader','recaller') AND (state <> 'idle' OR backend_xid IS NOT NULL)"; }
