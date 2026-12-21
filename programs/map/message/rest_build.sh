#!/bin/bash
# the last part of final_build.sh, from the build on, after the data have been fetched. usage: bash rest_build.sh > /home/study/an/final.log
S=/tmp/scratch; W=$S/work; H=/home/study; RG=/mnt/shared/regrade; C=/mnt/shared/code
say() { echo "$(date -u +%T) $*"; }; stop() { say "STOPPED: $*"; exit 1; }
open() { python3 - "$1" <<'P'
import json, os, sys
d = '/mnt/shared/regrade/' + sys.argv[1]; w = json.load(open(d + '/why.json')); t = {f.split('.')[0] for f in os.listdir(d + '/t') if f.endswith('.zst')}; print(len([i for i in w if str(i) not in t]))
P
}
X=$(bash $H/an/pagecode.sh) || stop "page code: $X"; say "$X"  # the page code is edited in v7
bash $H/t4/local.sh > $H/an/local.log 2>&1 || stop "local.sh: $(tail -2 $H/an/local.log)"; grep -q "second: 837 tasks" $H/an/local.log || stop "the second opinion does not have its 837 tasks"; say "built"; head -2 $H/an/local.log | cut -c1-500
x=$(grep -h LOOK $H/an/local.log | head -5 | cut -c1-400); [ -z "$x" ] || say "$x"
say "$(python3 $H/an/straywords.py $H/about2.html $H/findings2.json $H/v/data/second.json)"
bash $S/sh24/tests.sh > $S/sh24/tests_final.log 2>&1; for f in row rowflat smoke others hours tableaddr addr toc tocsmall $(cd $S/sh24; ls crew[0-9]*.txt | sed 's/\.txt//') hidden save legible; do say "test $f: $(tail -1 $S/sh24/$f.txt | cut -c1-200)"; done
cd $H/v; n=$(grep -rlE "[Tt]he-earlier-name|the-account-that-runs-this|[Tt]he-account|session_0|cmsg_|cse_0|/home/study|/mnt/project|scratchpad|the-chat-system|onetcode|run2/t" --include=*.js --include=*.json --include=*.html --include=*.css --include=*.csv . | wc -l); say "files with a private trace: $n"; [ $n -gt 0 ] && grep -rlE "[Tt]he-earlier-name|the-account-that-runs-this|[Tt]he-account|session_0|cmsg_|cse_0|/home/study|/mnt/project|scratchpad|the-chat-system|onetcode|run2/t" --include=*.js --include=*.json --include=*.html --include=*.css --include=*.csv . | head
say "files with more than one hard link: $(find $H/v -type f -links +1 | wc -l)"
python3 $H/an/models.py | grep LOOK || say "no task with another model to look at"
cd $W; python3 pics.py $H/v $H/pics/pics.json > $H/an/pics.out; say "$(tail -1 $H/an/pics.out | cut -c1-300)"
# the form that goes to claude.ai (live.py): texts and tables packed, most pictures elsewhere
pkill -f "live.py serve 8150"; (setsid python3 live.py serve 8150 $H/v > $H/live8150.log 2>&1 &); sleep 2; cd $S/shots; say "packed form: $(node packed.js 8150 | tr '\n' ';' | cut -c1-600)"; say "packed form, every view: $(node smoke.js 8150 2>&1 | tail -1)"
cd $W; python3 changes.py $H/v $H/published.json > $H/an/changes.txt; say "$(grep '^#' $H/an/changes.txt | cut -c1-200 | tr '\n' ' ')"
say "READY TO UPLOAD"
