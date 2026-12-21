#!/bin/bash
# read everything that has been unpacked and not been read yet; results also go to the shared folder
cd /home/study/pub; export SCREEN_EFFORT=high
python3 tools/screen.py x/run2 everyday screen/everyday ${1:-8}
python3 tools/screen.py x/run3 demanding screen/demanding ${1:-8}
python3 tools/screen.py x/run1 demanding screen/demanding ${1:-8}
echo ALL READ
