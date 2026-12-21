#!/bin/bash
# The factory for tasks with very long computations, on the leading thread's machine (L2), beside nothing else. usage: long.sh [start|state|stop|fresh]
# How many agents it may have stands in the plan.json of each stage under L2 ("conc"), which only the leading thread changes. It has no calm.py, because these computations may take long. The guards of the disk and of the clock run.
S=${FACTORY:-/mnt/shared/factory}; B=${FACTORY_HOME:-/home/study/factory_long}; N=L2; DO=${1:-start}; STAGES="${LONG_STAGES:-demanding everyday}"
is() { [ -n "$1" ] && [ -r /proc/$1/cmdline ] && tr '\0' ' ' < /proc/$1/cmdline | grep -q -- "$2"; }
ours() { is "$(cat $B/$1/pid 2>/dev/null)" "$B/code/long.py .*--shared $S/$1 "; }
guards() { for x in guard clock; do Q=$(cat $B/$x.pid 2>/dev/null); is "$Q" "$B/" && kill $Q; done; }
state() { for s in $STAGES; do P=$(cat $B/$s/pid 2>/dev/null); if ours $s; then echo "$s: RUNNING as $P ($N), $(pgrep -P $P -x unshare | wc -l) agents at work"; else echo "$s: NOT RUNNING ($N)"; fi; tail -n 2 $B/$s/run.log 2>/dev/null | cut -c1-300; done; for x in guard clock; do is "$(cat $B/$x.pid 2>/dev/null)" "$B/" && echo "$x: running" || echo "$x: NOT RUNNING"; done; }
halt() { for s in $STAGES; do P=$(cat $B/$s/pid 2>/dev/null); K=""; if ours $s; then K=$(pgrep -P $P -x unshare | tr '\n' ' '); kill -TERM $P; sleep 2; ours $s && kill -KILL $P; for k in $K; do kill -KILL $k 2>/dev/null; done; fi; echo "$s: stopped, with $(echo $K | wc -w) agents"; done; guards; }
start() {
  mkdir -p $B/code $B/run; new=""; for s in $STAGES; do ours $s || new="$new $s"; done
  if [ -n "$new" ]; then cp $S/code/*.py $B/code/ && cp $S/code/run/*.py $S/code/run/*.json $B/run/ || { echo "COPYING FAILED"; exit 1; }; fi
  export ONET_CODE=$B/run; unset ONET_LEVEL ONET_MSG ONET_REPEAT; cd $B/code
  for s in $new; do export ONET_ROOT=$B/$s; mkdir -p $ONET_ROOT; setsid nohup python3 $B/code/long.py --order $S/$s/order.json --name $N --shared $S/$s --conc 0 >> $ONET_ROOT/run.log 2>&1 < /dev/null & echo $! > $B/$s/pid; done
  sleep 8; guards; all=$(for s in $STAGES; do echo "'${B#/home/study/}/$s'"; done | paste -sd,)
  cp $S/code/run/diskguard_run.py $B/run/   # always the newest, so that "start" can change the guard while agents are at work
  sed "s#^\(H=.*\)RUNS=([^)]*)#\1RUNS=($all,)#; s/'run2.py' in x/'long.py' in x/; s#H/'diskguard.log'#pathlib.Path('$B')/'guard.log'#" $B/run/diskguard_run.py > $B/code/guard.py; grep -q "RUNS=('" $B/code/guard.py && grep -q "'long.py' in x" $B/code/guard.py || echo "THE GUARD COULD NOT BE MADE"
  setsid nohup python3 $B/code/guard.py > $B/guard.err 2>&1 < /dev/null & echo $! > $B/guard.pid
  mkdir -p $S/clock; cp $S/code/run/clockguard.py $B/run/; setsid nohup python3 $B/run/clockguard.py $B/clock.log $S/clock/$N.log > $B/clock.err 2>&1 < /dev/null & echo $! > $B/clock.pid   # puts the clock back when an agent sets it (see go.sh)
  sleep 2; state
}
case $DO in state) state;; stop) halt;; start) start;; fresh) halt; sleep 1; start;; *) sed -n 2,4p "$0";; esac
