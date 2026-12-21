#!/bin/bash
# the paper's repeats, once no machine has agents at work on them: read again what a second machine replaced later (recheck.py), sort the last requests, wait for the second gradings, put them in place
# usage: final_rep.sh <UTC time at which it goes on in any case, such as 2045>
H=/home/study; P=/mnt/shared/paper/repeats; RG=/mnt/shared/regrade; say() { echo "$(date -u +%T) $*"; }
state() { python3 - <<'P'
import json, glob, time
a = b = 0
for k in ('new', 'again'):
    for f in glob.glob(f'/mnt/shared/paper/repeats/{k}/status/*.json'):
        try: d = json.load(open(f))
        except Exception: continue
        if time.time() - d['t'] < 720: a += d['active'] + d['queued']; b += 1
print(a if b >= 8 else 999)
P
}
while :; do n=$(ls $P/new/t | wc -l); a=$(ls $P/again/t | wc -l); w=$(state); [ $n -ge 149 ] && [ $a -ge 149 ] && [ $w -eq 0 ] && break; [ $(date -u +%H%M) -ge $1 ] && break; sleep 30; done
say "new $n, again $a, agents at work $w"; touch $H/msg/stop_rounds_rep
for k in new again; do while pgrep -f 'msg/round.py' > /dev/null; do sleep 5; done; python3 $H/msg/recheck.py $k --fix 2>&1 | cut -c1-900; python3 $H/msg/round.py $k 12 | tail -1; done
for i in $(seq 1 160); do o=$(python3 - <<'P'
import json, os
n = 0
for k in ('new', 'again'):
    d = '/mnt/shared/regrade/' + k; w = json.load(open(d + '/why.json')) if os.path.exists(d + '/why.json') else {}; t = {f.split('.')[0] for f in os.listdir(d + '/t') if f.endswith('.zst')} if os.path.isdir(d + '/t') else set(); n += len([i for i in w if str(i) not in t])
print(n)
P
); [ "$o" = 0 ] && break; sleep 15; done; say "second gradings still open: $o"
for k in new again; do python3 /mnt/shared/code/regrade.py merge $RG/$k $P/$k | tail -2; done
say "REPEATS READY: new $(ls $P/new/s | grep -c '^[0-9]*.tar$'), again $(ls $P/again/s | grep -c '^[0-9]*.tar$')"
