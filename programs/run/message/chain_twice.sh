#!/bin/bash
# the second look at 150 everyday and then 150 demanding pieces (twice_msg.py): starts each part, keeps it going, and ends when both are complete. One copy at a time.
R=/mnt/shared/regrade; n() { ls $R/twice_$1/t 2>/dev/null | grep -c '^[0-9]*\.tar\.zst$'; }
while :; do
  e=$(n e); h=$(n h); k=
  if [ $e -lt 150 ]; then k=e; elif [ $h -lt 150 ]; then k=h; fi
  [ -z "$k" ] && { echo "$(date -u +%T) both complete: $e and $h"; exit; }
  if [ "$k" = h ] && [ -f /home/study/regrade_twice_e/pid ]; then p=$(cat /home/study/regrade_twice_e/pid); tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | grep -q twice_msg.py && { echo "$(date -u +%T) everyday complete: $e, its program ends"; kill $p; sleep 20; }; fi
  bash /home/study/an/gotwice.sh $k | grep -v "already running" | sed "s/^/$(date -u +%T) $k /"
  pgrep -f "^python3 -u /home/study/an/low.py" > /dev/null || (setsid nohup nice -n 5 python3 -u /home/study/an/low.py >> /home/study/an/low.log 2>&1 < /dev/null &)
  sleep 120
done
