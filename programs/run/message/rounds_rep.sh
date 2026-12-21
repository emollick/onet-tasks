#!/bin/bash
# the same as rounds.sh for the paper's repeats: sort the requests of newly finished ones and give out what has to be graded again. Ends by itself when both are complete (150 each) or /home/study/msg/stop_rounds_rep is there
# usage: setsid nohup bash rounds_rep.sh > /dev/null 2>&1 < /dev/null &
while [ ! -e /home/study/msg/stop_rounds_rep ]; do
  all=0
  for k in new again; do
    n=$(ls /mnt/shared/paper/repeats/$k/s 2>/dev/null | grep -c '^[0-9]*\.tar$'); m=$(cat /home/study/msg/last_$k 2>/dev/null || echo 0); all=$((all+n))
    if [ "$n" != "$m" ]; then python3 /home/study/msg/round.py $k 8 >> /home/study/msg/rounds_rep.log 2>&1 && echo $n > /home/study/msg/last_$k; bash /home/study/msg/goregrade.sh $k >> /home/study/msg/rounds_rep.log 2>&1; fi
  done
  [ $all -ge 300 ] && break
  sleep 600
done
echo "$(date -u +%T) rounds_rep ended with $all results" >> /home/study/msg/rounds_rep.log
