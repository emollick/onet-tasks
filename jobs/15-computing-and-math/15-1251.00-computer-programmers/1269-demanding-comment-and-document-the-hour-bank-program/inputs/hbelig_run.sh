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

usage() { sed -n '4,11p' "$0" | cut -c3-; exit 2; }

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
VER=$(grep -m1 '^# VERSION' $PGM | awk '{print $3}')

mkdir -p $OUT $H/log $H/xmit
echo "== hbelig_run $MON $FORCE ver $VER $DT" >> $LOG

# audit - programs must match what was promoted
cd $H/bin || exit 12
if ! md5sum -c --quiet hbelig.manifest >> $LOG 2>&1; then
    echo "HBELIG manifest check failed, see $LOG"
    exit 12
fi

if [ ! -f $HRS ]; then
    echo "no hours file $HRS" | tee -a $LOG
    exit 8
fi

rm -f $OUT/bank.new $OUT/elig_$MON.*

perl $PGM -m $MON $FORCE -v $VER -d $DT \
     -b $BANK -h $HRS -r $RUL \
     -o $OUT/bank.new -x $OUT/elig_$MON.ext \
     -p $OUT/elig_$MON.rpt -e $OUT/elig_$MON.exc 2>&1 | tee -a $LOG
rc=$?

# 0 ok, 4 exceptions, 8 and up stop here, nothing promoted
if [ $rc -ge 8 ]; then
    echo "HBELIG FAILED rc=$rc - master not changed" | tee -a $LOG
    exit $rc
fi
[ -n "$NOPROM" ] && exit $rc

# new master in, keep the old one
mv -f $BANK $BANK.bak
mv -f $OUT/bank.new $BANK

# carrier pickup is 06:00
cp $OUT/elig_$MON.ext $H/xmit/
echo "== hbelig_run $MON done rc=$rc" >> $LOG
exit $rc
