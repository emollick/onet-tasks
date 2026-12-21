#!/bin/bash
# Starts the waiting program of one stage again on this machine, so that it reads the settings of the stage anew. It does so only while that program has no agents. The other stages, their agents and the guards go on untouched, and no file is copied.
# usage: bash /mnt/shared/factory/code/again.sh <machine name, such as m3> <stage, such as everyday>
S=${FACTORY:-/mnt/shared/factory}; B=${FACTORY_HOME:-/home/study/factory}; N=$1; s=$2
[ -n "$N" ] && [ -n "$s" ] && [ -f "$S/$s/settings.json" ] && [ -f "$B/code/factory.py" ] || { sed -n 2,3p "$0"; echo "NOT DONE: a name is missing, or the factory is not on this machine (go.sh puts it there)"; exit 1; }
ours() { [ -n "$1" ] && [ -r /proc/$1/cmdline ] && tr '\0' ' ' < /proc/$1/cmdline | grep -q -- "$B/code/factory.py .*--shared $S/$2 "; }
ALL=$(for p in $(pgrep -x python3) $(cat $B/$s/pid 2>/dev/null); do ours "$p" $s && echo $p; done | sort -u)   # found by its command line, so that no second one is started beside it
for P in $ALL; do k=$(pgrep -P $P -x unshare | wc -l); [ "$k" = 0 ] || { echo "NOT DONE: $s has $k agents at work on $N"; exit 1; }; done
for P in $ALL; do kill -TERM $P; for x in 1 2 3 4 5 6 7 8 9 10; do ours "$P" $s || break; sleep 0.5; done; ours "$P" $s && { kill -KILL $P; sleep 1; }; done
export ONET_CODE=$B/run ONET_ROOT=$B/$s; unset ONET_LEVEL ONET_MSG ONET_REPEAT; mkdir -p $ONET_ROOT; cd $B/code
setsid nohup python3 $B/code/factory.py --order $S/$s/order.json --name $N --shared $S/$s --conc 0 >> $ONET_ROOT/run.log 2>&1 < /dev/null & echo $! > $B/$s/pid
sleep 12; bad=0
for x in $(grep -v '^#' $S/stages.txt); do Q=$(cat $B/$x/pid 2>/dev/null); if ours "$Q" $x; then echo "$x: RUNNING as $Q ($N), $(pgrep -P $Q -x unshare | wc -l) agents at work"; else echo "$x: NOT RUNNING ($N)"; bad=1; fi; done
echo "$s reads: $(cat $S/$s/settings.json)"; tail -n 2 $B/$s/run.log | cut -c1-300
[ $bad = 0 ] && echo "DONE" || echo "SOMETHING DOES NOT RUN: bash $S/code/go.sh $N start"
