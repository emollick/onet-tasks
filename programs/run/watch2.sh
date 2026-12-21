#!/bin/bash
# wait while this machine works; ends early if a program stops, many tasks fail, or the account refuses calls. usage: watch2.sh [minutes]
# looks at every program that was started here: /home/study/run2 (everyday), /home/study/run3 (demanding) and /home/study/regrade_all (the everyday tasks graded again)
end=$((SECONDS + ${1:-110} * 60)); why="time is up, still working"; st() { python3 -c "import json;s=json.load(open('$1/status.json'));print(s.get('$2') or 0)" 2>/dev/null || echo 0; }
roots() { for r in /home/study/run2 /home/study/run3 /home/study/regrade_all; do [ -f $r/pid ] && echo $r; done; }
idle() { for r in $(roots); do [ "$(st $r left)" = 0 ] && [ "$(st $r active)" = 0 ] || return 1; done; [ "$(st /home/study/run2 total)" -gt 0 ]; }
while [ $SECONDS -lt $end ]; do
  for R in $(roots); do
    kill -0 $(cat $R/pid) 2>/dev/null || { why="THE PROGRAM HAS STOPPED: $R"; tail -n 3 $R/run.log | grep -q FINISHED && why="FINISHED: $R"; break 2; }
    [ "$(st $R failed)" -ge 15 ] && { why="MANY FAILURES: $(st $R failed) in $R"; break 2; }
    [ "$(st $R stuck)" = True ] && { sleep 60; [ "$(st $R stuck)" = True ] && { why="THE ACCOUNT REFUSES CALLS (the program waits and tests once every ten minutes)"; break 2; }; }
  done
  idle && { sleep 90; idle && { why="ALL GIVEN WORK IS DONE"; break; }; }
  sleep 20
done
echo "$(date -u +%H:%M:%S) $why"
for R in $(roots); do python3 -c "
import json; s=json.load(open('$R/status.json')); print('$R:',s['done'],'done here of',s['total'],'given,',s.get('left'),'not begun,',s['failed'],'failed,',s['active'],'agents at work, load',s['load'][0]); print(s['fails'][-4:])"; tail -n 2 $R/run.log; done
