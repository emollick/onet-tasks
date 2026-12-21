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
