#!/bin/bash
# disk_sample.sh   on BISTPG01, user postgres, every 5 minutes.
# Writes how full the two disks are into dba.disk_sample, where the monitor reads it.
set -u
PGDATA_DISK=${PGDATA_DISK:-/pgdata}; PGWAL_DISK=${PGWAL_DISK:-/pgwal}
read -r du df < <(df -B1 --output=used,avail "$PGDATA_DISK" | tail -1)
read -r wu wf < <(df -B1 --output=used,avail "$PGWAL_DISK"  | tail -1)
psql -X -q -d swdprod -v ON_ERROR_STOP=1 -c "
  INSERT INTO dba.disk_sample (pgdata_pct, pgdata_used_gb, pgdata_free_gb, pgwal_used_gb, pgwal_free_gb)
  VALUES (round(100.0*$du/($du+$df),1), round($du/1073741824.0,1), round($df/1073741824.0,1),
          round($wu/1073741824.0,1), round($wf/1073741824.0,1))"
