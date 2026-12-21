#!/bin/bash
# hbelig_run.sh - run hbelig for one work month
#
#   hbelig_run.sh -m YYYYMM [-f] [-n]
#
#     -m  work month to post (coverage is two months later)
#     -f  force, skip the already-posted and next-month checks
#     -n  no promote, leave everything in $HB_HOME/out
#
#   Scheduled 19:00 on the 22nd, or the next business day.
#   Log is $HB_HOME/log/hbelig_YYYYMM.log
#
# Lines 4 to 11 above are printed by usage() below, which picks them by LINE NUMBER. Do not
# add, remove or move a line before this point without changing usage() to match.
#
# PROGRAM DOCUMENT   HB-100, revision D or later, covers this script and hbelig.pl. "HB-100
# 8.x" below is an item in section 8.
#
# WHAT IT IS FOR
#   Monthly job for the Indiana Mechanical Trades Health Fund hour bank. Checks that the
#   programs are the approved ones, runs hbelig.pl, puts the new master in place of the old
#   one, and sends the list of covered members to the carrier pickup directory.
#
# FILES, under $HB_HOME (production is /apps/hb)
#   in    bin/hbelig.pl  bin/hbrules.tbl  bin/hbelig.manifest
#         data/bank.mast         hour bank master
#         data/hours.YYYYMM      hours file, left by the remittance system on the 20th
#   out   out/bank.new           new master, moved to data/bank.mast at the end
#         data/bank.mast.bak     the master as it was. One copy only, replaced on every run.
#         out/elig_YYYYMM.ext    covered members. A copy goes to xmit/ for the carrier.
#         out/elig_YYYYMM.rpt    register
#         out/elig_YYYYMM.exc    exceptions
#         log/hbelig_YYYYMM.log  log, added to on every run of the month
#
# SETTINGS from outside the script
#   HB_HOME  base directory, for a test copy
#   HB_DATE  run date YYYYMMDD, to get the same dates when a month is run for test
#
# RETURN CODES
#    0  hbelig.pl was started. IT DOES NOT MEAN THE RUN WORKED. See "return code" below.
#    2  bad or missing switch, usage printed
#    8  no hours file; nothing was changed
#   12  no bin directory, or a program or the rates table is not the one promoted; nothing
#       was changed
#   Codes 4 and 8 from hbelig.pl do not get through. A good run shows the three summary lines
#   on the screen and in the log. HBELIG ABORT, or no summary, means it failed (HB-100 6.1
#   and 6.3).
#
# REVISIONS   this script has no version number of its own. Full history in HB-100 section 7.
#   11/14  CR-2014-022  rates table passed to the program
#   10/20  CR-2020-021  messages on the screen as well as the log
#   04/22  CR-2022-003  manifest check; version on the log
#   02/23  CR-2023-004  -n and HB_DATE
#   09/24  CR-2024-015  exceptions by e-mail; backed out the same month
#   04/26  CR-2026-007  comments only, no statement changed

usage() { sed -n '4,11p' "$0" | cut -c3-; exit 2; }

# :- gives the value after it when HB_HOME is not set. HB_DATE below works the same way.
H=${HB_HOME:-/apps/hb}
MON= FORCE= NOPROM=
while getopts "m:fnh" c; do
    case $c in
        m) MON=$OPTARG ;;
        f) FORCE=-f ;;
        n) NOPROM=1 ;;
        *) usage ;;
    esac
done
[ -z "$MON" ] && usage

PGM=$H/bin/hbelig.pl
BANK=$H/data/bank.mast
HRS=$H/data/hours.$MON
RUL=$H/bin/hbrules.tbl
OUT=$H/out
LOG=$H/log/hbelig_$MON.log
DT=${HB_DATE:-$(date +%Y%m%d)}
# The version is the third word of the first line in hbelig.pl that starts "# VERSION".
VER=$(grep -m1 '^# VERSION' $PGM | awk '{print $3}')

mkdir -p $OUT $H/log $H/xmit
echo "== hbelig_run $MON $FORCE ver $VER $DT" >> $LOG

# Integrity check, audit finding 2021-06, CR-2022-003. The manifest holds an MD5 sum for
# hbelig.pl, hbelig_run.sh and hbrules.tbl. Operations makes a new one at each promotion. If
# any of the three is changed, even a comment, without a new manifest, the job stops here.
cd $H/bin || exit 12
if ! md5sum -c --quiet hbelig.manifest >> $LOG 2>&1; then
    echo "HBELIG manifest check failed, see $LOG"
    exit 12
fi

if [ ! -f $HRS ]; then
    echo "no hours file $HRS" | tee -a $LOG
    exit 8
fi

# Clear out this month's files from an earlier try, so that old output is not taken for new.
rm -f $OUT/bank.new $OUT/elig_$MON.*

# Run the program. Its messages go to the screen and the log (CR-2020-021).
#
# Return code: $? after a pipe belongs to the LAST command in it, here tee, which always
# works. rc is therefore 0 whatever hbelig.pl returned, and has been since October 2020.
perl $PGM -m $MON $FORCE -v $VER -d $DT \
     -b $BANK -h $HRS -r $RUL \
     -o $OUT/bank.new -x $OUT/elig_$MON.ext \
     -p $OUT/elig_$MON.rpt -e $OUT/elig_$MON.exc 2>&1 | tee -a $LOG
rc=$?

# hbelig.pl returns 0 for normal, 4 for normal with exceptions, 8 for stopped. This test is
# meant to stop the job on 8 and leave the master alone. Because rc is always 0 it NEVER
# STOPS THE JOB. After a failed run the lines below still move the good master to
# bank.mast.bak, put an incomplete bank.new or nothing at all in its place, and log "done
# rc=0". Do not run the job again before putting the good copy back: a second run can
# replace it. HB-100 6.3 has the steps, 8.2 the detail.
if [ $rc -ge 8 ]; then
    echo "HBELIG FAILED rc=$rc - master not changed" | tee -a $LOG
    exit $rc
fi
# -n stops here: the new files stay in out/ and the master and xmit/ are not touched.
[ -n "$NOPROM" ] && exit $rc

# New master in. The old one is kept as bank.mast.bak, over the one from last month.
mv -f $BANK $BANK.bak
mv -f $OUT/bank.new $BANK

# The carrier picks up from xmit/ at 06:00 the next morning. It is a full file: anyone not on
# it is terminated for the month.
cp $OUT/elig_$MON.ext $H/xmit/
echo "== hbelig_run $MON done rc=$rc" >> $LOG
exit $rc
