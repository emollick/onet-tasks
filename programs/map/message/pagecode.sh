#!/bin/bash
# the page code of the site: v7 (the one to edit), and with the second layer on top (v8/patch8.py) when code/state.py has TEAM_ON. Used by the two build scripts. Ends with an error if a part fails
W=/tmp/scratch/work; H=/home/study
rm -rf $H/v7/data; cd $W; ON=$(python3 -c "import state; print(getattr(state, 'TEAM_ON', ''))") || exit 1
if [ -z "$ON" ]; then cp $H/v7/* $H/v/ && echo "page code: one try"; exit; fi
python3 $H/v8/patch8.py > $H/an/patch8.log 2>&1 || { echo "patch8.py: $(tail -1 $H/an/patch8.log)"; exit 1; }
cp $H/v8/site/*.* $H/v/ && echo "page code with the second layer ($ON): $(tail -1 $H/an/patch8.log)" && python3 team_site.py $H/rec $H/v | grep -E 'LOOK|^without a result|^team:'  # once before the texts are written: about2.py needs team_sum.json
