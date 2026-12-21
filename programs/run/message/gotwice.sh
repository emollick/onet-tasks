#!/bin/bash
# grade 150 finished pieces once more (twice_msg.py), on this machine, at low priority: the long attempts come first. Goes on after a restart when started again. usage: gotwice.sh e|h
k=$1; export ONET_CODE=/home/study/onetcode ONET_ROOT=/home/study/regrade_twice_$k; S=/mnt/shared/regrade/twice_$k
case $k in e) export REGRADE_FROM=/mnt/shared/run2; unset ONET_LEVEL;; h) export REGRADE_FROM=/mnt/shared/run3 ONET_LEVEL=hard;; *) echo "e or h"; exit 1;; esac
mkdir -p $ONET_ROOT; cd $ONET_CODE
if [ -f $ONET_ROOT/pid ] && tr '\0' ' ' < /proc/$(cat $ONET_ROOT/pid)/cmdline 2>/dev/null | grep -q twice_msg.py; then echo "already running as $(cat $ONET_ROOT/pid)"; exit; fi
setsid nohup nice -n 10 python3 -u /home/study/onetcode/twice_msg.py --order $S/order.json --name m1 --shared $S --conc 12 >> $ONET_ROOT/run.log 2>&1 < /dev/null &
echo $! > $ONET_ROOT/pid; sleep 6; p=$(cat $ONET_ROOT/pid); kill -0 $p && echo "started $p" || tail -5 $ONET_ROOT/run.log
echo 10 > /proc/$p/autogroup 2>/dev/null
setsid nohup python3 tidy.py $ONET_ROOT/pid >> $ONET_ROOT/tidy.log 2>&1 < /dev/null &
echo $! > $ONET_ROOT/tidy.pid
