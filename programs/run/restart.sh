#!/bin/bash
# stop this machine's part of the run and start it again with the code in this folder. Finished steps are kept.
# usage: restart.sh <machine name>      all its programs: the everyday run, the demanding assignments and the paper's repeats
W=$(cd "$(dirname "$0")" && pwd)
for R in /home/study/run2 /home/study/run3; do
  P=$(cat $R/pid 2>/dev/null)
  if [ -n "$P" ] && kill -0 $P 2>/dev/null; then
    K=$(pgrep -P $P -x unshare | tr '\n' ' '); echo "stopping $P with $(echo $K | wc -w) agents at work"; kill -TERM $P; sleep 2; kill -0 $P 2>/dev/null && kill -KILL $P; for k in $K; do kill -KILL $k 2>/dev/null; done; sleep 1
  fi
  rm -f $R/pid
done
# what agents left in /root before each of them had its own copy of it: moved to where no agent can see it, nothing is deleted
for f in /root/*; do [ -e "$f" ] && mkdir -p /home/study/left && mv "$f" "/home/study/left/$(date +%H%M%S).$(basename "$f")" && echo "moved $f to /home/study/left"; done
bash $W/go.sh $1; bash $W/go3.sh $1
[ -f /home/study/rep_new/pid ] && bash /mnt/shared/paper/repeats/gorep.sh $1 fresh  # the two programs for the paper's repeats, where they were started
