"""Adds people's votes from the blind rating page to the results. Works on what the page keeps; asks nobody anything.
usage: human_votes.py <file> [<file> ...]      then: outside.py report
A file holds votes as the page's database gives them (one JSON object per line, or a list), or the text that "Copy my votes" puts on the clipboard. Only here the works get their makers back: human/key.json says which of the two was the professional's, and it is never on the page.
Each judged request gives four records, with the same columns as the AI judges' votes: the side by side choice, what is left to do on each of the two works, and the hours from scratch. Give the files of every person each time: human/votes.json is written anew."""
import json, os, pathlib, sys
HOME = pathlib.Path(os.environ.get('OUTSIDE_HOME', '/mnt/shared/outside')); ASP = ('accuracy', 'coverage', 'judgment', 'clarity', 'finish')


def found(x):
    """every vote in a piece of JSON, however it is wrapped"""
    if isinstance(x, dict):
        if 'item' in x and 'prefer' in x: yield x
        else:
            for v in x.values(): yield from found(v)
    elif isinstance(x, list):
        for v in x: yield from found(v)


def read(f):
    t = pathlib.Path(f).read_text()
    try: return list(found(json.loads(t)))
    except ValueError: pass
    L = []
    for l in t.splitlines():
        try: L += found(json.loads(l.strip().rstrip(',')))
        except ValueError: pass
    return L


def records(v, key):
    k = key[v['item']]; made = {'A': k[v['A']], 'B': k[v['B']]}; base = f"{k['set']}/{k['task']}"; who = dict(judge=(v.get('name') or '').strip() or f"person {v.get('by', '')[-4:]}".strip(), knows=v.get('knows', ''), when=v.get('when', ''), question=v.get('question', '')); s = v.get('secs') or [0, 0, 0]; ai = next(x for x in made.values() if x != 'human')
    yield dict(who, piece=f'{base}/{ai}', way='side', A=made['A'], B=made['B'], **{a: v.get(a) for a in ASP}, prefer=v['prefer'], accept_A=v.get('accept_A') == 'yes', accept_B=v.get('accept_B') == 'yes', why=v.get('why', ''), seconds=s[1])
    for L in 'AB':
        left = v.get(f'left_{L}')
        if left: yield dict(who, piece=f'{base}/{made[L]}', way='left', left=left, todo=[dict(what=(v.get(f'todo_{L}') or 'not said').strip(), minutes=v.get(f'mins_{L}') or 0)] if left == 'some work' else [], hours=v['hours'], why=v.get('why', ''), seconds=s[2])
    yield dict(who, piece=f'{base}/{ai}', way='hours', hours=v['hours'], why='', seconds=s[0])


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    key = json.loads((HOME / 'human/key.json').read_text()); V = {}
    for f in sys.argv[1:]:
        for v in read(f):
            if v['item'] not in key: print('skipped: no such request', v['item']); continue
            k = (v.get('by') or v.get('name'), v['item'])      # one vote per person and request, the latest
            if k not in V or v.get('when', '') > V[k].get('when', ''): V[k] = v
    ids = {}
    for v in V.values(): ids.setdefault((v.get('name') or '').strip(), set()).add(v.get('by') or '')
    for v in V.values():      # two people with the same name or initials stay two judges
        n = (v.get('name') or '').strip()
        if len(ids[n]) > 1 and v.get('by'): v['name'] = f"{n or 'person'} ({v['by'][-4:]})"
    R = [r for k in sorted(V, key=str) for r in records(V[k], key)]; f = HOME / 'human/votes.json'; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(R, indent=1, ensure_ascii=False))
    print(f"{len(V)} judged requests by {len({r['judge'] for r in R})} people, {len(R)} records in {f}. Now run: python3 outside.py report")


if __name__ == '__main__': main()
