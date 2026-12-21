"""The same search as scan.py, in the text that ocr.py recognized in scanned pages and pictures: names, keys, paths and account details that only a person would see in a picture. Also numbers of prescribers and of people that look real.
usage: scan_ocr.py <working folder>     prints what is found, by assignment"""
import collections, pathlib, re, sys
W = pathlib.Path(sys.argv[1]).resolve(); sys.argv = sys.argv[:1]; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N, ocr
from scan import PAT
DEA = re.compile(r'(?<![A-Z0-9])([ABCDEFGHJKLMPRSTUX][A-Z9])\s?(\d{7})(?![0-9A-Z])')
def valid(d): d = [int(c) for c in d]; return (d[0] + d[2] + d[4] + 2 * (d[1] + d[3] + d[5])) % 10 == d[6]


C = collections.Counter(); n = 0
for l, r in [*N.DIR.items(), ('h', 'run3_next')]:
    for d in sorted((W / 'x' / r).iterdir(), key=lambda p: p.name) if (W / 'x' / r).exists() else ():
        for s in ('a/assignment/inputs', 'real/sub'):
            for p in (d / s).rglob('*') if (d / s).exists() else ():
                if not p.is_file() or p.suffix.lower() not in ocr.PIC | ocr.BOX | {'.pdf'}: continue
                t = ocr.text(p); n += bool(t)
                if not t: continue
                for k, q in PAT.items():
                    if k == 'license': continue
                    H = {m.group(0).decode('utf-8', 'replace') for m in q.finditer(t.encode())}
                    if H: C[k] += 1; print(k, l + d.name, p.name, len(H), sorted(H)[:4], flush=True)
                H = {m.group(0) for m in DEA.finditer(t) if valid(m.group(2)) and 'DEA' in t[max(0, m.start() - 80):m.start()]}
                if H: C['dea'] += 1; print('dea', l + d.name, p.name, len(H), sorted(H)[:4], flush=True)
print('DONE', n, 'files with recognized text', dict(C))
