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
