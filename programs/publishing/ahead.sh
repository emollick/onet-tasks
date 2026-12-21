#!/bin/bash
# work ahead for the next step: fetch the demanding tasks that have been finished since, have them read, recognize the text in their scans and have that read too. Nothing is built. take_next.sh moves them to their place when a new map has them
# usage: ahead.sh [agents at a time]
cd /home/study/pub; bash prefetch.sh
export SCREEN_EFFORT=high
python3 tools/screen.py x/run3_next demanding screen/demanding ${1:-8} | tail -3
nice -n 10 python3 tools/ocr.py /home/study/pub 2 | tail -1
python3 tools/screen_scans.py /home/study/pub ${1:-8} | tail -2
python3 tools/flags.py screen /mnt/shared/repo/findings/flags.jsonl
echo $(date -u +%T) AHEAD DONE
