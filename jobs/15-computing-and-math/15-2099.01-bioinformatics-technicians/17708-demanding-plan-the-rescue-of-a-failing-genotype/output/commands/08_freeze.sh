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
