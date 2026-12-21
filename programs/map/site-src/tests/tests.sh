#!/bin/bash
# the page tests of the build, side by side (one after the other they took 37 minutes, and with both kinds of work of the team twice as long): the pages of the reviewed work in several parts that two workers take one after the other, and everything else in a row of its own. When that row is through, it helps with the parts
# usage: tests.sh [port, 8130 if not named] [folder for what they say, this one if not named] [folder of the site, /home/study/v if not named]     PARTS=6 in front: how many parts
P=${1:-8130}; O=${2:-/tmp/scratch/sh24}; V=${3:-/home/study/v}; N=${PARTS:-6}; K=/tmp/scratch/sh24/keep; mkdir -p $O $K; cd /tmp/scratch/shots
rm -rf $O/part $O/crew[0-9]*.txt; mkdir $O/part
t() { local f=$1 a=$(date -u +%T); shift; node "$@" > $O/$f.txt 2>&1; echo "$a $f $? until $(date -u +%T)"; }
parts() { local i; for i in $(seq 1 $N); do mkdir $O/part/$i 2> /dev/null && t crew$i crew.js $P $i/$N $K/passed.json; done; }  # pages that passed before and have not changed since (keep/passed.json) are not opened again
parts & parts &
(t row rowtest.js $P; t rowflat rowtest.js $P flat; t smoke smoke.js $P; t others others.js $P; t hours hours.js $P; t tableaddr tableaddr.js $P; t addr addr.js $P; t toc toc.js $P; t tocsmall toc.js $P 390 800; t hidden hidden.js $P; t save save.js $P $V $(dirname $V)/results2; python3 ctrl_list.py $V > /dev/null; t legible legible.js $P all; parts) &
wait; python3 $K/../keep.py $K; echo ALLTESTS
