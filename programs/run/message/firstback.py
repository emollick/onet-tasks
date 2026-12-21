"""A task counts with its second grading only if its request, as it stands now, wants something said in the reply or leaves that open (yes, maybe in why.json).
When a second machine replaced a task after it was read, the answer can change to "no" while the second grading is already under way. This finds such tasks, puts the first grading back, and keeps the second one aside.
usage: firstback.py everyday|demanding [--fix]"""
import json, os, pathlib, shutil, sys, time
K = sys.argv[1]; R = pathlib.Path('/mnt/shared') / dict(everyday='run2', demanding='run3')[K]; G = pathlib.Path('/mnt/shared/regrade') / K; fix = '--fix' in sys.argv
no = {str(x['id']) for x in map(json.loads, open(f'/home/study/msg/ask_{K}.jsonl')) if x['message'] == 'no'}
B = pathlib.Path('/home/study/msg/before_recheck/first_back') / K
ids = lambda d, e: {p.name.split('.')[0] for p in d.glob('*' + e) if p.name[0] != '.'}
put = sorted(ids(R / 't_nomsg', '.tar.zst') & no, key=int); lie = sorted(ids(G / 't', '.tar.zst') & no, key=int)
print(time.strftime('%T'), K, 'second grading in place although the request says no:', put, '| second grading not wanted:', lie)
if fix:
    B.mkdir(parents=True, exist_ok=True)
    for i in put:
        for k, n in (('t', f'{i}.tar.zst'), ('s', f'{i}.tar')):
            shutil.copy2(R / k / n, B / f'second_{n}'); tmp = R / k / f'.{n}.part'; shutil.copyfile(R / f'{k}_nomsg' / n, tmp); os.replace(tmp, R / k / n); shutil.move(str(R / f'{k}_nomsg' / n), B / f'first_{n}')
        print('first grading back:', i)
    for i in lie:
        for k, n in (('t', f'{i}.tar.zst'), ('s', f'{i}.tar')):
            if (G / k / n).exists(): shutil.move(str(G / k / n), B / f'regrade_{n}')
        print('set aside:', i)
