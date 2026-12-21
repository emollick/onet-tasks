#!/bin/bash
# between two versions of the map: fetch what was finished since, name the kind of work, and put new third questions on the list (fix5.py answers them). Not while a build runs. usage: bash prep.sh > /home/study/an/prep.log
W=/tmp/scratch/work; H=/home/study
pgrep -f "an/final_build.sh|an/rest_build.sh" > /dev/null && { echo "a build is running"; exit 1; }
for k in everyday demanding; do while pgrep -f 'msg/round.py' > /dev/null; do sleep 5; done; python3 $H/msg/round.py $k | tail -1; done
bash $H/an/pre.sh | cut -c1-300; cd $W; python3 fixlist.py $H/rec $H/gdpc | tail -1; date -u +"%T PREPARED"
