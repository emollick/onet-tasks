#!/bin/bash
# STEP 25  Full backup of the new tables.   Host: kr-bio-db02   Sun 22 Nov 11:30, ~5 h 20
MINFREE=220 exec "$(dirname "$0")/17_full_backup.sh"
