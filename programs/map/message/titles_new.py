"""titles in the built map that nobody has read yet. usage: titles_new.py [save-as.json]"""
import json, sys
seen = {}
import glob
for f in ['/home/study/an/titles_all.json'] + sorted(glob.glob('/home/study/an/newtitles[0-9]*.json')): seen.update(json.load(open(f)) if isinstance(json.load(open(f)), dict) else {})
R = json.load(open('/home/study/v/data/results.json')); now = {l + i: r[2] for l in 'eh' for i, r in R[l].items()}
new = {k: t for k, t in now.items() if seen.get(k) != t}; print(len(now), 'titles,', len(new), 'not read yet')
for k, t in sorted(new.items(), key=lambda x: x[1]): print(k, t)
if len(sys.argv) > 1: json.dump(new, open(sys.argv[1], 'w'), ensure_ascii=False)
