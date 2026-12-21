"""Is everything there that the pages of the site ask for? Reads the data files and looks up every file they point at: tables (with all their parts), texts of the tasks, pictures, sounds, the words of other companies' judges, the texts about the team. changes.py calls it before it plans an upload.
(On Dec 13 a late change of the method page dropped the entry that says that two tables lie there in parts, and for five minutes only the first part could be saved.)
usage: whole.py <site dir>"""
import collections, json, pathlib, re, sys


def check(S):
    """-> (what is wrong, files that nothing points at)"""
    S = pathlib.Path(S); D = S / 'data'; have = {str(p.relative_to(S)) for p in S.rglob('*') if p.is_file() and not p.name.startswith('.')}; used = set(); bad = []; J = lambda n: json.loads((D / n).read_text())
    def need(f, why):
        if f not in used and f not in have: bad.append(f'{f} is missing ({why})')
        used.add(f)
    need('index.html', 'the page'); [need(f, 'index.html') for f in re.findall(r'(?:src|href)="([\w./-]+\.(?:js|css|webp|png|svg|woff2))"', (S / 'index.html').read_text())]
    code = ''.join(p.read_text() for p in S.glob('*.js')); [need(f, 'the code') for f in re.findall(r"getJSON\('(data/\w+\.json)'\)|load\('(data/\w+\.json)'\)", code) for f in f if f]; [need(f'data/{n}.json', 'the code') for n in ('other', 'second', 'team', 'pics')]
    if (S / 'video').is_dir(): [need(f, 'the film') for f in ('video/film.mp4', 'video/film.webp', 'video/film.vtt')]  # the page plays it; on claude.ai the film itself is an asset (pics.json), the other two lie in the version
    R = J('results.json'); known = set(map(str, J('map.json')['id']))
    tables = set(re.findall(r'data-save="(\w+)"', R['about'])); parts = R.get('parts') or {}
    if len(tables) < 4: bad.append(f'the method page offers only {sorted(tables)}')
    for n in tables:
        k = parts.get(n, 1); [need(f'data/{n}{"" if q == 1 else f".{q}"}.csv', f'a table in {k} parts') for q in range(1, k + 1)]; there = sum(bool(re.fullmatch(rf'data/{n}(\.\d+)?\.csv', f)) for f in have)
        if there != k: bad.append(f'the table {n} lies there in {there} parts, and results.json says {k}')
    def pictures(x, why):
        if isinstance(x, dict): [pictures(v, why) for v in x.values()]
        elif isinstance(x, list):
            if len(x) == 5 and isinstance(x[4], str) and re.fullmatch(r'a\d+|t[0-9a-f]{8}', x[4]) and all(isinstance(q, (int, float)) for q in x[:4]): need(f'img/{x[4]}.webp', why)
            else: [pictures(v, why) for v in x]
    for l in 'eh':
        G = collections.defaultdict(list); [G[r[3]].append(i) for i, r in R[l].items()]; off = [i for i in R[l] if i not in known]; off and bad.append(f'{l}: tasks that the map does not know {off[:5]}'); [pictures(r[4], f'thumbnail of {l} {i}') for i, r in R[l].items() if r[4]]
        for n, ids in G.items():
            f = f'{l}{n}.json'; need('data/' + f, f'texts of {l} {ids[0]}')
            if 'data/' + f not in have: continue
            T = J(f); lost = [i for i in ids if i not in T]; lost and bad.append(f'{f} lacks {lost[:5]}'); extra = [i for i in T if i not in R[l]]; extra and bad.append(f'{f} holds tasks without a result {extra[:5]}')
            for i in ids:
                t = T.get(i) or {}; pictures(t, f'page of {l} {i}')
                if t.get('audio'): need(f'audio/{l}{i}.mp3', f'sound of {l} {i}')
    def texts(name, C, rows):
        """rows: (number of the file, key in it)"""
        G = collections.defaultdict(list); [G[n].append(q) for n, q in rows]
        for n, qs in G.items():
            if not 0 <= n < len(C): bad.append(f'{name}: no file number {n}'); continue
            f = C[n] + '.json'; need('data/' + f, name)
            if 'data/' + f in have: T = J(f); lost = [q for q in qs if q not in T]; lost and bad.append(f'{f} lacks {lost[:5]}')
    if (D / 'second.json').exists(): Q = J('second.json'); [texts('second.json', Q['c'], [(r[0], i) for i, r in (Q.get(k) or {}).items()]) for k in ('r', 'rh')]; need('data/other_judges.csv', 'second.json')
    if (D / 'team.json').exists():
        Q = J('team.json'); texts('team.json', Q['c'], [(r[0], l + i) for l in 'eh' for i, r in Q[l].items()])
        for l in Q.get('on') or []:
            lost = [i for i in R[l] if i not in Q[l]]; lost and print(f'for your information: {len(lost)} of {len(R[l])} tasks ({l}) without a result of the team {lost[:8]}')
    return bad, sorted(have - used)


if __name__ == '__main__':
    bad, left = check(sys.argv[1]); print('\n'.join(bad[:40]) or 'everything is there that the pages ask for'); print(len(left), 'files that nothing points at', left[:12]); sys.exit(bool(bad))
