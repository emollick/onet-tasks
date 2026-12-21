"""The reading agents see files as text. Here an agent reads what ocr.py recognized in an assignment's scanned pages and pictures, and what it finds is added to the first reader's findings (with "from": "scan"), so that build.py marks such files too.
usage: screen_scans.py <working folder> [agents at a time]     What has been read is remembered in screen/scans.json by the files' texts"""
import asyncio, hashlib, json, os, pathlib, random, sys, time
W = pathlib.Path(sys.argv[1]).resolve(); CONC = int(sys.argv[2]) if len(sys.argv) > 2 else 8; HERE = pathlib.Path(__file__).parent; sys.argv = [sys.argv[0], str(W / 'x/run3'), 'demanding', str(W / 'screen/demanding')]; sys.path.insert(0, str(HERE))
import names as N, ocr, screen as S
DONE = W / 'screen/scans.json'; seen = json.loads(DONE.read_text()) if DONE.exists() else {}; os.environ.setdefault('SCREEN_EFFORT', 'high')
PROMPT = S.PROMPT.split('# The files')[0] + """# The files
Another reader has already been through this folder, but saw only text. The files below are scanned pages and pictures. What you see is what a program recognized in them, with errors, so do not report garbled words. Report what the first reader could not see. Give each file's name exactly as it stands here.

The request, for orientation (cut):
{brief}

{files}"""


def material(d):
    L = []
    for what, root in (('input', d / 'a/assignment/inputs'), ('handed in', d / 'real/sub')):
        for p in sorted(root.rglob('*')) if root.exists() else ():
            if p.is_file() and p.suffix.lower() in ocr.PIC | ocr.BOX | {'.pdf'}:
                t = ocr.text(p)
                if len(t) >= 80: L.append((what, p.name, t))
    if not L: return None, []
    parts = [[]]; used = 0   # long scans are read in parts, each by an agent of its own
    for w, n, t in L:
        for k in range(0, len(t), 55000):
            x = t[k:k + 55000]
            if used and used + len(x) > 60000: parts.append([]); used = 0
            parts[-1].append(f'<file name="{n}" role="{w}">\n{x}\n</file>'); used += len(x)
    b = d / 'a/assignment/brief.md'; brief = b.read_text(errors='replace')[:1500] if b.exists() else ''; body = ['\n\n'.join(x) for x in parts]
    return hashlib.sha256('\n\n'.join(body).encode()).hexdigest()[:20], [PROMPT.replace('{brief}', brief).replace('{files}', x) for x in body]


async def main():
    J = []
    for l, r in [*N.DIR.items(), ('h', 'run3_next')]:   # run3_next: fetched already, but not in the map yet
        for d in (W / 'x' / r).iterdir() if (W / 'x' / r).exists() else ():
            f = W / 'screen' / N.READ[l] / f'{d.name}.json'
            if not d.name.isdigit() or not f.exists(): continue
            h, q = material(d)
            if h and seen.get(f'{l}{d.name}') != h: J.append((l, d.name, f, h, q))
    random.Random(3).shuffle(J); print(len(J), 'assignments with scans to read', flush=True); sem = asyncio.Semaphore(CONC); n = [0, 0, 0]; t0 = time.time()
    async def one(l, i, f, h, q):
        async with sem:
            F = []
            for part in q:
                for k in range(4):
                    r, err = await S.ask(part)
                    if r: break
                    print(time.strftime('%T'), l + i, 'try', k, err[:200], flush=True); await asyncio.sleep(15 * (k + 1) * (1 + random.random()))
                else: n[1] += 1; return
                F += [dict(x, **{'from': 'scan'}) for x in r['structured_output']['findings']]
            x = json.loads(f.read_text()); x['findings'] = [y for y in x['findings'] if y.get('from') != 'scan'] + F
            if F: tmp = f.with_name(f'.{f.stem}.part'); tmp.write_text(json.dumps(x, ensure_ascii=False)); os.replace(tmp, f)
            seen[l + i] = h; tmp = DONE.with_suffix('.part'); tmp.write_text(json.dumps(seen)); os.replace(tmp, DONE); n[0] += 1; n[2] += len(F)
            if n[0] % 25 == 0: print(time.strftime('%T'), n[0], 'of', len(J), 'read,', n[2], 'findings,', n[1], 'failed,', round((time.time() - t0) / 60, 1), 'min', flush=True)
    await asyncio.gather(*(one(*a) for a in J)); print('DONE', n, round((time.time() - t0) / 60, 1), 'min', flush=True)
asyncio.run(main())
