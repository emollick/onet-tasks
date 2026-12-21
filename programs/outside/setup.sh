#!/bin/bash
# Prepares a machine to run the outside judges. Safe to run again.
set -e
S=/mnt/shared/outside/code; D=/home/study/outside; mkdir -p $D
bash /mnt/shared/code/setup.sh | tail -n 1
command -v bwrap >/dev/null || { apt-get update -qq >/dev/null 2>&1 || true; apt-get install -y -qq bubblewrap >/tmp/apt_bwrap.log 2>&1 || tail -n 3 /tmp/apt_bwrap.log; }
pip install -q requests jsonschema >/dev/null 2>&1 || true
cp $S/*.py $S/*.json $S/*.sh $D/; cd $D; python3 test_loop.py | tail -n 1
echo "ready: cd $D, then python3 outside.py check"
