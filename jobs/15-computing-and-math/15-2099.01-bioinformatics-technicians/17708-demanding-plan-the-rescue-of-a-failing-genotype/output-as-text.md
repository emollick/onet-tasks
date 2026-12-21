# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## commands/01\_baseline.sh

[Open the file](output/commands/01_baseline.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 01  Baseline. Read-only, safe at any time.            Host: kr-bio-db02     ~5 min
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
say "Connection as postgres"; q "SELECT 'connected to '||current_database()||' on '||version()"
say "Scheduled jobs that start a backup (note the file; step 19 needs it)"
grep -rn pgbackrest /etc/cron.d /etc/crontab /var/spool/cron 2>/dev/null || echo "    none found on this host: ask Dylan where the Saturday 21:00 backup is scheduled"
say "Age of each database, oldest first. Writes stop when left_before_stop reaches 0"
db -c "SELECT datname, age(datfrozenxid) AS age, 2147483647-3000000-age(datfrozenxid) AS left_before_stop FROM pg_database ORDER BY 2 DESC"
say "Everything that holds old rows in place"
db -f "$HERE/holders.sql"
say "Call numbers left before the 32-bit limit"
q "SELECT 2147483647 - last_value FROM geno.geno_call_call_id_seq"
say "Disk"; df -h /pgdata /backup
say "Log files waiting to be archived"; q "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'"
say "Baseline saved in $LOG"
```

## commands/02\_backup\_space.sh

[Open the file](output/commands/02_backup_space.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 02  Make room on /backup so log archiving restarts.   Host: kr-bio-db02     ~45 min
# Removes: the failed 8 Nov backup (never completed) and the two oldest full backups, 11 and 18 Oct.
# Keeps:   the two most recent completed full backups, 25 Oct and 1 Nov (Schedule HD-07 clause 5.2).
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
CONF="${BR_CONF:-/etc/pgbackrest/pgbackrest.conf}"; REPO="${BR_REPO:-/backup}"; BAD=20261108-070003F
br() { sudo -u postgres pgbackrest --stanza=pfg "$@"; }

say "Completed backups now"
INFO="$(br info)"; echo "$INFO"
for b in 20261025-070004F 20261101-070004F; do grep -q "full backup: $b" <<<"$INFO" || die "backup $b is missing: nothing may be deleted"; done
grep -q "$BAD" <<<"$INFO" && die "$BAD is listed as a completed backup. It should not be. Call Aisha"
pgrep -f 'pgbackrest.* backup' >/dev/null && die "a backup is running: wait for it to end"

confirm DELETE "Delete failed backup $BAD and full backups 20261011 and 20261018?"
# The failed one goes first: pgbackrest needs a little free space before it can expire anything.
[ -d "$REPO/backup/pfg/$BAD" ] && sudo -u postgres rm -rf -- "$REPO/backup/pfg/$BAD"
ok "failed backup removed, $(free_gib "$REPO") GiB free"

cp -p "$CONF" "$CONF.before_20261113"
sed -i 's/^repo1-retention-full=.*/repo1-retention-full=2/' "$CONF"
grep -q '^repo1-retention-archive=' "$CONF" || sed -i '/^repo1-retention-full=/a repo1-retention-archive=1' "$CONF"
grep '^repo1-retention' "$CONF"
br expire
say "Completed backups kept"; br info | grep -E 'full backup|wal archive'
[ "$(br info | grep -c 'full backup:')" -ge 2 ] || die "fewer than two full backups left: call Aisha now"

say "Waiting for the log backlog to clear (626 files on 12 Nov)"
for i in $(seq 1 "${TRIES:-90}"); do
  n=$(q "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'")
  say "$n files waiting, $(free_gib "$REPO") GiB free on /backup"
  [ "$n" -le 2 ] && break; sleep "${NAP:-60}"
done
[ "$n" -le 2 ] || die "backlog not cleared in 90 min. Archiving may just be slow: if the count is falling, wait and run 'pgbackrest --stanza=pfg check'. If it is not falling, call Aisha"
br check
ok "archiving works again. Recovery to any moment since the 1 Nov backup is possible from now"
```

## commands/03\_staging\_restore.sh

[Open the file](output/commands/03_staging_restore.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 03  Restore the newest full backup plus logs to staging.  Host: kr-bio-stg01   ~8 h unattended
# Doubles as the restore test. Overwrites /pgdata on STAGING ONLY.
#   Fri 13 Nov 14:00   ./03_staging_restore.sh 20261101-070004F
#   Mon 23 Nov 20:00   ./03_staging_restore.sh <name of the 22 Nov backup>     (for step 28)
. "$(dirname "$0")/common.sh"
[ "$HOST" = "kr-bio-stg01" ] || die "staging only. You are on $HOST"
need_tmux
SET="${1:?name of the full backup to restore}"
df -h /pgdata
confirm OVERWRITE "Everything in /pgdata/14/data on $HOST will be replaced."
systemctl stop postgresql-14 || true
T0=$(date +%s)
# archive-mode=off matters: without it staging would write its own logs into the production backup area
sudo -u postgres pgbackrest --stanza=pfg --delta --archive-mode=off --type=default --set="$SET" restore
R=$(date +%s); say "files back after $(( (R-T0)/60 )) min; replaying logs"
timeout 43200 systemctl start postgresql-14 || true
until [ "$(sudo -u postgres psql -XAtc 'SELECT pg_is_in_recovery()' 2>/dev/null)" = "f" ]; do sleep 60; done
say "open for use after $(( ($(date +%s)-T0)/60 )) min in all. Promised recovery time is 720 min"
q "SELECT 'archive_mode='||current_setting('archive_mode')||'  newest call '||max(call_id) FROM geno.geno_call WHERE load_year=2026"
[ "$(q 'SHOW archive_mode')" = "off" ] || die "archive_mode is not off on staging: stop PostgreSQL here at once"
ok "restore test passed; write the minutes into the runbook"
```

## commands/04\_stop\_writers.sh

[Open the file](output/commands/04_stop_writers.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 04  Stop the loader and the recaller, prove nothing is in flight.   Host: kr-bio-db02   ~10 min
# Used again in steps 18 and 19. If ssh from here is refused, log in to app09 and app10 and run the same systemctl line.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
if [ "${REHEARSAL:-0}" != 1 ]; then
  say "Batches still loading (must be none)"
  n=$(q "SELECT count(*) FROM pg_stat_activity WHERE application_name LIKE 'krslims-loader%' AND backend_xid IS NOT NULL")
  [ "$n" = 0 ] || die "the loader is in the middle of a batch (up to 3 h each). Let it finish, then run this again"
  ssh kr-bio-app09 sudo systemctl stop krslims-loader
  ssh kr-bio-app10 sudo systemctl stop gq-recaller
fi
for i in $(seq 1 30); do n=$(writers); [ "$n" = 0 ] && break; say "$n writing sessions still open"; sleep "${NAP:-10}"; done
[ "$n" = 0 ] || die "writing sessions still open after 5 min: call Natalie. Do not kill them"
ok "loader and recaller stopped, nothing in flight"
```

## commands/05\_stuck\_transactions.sh

[Open the file](output/commands/05_stuck_transactions.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 05  Finish the April batch, discard the cancelled September batch.   Host: kr-bio-db02   ~10 min
#   krslims:260417:03  batch 26-0417-03 (42227): LIMS logged COMMIT, 18 Apr 00:37:49 UTC  ->  COMMIT PREPARED
#   krslims:260903:02  batch 26-0903-02 (42708): LIMS logged ROLLBACK, 3 Sep 21:33:06 UTC ->  ROLLBACK PREPARED
# NEVER swap these two. Rolling back the April one destroys 921,600 genotype calls.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
APR=krslims:260417:03; SEP=krslims:260903:02
rows() { q "SELECT count(*) FROM geno.geno_call WHERE load_year=2026 AND batch_id=$1"; }
has()  { q "SELECT count(*) FROM pg_prepared_xacts WHERE gid='$1' AND database='pfg_geno' AND owner='krslims_loader'"; }

db -c "SELECT transaction, gid, prepared, owner, database FROM pg_prepared_xacts ORDER BY prepared"
[ "$(q "SELECT count(*) FROM pg_prepared_xacts WHERE gid NOT IN ('$APR','$SEP')")" = 0 ] || die "there is a third one. It may be tonight's load. Call Natalie"

if [ "$(has $APR)" = 1 ]; then
  [ "$(rows 42227)" = 0 ] || die "batch 42227 already has visible rows: call Aisha"
  confirm COMMIT "Natalie has read you the LIMS log line 'DECISION gid=$APR outcome=COMMIT'?"
  db -c "COMMIT PREPARED '$APR'"
fi
n=$(rows 42227); [ "$n" = "${APR_ROWS:-921600}" ] || die "batch 42227 has $n rows, expected ${APR_ROWS:-921600}: call Aisha and Natalie"
ok "April batch is in: $n calls"

if [ "$(has $SEP)" = 1 ]; then
  confirm ROLLBACK "Natalie has read you the LIMS log line 'DECISION gid=$SEP outcome=ROLLBACK'?"
  db -c "ROLLBACK PREPARED '$SEP'"
fi
[ "$(rows 42708)" = 0 ] || die "batch 42708 has rows and should have none: call Natalie"
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "a stuck transaction is still listed"
ok "September batch discarded (its re-punch 26-0904-04R was loaded on 4 Sep). Nothing is stuck"
```

## commands/06\_old\_session\_and\_mirror.sh

[Open the file](output/commands/06_old_session_and_mirror.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 06  End the abandoned analyst session, remove the retired Ames mirror.   Host: kr-bio-db02   ~15 min
# Frees about 400 GiB on /pgdata.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
say "Analyst sessions left open inside a transaction for more than an hour"
db -c "SELECT pid, usename, client_addr, xact_start, state FROM pg_stat_activity WHERE usename='tbradley_ro' AND state LIKE 'idle in transaction%' AND xact_start < now()-interval '1 hour'"
db -c "SELECT pid, pg_terminate_backend(pid) AS ended FROM pg_stat_activity WHERE usename='tbradley_ro' AND state LIKE 'idle in transaction%' AND xact_start < now()-interval '1 hour'"
db -c "ALTER ROLE tbradley_ro SET idle_in_transaction_session_timeout='30min'"

say "Replication slots"
db -c "SELECT slot_name, slot_type, active, wal_status, pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(),restart_lsn)) AS log_held FROM pg_replication_slots"
[ "$(q "SELECT count(*) FROM pg_replication_slots WHERE slot_name='db03_phys'")" = 1 ] || die "db03_phys is missing: call Aisha"
if [ "$(q "SELECT count(*) FROM pg_replication_slots WHERE slot_name='pfg_ames_mirror'")" = 1 ]; then
  [ "$(q "SELECT active FROM pg_replication_slots WHERE slot_name='pfg_ames_mirror'")" = f ] || die "the Ames mirror slot is ACTIVE. Somebody is using it: call Aisha"
  confirm DROP "Remove slot pfg_ames_mirror? (NOT db03_phys, which feeds the breeders' server)"
  q "SELECT pg_drop_replication_slot('pfg_ames_mirror')"
fi
ok "mirror slot gone"
for p in $(q "SELECT quote_ident(pubname) FROM pg_publication"); do
  confirm DROP "Publication $p was for the mirror. Remove it?"; db -c "DROP PUBLICATION $p"
done
[ "$(q "SELECT count(*) FROM pg_replication_slots")" = 1 ] || die "unexpected slots left: call Aisha"
q "ALTER SYSTEM SET max_slot_wal_keep_size='200GB'"; q "SELECT pg_reload_conf()"

say "Releasing the disk space (two checkpoints)"
db -c CHECKPOINT; sleep "${NAP:-20}"; q "SELECT pg_switch_wal()" >/dev/null; db -c CHECKPOINT
say "Log on disk: $(q "SELECT pg_size_pretty(sum(size)) FROM pg_ls_waldir()") (was 421 GB)"; df -h /pgdata
```

## commands/07\_restart\_platewatch.sh

[Open the file](output/commands/07_restart_platewatch.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 07  Restart plate-watchd, then prove nothing old is left.   Host: kr-bio-db02   ~10 min
# MUST come after 05 and 06. Restarted earlier, its new scratch table is born as old as the April transaction
# and blocks the repair all over again.  Also run every Sunday (step 27).
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "a stuck transaction is still there: step 05 (or a load in progress) comes first"
# automatic cleanup workers started before step 05 still carry the old limit; they restart by themselves
q "SELECT count(pg_cancel_backend(pid)) FROM pg_stat_activity WHERE backend_type='autovacuum worker'" >/dev/null
if [ "${REHEARSAL:-0}" != 1 ]; then
  ssh kr-bio-app07 sudo systemctl restart plate-watchd; sleep "${NAP:-20}"
  ssh kr-bio-app07 systemctl is-active plate-watchd
fi
# everything must now be younger than 5 million; on 12 Nov the oldest was 2,059,537,713
LIMIT="${LIMIT:-5000000}"
for i in $(seq 1 "${TRIES:-12}"); do
  OLD=$(db -At -F' | ' -f "$HERE/holders.sql" | awk -F' [|] ' -v l="$LIMIT" '$3+0 > l')
  [ -z "$OLD" ] && break
  say "still old:"; echo "$OLD"; sleep "${NAP:-20}"
done
if [ -n "$OLD" ]; then
  echo "$OLD" | grep -q db03_phys && { say "db03_phys means a long report on db03. These are its open transactions:"; q3 "SELECT pid, usename, xact_start, state, left(query,80) FROM pg_stat_activity WHERE xact_start IS NOT NULL ORDER BY xact_start" || true; }
  die "something old is still holding. Do not start step 08. See 'If step 07 stops' in the runbook"
fi
db -f "$HERE/holders.sql"
ok "nothing old is holding: cleanup can work now"
```

## commands/08\_freeze.sh

[Open the file](output/commands/08_freeze.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 08  Take the database back from the shutdown limit (freeze).   Host: kr-bio-db02   ~35 min
# Fast pass over all databases. Index cleanup is left out on purpose: it is step 09.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
VB=$(command -v vacuumdb || echo /usr/pgsql-14/bin/vacuumdb)
say "Transaction numbers left before writes stop: $(xid_left)"
q "ALTER SYSTEM SET wal_compression=on"; q "SELECT pg_reload_conf()"   # keeps /backup from filling
# the automatic workers started with the old limits; let them go so they do not hold the tables
q "SELECT count(pg_cancel_backend(pid)) FROM pg_stat_activity WHERE backend_type='autovacuum worker'" >/dev/null
time sudo -u postgres env PGOPTIONS="-c statement_timeout=0 -c maintenance_work_mem=1GB" \
  "$VB" --all --freeze --no-index-cleanup --no-truncate --jobs=3
# template0 is closed to connections, so vacuumdb skips it. It counts towards the limit like the others.
q "ALTER DATABASE template0 ALLOW_CONNECTIONS true"
DB=template0 db -c "VACUUM FREEZE" || { q "ALTER DATABASE template0 ALLOW_CONNECTIONS false"; die "template0 failed"; }
q "ALTER DATABASE template0 ALLOW_CONNECTIONS false"
db -c "SELECT datname, age(datfrozenxid) AS age FROM pg_database ORDER BY 2 DESC"
A=$(q "SELECT max(age(datfrozenxid)) FROM pg_database")
[ "$A" -lt "${LIMIT:-50000000}" ] || { db -c "SELECT oid::regclass, relkind, age(relfrozenxid) FROM pg_class WHERE relfrozenxid<>'0' ORDER BY 3 DESC LIMIT 5"; die "oldest age is still $A, wanted under 50,000,000"; }
ok "shutdown risk removed. Numbers left: $(xid_left)"
say "Room on /backup, counting logs still to come: $(backup_room) GiB. Step 09 tonight needs 400 or more; with less, run it Sunday 15 Nov 08:00"
```

## commands/09\_cleanup.sh

[Open the file](output/commands/09_cleanup.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 09  Remove the dead rows so the report can trust its index again.   Host: kr-bio-db02   ~80 min
# Nobody is locked out while it runs. Safe to stop with Ctrl-C and run again.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
F=$(backup_room)
[ "$F" -ge "${MINFREE:-400}" ] || die "only $F GiB free on /backup, 400 needed. Run this step on Sunday 15 Nov at 08:00 instead, with MINFREE=250 ./09_cleanup.sh"
[ "$(q "SELECT max(age(relfrozenxid)) < 1000000000 FROM pg_class WHERE relkind='r' AND relfrozenxid<>'0'")" = t ] || die "step 08 has not worked: cleanup would be skipped"
PGX="-c maintenance_work_mem=1GB"
for t in geno_call_2026 geno_call_2025 geno_call_2024 geno_call_2023 sample plate batch geno_call_override; do
  say "$t"
  T=$(mktemp)
  db -c "VACUUM (INDEX_CLEANUP ON, TRUNCATE OFF, VERBOSE, ANALYZE) geno.$t" > "$T" 2>&1 || { tail -20 "$T"; die "cleanup of $t failed"; }
  grep -E 'index scans|tuples:|found .* removable|cannot be removed|not yet removable|failsafe' "$T" || true; rm -f "$T"
done
db -c "VACUUM (INDEX_CLEANUP ON, ANALYZE) ops.recall_queue"
db -c "SELECT relname, relpages, relallvisible, round(100.0*relallvisible/nullif(relpages,0),1) AS pct_clean FROM pg_class WHERE relname ~ '^geno_call_20..\$' AND relkind='r' ORDER BY 1"
P=$(q "SELECT coalesce(round(100.0*relallvisible/nullif(relpages,0)),100) FROM pg_class WHERE oid='geno.geno_call_2026'::regclass")
[ "$P" -ge 95 ] || die "only $P% of geno_call_2026 is clean, wanted 95 or more. Run step 07 again to find what is holding, then this step"
ok "$P% of geno_call_2026 is clean"
```

## commands/10\_check\_report.sh

[Open the file](output/commands/10_check_report.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 10  Time the breeders' family report on db03 and restart the loader and recaller.   Host: kr-bio-db02   ~15 min
# Same families and panel as the 19 March baseline (2.95 s) and the 12 November run (369.7 s).
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
say "Is db03 up to date?"
for i in $(seq 1 60); do
  L=$(q "SELECT coalesce(max(pg_wal_lsn_diff(pg_current_wal_lsn(),replay_lsn)),-1)::bigint FROM pg_stat_replication WHERE application_name='kr-bio-db03'")
  [ "$L" = -1 ] && die "db03 is not connected"; [ "$L" -lt 50000000 ] && break; say "$L bytes behind"; sleep "${NAP:-30}"
done
R=$(ssh kr-bio-db03 "sudo -u postgres psql -X -At -v ON_ERROR_STOP=1 -d pfg_geno" < "$HERE/report_test.sql"); echo "$R"
MS=$(grep -oP 'Execution Time: \K[0-9]+' <<<"$R" | tail -1); HF=$(grep -oP 'Heap Fetches: \K[0-9]+' <<<"$R" | tail -1)
say "report took $MS ms, heap fetches ${HF:-none} (12 Nov: 369702 ms, 1727904)"
[ "${1:-}" = --report-only ] || { ssh kr-bio-app09 sudo systemctl start krslims-loader; ssh kr-bio-app10 sudo systemctl start gq-recaller
  ssh kr-bio-app09 systemctl is-active krslims-loader; ssh kr-bio-app10 systemctl is-active gq-recaller; ok "loader and recaller started; loading begins 06:00"; }
[ "$MS" -lt 10000 ] || die "over the 10 s target. Loader and recaller are fine to leave running. See runbook step 10"
ok "report is inside the 10-second target"
```

## commands/11\_rehearse\_on\_staging.sh

[Open the file](output/commands/11_rehearse_on_staging.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 11  Rehearse the 21 November work on the restored copy.   Host: kr-bio-stg01 ONLY
#   Sat 14 Nov 08:00   ./11_rehearse_on_staging.sh build     ~14 h, unattended
#   Sun 15 Nov 09:00   ./11_rehearse_on_staging.sh switch    ~4 h, includes going back and forward again
# The TIMING lines are what goes to Omar and Stephanie on Monday 16 November.
. "$(dirname "$0")/common.sh"
[ "$HOST" = kr-bio-stg01 ] || die "staging only. You are on $HOST"; need_tmux
export REHEARSAL=1 BR_REPO=/pgdata; cd "$HERE"
run() { local t=$(date +%s); "$@"; say "TIMING $*: $(( ($(date +%s)-t)/60 )) min"; }
case "${1:-}" in
build)
  run ./05_stuck_transactions.sh <<<$'COMMIT\nROLLBACK'      # the restored copy has the same two stuck transactions
  run ./08_freeze.sh
  run ./21_minor_update.sh <<<RESTART
  run ./16_build_old_years.sh 2023 2024
  run ./16_build_old_years.sh 2025
  run ./18_build_2026.sh ;;
switch)
  run ./19_window_open.sh <<<HELD
  run ./20_bring_across_and_compare.sh
  run ./22_swap.sh <<<SWAP
  run ./23_after_swap.sh
  run ./22R_swap_back.sh <<<BACK
  run ./22_swap.sh <<<SWAP
  run ./23_after_swap.sh
  db -At -f "$HERE/report_test.sql"
  run ./24_drop_originals.sh <<<DROP ;;
*) die "say build or switch" ;;
esac
ok "$1 rehearsal complete. The times are in $LOG"
```

## commands/12\_settings\_and\_nightly.sh

[Open the file](output/commands/12_settings_and_nightly.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 12  Settings that stop this coming back, and the nightly cleanup.   Host: kr-bio-db02   ~5 min
# No restart needed.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
q "ALTER SYSTEM SET autovacuum_work_mem='1GB'"
q "ALTER SYSTEM SET autovacuum_vacuum_cost_limit=2000"
q "SELECT pg_reload_conf()"
# at the default 20 per cent, cleanup of this table would wait for about 200 million dead rows
q "ALTER TABLE geno.geno_call_2026 SET (autovacuum_vacuum_scale_factor=0.02, autovacuum_vacuum_insert_scale_factor=0.02, autovacuum_analyze_scale_factor=0.02)"
[ "$(date +%Z)" = HST ] || [ "${ANYTZ:-0}" = 1 ] || die "this host is not on Hawaii time: change 20:30 in this script to match, then run again with ANYTZ=1"
D=${INSTALL_DIR:-/srv/maint/pfg}; [ -x "$D/nightly_cleanup.sh" ] || die "$D/nightly_cleanup.sh not found: copy this folder to $D"
install -d -o postgres -g postgres /var/log/pfg_maint
echo "30 20 * * * postgres $D/nightly_cleanup.sh" > "${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}"
chmod 644 "${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}"; cat "${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}"
db -c "SELECT name, setting, unit FROM pg_settings WHERE name IN ('autovacuum_work_mem','autovacuum_vacuum_cost_limit','max_slot_wal_keep_size','wal_compression')"
ok "nightly cleanup runs at 20:30 from tonight"
```

## commands/13\_index\_check.sh

[Open the file](output/commands/13_index_check.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 13  Are the two indexes built "concurrently" on 14.2 complete?   Host: kr-bio-db02   ~1-2 h, read-only
# PostgreSQL 14.0-14.3 could leave rows out of an index built that way while rows were being changed (fixed in 14.4).
# Rebuilt 21 Feb and built 7 Mar with the loader and recaller running. The family report reads the second one.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
q "CREATE EXTENSION IF NOT EXISTS amcheck"
BAD=0; PGX="-c maintenance_work_mem=2GB"
for i in geno_call_2026_family_marker_ix geno_call_2026_sample_marker_key; do
  say "checking $i"
  if db -c "SELECT bt_index_check('geno.$i'::regclass, true)"; then ok "$i is complete"; else echo "*** DAMAGED: $i"; BAD=1; fi
done
# leftover of the cancelled 28 October rebuild: empty, unusable, and it slows loading down
if [ "$(q "SELECT count(*) FROM pg_index WHERE indexrelid=to_regclass('geno.geno_call_2026_sample_marker_key_ccnew') AND NOT indisvalid")" = 1 ]; then
  PGX="-c lock_timeout=5s" db -c "DROP INDEX geno.geno_call_2026_sample_marker_key_ccnew" || say "table busy: run this script again after 20:00"
fi
[ $BAD = 0 ] || die "an index is damaged. Tell Aisha tonight: step 13R is for Sunday 15 November"
ok "both complete: no rebuild needed. Step 13R is not used"
```

## commands/13R\_rebuild\_damaged\_index.sh

[Open the file](output/commands/13R_rebuild_damaged_index.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 13R  ONLY if step 13 said DAMAGED. Rebuild the index without stopping anyone.   Host: kr-bio-db02
# Needs 14.19 first (step 21 on db03, then db02): the fault is in 14.2 itself.
# Usage: ./13R_rebuild_damaged_index.sh geno_call_2026_family_marker_ix      ~30-60 min each
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
I="${1:?name of the damaged index}"
case "$I" in geno_call_2026_family_marker_ix|geno_call_2026_sample_marker_key) ;; *) die "not one of the two";; esac
[ "$(q 'SHOW server_version_num')" -ge 140004 ] || die "still on $(q 'SHOW server_version'). Never use CONCURRENTLY here before 14.19"
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "a load is in progress: it would wait for ever"
[ "$(free_gib /pgdata)" -ge 150 ] || die "needs 150 GiB free on /pgdata"
PGX="-c maintenance_work_mem=4GB -c max_parallel_maintenance_workers=4" db -c "REINDEX INDEX CONCURRENTLY geno.$I"
PGX="-c maintenance_work_mem=2GB" db -c "SELECT bt_index_check('geno.$I'::regclass, true)"
ok "$I rebuilt and complete"
```

## commands/14\_april\_calls\_file.sh

[Open the file](output/commands/14_april_calls_file.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 14  Send PFG the 921,600 calls from batch 26-0417-03 that never left.   Host: kr-bio-app07   ~10 min
# Same columns and order as the nightly file. Its own file name. Run as the account that owns the nightly export cron job.
# It does NOT write a 'pfg_delta' line in ops.export_state: that would send the nightly feed back to April.
. "$(dirname "$0")/common.sh"
need_host kr-bio-app07
export PGHOST=${PGHOST:-kr-bio-db02} PGDATABASE=pfg_geno PGUSER=pfg_export
OUT=${OUT:-/srv/feeds/pfg}; F=pfg_catchup_26-0417-03.csv.gz
[ -e "$OUT/$F" ] && die "$OUT/$F exists already"
confirm RECALLED "Natalie confirms the recaller has finished batch 42227?"
psql -Xq -v ON_ERROR_STOP=1 <<'SQL' | gzip -6 > "$OUT/$F.part"
COPY (
  SELECT c.call_id, p.barcode, s.well, s.row_tag, c.family_id, m.marker_name, c.gt, c.gq, c.called_at
    FROM geno.geno_call c
    JOIN geno.sample s USING (sample_id)
    JOIN geno.plate  p USING (plate_id)
    JOIN geno.marker m USING (marker_id)
   WHERE c.load_year = 2026 AND c.batch_id = 42227
   ORDER BY c.call_id
) TO STDOUT WITH (FORMAT csv, HEADER)
SQL
N=$(zcat "$OUT/$F.part" | tail -n +2 | wc -l)
[ "$N" = "${APR_ROWS:-921600}" ] || die "$N rows, expected ${APR_ROWS:-921600}. File left as $F.part, not delivered"
mv "$OUT/$F.part" "$OUT/$F"; ls -l "$OUT/$F"
ok "$N calls ready for the 01:00 pickup"
```

## commands/15\_backup\_check.sh

[Open the file](output/commands/15_backup_check.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 15  Did the full backup finish, and are logs flowing?   Host: kr-bio-db02   ~5 min
# Usage: ./15_backup_check.sh 20261115     Backup names are in UTC: Saturday 21:00 HST carries Sunday's date.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
WANT="${1:?date, e.g. 20261115}"
INFO="$(sudo -u postgres pgbackrest --stanza=pfg info)"; echo "$INFO"
LAST=$(grep -oP 'full backup: \K[0-9]{8}' <<<"$INFO" | tail -1)
[ "$LAST" -ge "$WANT" ] || die "newest full backup is $LAST, expected $WANT or later"
[ "$(grep -c 'full backup:' <<<"$INFO")" -ge 2 ] || die "fewer than two full backups on site"
n=$(q "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'"); [ "$n" -lt 50 ] || die "$n log files are waiting"
sudo -u postgres pgbackrest --stanza=pfg check
df -h /backup; ok "backup $LAST complete, logs flowing"
```

## commands/16\_build\_old\_years.sh

[Open the file](output/commands/16_build_old_years.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 16  Build 64-bit copies of earlier years beside the originals. Nobody is locked out.   Host: kr-bio-db02
#   Mon 16 Nov 20:15   ./16_build_old_years.sh 2023 2024     ~3 h
#   Tue 17 Nov 20:15   ./16_build_old_years.sh 2025          ~3 h 10
# Safe to stop and run again: it starts that year's copy from the beginning.
. "$(dirname "$0")/common.sh"; . "$HERE/convert_lib.sh"
need_host kr-bio-db02; need_tmux
[ $# -ge 1 ] || die "which year? e.g. 2023 2024"
for y in "$@"; do case "$y" in 2023|2024|2025) ;; *) die "this step is for 2023, 2024 and 2025";; esac; done
setup_log; for y in "$@"; do build_year "$y"; done
```

## commands/17\_full\_backup.sh

[Open the file](output/commands/17_full_backup.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 17  Extra full backup.   Host: kr-bio-db02   Thu 19 Nov 20:15, ~7 h 45   (step 25 calls this too)
# When it completes, the older of the two kept backups and its logs are removed automatically.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
F=$(backup_room); [ "$F" -ge "${MINFREE:-300}" ] || die "only $F GiB free on /backup, ${MINFREE:-300} needed"
time sudo -u postgres pgbackrest --stanza=pfg --type=full backup
sudo -u postgres pgbackrest --stanza=pfg info; df -h /backup
```

## commands/18\_build\_2026.sh

[Open the file](output/commands/18_build_2026.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 18  Build the 64-bit copy of 2026.   Host: kr-bio-db02   Fri 20 Nov 20:15, ~7 h
# Nothing has to be stopped. If a batch is still loading, the script waits for the gap after it, up to 4 h.
. "$(dirname "$0")/common.sh"; . "$HERE/convert_lib.sh"
need_host kr-bio-db02; need_tmux
for y in 2023 2024 2025; do [ "$(q "SELECT count(*) FROM pg_class WHERE oid=to_regclass('geno.geno_call_${y}_new') AND reltuples>=0")" = 1 ] || die "copy of $y is missing: step 16 first"; done
setup_log
build_year 2026
```

## commands/19\_window\_open.sh

[Open the file](output/commands/19_window_open.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 19  Window opens: last checks before anything is stopped.   Host: kr-bio-db02   Sat 21 Nov 18:00, ~10 min
# Then run 04_stop_writers.sh. Also holds the 20:30 nightly cleanup, which would block the switch.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(q "SELECT count(*) FROM pg_class WHERE relname ~ '^geno_call_202[3-6]_new\$'")" = 4 ] || die "the four copies are not all there"
[ "$(q "SELECT count(*) FROM pg_index i JOIN pg_class c ON c.oid=i.indrelid WHERE c.relname ~ '^geno_call_202[3-6]_new\$' AND i.indisvalid")" = 17 ] || die "an index is missing on a copy"
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "a load is in progress or stuck"
[ "$(q "SELECT count(*) FROM pg_stat_replication WHERE application_name='kr-bio-db03' AND state='streaming'")" = 1 ] || [ "${REHEARSAL:-0}" = 1 ] || die "db03 is not following"
say "Changes waiting to be brought across"; db -c "SELECT load_year, count(*) FROM ops.call_change_log GROUP BY 1 ORDER BY 1"
df -h /pgdata /backup
C=${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}; [ -f "$C" ] && mv "$C" "$HERE/pfg_nightly_cleanup.held" && say "nightly cleanup held until step 24"
grep -rn pgbackrest /etc/cron.d /etc/crontab /var/spool/cron 2>/dev/null || true
confirm HELD "Tonight's 21:00 backup is commented out in the schedule above?"
ok "ready: run 04_stop_writers.sh"
```

## commands/20\_bring\_across\_and\_compare.sh

[Open the file](output/commands/20_bring_across_and_compare.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 20  Bring Saturday's changes across, then compare every row of all four years.   Host: kr-bio-db02   ~75 min
. "$(dirname "$0")/common.sh"; . "$HERE/convert_lib.sh"
need_host kr-bio-db02; need_tmux
[ "$(writers)" = 0 ] || die "loader or recaller still writing: step 04 first"
for y in 2023 2024 2025 2026; do sync_year $y; done
[ "$(q 'SELECT count(*) FROM ops.call_change_log')" = 0 ] || die "changes still arriving: something is writing"
q "DELETE FROM ops.call_compare"
for y in 2023 2024 2025 2026; do compare_year $y; done
# the few pages touched just now need tidying before readers arrive
for y in 2023 2024 2025 2026; do db -qc "VACUUM (INDEX_CLEANUP ON, ANALYZE) geno.geno_call_${y}_new"; done
ok "all four copies are identical to the originals"
```

## commands/21\_minor\_update.sh

[Open the file](output/commands/21_minor_update.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 21  PostgreSQL 14.2 to 14.19. Run on kr-bio-db03 FIRST, check it, then on kr-bio-db02.   ~10 min each, ~3 min down
. "$(dirname "$0")/common.sh"
case "$HOST" in kr-bio-db03|kr-bio-db02|kr-bio-stg01) ;; *) die "not a database host";; esac
need_tmux
v() { sudo -u postgres psql -XAtc 'SHOW server_version'; }
[ "$(v)" = 14.19 ] && { ok "$HOST is already on 14.19"; exit 0; }
[ "$HOST" != kr-bio-db02 ] || [ "$(q3 'SHOW server_version')" = 14.19 ] || die "db03 goes first"
PK="postgresql14-server-14.19* postgresql14-contrib-14.19*"
set -f; dnf -y install --downloadonly $PK
# the mirror does not carry 14.2, so keep the programs we have: this is the way back
tar czf /var/tmp/pgsql-14.2-$HOST.tgz -C /usr pgsql-14; ls -l /var/tmp/pgsql-14.2-$HOST.tgz
confirm RESTART "PostgreSQL on $HOST will be down for about 3 minutes."
T0=$(date +%s)
sudo -u postgres psql -Xqc CHECKPOINT
systemctl stop postgresql-14; dnf -y install $PK; systemctl start postgresql-14
for i in $(seq 1 60); do [ "$(v 2>/dev/null)" = 14.19 ] && break; sleep 5; done
[ "$(v)" = 14.19 ] || die "not up on 14.19 after 5 min. Way back: see runbook step 21"
say "down for $(( $(date +%s)-T0 )) seconds"
[ "$HOST" = kr-bio-db03 ] && sudo -u postgres psql -Xc "SELECT status, sender_host, latest_end_time FROM pg_stat_wal_receiver"
[ "$HOST" = kr-bio-db02 ] && { sleep 20; db -c "SELECT application_name, state, replay_lag FROM pg_stat_replication"; ssh kr-bio-app07 sudo systemctl restart plate-watchd; }
ok "$HOST is on 14.19"
```

## commands/22\_swap.sh

[Open the file](output/commands/22_swap.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 22  Put the 64-bit tables in place. One transaction: all of it happens or none of it.   Host: kr-bio-db02   ~5 min
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(writers)" = 0 ] || die "loader or recaller still writing: step 04 first"
[ "$(q "SELECT count(DISTINCT load_year) FROM ops.call_compare WHERE same AND checked_at > now()-interval '12 hours'")" = 4 ] || die "the comparison (step 20) has not passed for all four years tonight"
if [ "${REHEARSAL:-0}" != 1 ]; then
  # a long read on db03 would make the breeders' app wait behind the switch, for up to 30 minutes
  W="backend_type='client backend' AND pid<>pg_backend_pid() AND xact_start < now()-interval '2 minutes'"
  L=$(q3 "SELECT pid, usename, xact_start, left(query,60) FROM pg_stat_activity WHERE $W")
  if [ -n "$L" ]; then echo "$L"; confirm END "End these long reads on db03? (clause 6.1 allows it; tell the analyst afterwards)"; q3 "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE $W"; fi
fi
confirm SWAP "Stephanie has said go?"
for i in $(seq 1 20); do
  T=$(mktemp)
  if PGX="-c lock_timeout=10s" db -q -f "$HERE/22_swap.sql" > "$T" 2>&1; then
    db -c "SELECT attrelid::regclass AS table, format_type(atttypid,atttypmod) AS call_id_type FROM pg_attribute WHERE attname='call_id' AND attrelid IN (SELECT inhrelid FROM pg_inherits WHERE inhparent='geno.geno_call'::regclass UNION SELECT 'geno.geno_call'::regclass UNION SELECT 'geno.geno_call_override'::regclass) ORDER BY 1"
    ok "swapped. The originals are kept as geno_call_YYYY_old until step 24"; exit 0
  fi
  cat "$T"; grep -q 'lock timeout' "$T" || die "nothing has changed, and trying again will not help: read the line above"
  say "a reader had the table; nothing changed; trying again in 15 s"; sleep "${NAP:-15}"
done
die "could not get the table for 20 tries. Nothing has changed"
```

## commands/22\_swap.sql

[Open the file](output/commands/22_swap.sql) · SQL code, 2 KB

```
-- 22_swap.sql - run by 22_swap.sh. The parent table, its rights, its view and its number sequence all stay as they are.
BEGIN;
LOCK TABLE geno.geno_call, geno.geno_call_2023, geno.geno_call_2024, geno.geno_call_2025, geno.geno_call_2026 IN ACCESS EXCLUSIVE MODE;
DO $$
DECLARE y int; s text; BEGIN
  IF EXISTS (SELECT 1 FROM ops.call_change_log) THEN RAISE EXCEPTION 'calls changed since the comparison: run step 20 again'; END IF;
  IF EXISTS (SELECT 1 FROM pg_prepared_xacts) THEN RAISE EXCEPTION 'a load is half finished'; END IF;
  IF EXISTS (SELECT 1 FROM geno.geno_call_2027) THEN RAISE EXCEPTION 'geno_call_2027 was expected to be empty'; END IF;
  FOREACH y IN ARRAY ARRAY[2023,2024,2025,2026] LOOP
    EXECUTE format('DROP TRIGGER IF EXISTS note_call_change ON geno.geno_call_%s', y);
    EXECUTE format('ALTER TABLE geno.geno_call DETACH PARTITION geno.geno_call_%s', y);
  END LOOP;
  ALTER TABLE geno.geno_call          ALTER COLUMN call_id      TYPE bigint;  -- only the empty 2027 table is attached now
  ALTER TABLE geno.geno_call_override ALTER COLUMN call_id      TYPE bigint;
  ALTER TABLE ops.export_state        ALTER COLUMN last_call_id TYPE bigint;
  FOREACH y IN ARRAY ARRAY[2023,2024,2025,2026] LOOP
    EXECUTE format('ALTER TABLE geno.geno_call_%s RENAME TO geno_call_%s_old', y, y);
    EXECUTE format('ALTER TABLE geno.geno_call_%s_new RENAME TO geno_call_%s', y, y);
    FOREACH s IN ARRAY ARRAY['pkey','sample_marker_key','family_marker_ix','batch_ix','called_at_brin'] LOOP
      CONTINUE WHEN s='called_at_brin' AND y<>2026;
      EXECUTE format('ALTER INDEX geno.geno_call_%s_%s RENAME TO geno_call_%s_old_%s', y, s, y, s);
      EXECUTE format('ALTER INDEX geno.geno_call_%s_new_%s RENAME TO geno_call_%s_%s', y, s, y, s);
    END LOOP;
    EXECUTE format('ALTER TABLE geno.geno_call ATTACH PARTITION geno.geno_call_%s FOR VALUES IN (%s)', y, y);
  END LOOP;
END $$;
COMMIT;
```

## commands/22R\_swap\_back.sh

[Open the file](output/commands/22R_swap_back.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 22R  ONLY if step 23 fails: put the original tables back.   Host: kr-bio-db02   ~25 min: the old tables are re-read as they go back
# Works until the loader or recaller is started again. After that the originals are out of date: do not use it.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(writers)" = 0 ] || die "loader or recaller is running"
A=$(q "SELECT count(*) FROM pg_class WHERE relname='geno_call_2026_old'"); [ "$A" = 1 ] || die "there is nothing to put back"
N=$(q "SELECT (SELECT max(call_id) FROM geno.geno_call_2026) = (SELECT max(call_id) FROM geno.geno_call_2026_old)"); [ "$N" = t ] || die "calls have been loaded since the swap. Do not go back: call Aisha"
confirm BACK "Put the original 32-bit tables back?"
PGX="-c lock_timeout=10s" db -q -f "$HERE/22R_swap_back.sql"
ok "originals are back in place. The new copies are kept as geno_call_YYYY_new"
```

## commands/22R\_swap\_back.sql

[Open the file](output/commands/22R_swap_back.sql) · SQL code, 1 KB

```
-- 22R_swap_back.sql - run by 22R_swap_back.sh
BEGIN;
LOCK TABLE geno.geno_call IN ACCESS EXCLUSIVE MODE;
DO $$
DECLARE y int; s text; BEGIN
  FOREACH y IN ARRAY ARRAY[2023,2024,2025,2026] LOOP
    EXECUTE format('ALTER TABLE geno.geno_call DETACH PARTITION geno.geno_call_%s', y);
  END LOOP;
  ALTER TABLE geno.geno_call          ALTER COLUMN call_id      TYPE integer;
  ALTER TABLE geno.geno_call_override ALTER COLUMN call_id      TYPE integer;
  ALTER TABLE ops.export_state        ALTER COLUMN last_call_id TYPE integer;
  FOREACH y IN ARRAY ARRAY[2023,2024,2025,2026] LOOP
    EXECUTE format('ALTER TABLE geno.geno_call_%s RENAME TO geno_call_%s_new', y, y);
    EXECUTE format('ALTER TABLE geno.geno_call_%s_old RENAME TO geno_call_%s', y, y);
    FOREACH s IN ARRAY ARRAY['pkey','sample_marker_key','family_marker_ix','batch_ix','called_at_brin'] LOOP
      CONTINUE WHEN s='called_at_brin' AND y<>2026;
      EXECUTE format('ALTER INDEX geno.geno_call_%s_%s RENAME TO geno_call_%s_new_%s', y, s, y, s);
      EXECUTE format('ALTER INDEX geno.geno_call_%s_old_%s RENAME TO geno_call_%s_%s', y, s, y, s);
    END LOOP;
    EXECUTE format('ALTER TABLE geno.geno_call ATTACH PARTITION geno.geno_call_%s FOR VALUES IN (%s)', y, y);
    EXECUTE format('CREATE TRIGGER note_call_change AFTER INSERT OR UPDATE OR DELETE ON geno.geno_call_%s FOR EACH ROW EXECUTE FUNCTION ops.note_call_change()', y);
  END LOOP;
END $$;
COMMIT;
```

## commands/23\_after\_swap.sh

[Open the file](output/commands/23_after_swap.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 23  Prove the new tables work.   Host: kr-bio-db02   ~15 min. Leaves the loader and recaller stopped.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
say "Calls by year"; db -c "SELECT load_year, n AS compared_rows, checked_at FROM ops.call_compare ORDER BY 1"
say "A call number above the old limit is accepted (written, read, then undone)"
R=$(db -Atq <<'SQL'
BEGIN;
INSERT INTO geno.geno_call (call_id,sample_id,marker_id,family_id,batch_id,gt,gq,dp,load_year) VALUES (2147483648,-1,-1,-1,-1,0,0,0,2026);
SET LOCAL ROLE recaller;
UPDATE geno.geno_call SET gt=1, gq=9 WHERE call_id=2147483648 AND load_year=2026;
RESET ROLE;
SELECT call_id, gt FROM geno.geno_call WHERE call_id=2147483648 AND load_year=2026;
ROLLBACK;
SQL
); [ "$R" = "2147483648|1" ] || die "got '$R'"; ok "accepted"
say "The nightly file's own two queries, as its own account"
q "SET ROLE pfg_export; SELECT 'last sent '||last_call_id FROM ops.export_state WHERE feed='pfg_delta' ORDER BY run_at DESC LIMIT 1"
q "SET ROLE pfg_export; SELECT 'highest now '||max(call_id) FROM geno.geno_call WHERE load_year >= 2026"
q "SET ROLE pfg_select; SELECT 'app view answers: '||count(*) FROM (SELECT 1 FROM geno.v_family_call LIMIT 5) x"
[ "${REHEARSAL:-0}" = 1 ] || "$HERE/10_check_report.sh" --report-only
ok "new tables work. Keep loader and recaller STOPPED until step 24 is decided on Sunday"
```

## commands/24\_drop\_originals.sh

[Open the file](output/commands/24_drop_originals.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 24  Remove the old copies of the tables. No way back to them after this.   Host: kr-bio-db02   Sun 22 Nov 11:00, ~5 min
# Every call stays, in the new tables. Only the second copy goes.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(q "SELECT count(*) FROM pg_attribute WHERE attname='call_id' AND atttypid='bigint'::regtype AND attrelid IN (SELECT inhrelid FROM pg_inherits WHERE inhparent='geno.geno_call'::regclass)")" = 5 ] || die "the new tables are not all in place"
[ "$(q "SELECT count(*) FROM pg_inherits WHERE inhrelid::regclass::text LIKE '%\_old'")" = 0 ] || die "an old table is still in use"
db -c "SELECT relname, pg_size_pretty(pg_total_relation_size(oid)) FROM pg_class WHERE relname ~ '^geno_call_202[3-6]_old\$' ORDER BY 1"
confirm DROP "Stephanie has approved removing these four?"
db -q <<'SQL'
BEGIN;
SET LOCAL lock_timeout='10s';
DROP TABLE geno.geno_call_2023_old, geno.geno_call_2024_old, geno.geno_call_2025_old, geno.geno_call_2026_old;
ALTER TABLE geno.geno_call_2023 DROP CONSTRAINT geno_call_2023_new_year;
ALTER TABLE geno.geno_call_2024 DROP CONSTRAINT geno_call_2024_new_year;
ALTER TABLE geno.geno_call_2025 DROP CONSTRAINT geno_call_2025_new_year;
ALTER TABLE geno.geno_call_2026 DROP CONSTRAINT geno_call_2026_new_year;
DROP TABLE ops.call_change_log; DROP TABLE ops.call_compare; DROP FUNCTION ops.note_call_change();
COMMIT;
SQL
[ -f "$HERE/pfg_nightly_cleanup.held" ] && mv "$HERE/pfg_nightly_cleanup.held" "${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}" && say "nightly cleanup is back in the schedule"
db -c CHECKPOINT; df -h /pgdata
[ "$(q "SELECT pg_get_serial_sequence('geno.geno_call','call_id')")" = geno.geno_call_call_id_seq ] || die "the number sequence is gone: call Aisha before loading starts"
[ "$(q "SELECT count(*) FROM geno.geno_call WHERE load_year=2026 AND batch_id=42227")" = "${APR_ROWS:-921600}" ] || die "April batch is not complete: call Aisha"
ok "done. Put the Saturday backup back in the schedule, run 25_full_backup.sh, then 10_check_report.sh to start the loader and recaller"
```

## commands/25\_full\_backup.sh

[Open the file](output/commands/25_full_backup.sh) · shell script, 1 KB

```
#!/bin/bash
# STEP 25  Full backup of the new tables.   Host: kr-bio-db02   Sun 22 Nov 11:30, ~5 h 20
MINFREE=220 exec "$(dirname "$0")/17_full_backup.sh"
```

## commands/26\_daily\_check.sh

[Open the file](output/commands/26_daily_check.sh) · shell script, 3 KB

```
#!/bin/bash
# STEP 26  Daily check, 05:30 HST, from Sat 14 Nov to Fri 18 Dec. Read-only.   Host: kr-bio-db02   ~2 min
# Every line must say ok. Exit code is the number of lines that do not.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
BAD=0
t() { # name value limit (value must be at or below the limit; with a 4th word 'min', at or above)
  local r=ok; if [ "${4:-max}" = min ]; then [ "$2" -ge "$3" ] || r=ALARM; else [ "$2" -le "$3" ] || r=ALARM; fi
  [ $r = ok ] || BAD=$((BAD+1)); printf '%-6s %-52s %15s   (%s %s)\n' "$r" "$1" "$2" "$([ "${4:-max}" = min ] && echo 'at least' || echo 'at most')" "$3"; }
t "oldest database age"                      "$(q 'SELECT max(age(datfrozenxid)) FROM pg_database')" 400000000
if [ "$(q "SELECT atttypid='int4'::regtype FROM pg_attribute WHERE attrelid='geno.geno_call'::regclass AND attname='call_id'")" = t ]; then
t "call numbers left before the 32-bit limit" "$(q 'SELECT 2147483647-last_value FROM geno.geno_call_call_id_seq')" 40000000 min; fi
t "stuck transactions older than 4 h"        "$(q "SELECT count(*) FROM pg_prepared_xacts WHERE prepared < now()-interval '4 hours'")" 0
t "replication slots"                        "$(q 'SELECT count(*) FROM pg_replication_slots')" 1
t "sessions idle in a transaction over 1 h"  "$(q "SELECT count(*) FROM pg_stat_activity WHERE state LIKE 'idle in transaction%' AND xact_start<now()-interval '1 hour'")" 0
t "scratch tables, oldest age"               "$(q "SELECT coalesce(max(age(relfrozenxid)),0) FROM pg_class WHERE relpersistence='t' AND relkind='r'")" 400000000
t "log files waiting for the archive"        "$(q "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'")" 100
t "db03 behind, bytes"                       "$(q "SELECT coalesce(max(pg_wal_lsn_diff(pg_current_wal_lsn(),replay_lsn))::bigint,999999999999) FROM pg_stat_replication WHERE application_name='kr-bio-db03'")" 1000000000
t "/pgdata free, GiB"                        "$(free_gib /pgdata)" 60 min
t "/backup free, GiB"                        "$(free_gib /backup)" 80 min
t "hours since the newest full backup"       "$(( ( $(date +%s) - $(date -ud "$(sudo -u postgres pgbackrest --stanza=pfg info | grep -oP 'full backup: \K[0-9]{8}' | tail -1)" +%s) ) / 3600 ))" 216
t "hours since 2026 calls were last cleaned" "$(q "SELECT coalesce(extract(epoch FROM now()-greatest(last_vacuum,last_autovacuum))::int/3600,9999) FROM pg_stat_user_tables WHERE relid='geno.geno_call_2026'::regclass")" 30
R=$(ssh kr-bio-db03 "sudo -u postgres psql -X -At -v ON_ERROR_STOP=1 -d pfg_geno" < "$HERE/report_test.sql") || R=""
t "family report on db03, ms"                "$(grep -oP 'Execution Time: \K[0-9]+' <<<"$R" | tail -1 || echo 999999)" 10000
q "SELECT 'sent last night: '||file_name||', '||rows_sent||' calls' FROM ops.export_state WHERE feed='pfg_delta' ORDER BY run_at DESC LIMIT 1"
[ $BAD = 0 ] && ok "all clear" || { say "$BAD alarm(s): see runbook step 26"; exit $BAD; }
```

## commands/28\_pg17\_rehearsal.sh

[Open the file](output/commands/28_pg17_rehearsal.sh) · shell script, 2 KB

```
#!/bin/bash
# STEP 28  Rehearse PostgreSQL 17 on a full restored copy, including the way back.   Host: kr-bio-stg01 ONLY
# Run after a fresh 03_staging_restore.sh and 21_minor_update.sh on staging. Prints the timings clause 3.2 asks for.
. "$(dirname "$0")/common.sh"
[ "$HOST" = kr-bio-stg01 ] || die "staging only"; need_tmux
O=/pgdata/14/data; B=/pgdata/14/data_wayback; N=/pgdata/17/data
lap() { say "TIMING $1: $(( ($(date +%s)-T)/60 )) min"; T=$(date +%s); }
pgu() { sudo -u postgres "$@"; }
[ "$(q 'SHOW server_version')" = 14.19 ] || die "staging must be on 14.19 first"
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "stuck transactions block an upgrade"
[ "$(q "SELECT count(*) FROM pg_replication_slots")" = 0 ] || die "slots block an upgrade"
E=$(q "SELECT extname FROM pg_extension WHERE extname NOT IN ('plpgsql','pg_stat_statements','amcheck')"); [ -z "$E" ] || die "unexpected extension: $E"
L=$(q "SELECT datcollate FROM pg_database WHERE datname='template0'"); ENC=$(q "SELECT pg_encoding_to_char(encoding) FROM pg_database WHERE datname='template0'")
set -f; dnf -y install postgresql17-server-17.6* postgresql17-contrib-17.6*; set +f
T=$(date +%s); systemctl stop postgresql-14
[ "$(free_gib /pgdata)" -gt "$(du -sBG $O | tr -dc '0-9\n' | head -1)" ] || die "not enough room for the way-back copy"
pgu cp -a $O $B; lap "copy kept for the way back (on the night, db03 is this copy)"
pgu mkdir -p $N; pgu /usr/pgsql-17/bin/initdb -D $N --data-checksums --locale="$L" -E "$ENC"
pgu cp $O/pg_hba.conf $N/pg_hba.conf
UP=(/usr/pgsql-17/bin/pg_upgrade -b /usr/pgsql-14/bin -B /usr/pgsql-17/bin -d $O -D $N --link -j 8 -O "-c shared_preload_libraries=pg_stat_statements")
cd /var/tmp; pgu "${UP[@]}" --check; lap "check"
pgu "${UP[@]}"; lap "upgrade"
echo "shared_preload_libraries='pg_stat_statements'
shared_buffers=32GB" | pgu tee -a $N/postgresql.conf >/dev/null
systemctl start postgresql-17
pgu /usr/pgsql-17/bin/vacuumdb --all --analyze-in-stages --jobs=8; lap "statistics"
pgu /usr/pgsql-17/bin/psql -X -d pfg_geno -f "$HERE/report_test.sql"
confirm COMPARED "The ten PFG reports have been run here and saved?"
T=$(date +%s); systemctl stop postgresql-17; pgu rm -rf $O; pgu mv $B $O; systemctl start postgresql-14
q "SELECT 'way back works: '||version()"; lap "way back"
```

## commands/common.sh

[Open the file](output/commands/common.sh) · shell script, 2 KB

```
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
```

## commands/convert\_lib.sh

[Open the file](output/commands/convert_lib.sh) · shell script, 5 KB

```
# convert_lib.sh - used by steps 16, 18, 20, 22 and 24. Not run on its own.
# New copies of the yearly tables, geno_call_YYYY_new, carry a 64-bit call_id. While a copy exists, a trigger on the
# original notes the number of every call that is added or changed, and sync_year brings those across.
COLS="sample_id, marker_id, family_id, batch_id, gt, gq, dp, load_year, called_at"
setup_log() { db -q <<'SQL'
SET client_min_messages=warning;
CREATE TABLE IF NOT EXISTS ops.call_change_log (load_year smallint NOT NULL, call_id integer NOT NULL);
CREATE TABLE IF NOT EXISTS ops.call_compare (load_year smallint NOT NULL, checked_at timestamptz NOT NULL DEFAULT now(), same boolean NOT NULL, n bigint NOT NULL);
CREATE OR REPLACE FUNCTION ops.note_call_change() RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
BEGIN
  IF TG_OP <> 'INSERT' THEN INSERT INTO ops.call_change_log VALUES (OLD.load_year, OLD.call_id); END IF;
  IF TG_OP = 'INSERT' OR (TG_OP = 'UPDATE' AND NEW.call_id <> OLD.call_id) THEN INSERT INTO ops.call_change_log VALUES (NEW.load_year, NEW.call_id); END IF;
  RETURN NULL;
END $$;
SQL
}
build_year() { # YEAR
  local Y=$1 N=geno_call_$1_new O=geno_call_$1 T0 i
  T0=$(date +%s)
  local NEED; NEED=$(q "SELECT (greatest(reltuples,0)*180*1.15/1073741824)::int + ${HEADROOM:-60} FROM pg_class WHERE oid='geno.$O'::regclass")
  [ "$(free_gib "${PGDATA_MNT:-/pgdata}")" -ge "$NEED" ] || die "$Y needs $NEED GiB free on /pgdata, there are $(free_gib "${PGDATA_MNT:-/pgdata}")"
  say "$Y: switching on the change log, then making the empty copy"
  for i in $(seq 1 "${TRIES:-2880}"); do
    if PGX="-c lock_timeout=3s" db -q 2>/dev/null <<SQL
BEGIN;
DROP TRIGGER IF EXISTS note_call_change ON geno.$O;
CREATE TRIGGER note_call_change AFTER INSERT OR UPDATE OR DELETE ON geno.$O FOR EACH ROW EXECUTE FUNCTION ops.note_call_change();
COMMIT;
SQL
    then break; fi
    [ $i = "${TRIES:-2880}" ] && die "geno.$O stayed busy for four hours"
    [ $((i % 12)) = 1 ] && say "$O is busy (a batch is loading); trying again every few seconds"; sleep 2
  done
  db -q <<SQL
DROP TABLE IF EXISTS geno.$N;
CREATE TABLE geno.$N (LIKE geno.$O INCLUDING DEFAULTS INCLUDING CONSTRAINTS INCLUDING STORAGE);
ALTER TABLE geno.$N ALTER call_id TYPE bigint;
ALTER TABLE geno.$N ADD CONSTRAINT ${N}_year CHECK (load_year IS NOT NULL AND load_year = '$Y'::smallint);
ALTER TABLE geno.$N OWNER TO geno_owner;
DELETE FROM ops.call_compare WHERE load_year=$Y;
SQL
  say "$Y: copying rows"
  # FREEZE writes the rows already clean, so the report is fast from the first minute
  PGX="-c synchronize_seqscans=off" db -qc "COPY (SELECT call_id::bigint, $COLS FROM geno.$O) TO STDOUT (FORMAT binary)" \
   | db -q -1 -c "TRUNCATE geno.$N" -c "COPY geno.$N (call_id, $COLS) FROM STDIN (FORMAT binary, FREEZE)"
  say "$Y: rows copied after $(( ($(date +%s)-T0)/60 )) min; building four indexes"
  PGX="-c maintenance_work_mem=${MWM:-4GB} -c max_parallel_maintenance_workers=4" db -q <<SQL
\timing on
ALTER TABLE geno.$N ADD CONSTRAINT ${N}_pkey PRIMARY KEY (call_id, load_year);
ALTER TABLE geno.$N ADD CONSTRAINT ${N}_sample_marker_key UNIQUE (sample_id, marker_id, load_year);
CREATE INDEX ${N}_family_marker_ix ON geno.$N (family_id, marker_id) INCLUDE (sample_id, gt, load_year);
CREATE INDEX ${N}_batch_ix ON geno.$N (batch_id);
SQL
  [ "$Y" = 2026 ] && db -q <<SQL
CREATE INDEX ${N}_called_at_brin ON geno.$N USING brin (called_at);
ALTER TABLE geno.$N SET (autovacuum_vacuum_scale_factor=0.02, autovacuum_vacuum_insert_scale_factor=0.02, autovacuum_analyze_scale_factor=0.02);
SQL
  db -q <<SQL
DO \$\$ DECLARE r record; BEGIN   -- same read rights as the original
  FOR r IN SELECT a.privilege_type p, CASE WHEN a.grantee=0 THEN 'PUBLIC' ELSE quote_ident(pg_get_userbyid(a.grantee)) END g
             FROM pg_class c, aclexplode(c.relacl) a WHERE c.oid='geno.$O'::regclass AND a.grantee<>c.relowner
  LOOP EXECUTE format('GRANT %s ON geno.$N TO %s', r.p, r.g); END LOOP; END \$\$;
ANALYZE geno.$N;
SQL
  ok "$Y copy built in $(( ($(date +%s)-T0)/60 )) min. /pgdata free: $(free_gib "${PGDATA_MNT:-/pgdata}") GiB"
}
sync_year() { # YEAR
  db -q <<SQL
BEGIN;
CREATE TEMP TABLE ids ON COMMIT DROP AS WITH d AS (DELETE FROM ops.call_change_log WHERE load_year=$1 RETURNING call_id) SELECT DISTINCT call_id FROM d;
ALTER TABLE ids ADD PRIMARY KEY (call_id); ANALYZE ids;
DELETE FROM geno.geno_call_$1_new n USING ids WHERE n.call_id=ids.call_id AND n.load_year=$1;
INSERT INTO geno.geno_call_$1_new (call_id, $COLS) SELECT o.call_id, $(sed 's/\([a-z_]*\)\(,\|$\)/o.\1\2/g;s/ o\.\([a-z]\)/ o.\1/g' <<<"$COLS") FROM geno.geno_call_$1 o JOIN ids USING (call_id) WHERE o.load_year=$1;
\echo     calls brought across for $1:
SELECT count(*) FROM ids;
COMMIT;
SQL
}
fingerprint() { # TABLE -> count and a fingerprint of every value in every row
  PGX="-c max_parallel_workers_per_gather=6 -c max_parallel_workers=12" q \
  "SELECT count(*)||':'||bit_xor(hash_record_extended(ROW(call_id::bigint,sample_id,marker_id,family_id,batch_id,gt,gq,dp,load_year,called_at),0)) FROM geno.$1"
}
compare_year() { # YEAR
  local a b t; t=$(mktemp); fingerprint geno_call_$1 > "$t" & local p=$!
  b=$(fingerprint geno_call_$1_new); wait $p; a=$(cat "$t"); rm -f "$t"
  say "$1  original $a"; say "$1  new copy $b"
  if [ "$a" = "$b" ]; then q "INSERT INTO ops.call_compare(load_year,same,n) VALUES ($1,true,${a%%:*})"; ok "$1 identical"
  else q "INSERT INTO ops.call_compare(load_year,same,n) VALUES ($1,false,${a%%:*})"; die "$1 differs: do not swap"; fi
}
```

## commands/holders.sql

[Open the file](output/commands/holders.sql) · SQL code, 1 KB

```
-- holders.sql - who or what is holding back cleanup. Read-only. Used by steps 01, 07 and 26.
SELECT * FROM (
  SELECT 'stuck transaction' AS kind, gid AS name, age(transaction) AS age, 'prepared '||prepared::text AS detail FROM pg_prepared_xacts
  UNION ALL
  SELECT 'replication slot', slot_name, greatest(age(xmin), age(catalog_xmin)), slot_type||', active='||active FROM pg_replication_slots WHERE xmin IS NOT NULL OR catalog_xmin IS NOT NULL
  UNION ALL
  SELECT 'session', coalesce(usename,'(system)')||' pid '||pid, age(backend_xmin), coalesce(state,'')||' since '||coalesce(xact_start::text,'-') FROM pg_stat_activity WHERE backend_xmin IS NOT NULL AND pid <> pg_backend_pid()
  UNION ALL
  SELECT 'scratch table', c.relname, age(c.relfrozenxid), 'in '||n.nspname FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE c.relpersistence='t' AND c.relkind='r'
) h ORDER BY age DESC NULLS LAST;
```

## commands/nightly\_cleanup.sh

[Open the file](output/commands/nightly_cleanup.sh) · shell script, 1 KB

```
#!/bin/bash
# Nightly cleanup of this year's calls, 20:30 HST, as postgres, from /etc/cron.d (installed by step 12). ~25 min
# Without it, calls loaded today read slowly tomorrow. INDEX_CLEANUP ON is needed: left to itself PostgreSQL skips
# the index step when few pages changed, and those pages stay slow.
set -euo pipefail
exec >> "${LOGDIR:-/var/log/pfg_maint}/nightly_cleanup_$(date +%Y%m).log" 2>&1
echo "== $(date '+%F %T') start"
PGOPTIONS="-c statement_timeout=0 -c maintenance_work_mem=1GB" psql -X -v ON_ERROR_STOP=1 -d pfg_geno \
  -c "VACUUM (INDEX_CLEANUP ON, TRUNCATE OFF, ANALYZE) geno.geno_call_2026" \
  -c "VACUUM (ANALYZE) geno.sample" -c "VACUUM (ANALYZE) geno.plate" -c "VACUUM (ANALYZE) geno.batch" -c "VACUUM (ANALYZE) ops.recall_queue"
echo "== $(date '+%F %T') done"
```

## commands/report\_test.sql

[Open the file](output/commands/report_test.sql) · SQL code, 1 KB

```
-- report_test.sql - the family report, as the selection app runs it. Read-only. Used by steps 10, 23 and 26 on db03.
SELECT array_agg(pm.marker_id ORDER BY pm.marker_id) AS m FROM geno.panel_marker pm JOIN geno.panel p USING (panel_id) WHERE p.panel_code='PF1200' \gset
SET ROLE pfg_select;
EXPLAIN (ANALYZE, BUFFERS)
SELECT sample_id, marker_id, gt FROM geno.geno_call
 WHERE load_year = 2026 AND family_id = ANY ('{58113,58114,58117,58120,58121,58126,58131,58140}'::int[]) AND marker_id = ANY (:'m'::int[]);
```

## PFG\_database\_runbook.docx

[Open the file](output/PFG_database_runbook.docx) · Word document, 136 KB

Servers kr-bio-db02 (main) and kr-bio-db03 (standby, serves the breeders). Run by James Romero. Read first by Omar Kim. Approved by Stephanie Castillo. Plan owner Aisha Bailey. All times HST unless marked UTC. Figures are from the 12 November 14:00 bundle.

#### 1 The plan in brief

- **The repair starts tonight, Friday 13 November at 19:00, not on 21 November.** The main server is running out of transaction numbers. At the intake schedule’s rate it refuses all writes early on **Wednesday 18 November**, three days before the pencilled outage.

- **Reindexing is not the fix.** A load from 17 April was left half finished inside the database. While it is there no dead row can be removed, the report has to check 1.7 million rows one at a time, and a reindex just waits behind it, as it did on 28 October.

- **That half-finished load must be completed, not rolled back.** LIMS logged it as committed and shows the batch COMPLETE. Rolling it back, as the notebook suggests, would destroy 921,600 of PFG’s calls.

- **21 November is still needed, for a different job.** The number given to each genotype call runs out on **Thursday 10 December**. We move it to a 64-bit number that night, and take PostgreSQL from 14.2 to 14.19.

- **PostgreSQL 17 goes to Saturday 19 December,** the first Saturday after intake. Clause 3.2 needs a rehearsal and 10 business days’ notice, so 21 November was never open to it.

(picture)

If nothing is done. Solid lines: every plate loaded on its intake day, at the measured 2.96 transaction numbers per call. Dotted line: loading never beats its best day this year (5.64 million calls, 21 July), which moves the stop only to Friday 20 November.

#### 2 Calendar

Class is from Schedule HD-07 clause 3.1. Stephanie approves every line before it starts. Red rows are tonight’s repair, yellow rows the 21 November window and the decisions around PostgreSQL 17. Step 04 is used twice and step 10 twice.

| **Step** | **When**                            | **What**                                               | **How long**    | **Class** |
|----------|-------------------------------------|--------------------------------------------------------|-----------------|-----------|
| 01       | Fri 13, 13:00                       | Baseline check                                         | 5 min           | Routine   |
| 02       | Fri 13, 13:10                       | Make room on /backup; log archiving restarts           | 45 min          | Routine   |
| 03       | Fri 13, 14:00                       | Restore to staging (also the restore test)             | 8 h, unattended | Routine   |
| 04       | Fri 13, 19:00                       | Stop loader and recaller                               | 10 min          | Emergency |
| 05       | Fri 13, 19:10                       | Commit the April load, roll back the September one     | 10 min          | Emergency |
| 06       | Fri 13, 19:20                       | End abandoned analyst session; remove Ames mirror slot | 15 min          | Emergency |
| 07       | Fri 13, 19:35                       | Restart plate-watchd; prove nothing old is left        | 10 min          | Emergency |
| 08       | Fri 13, 19:45                       | Freeze: removes the shutdown risk                      | 35 min          | Emergency |
| 09       | Fri 13, 20:20                       | Remove dead rows: makes the report fast                | 80 min          | Emergency |
| 10       | Fri 13, 21:45                       | Time the report; restart loader and recaller           | 15 min          | Emergency |
| 11       | Sat 14, 08:00; Sun 15, 09:00        | Rehearse 21 November on staging                        | 14 h + 4 h      | Routine   |
| 12       | Sat 14, 09:00                       | Settings and nightly cleanup job                       | 5 min           | Routine   |
| 13       | Sat 14, 19:30                       | Check two indexes for missing rows                     | 1 to 2 h        | Routine   |
| 14       | Sat 14, 20:00                       | Send PFG the April calls (clause 4.2)                  | 10 min          | Routine   |
| 15       | Sun 15, 08:00                       | Check Saturday’s full backup                           | 5 min           | Routine   |
| 16       | Mon 16 and Tue 17, 20:15            | Build 64-bit copies of 2023, 2024, 2025                | 3 h, 3 h 10     | Routine   |
| 17       | Thu 19, 20:15                       | Extra full backup                                      | 7 h 45          | Routine   |
|          | Fri 20, 12:00                       | **Go / no-go for 21 November** (Stephanie)             |                 |           |
| 18       | Fri 20, 20:15                       | Build 64-bit copy of 2026                              | 7 h             | Routine   |
| 19, 04   | Sat 21, 18:00                       | Open the window; stop loader and recaller              | 20 min          | Standard  |
| 20       | Sat 21, 18:20                       | Bring last changes across; compare every row           | 75 min          | Standard  |
| 21       | Sat 21, 20:00 and 20:15             | 14.19 on db03, then on db02                            | 10 min each     | Standard  |
| 22       | Sat 21, 20:30                       | Switch to the 64-bit tables                            | 5 min           | Standard  |
| 23       | Sat 21, 20:35                       | Check                                                  | 15 min          | Standard  |
| 24       | Sun 22, 11:00                       | Remove the old copies                                  | 5 min           | Routine   |
| 25, 10   | Sun 22, 11:30                       | Full backup; then restart loader and recaller (17:00)  | 5 h 20 + 15 min | Routine   |
| 26       | Daily from Sat 14, 05:30            | Daily check                                            | 2 min           | Routine   |
| 27       | Sundays 29 Nov, 6 and 13 Dec, 20:00 | Weekly plate-watchd restart                            | 5 min           | Routine   |
| 28       | Mon 23 to Wed 25 Nov                | Rehearse PostgreSQL 17 on staging                      | 2 days          | Routine   |
| 29       | Wed 2 Dec                           | PG17 timings and ten-report comparison to PFG          |                 | Standard  |
| 30       | Sat 19 Dec, 18:00                   | PostgreSQL 17 (its runbook comes with step 29)         | from rehearsal  | Standard  |

**Reserve dates for steps 18 to 25:** Friday 27 and Saturday 28 November, then Friday 4 and Saturday 5 December. After that there is no weekend left before 10 December. The one-page letter gives PFG notice of all three Saturdays. If we use one, the copies of 2023 to 2025 stay and keep collecting changes; repeat step 17 that Thursday and step 18 that Friday.

#### 3 What is wrong, with the evidence

For Omar. File names are from the bundle.

| **Finding**                                                                                                                                                                                                                                    | **Evidence**                                                                                                                                                        | **What follows**                                                                                                                                        |

… (the rest is in the original file)

## PFG\_one\_page\_for\_Tamika\_Weber.pdf

[Open the file](output/PFG_one_page_for_Tamika_Weber.pdf) · PDF, 36 KB

```
Your genotype database: we repair it tonight
To Tamika Weber, Prairie Fork Genetics. From Aisha Bailey, Kunia Ridge Seed. Friday 13 November 2026. All times Hawaii.
What is wrong. One load from 17 April was never finished inside the database. Since then the database has been
unable to clean up after itself, and the family report has had to dig through seven months of leftovers. Reindexing
would not touch that. The same fault will make the database refuse new plates from about Wednesday 18
November, three days before the outage you were offered. So we start tonight.
What we do, and what your people will notice
When
What we do
What your people notice
Tonight, Fri 13 Nov, 19:00
to about 22:00
Finish the April load and clear the leftovers.
Saturday and Sunday nights are in reserve.
Nothing tonight. The report should be back
to 3 to 5 seconds by Saturday morning.
Sat 21 Nov, 18:00 to Sun
06:00
The number we give each genotype call runs out
about 10 December. We switch to longer
numbers, and install overdue fixes to the current
version.
App off for about 3 minutes just after 20:00,
and a pause of seconds at about 20:30. No
plates loaded after 18:00. Reserve dates: 28
Nov, 5 Dec.
Sat 19 Dec, 18:00 to Sun
06:00
PostgreSQL 17.
App off for part of the night. We give you the
length by 2 December.
Why PostgreSQL 17 waits. Our contract asks for a full rehearsal, and your results 10 business days ahead. That could
never fit 21 November, and the number change cannot wait. 19 December is the first Saturday after your intake ends,
and still this year.
Five things you should hear from us
1. Calls you never received. That April load was batch 26-0417-03: 8 plates, 921,600 calls, about 750 plants. We
reported it complete and it was not. The calls appear in the app tonight and reach Ames as a separate file early
Sunday. Please have your breeders recheck any selection that should have included those plants.
2. Backups. Our backup disk filled up. Since Saturday 7 November, 21:00, we could not have met the promise to lose
no more than 24 hours of data. We found the failed backup on Monday the 9th and should have told you by Tuesday.
A live second copy has run throughout. It is put right this afternoon.
3. Monday’s plates. You are sending 64. Our loader needs about 24 hours for them and works 13 hours a day. It has
never loaded more than about half that many calls in a day. Tonight’s repair does not change that. You will have our
answer by 17:00 today. Until then we plan to load the family-selection plates first each day and the 3,072-marker
plates overnight, so some of those may miss 08:00 next morning.
4. If tonight fails. We try again Saturday and Sunday night. If it is still not fixed by Monday 05:00, we hold the loading,
keep your reports running, and ring you before 06:00.
5. A check on the report itself. A known fault in our current version can leave rows out of a report. We have no sign
that it did. We check on Saturday night and tell you on Sunday.
What I need from you
Decision or signature
By
Signed
Omar confirms in writing that your Ames import accepts call numbers above
2,147,483,647. Without it we do not switch on 21 November.
Thu 19 Nov, 17:00
You agree to family-selection plates first, or tell us another order.
Today, 17:00
You name the ten reports to compare for PostgreSQL 17.
Fri 20 Nov
You accept the PostgreSQL 17 date in writing, once you have our results (due 2
December).
Fri 11 Dec
This page is our written notice of tonight’s emergency work (reserve nights 14 and 15 November), of the 21 November work and its reserve
dates, of the longer call numbers in your nightly file, and of items 1 and 2 above (Schedule HD-07, clauses 3.1, 4.2, 4.3 and 5.3).
```
