#!/bin/bash
# grade again with the message, on this machine. usage: goregrade.sh everyday|demanding|check|new|again
export ONET_CODE=/home/study/onetcode ONET_ROOT=/home/study/regrade_$1 REGRADE_FROM=/mnt/shared/run2; O=order.json; [ "$1" = demanding ] && export ONET_LEVEL=hard REGRADE_FROM=/mnt/shared/run3
case $1 in new|again) export REGRADE_FROM=/mnt/shared/paper/repeats/$1; O=/mnt/shared/paper/repeats/repeat_order.json;; esac
mkdir -p $ONET_ROOT; cd $ONET_CODE
if [ -f $ONET_ROOT/pid ] && tr '\0' ' ' < /proc/$(cat $ONET_ROOT/pid)/cmdline 2>/dev/null | grep -q regrade.py; then echo "already running as $(cat $ONET_ROOT/pid)"; exit; fi
setsid nohup python3 /mnt/shared/code/regrade.py --order $O --name m1 --shared /mnt/shared/regrade/$1 --conc 0 >> $ONET_ROOT/run.log 2>&1 < /dev/null &
echo $! > $ONET_ROOT/pid; sleep 5; kill -0 $(cat $ONET_ROOT/pid) && echo "started $(cat $ONET_ROOT/pid)" || tail -5 $ONET_ROOT/run.log
setsid nohup python3 tidy.py $ONET_ROOT/pid >> $ONET_ROOT/tidy.log 2>&1 < /dev/null &
echo $! > $ONET_ROOT/tidy.pid
