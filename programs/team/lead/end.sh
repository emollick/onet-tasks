#!/bin/bash
# The end of a stage: every check and every table, one after the other, nothing is changed (no --do). usage: end.sh <stage> [--quiet]
# Output in /home/study/lead/end/<stage>/. --quiet: show only whether each program ran and how long it took (for a trial before the stage is complete)
s=$1; q=$2; C=/mnt/shared/factory/code; H=$(cd "$(dirname "$0")" && pwd); O=/home/study/lead/end/$s; mkdir -p $O
run() { n=$1; shift; a=$(date +%s); "$@" > $O/$n.txt 2> $O/$n.err; r=$?; echo "$(date -u +%T) $n: exit $r, $(( $(date +%s) - a )) s, $(wc -l < $O/$n.txt) lines$([ -s $O/$n.err ] && echo ", ERRORS: $(tail -1 $O/$n.err | cut -c1-200)")"; [ "$q" = --quiet ] || { cat $O/$n.txt; echo; }; }
run failed bash -c "cat /mnt/shared/factory/$s/failed/*.jsonl 2>/dev/null; true"
run missing python3 -B $H/missing.py $s
run twice python3 -B $C/lead/twice.py $s
[ $s = demanding -o $s = everyday ] && run stale python3 -B $C/lead/stale.py $s
run clocks python3 -B $H/clocks.py $s
run others python3 -B $H/others.py
run look python3 -B $H/look.py --stage $s --since 200
run aside python3 -B $C/aside.py $s --long
run by_machine python3 -B $C/lead/by_machine.py $s
run drift python3 -B $C/drift.py $s --json $O/drift.json
run insight python3 -B $C/insight.py $s --json $O/insight.json
run results python3 -B $C/results.py --stage $s --json $O/results.json
