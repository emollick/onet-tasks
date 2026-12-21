"""Could the graders of a reviewed version tell that there had been an earlier one? They are not told, and the AI is told to keep it out of its files and its message. Written on 2026-12-14, after the demanding level had been counted (a check that nobody had planned).
usage: factory_blind.py <results folder> --factory DIR [--show LEVEL]      DIR holds light copies (lean.py) of released stages only
Reads the message that went out with the first try and with the last version of every piece that the reviewers changed. Counts (1) messages with words for an earlier or a corrected version, (2) messages that name a file whose name hints at a version, in both. Most such words are about the client's own drafts, so the first tries are the yardstick. --show prints every place that only the last version has, to be read by eye
-> <results>/factory_blind.json: {level: {pieces, words: {O, R, only_R}, names: {O, R, only_R}}}, counts of messages"""
import argparse, concurrent.futures as cf, io, json, pathlib, re, subprocess, tarfile
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--factory', required=True); ap.add_argument('--show'); A = ap.parse_args(); X, F = pathlib.Path(A.data), pathlib.Path(A.factory); LAST = dict(everyday='F1', demanding='F2')
SAYS = re.compile('|'.join([r"\b(?:earlier|previous|prior|first|initial|last|older|original)\s+(?:version|draft|attempt|submission)\b", r"\b(?:revised|corrected|updated|improved|fixed|new|final)\s+(?:version|draft)\b", r"\b(?:this|the)\s+(?:new version|updated version|latest version)\b", r"\b(?:I|we) (?:had|was|were) (?:wrong|mistaken)\b|\bmy (?:earlier|previous|original)\b|\bI (?:previously|originally|initially)\b"]), re.I)
FILE = re.compile(r"[\w][\w\-. ()&']{1,80}?\.(?:docx|xlsx|pdf|pptx|csv|md|txt|html|py|zip|png|svg|eml|dxf|sql|json)\b", re.I); HINT = re.compile(r"(?:^|[_\-. ])(?:v\d+|ver\d*|rev(?:ised|ision)?\d*|final|corrected|updated|new)(?=[_\-. ])", re.I)


def notes(f):
    b = subprocess.run(['zstd', '-dc', str(f)], capture_output=True).stdout
    with tarfile.open(fileobj=io.BytesIO(b)) as z: return {m.name.split('/')[1]: z.extractfile(m).read().decode('utf-8', 'replace') for m in z if m.isreg() and m.name.endswith('/sub/note.md')}


def one(f, last):
    r = json.loads(f.read_text()); v = last
    if last not in r['versions']: return None
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    if v == 'O': return None
    n = notes(f.parent.parent / 't' / f'{f.stem}.tar.zst'); return (int(f.stem), n['O'], n[v]) if 'O' in n and v in n else (int(f.stem), None, None)


O = {}
for lv, last in LAST.items():
    L = sorted((F / lv / 'r').glob('*.json'), key=lambda f: int(f.stem))
    if not L: continue
    with cf.ThreadPoolExecutor(6) as e: R = [x for x in e.map(lambda f: one(f, last), L) if x]
    o = dict(pieces=0, without_message=sum(x[1] is None for x in R), words=dict(O=0, R=0, only_R=0), names=dict(O=0, R=0, only_R=0)); named = lambda t: any(HINT.search(x.group(0)) for x in FILE.finditer(t))
    for i, a, b in R:
        if a is None: continue
        o['pieces'] += 1
        for k, g in (('words', lambda t: bool(SAYS.search(t))), ('names', named)):
            x, y = g(a), g(b); o[k]['O'] += x; o[k]['R'] += y; o[k]['only_R'] += y and not x
            if y and not x and A.show == lv and k == 'words': m = SAYS.search(b); print(i, '…', re.sub(r'\s+', ' ', b[max(0, m.start() - 90):m.end() + 70]))
    O[lv] = o
(X / 'factory_blind.json').write_text(json.dumps(O, indent=1)); print(json.dumps(O))
