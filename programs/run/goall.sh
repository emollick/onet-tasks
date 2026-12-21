#!/bin/bash
# The everyday tasks graded again with the AI's message at hand (the author of the study's choice of 2026-12-12): this machine's part, in the background beside the demanding run.
# usage: goall.sh <machine name, such as m2> [fresh]      fresh: stop it and its agents first, so that it takes the code as it is now. Finished steps are kept.
# What each machine does is set in /mnt/shared/regrade/everyday_all/plan.json. As long as demanding tasks are left to begin, the program only waits: code/pools.py divides the agents.
W=$(cd "$(dirname "$0")" && pwd); N=$1; [ -n "$N" ] || { echo "usage: goall.sh <machine name> [fresh]"; exit 1; }
H=/home/study/onetcode; S=/mnt/shared/regrade/everyday_all; export ONET_CODE=$H ONET_ROOT=/home/study/regrade_all REGRADE_FROM=/mnt/shared/run2; unset ONET_LEVEL ONET_MSG ONET_REPEAT; R=$ONET_ROOT; mkdir -p $R; cd $H || exit 1
is() { [ -n "$1" ] && [ -r /proc/$1/cmdline ] && tr '\0' ' ' < /proc/$1/cmdline | grep -q -- "$2"; }  # after a restart of the machine an old number can belong to another program
P=$(cat $R/pid 2>/dev/null)
if is "$P" "regrade.py .*everyday_all "; then
  if [ "$2" != fresh ]; then echo "already running as $P"; exit 0; fi
  K=$(pgrep -P $P -x unshare | tr '\n' ' '); echo "stopping $P with $(echo $K | wc -w) agents at work"; kill -TERM $P; sleep 2; is "$P" "regrade.py " && kill -KILL $P; for k in $K; do kill -KILL $k 2>/dev/null; done; sleep 1
fi
setsid nohup python3 $H/regrade.py --order $S/order.json --name $N --shared $S --conc 0 >> $R/run.log 2>&1 < /dev/null &
echo $! > $R/pid; sleep 5; if kill -0 $(cat $R/pid) 2>/dev/null; then echo "started $(cat $R/pid) as $N (everyday tasks graded again)"; else echo "DID NOT START"; tail -5 $R/run.log; exit 1; fi
T=$(cat $R/tidy.pid 2>/dev/null); is "$T" "tidy.py .*regrade_all" && kill $T
setsid nohup python3 tidy.py $R/pid >> $R/tidy.log 2>&1 < /dev/null &
echo $! > $R/tidy.pid
# the guard of the disk has to know this program too, so the older one makes room for the newest
for g in $(pgrep -f '^python3 .*diskguard.py'); do kill $g; done; sleep 1; (setsid nohup python3 $H/diskguard.py > /dev/null 2>&1 < /dev/null &); sleep 1; pgrep -f '^python3 .*diskguard.py' > /dev/null && echo "guard: started" || echo "GUARD DID NOT START"
