#!/bin/bash
# One step for every helper machine (2026-12-11, 18:10Z). Nothing at work is stopped: the everyday run and the paper's repeats go on as they are.
#   1. Agents of the demanding run get a cleaner box: nothing new at the top of the disk, an empty /home, their own /run (common.py). Only that program starts again, and only while none of its agents is at work.
#   2. diskguard.py (from m2) runs beside the rest: with less than 3 GB free it stops the one agent whose private copy of the disk is the largest, and that agent is asked again.
#   3. Shows what earlier agents left at the top of the disk.
# usage: bash diskstep.sh <machine name>
N=$1; W=/home/study/onetcode; S=/mnt/shared/code; R=/home/study/run3
[ -n "$N" ] || { echo "usage: diskstep.sh <machine name>"; exit 1; }
cp $S/common.py $S/diskguard.py $S/HELPER.md $W/ && python3 -c "import ast;ast.parse(open('$W/common.py').read())" || { echo "COPYING FAILED"; exit 1; }
P=$(cat $R/pid 2>/dev/null); ours=""; [ -n "$P" ] && tr '\0' ' ' < /proc/$P/cmdline 2>/dev/null | grep -q "run2.py .*project-files/run3" && ours=1
if [ -n "$ours" ]; then
  n=$(pgrep -P $P -x unshare | wc -l)
  if [ $n -gt 0 ]; then echo "demanding run: $n agents are at work, so it was NOT started again. Run this script again when there are none."
  else kill -TERM $P; for i in 1 2 3 4 5; do sleep 1; kill -0 $P 2>/dev/null || break; done; kill -0 $P 2>/dev/null && kill -KILL $P; rm -f $R/pid; (cd $W && bash go3.sh $N); fi
else rm -f $R/pid; (cd $W && bash go3.sh $N); fi
if pgrep -f '^python3 .*diskguard.py' > /dev/null; then echo "guard: already running"; else (cd $W && setsid nohup python3 diskguard.py > /dev/null 2>&1 < /dev/null &); sleep 2; pgrep -f '^python3 .*diskguard.py' > /dev/null && echo "guard: started" || echo "GUARD DID NOT START"; fi
sleep 3; echo "last lines of the demanding run's log:"; tail -3 $R/run.log | cut -c1-300
echo "disk:"; df -h / | tail -1; echo "at the top of the disk and in /home (what is not listed here as normal was left by agents):"
du -xsh /home/* /* 2>/dev/null | sort -h | awk '{ if ($2 !~ "^/(bin|boot|dev|etc|home|lib|lib64|media|mnt|opt|proc|root|run|sbin|srv|sys|tmp|usr|var|work|old_root|nix|lost\\+found|container_info.json|bin.usr-is-merged|lib.usr-is-merged|sbin.usr-is-merged)$" && $2 !~ "^/home/(user|claude|ubuntu)$") print }' | tail -30
