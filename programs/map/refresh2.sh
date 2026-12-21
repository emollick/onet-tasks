#!/bin/bash
# Bring everything that is finished into the site. usage: refresh2.sh [extra build2 options, e.g. --repack]
set -e; W=$(cd "$(dirname "$0")" && pwd); cd $W; H=/home/study
python3 unpack2.py $H/rec; ONET_ROOT=$H/kinds python3 kinds2.py $H/rec $H/kinds2.json --conc 6; python3 planted2.py $H/rec $H/planted2.json --conc 4; python3 gdpget.py $H/gdpc
python3 twice.py $H/rec $H/twice.json
python3 findings2.py $H/rec $H/gdpc $H/kinds2.json $H/v/data/map.json ${SAY:-$H/say2.json} $H/findings2.json $H/pro.json > $H/findings2.log; head -1 $H/findings2.log
python3 about2.py $H/rec $H/gdpc $H/findings2.json $H/pro.json $H/about2.html
python3 build2.py $H/rec $H/v --about $H/about2.html --findings $H/findings2.json --pro $H/pro.json "$@"
python3 export2.py $H/rec $H/v $H/kinds2.json $H/results2 $H/v/data
python3 other2.py $H/v/data/map.json $H/v/data/other.json | tail -1
python3 parts2.py $H/partly.json $H/v/data/map.json $H/v/data/other.json $H/v/data/parts.json
python3 second2.py /mnt/shared/outside $H/v $H/results2
echo '{}' > $H/v/data/pics.json  # only the version on claude.ai keeps pictures elsewhere (pics.py, changes.py)
