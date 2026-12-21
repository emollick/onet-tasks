#!/bin/bash
# The second round of goes for pieces that the safety filter stopped (PLAN.md, "Seen while it runs", 8): the same question, the same model, the same nine goes, once more at the end of the stage. To be run on the machine that has the pieces.
# usage: bash /mnt/shared/factory/code/lead/second_goes.sh <machine name, such as m4> <stage> <task number> ...
# Each piece goes on in a folder of its own (go_on.py), beside the machine's other work. If it is stopped again it ends by itself after about five minutes; if not, it goes on to its end, which takes two to three hours.
S=/mnt/shared/factory; B=/home/study/factory; N=$1; s=$2; shift 2; mkdir -p /home/study/go_on; cd /home/study
[ -n "$N" ] && [ -n "$s" ] && [ -n "$1" ] || { sed -n 3,4p "$0"; exit 1; }
grep -q switchModelsOnFlag $B/run/common.py && grep -q ONE_MODEL $B/code/stream.py || { echo "NOT STARTED: the programs on this machine are older than the setting that keeps other models out"; exit 1; }
for i in "$@"; do
  L=/home/study/go_on/$s.$i.log
  pgrep -f "go_on.py $s $i " > /dev/null && { echo "$i: runs already"; continue; }
  [ -f "$S/$s/t/$i.tar.zst" ] && { echo "$i: is finished already"; continue; }
  D=$(python3 -B $S/code/lead/go_on.py $s $i --name $N --dry 2>&1 | tail -n 1)
  case "$D" in *"programs as in the finished pieces: True"*"marks of others: []"* | *"programs as in the finished pieces: ['common.py', 'stream.py']"*"marks of others: []"*) ;; *) echo "$i: NOT STARTED, look at this: ${D:0:600}"; continue;; esac
  setsid nohup nice -n 5 python3 -B $S/code/lead/go_on.py $s $i --name $N >> $L 2>&1 < /dev/null &
  echo "$i: started, log $L"
done
