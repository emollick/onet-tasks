#!/bin/bash
# every number of the site a second time, from the original answers and without the code of the site: the first tries, the team, the texts of the findings and the method page, the test on 200 pieces and the ten rounds. It only reads the site, so it can run beside the page tests
# usage: bash counts.sh <levels of the team that the site shows: h or eh, or - for none> > /home/study/an/counts.log 2>&1      about 9 minutes, ends with COUNTED
S=/tmp/scratch; H=/home/study; ON=${1#-}; say() { echo "$(date -u +%T) $*"; }
cd $H/recount; python3 recount.py raw > $H/an/count_raw.out 2>&1; python3 recount.py all $H/v > $H/an/count_all.out 2>&1; say "first tries: $(tail -2 $H/an/count_all.out | tr '\n' ' ' | cut -c1-400)"
for k in $(echo $ON | grep -o .); do python3 team.py raw $k 2 > $H/an/count_team_raw_$k.out 2>&1; python3 team.py all $H/v $k > $H/an/count_team_$k.out 2>&1; say "the team, $k: $(tail -4 $H/an/count_team_$k.out | tr '\n' ' ' | cut -c1-760)"; done
cd $S/shots; node ptext2.js 8130 findings 1280 2500 > $S/findings_live.txt; node ptext2.js 8130 about 1280 2500 > $S/about_live.txt
cd $H/recount; for p in pages pages2; do python3 $p.py $S/findings_live.txt $S/about_live.txt > $H/an/count_$p.out 2>&1; say "texts, $p.py: $(tail -1 $H/an/count_$p.out) $(grep -A1 DIFFERENT $H/an/count_$p.out | cut -c1-260 | tr '\n' ' ')"; done
python3 small.py raw 3 > $H/an/count_small_raw.out 2>&1; python3 small.py all $H/v $S/findings_live.txt $S/about_live.txt > $H/an/count_small.out 2>&1; say "the two small stages, small.py: $(tail -1 $H/an/count_small.out) $(grep -E 'DIFFERENT|NOT ON' $H/an/count_small.out | cut -c1-260 | tr '\n' ' ')"
for p in loop_count loop_count2; do timeout 900 python3 $p.py $H/v > $H/an/count_$p.out 2>&1; say "the test on 200 tasks and the ten rounds, $p.py: $(tail -1 $H/an/count_$p.out)"; done
say COUNTED
