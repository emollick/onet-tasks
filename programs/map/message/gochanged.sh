#!/bin/bash
# what the factory's revisions changed in the files (changed_run.py), beside the factory, at low priority. Does what is missing, every minute. usage: gochanged.sh [workers]
W=/tmp/scratch/work
pgrep -f "^python3 -u $W/changed_run.py" > /dev/null && { echo "already running"; exit; }
cd $W && setsid nohup nice -n 15 python3 -u $W/changed_run.py /mnt/shared/factory ${1:-1} 6000 >> /home/study/changed.log 2>&1 < /dev/null &
sleep 2; p=$(pgrep -f "^python3 -u $W/changed_run.py"); echo 12 > /proc/$p/autogroup; echo "started $p"
