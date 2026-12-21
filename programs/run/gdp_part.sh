#!/bin/bash
# one part of the human yardstick (gdp.py). usage: gdp_part.sh anchor|b|c   waits until it is done and prints the end of its log
cd "$(dirname "$0")"; mkdir -p /home/study/gdp; L=/home/study/gdp/part_$1.log
IDS=$(python3 -c "
import json,sys; s=json.load(open('/mnt/shared/gdp/sample.json')); p=sys.argv[1]
print(','.join(map(str, {'anchor': s['first']+s['rest'], 'b': s['rest'][:31], 'c': s['rest'][31:]}[p])))" $1)
if [ $1 = anchor ]; then X="--ai o41=claude-opus-4-1 --steps attempt,side --conc 45"; else X="--conc 45"; fi
python3 gdp.py --ids $IDS $X > $L 2>&1; tail -n 4 $L; grep -c done $L
