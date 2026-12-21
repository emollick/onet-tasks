#!/bin/bash
# pfg_delta_export.sh - nightly genotype feed to Prairie Fork (SFTP pickup 01:00 HST)
# cron on kr-bio-app07: 15 0 * * *  (HST)
# 2026-04-15 LH  first version, replaces the logical mirror
# 2026-06-03 LH  row count in the log mail
set -euo pipefail
export PGHOST=kr-bio-db02 PGDATABASE=pfg_geno PGUSER=pfg_export
OUT=/srv/feeds/pfg
DAY=$(date -d yesterday +%Y%m%d)
F=pfg_delta_${DAY}.csv.gz

LAST=$(psql -XAtc "SELECT last_call_id FROM ops.export_state WHERE feed='pfg_delta' ORDER BY run_at DESC LIMIT 1")
HIGH=$(psql -XAtc "SELECT coalesce(max(call_id), ${LAST}) FROM geno.geno_call WHERE load_year >= 2026 AND call_id > ${LAST}")

psql -Xq <<SQL | gzip -6 > "${OUT}/${F}.part"
COPY (
  SELECT c.call_id, p.barcode, s.well, s.row_tag, c.family_id, m.marker_name, c.gt, c.gq, c.called_at
    FROM geno.geno_call c
    JOIN geno.sample s USING (sample_id)
    JOIN geno.plate  p USING (plate_id)
    JOIN geno.marker m USING (marker_id)
   WHERE c.load_year >= 2026
     AND c.call_id > ${LAST}
     AND c.call_id <= ${HIGH}
   ORDER BY c.call_id
) TO STDOUT WITH (FORMAT csv, HEADER)
SQL

N=$(zcat "${OUT}/${F}.part" | tail -n +2 | wc -l)
mv "${OUT}/${F}.part" "${OUT}/${F}"
psql -Xqc "INSERT INTO ops.export_state VALUES ('pfg_delta', now(), ${HIGH}, ${N}, '${F}')"
echo "pfg_delta ${DAY}: ${N} rows, up to call_id ${HIGH}" | mail -s "pfg_delta ok" bio-feeds@kuniaridgeseed.com
