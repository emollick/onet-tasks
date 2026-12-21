#!/bin/bash
# The factory on all tasks: one machine's part, beside the programs of the main run.
# usage: bash /mnt/shared/factory/code/go.sh <machine name, such as m3> [start|state|stop|fresh|remove]
# start   copies the programs to /home/study/factory and starts one for every stage in stages.txt. One that runs already is left alone. Use it again after a restart of the machine: finished steps are kept
# state   which programs run, and the last lines of their logs
# stop    ends these programs and their agents, and nothing else
# fresh   stop, then start with the newest programs. Finished steps are kept
# remove  stop, then delete /home/study/factory
# It takes nothing from /home/study/onetcode and changes nothing of the run. What a machine does and how many agents it may have is in the plan.json of each stage, which only the leading thread and its program pools_all.py change.
S=${FACTORY:-/mnt/shared/factory}; B=${FACTORY_HOME:-/home/study/factory}; N=$1; DO=${2:-start}; [ -n "$N" ] || { sed -n 2,9p "$0"; exit 1; }
STAGES=$(grep -v '^#' $S/stages.txt)
is() { [ -n "$1" ] && [ -r /proc/$1/cmdline ] && tr '\0' ' ' < /proc/$1/cmdline | grep -q -- "$2"; }   # after a restart of the machine an old number can belong to another program
ours() { is "$(cat $B/$1/pid 2>/dev/null)" "$B/code/factory.py .*--shared $S/$1 "; }
guards() { for x in calm guard clock; do Q=$(cat $B/$x.pid 2>/dev/null); is "$Q" "$B/" && kill $Q; done; }
state() { for s in $STAGES; do P=$(cat $B/$s/pid 2>/dev/null); if ours $s; then echo "$s: RUNNING as $P ($N), $(pgrep -P $P -x unshare | wc -l) agents at work"; else echo "$s: NOT RUNNING ($N)"; fi; tail -n 2 $B/$s/run.log 2>/dev/null | cut -c1-300; done; for x in calm guard clock; do is "$(cat $B/$x.pid 2>/dev/null)" "$B/" && echo "$x: running" || echo "$x: NOT RUNNING"; done; }
halt() { for s in $(cd $B 2>/dev/null && ls -d */pid 2>/dev/null | cut -d/ -f1); do P=$(cat $B/$s/pid); K=""; if is "$P" "$B/code/factory.py "; then K=$(pgrep -P $P -x unshare | tr '\n' ' '); kill -TERM $P; sleep 2; is "$P" "$B/code/factory.py " && kill -KILL $P; for k in $K; do kill -KILL $k 2>/dev/null; done; fi; echo "$s: stopped, with $(echo $K | wc -w) agents"; done; guards; }
start() {
  mkdir -p $B/code $B/run; new=""; for s in $STAGES; do ours $s || new="$new $s"; done
  if [ -n "$new" ]; then cp $S/code/*.py $B/code/ && cp $S/code/run/*.py $S/code/run/*.json $B/run/ || { echo "COPYING FAILED"; exit 1; }; fi
  export ONET_CODE=$B/run; unset ONET_LEVEL ONET_MSG ONET_REPEAT; cd $B/code
  for s in $new; do
    export ONET_ROOT=$B/$s; mkdir -p $ONET_ROOT; setsid nohup python3 $B/code/factory.py --order $S/$s/order.json --name $N --shared $S/$s --conc 0 >> $ONET_ROOT/run.log 2>&1 < /dev/null & echo $! > $B/$s/pid
  done
  sleep 8; guards; all=$(for s in $STAGES; do echo "'${B#/home/study/}/$s'"; done | paste -sd,)
  # this machine's guards for our own agents: calm.py gives way to short commands and ends runaways, guard.py ends the one agent whose copy of the disk grows largest when less than 3 GB are free
  cp $S/code/run/diskguard_run.py $B/run/   # always the newest, so that "start" can change the guard while agents are at work
  sed "s#^\(H=.*\)RUNS=([^)]*)#\1RUNS=($all,)#; s/'run2.py' in x/'factory.py' in x/; s#H/'diskguard.log'#pathlib.Path('$B')/'guard.log'#" $B/run/diskguard_run.py > $B/code/guard.py; grep -q "RUNS=('" $B/code/guard.py && grep -q "'factory.py' in x" $B/code/guard.py || echo "THE GUARD COULD NOT BE MADE"
  setsid nohup python3 $B/run/calm.py $(for s in $STAGES; do echo $B/$s/pid; done) >> $B/calm.log 2>&1 < /dev/null & echo $! > $B/calm.pid
  setsid nohup python3 $B/code/guard.py > $B/guard.err 2>&1 < /dev/null & echo $! > $B/guard.pid
  # since Dec 14: clockguard.py puts the clock back when an agent sets it to try its program on another day. Before that, one such agent cut off the whole machine (m4, 00:22Z)
  mkdir -p $S/clock; cp $S/code/run/clockguard.py $B/run/; setsid nohup python3 $B/run/clockguard.py $B/clock.log $S/clock/$N.log > $B/clock.err 2>&1 < /dev/null & echo $! > $B/clock.pid
  sleep 2; state
}
case $DO in state) state;; stop) halt;; start) start;; fresh) halt; sleep 1; start;; remove) halt; sleep 2; [ "$B" != / ] && [ -d "$B/code" ] && rm -rf "$B" && echo "removed $B";; *) sed -n 2,9p "$0";; esac
