#!/bin/bash
# One round: fetch, read, build and check what has been finished since the last time. Nothing is uploaded: read round.txt first, then run
#   python3 tools/new.py /mnt/shared/repo/findings/flags.jsonl scan_repo.jsonl --ok; python3 tools/upload.py /home/study/onet-tasks
# usage: round.sh [agents at a time] [nofetch]     nofetch: only build and check again what is here already
cd /home/study/pub; S=/mnt/shared; R=/home/study/onet-tasks
{ date -u; [ "$2" = nofetch ] || { bash refresh.sh ${1:-8}; python3 tools/redraw.py /home/study/pub; }; python3 tools/defang.py /home/study/pub; python3 tools/soften.py /home/study/pub; python3 tools/late.py /home/study/pub; python3 tools/others.py /home/study/pub; cp $S/outside/votes.csv $S/outside/results.json $S/outside/two_judges.json $S/outside/two_judges.csv outside/; cp $S/outside/demanding/votes.csv outside/votes_demanding.csv; [ -f $S/outside/everyday_msg/votes.csv ] && cp $S/outside/everyday_msg/votes.csv outside/votes_everyday_msg.csv
  echo "== build"; python3 tools/build.py /home/study/pub $R --procs 4 | grep -E "ERROR|DONE|Traceback"
  echo "== graded twice"; python3 tools/twice.py /home/study/pub $R
  echo "== the team of AIs"; python3 tools/factory.py /home/study/pub $R
  echo "== pages"; python3 tools/pages.py /home/study/pub $R
  echo "== answers that are not published"; python3 tools/hide.py $R
  echo "== planted program"; python3 tools/defang.py /home/study/pub $R
  echo "== files too big"; python3 tools/big.py $R
  echo "== check"; python3 tools/check.py $R
  echo "== lint"; python3 tools/lint.py $R
  echo "== scan"; python3 tools/scan.py scan_repo.jsonl $R
  echo "== new"; python3 tools/new.py $S/repo/findings/flags.jsonl scan_repo.jsonl
  echo "== upload would be"; python3 tools/upload.py $R --dry
  date -u; echo ROUND DONE; } > round.txt 2>&1
