#!/bin/bash
# weekly_safety_screen.sh   runs Mondays 06:00 from svc-strain crontab
# AMR hits by species for the QA share, plus a count of hits on plasmids
# R. Castro 2022-06, last change 2024-03-12 (added 11)
set -e
Q=${Q:-/srv/strainq/strainq.py}
OUT=${OUT:-/srv/share/qa/amr}
D=$(date +%Y%m%d)

: > "$OUT/plasmid_count_$D.txt"
for T in 1 2 3 4 5 6 7 8 9 10 11; do
    F="$OUT/amr_sp${T}_$D.tsv"
    python3 "$Q" -m 5 -t $T -x 0.8 -c 0.6 -n 0 -o 1 > "$F"
    # column 7 = loc
    N=$(tail -n +2 "$F" | awk -F'\t' '$7 == "P"' | wc -l)
    echo "species $T plasmid hits $N" >> "$OUT/plasmid_count_$D.txt"
done

# tet(W) in Bifidobacterium is tracked on its own
python3 "$Q" -m 2 -g 'tet(W)' -t 9 -x 0.9 -n 0 -o 1 > "$OUT/tetW_blac_$D.tsv"
