#!/bin/bash
# Waits while this machine works for the factory. Ends early if a program stops, many pieces fail, or the account refuses calls. usage: wait.sh [minutes, default 110]
B=${FACTORY_HOME:-/home/study/factory}; end=$((SECONDS + ${1:-110} * 60)); why="time is up, still working"
st() { python3 -c "import json;s=json.load(open('$1/status.json'));print(s.get('$2') or 0)" 2>/dev/null || echo 0; }
roots() { for p in $B/*/pid; do [ -f $p ] && dirname $p; done; }
idle() { for r in $(roots); do [ "$(st $r left)" = 0 ] && [ "$(st $r active)" = 0 ] && [ "$(st $r queued)" = 0 ] || return 1; done; t=0; for r in $(roots); do t=$((t + $(st $r total))); done; [ $t -gt 0 ]; }
[ -n "$(roots)" ] || { echo "NOTHING RUNS HERE: start it with go.sh"; exit 1; }
while [ $SECONDS -lt $end ]; do
  for R in $(roots); do
    kill -0 $(cat $R/pid) 2>/dev/null || { why="THE PROGRAM HAS STOPPED: $R"; break 2; }
    [ "$(st $R failed)" -ge 15 ] && { why="MANY FAILURES: $(st $R failed) in $R"; break 2; }
    [ "$(st $R stuck)" = True ] && { sleep 60; [ "$(st $R stuck)" = True ] && { why="THE ACCOUNT REFUSES CALLS (the program waits and tests once every ten minutes)"; break 2; }; }
  done
  idle && { sleep 90; idle && { why="ALL GIVEN WORK IS DONE"; break; }; }
  sleep 20
done
echo "$(date -u +%H:%M:%S) $why"
for R in $(roots); do python3 -c "
import json; s=json.load(open('$R/status.json')); print('$(basename $R):',s['done'],'done here of',s['total'],'given,',s.get('left'),'not begun,',s['failed'],'failed,',s['active'],'agents at work, load',s['load'][0]); print(s['fails'][-4:]) if s['fails'] else None"; done
