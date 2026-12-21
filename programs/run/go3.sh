#!/bin/bash
# start (or restart) this machine's part of the demanding assignments in the background, beside the everyday run. usage: go3.sh <machine name, such as m2>
# What the machine works on is set in /mnt/shared/run3/plan.json. With nothing to do there it only waits.
W=$(cd "$(dirname "$0")" && pwd); export ONET_ROOT=/home/study/run3 ONET_LEVEL=hard; mkdir -p $ONET_ROOT; cd $W
if [ -f $ONET_ROOT/pid ] && kill -0 $(cat $ONET_ROOT/pid) 2>/dev/null; then echo "already running as $(cat $ONET_ROOT/pid)"; exit 0; fi
setsid nohup python3 run2.py --order order.json --name $1 --shared /mnt/shared/run3 --check-share 30 --conc 0 >> $ONET_ROOT/run.log 2>&1 < /dev/null &
sleep 3; pgrep -f "^python3 run2.py --order order.json --name $1 --shared /mnt/shared/run3 " | head -1 > $ONET_ROOT/pid
[ -f $ONET_ROOT/tidy.pid ] && kill $(cat $ONET_ROOT/tidy.pid) 2>/dev/null
setsid nohup python3 tidy.py $ONET_ROOT/pid >> $ONET_ROOT/tidy.log 2>&1 < /dev/null &
echo $! > $ONET_ROOT/tidy.pid; sleep 1; kill -0 $(cat $ONET_ROOT/pid) && echo "started $(cat $ONET_ROOT/pid) as $1 (demanding)"
