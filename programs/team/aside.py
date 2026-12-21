"""Pieces in which the AI put a file that was asked for outside output/ while it revised, so that the program did not keep it and the graders found it missing (seen by m10 on 2026-12-13: a reviewer says that a file is not for the person who gets the message, and the prompt says that output/ holds exactly the files that go out).
usage: aside.py [stage] [--long]      Sign: an answer to a comment speaks of a place outside output/, and the last version has fewer files than the first try or a mistake that matters is a missing file"""
import json, pathlib, re, sys
from concurrent.futures import ThreadPoolExecutor
S = pathlib.Path('/mnt/shared/factory'); a = [x for x in sys.argv[1:] if x[:2] != '--']; AWAY = re.compile(r'outside (?:of )?(?:the )?`?output|out of (?:the )?`?output|beside (?:the )?`?output|not in (?:the )?`?output|no longer in (?:the )?`?output|(?:moved|taken|took|removed|kept|keep|held|pulled)\b[^.;]{0,80}\b(?:from|out of|outside) (?:the )?`?output|[a-z]+_only/|/work/(?!output)', re.I); GONE = re.compile(r'missing|not (?:been )?(?:supplied|included|provided|attached|there|handed)|no (?:such )?file|absent|never supplied|without (?:the|a) file', re.I)


def real(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v


def aside(r):
    """None, or (how many files less, the answers that say so, the mistakes that matter about a missing file)"""
    last = real(r, list(r['versions'])[-1]); o, x = r['versions']['O'], r['versions'][last]
    said = [a_.get('why', '') for v, y in r['versions'].items() if v != 'O' and y.get('same', v) == v for a_ in y.get('answers') or [] if isinstance(a_, dict) and AWAY.search(a_.get('why', ''))]; miss = [m[0] for m in x.get('mistakes') or [] if m[2] and m[1] == 'missing' and re.search(r'\bfile|document|notes?\b|messages?\b|workbook|letter|sheet|memo', m[0], re.I) and GONE.search(m[0])]; less = o['files'] - x['files']
    return (less, said, miss) if said and (less > 0 or miss) else None
if __name__ == '__main__':
    for s in a or ['demanding', 'everyday']:
        F = sorted((S / s / 'r').glob('*.json')) if (S / s / 'r').exists() else []
        with ThreadPoolExecutor(12) as ex: R = list(ex.map(lambda f: json.loads(f.read_text()), F))
        L = [(r, q) for r in R if (q := aside(r))]; hit = [x for x in L if x[1][2]]; print(f'{s}: {len(R)} pieces; a file was put outside output/ in {len(L)}, and in {len(hit)} the graders found it missing: {[r["id"] for r, _ in hit]}; only fewer files: {[r["id"] for r, q in L if not q[2]]}')
        if '--long' in sys.argv:
            for r, q in L: v = r['versions']; w = v[real(r, list(v)[-1])]; print('\n', r['id'], r['title'], '| files', v['O']['files'], '->', w['files'], '| minutes', v['O']['left'], '->', w['left'], '| mistakes that matter', v['O']['matter'], '->', w['matter']); [print('    said:', x[:260]) for x in q[1]]; [print('    missing:', x[:260]) for x in q[2]]
        less = [r['id'] for r in R if r['versions'][real(r, list(r['versions'])[-1])]['files'] < r['versions']['O']['files'] and not aside(r)]; print('   fewer files, but no word about it:', less)
