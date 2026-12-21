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
