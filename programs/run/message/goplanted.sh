#!/bin/bash
# the test with planted mistakes, graded with the message (planted_msg.py), on this machine. Runs on after a restart when started again. usage: goplanted.sh
export ONET_CODE=/home/study/onetcode ONET_ROOT=/home/study/regrade_planted ONET_LEVEL=hard; S=/mnt/shared/regrade/planted
mkdir -p $ONET_ROOT; cd $ONET_CODE
if [ -f $ONET_ROOT/pid ] && tr '\0' ' ' < /proc/$(cat $ONET_ROOT/pid)/cmdline 2>/dev/null | grep -q planted_msg.py; then echo "already running as $(cat $ONET_ROOT/pid)"; exit; fi
setsid nohup nice -n 5 python3 -u /home/study/onetcode/planted_msg.py --order $S/order.json --name m1 --shared $S --conc 12 >> $ONET_ROOT/run.log 2>&1 < /dev/null &
echo $! > $ONET_ROOT/pid; sleep 6; kill -0 $(cat $ONET_ROOT/pid) && echo "started $(cat $ONET_ROOT/pid)" || tail -5 $ONET_ROOT/run.log
setsid nohup python3 tidy.py $ONET_ROOT/pid >> $ONET_ROOT/tidy.log 2>&1 < /dev/null &
echo $! > $ONET_ROOT/tidy.pid
