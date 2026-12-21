#!/bin/bash
# every 20 minutes: sort the requests of newly finished tasks and give out what has to be graded again (round.py). Ends by itself when /home/study/msg/stop_rounds is there
while [ ! -e /home/study/msg/stop_rounds ]; do
  for k in everyday demanding; do
    run=$([ $k = everyday ] && echo run2 || echo run3); n=$(ls /mnt/shared/$run/s | grep -c '^[0-9]*\.tar$'); m=$(cat /home/study/msg/last_$k 2>/dev/null || echo 0)
    if [ "$n" != "$m" ]; then python3 /home/study/msg/round.py $k >> /home/study/msg/rounds.log 2>&1 && echo $n > /home/study/msg/last_$k; fi
  done
  sleep 1200
done
