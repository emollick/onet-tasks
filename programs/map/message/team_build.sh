#!/bin/bash
# The version of the map with the factory's results for all tasks (second layer), from the last finished piece to READY TO UPLOAD: is the level complete, which model worked, the switch, build, page tests, every count a second way, what to upload.
# with ANYWAY=1 in front it does not ask whether the level is complete: a whole build before the last pieces are in, to see what breaks. Never publish that one
# usage: bash team_build.sh <level that is new: h or e> <levels to show: h or eh> [how many pieces may be missing] > /home/study/an/team.log 2>&1     ends with READY TO UPLOAD or with STOPPED and the reason. It publishes nothing
S=/tmp/scratch; W=$S/work; H=/home/study; C=/mnt/shared/code; K=$1; ON=$2; LV=$([ "$K" = h ] && echo demanding || echo everyday)
say() { echo "$(date -u +%T) $*"; }; stop() { say "STOPPED: $*"; exit 1; }
case "$K$ON" in hh|eeh|heh|ee) ;; *) stop "usage: team_build.sh h|e h|e|eh";; esac
if [ -n "$ANYWAY" ]; then say "NOT COMPLETE, only to see what breaks (never publish this): $(python3 $H/an/team_ready.py $K | head -1 | cut -c1-400)"; else
for i in $(seq 1 120); do X=$(python3 $H/an/team_ready.py $K ${3:-0}); r=$?; [ $r = 0 ] && break; echo "$X" | head -1 | grep -q "at work: nobody" || break; sleep 60; done; say "$X"; [ $r = 0 ] || stop "the level is not complete"
fi
python3 $H/an/fmodels.py > $H/an/fmodels.out 2>&1; say "models: $(tail -3 $H/an/fmodels.out | tr '\n' ' ' | cut -c1-500)"
(cd /tmp; timeout 900 python3 /mnt/shared/factory/code/drift.py $LV > $H/an/drift.out 2>&1); say "drift: $(tail -4 $H/an/drift.out | tr '\n' ' ' | cut -c1-700)"
# the switch, in all three copies of the code (a trial leaves the shared one alone)
for d in $W $H/onetcode $([ -n "$ANYWAY" ] || echo $C); do sed -i '/^TEAM_ON/d; /^TEAM_GOING/d' $d/state.py; echo "TEAM_ON = '$ON'; TEAM_GOING = ''  # the kinds of assignment that the map shows for the team of AIs too (h demanding, e everyday), and those that it is still at work on" >> $d/state.py; done; say "TEAM_ON = '$ON'"
# how often both inspectors find the same mistake, for the method page (goes on where it stopped)
for k in $(echo $ON | grep -o .); do say "both inspectors, $k: $(cd $W; python3 overlap.py $k 3 2>&1 | tail -1 | cut -c1-300)"; done
# the build, its page tests, and beside them, as soon as the site is built, every number a second way (counts.sh), without the code of the site
: > $H/an/final.log; bash $H/an/rest_build.sh > $H/an/final.log 2>&1 & R=$!
(until grep -qE "^[0-9:]+ (built|STOPPED)" $H/an/final.log || ! kill -0 $R 2> /dev/null; do sleep 5; done; grep -qE "^[0-9:]+ built" $H/an/final.log && bash $H/an/counts.sh $ON) > $H/an/counts.log 2>&1 & Q=$!
wait $R; cat $H/an/final.log; tail -1 $H/an/final.log | grep -q "READY TO UPLOAD" || stop "rest_build.sh"
cd $S/shots; for t in two links8 nofont; do timeout 1500 node $t.js 8130 > $S/sh24/$t.txt 2>&1 & done; wait $(jobs -p | grep -vx $Q); for t in two links8 nofont; do say "test $t: $(tail -1 $S/sh24/$t.txt | cut -c1-200)"; done; timeout 300 node curve.js 8130 $S/sh24/curve 1280 900 light real > $S/sh24/curve.txt 2>&1; say "ten rounds: $(tail -1 $S/sh24/curve.txt | cut -c1-200)"
no=$(python3 -c "import json; x = json.load(open('$H/v/data/team.json')).get('not', {}); print(next(iter(x.get('h') or {}), ''))"); [ -n "$no" ] && (cd $S/shots; timeout 100 node noteam.js 8130 $no > $S/sh24/noteam.txt 2>&1; say "a task without a result of the team, $no: $(grep -c 'One try” shows what the AI did' $S/sh24/noteam.txt) (should be 1) $(grep PAGEERROR $S/sh24/noteam.txt | head -2)")
cd $S/shots; timeout 600 node foldclick.js 8130 > $S/sh24/foldclick.txt 2>&1; say "the names in the fold of the method page: $(tr '\n' ' ' < $S/sh24/foldclick.txt | cut -c1-300)"
wait $Q; cat $H/an/counts.log; tail -1 $H/an/counts.log | grep -q COUNTED || stop "counts.sh"
cd $W; python3 prepack.py $H/v 3 > $H/an/prepack.out 2>&1; say "packed: $(tail -1 $H/an/prepack.out | cut -c1-200)"; python3 changes.py $H/v $H/published.json > $H/an/changes.txt 2>&1; say "$(grep '^#' $H/an/changes.txt | cut -c1-200 | tr '\n' ' ')$(grep 'NOT WHOLE' $H/an/changes.txt | head -2)"
say "READY TO UPLOAD"
