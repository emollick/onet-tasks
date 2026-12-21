"""How the partly-computer tasks split (partly.py), for the map.
usage: parts2.py <partly.json> <data/map.json> <data/other.json> <out data/parts.json> [--pretend]
other.json gets s: one character for each task in the map's order, - or a letter (a = 5% of the time is computer work, b = 10%, ...). parts.json: the two parts in words, for the partly tasks in the same order."""
import json, random, sys
P = json.load(open(sys.argv[1])); M = json.load(open(sys.argv[2])); O = json.load(open(sys.argv[3])); ids = [i for k, i in enumerate(M['id']) if M['k'][k] == 1]; miss = [i for i in ids if len(P.get(str(i), {}).get('votes', [])) < 3]
if miss and '--pretend' in sys.argv:  # only to try the page out
    R = random.Random(1); some = list(P.values())
    for i in ids: P.setdefault(str(i), {**R.choice(some), 'percent': R.choice([15, 25, 30, 40, 45, 50, 60, 65, 75])})
elif miss: sys.exit(f'{len(miss)} of {len(ids)} tasks lack three answers, such as {miss[:5]}')
let = lambda v: chr(96 + max(1, min(19, round(v / 5)))); O['s'] = ''.join(let(P[str(i)]['percent']) if M['k'][k] == 1 else '-' for k, i in enumerate(M['id']))
json.dump(O, open(sys.argv[3], 'w'), separators=(',', ':')); json.dump([[P[str(i)]['computer'], P[str(i)]['other']] for i in ids], open(sys.argv[4], 'w'), separators=(',', ':'), ensure_ascii=False)
v = [P[str(i)]['percent'] for i in ids]; print(len(ids), 'partly tasks, mean share', round(sum(v) / len(v), 1), 'pretend' if miss else '')
