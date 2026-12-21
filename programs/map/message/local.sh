#!/bin/bash
# the steps of refresh2.sh after kinds2.py, for a quick rebuild
set -e; cd /tmp/scratch/work; H=/home/study
python3 gdpget.py $H/gdpc | tail -1
python3 twice.py $H/rec $H/twice.json
python3 twice_sum.py $H/rec $H/twice_msg.json  # the same work graded a second time (twice_msg.py)
python3 findings2.py $H/rec $H/gdpc $H/kinds2.json $H/v/data/map.json $H/say2.json $H/findings2.json $H/pro.json > $H/findings2.log; head -1 $H/findings2.log | cut -c1-600
python3 about2.py $H/rec $H/gdpc $H/findings2.json $H/pro.json $H/about2.html
python3 build2.py $H/rec $H/v --about $H/about2.html --findings $H/findings2.json --pro $H/pro.json "$@"
python3 export2.py $H/rec $H/v $H/kinds2.json $H/results2 $H/v/data
python3 other2.py $H/v/data/map.json $H/v/data/other.json | tail -1
python3 parts2.py $H/partly.json $H/v/data/map.json $H/v/data/other.json $H/v/data/parts.json
python3 second2.py /mnt/shared/outside $H/v $H/results2
python3 team_site.py $H/rec $H/v  # the tasks whose work was also reviewed and revised, step by step
echo '{}' > $H/v/data/pics.json  # only the version on claude.ai keeps pictures elsewhere (pics.py, changes.py)
