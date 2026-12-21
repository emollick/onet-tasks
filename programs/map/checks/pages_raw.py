"""For the second count of the numbers in the texts (pages.py): what the checker said about every report, about every answer worked out beforehand, and the kind of every confirmed mistake, straight from the archives.
usage: pages_raw.py [e|h|eh] [workers]     writes pages_raw_<k>.jsonl (goes on where it stopped, and reads again what has changed)"""
import collections, json, multiprocessing as mp, os, pathlib, subprocess, sys, tarfile
P = pathlib.Path('/mnt/shared'); HERE = pathlib.Path('/home/study/recount'); RUN = dict(e='run2', h='run3'); WANT = {f'real/g3/{n}.json' for n in ('i1', 'i2', 'c', 'j1', 'j2', 'j3')}
def read(a):
    k, i = a; f = P / RUN[k] / 't' / f'{i}.tar.zst'; got = {}
    try:
        p = subprocess.Popen(['zstd', '-dc', str(f)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        with tarfile.open(fileobj=p.stdout, mode='r|') as t:
            for m in t:
                n = m.name.split('/', 1)[1] if '/' in m.name else ''
                if n in WANT: got[n[8:-5]] = json.loads(t.extractfile(m).read())
        p.wait(); c = got['c']
        return dict(id=i, at=f.stat().st_mtime, found=[len(got[n]['mistakes']) for n in ('i1', 'i2')], ruled=len(c['rulings']), real=sum(bool(x['real']) for x in c['rulings']), answers=[x['result'] for x in c['answers'] or []], kinds=[[x['kind'], bool(x['matters'])] for x in c['mistakes']], asp=[[got[f'j{n}'].get(q) for q in ('accuracy', 'coverage', 'judgment', 'clarity', 'finish')] for n in (1, 2, 3)], grade=[got[f'j{n}'].get('grade') for n in (1, 2, 3)])
    except Exception as e: return dict(id=i, err=repr(e)[:200])
if __name__ == '__main__':
    os.nice(10)
    for k in sys.argv[1] if len(sys.argv) > 1 else 'eh':
        out = HERE / f'pages_raw_{k}.jsonl'; had = {r['id']: r for r in map(json.loads, out.read_text().splitlines())} if out.exists() else {}; R = json.load(open('/home/study/v/data/results.json'))[k]; now = {e.name.split('.')[0]: e.stat().st_mtime for e in os.scandir(P / RUN[k] / 't') if e.name[0].isdigit()}; ids = [i for i in R if had.get(i, {}).get('at') != now.get(i)]; print(k, len(ids), 'to read', flush=True)
        with mp.Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 3) as pool, out.open('a') as f:
            for c, r in enumerate(pool.imap_unordered(read, [(k, i) for i in ids], chunksize=4), 1):
                f.write(json.dumps(r) + '\n')
                if c % 500 == 0: f.flush(); print(k, c, flush=True)
        print(k, 'done', flush=True)
