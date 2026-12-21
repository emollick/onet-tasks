#!/bin/bash
# the slow steps of a refresh, ahead of time: fetch finished tasks, name the kind of work, code the planted mistakes
cd /tmp/scratch/work
date -u +%T; python3 unpack2.py /home/study/rec | tail -2; python3 rasters.py put /home/study/rec /home/study/rasters | tail -1; ONET_ROOT=/home/study/kinds python3 kinds2.py /home/study/rec /home/study/kinds2.json --conc 8 | tail -2; python3 planted2.py /home/study/rec /home/study/planted2.json --conc 4 | tail -2; date -u +%T; echo READY
