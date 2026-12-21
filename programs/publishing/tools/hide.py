"""Takes the answers to one question out of the records and tables: of 100 experienced professionals, how many would hand in something better? The study does not report this measure. The question itself stays in the graders' prompt and in the programs. Run it after build.py and pages.py.
usage: hide.py <repository> [records] [tables] [texts]"""
import os, sys, re, json, csv, io, pathlib, multiprocessing as mp
NAME = 'professionals_better_of_100'
number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)


WORD = re.compile(r'(?<![a-zA-Z])(better|standing|worse)(?![a-zA-Z])')   # what the programs of the analysis call it: "better" and "worse" are the number itself, "standing" is 100 minus the number


def strip(x, everything=False):
    """without the answers. everything: in the results of the analysis, where "better" can also be an average with its interval"""
    if isinstance(x, list): return [strip(v, everything) for v in x]
    if not isinstance(x, dict): return x
    gone = lambda k, v: NAME in k or k == 'better' and number(v) or everything and WORD.search(k) and k != 'better_worse' and not isinstance(v, (bool, str))
    return {k: strip(v, everything) for k, v in x.items() if not gone(k, v)}


VERDICT = {'p', 'n', 'p_holm', 'direction_as_predicted', 'held', 'matter_hard', 'matter_everyday', 'std_hard', 'std_everyday'}
def plan(name, x):
    """the results of the locked plan, where the names do not say it: six of its nine predictions are about "standing". Whether they held stays"""
    if name == 'results.json' and 'predictions' in x:
        x = {k: v for k, v in x.items() if k not in ('lean', 'preparation_given_hours', 'preparation_by_family')}
        x['difficulty_all'] = {k: v for k, v in x['difficulty_all'].items() if k in VERDICT}
        x['predictions'] = {k: {a: b for a, b in v.items() if a in VERDICT} if k[0] in '345678' else v for k, v in x['predictions'].items()}
        x['validity'] = {k: {a: b for a, b in v.items() if a not in ('gap', 'mean_abs')} for k, v in x['validity'].items()}
    if name == 'results2.json':
        F = x['families_of_tests']; F['demanding'] = {k: {a: b for a, b in v.items() if a in VERDICT} if k[0] in '34578' else v for k, v in F['demanding'].items()}
    if name == 'more.json' and 'pairs' in x.get('twice', {}) and len(x['twice']['pairs'][0]) == 9: x['twice']['pairs'] = [r[:1] + r[3:] for r in x['twice']['pairs']]   # the second and third number of a row were the answers of two gradings
    if name in ('nexttests.json', 'nexttests_rule.json'): x['B']['5'] = {k: v for k, v in x['B']['5'].items() if k == 'n'}
    return x


def record(p):
    t = p.read_text(encoding='utf-8'); x = json.loads(t); y = strip(x)
    if y == x: return 0
    q = p.with_name('.record.json'); q.write_text(json.dumps(y, ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); os.replace(q, p); return 1   # at once, since pages.py may be reading


def layout(t):
    """how a JSON file is written, so that only the answers change in it"""
    x = json.loads(t)
    for ind in (1, None, 2, 0, 4):
        for asc in (False, True):
            for sep in (None, (',', ':')):
                for end in ('', '\n'):
                    if json.dumps(x, ensure_ascii=asc, indent=ind, separators=sep) + end == t: return lambda y: json.dumps(y, ensure_ascii=asc, indent=ind, separators=sep) + end
    return lambda y: json.dumps(y, ensure_ascii=False, indent=1) + '\n'


COLUMN = re.compile(rf'{NAME}|(^|_)(better|worse|standing)($|_[0-9A-Z]$|_with_neutral_list$|_median$|_lo$|_hi$)')
def table(p):
    raw = p.read_bytes().decode('utf-8'); bom = raw.startswith('\ufeff'); t = raw.lstrip('\ufeff'); rows = list(csv.reader(io.StringIO(t, newline='')))
    if not rows: return 0
    out = [k for k, h in enumerate(rows[0]) if COLUMN.search(h)]
    if p.name == 'predictions.csv' and rows[0][:3] == ['prediction', 'estimate', 'ci']: out += [-1]; rows = [r[:1] + ['', ''] + r[3:] if r[0][:1] in '345678' else r for r in rows]
    if not out: return 0
    assert all(len(r) == len(rows[0]) for r in rows), p
    f = io.StringIO(newline=''); w = csv.writer(f, lineterminator='\r\n' if '\r\n' in t[:t.find('\n') + 1] else '\n'); w.writerows([v for k, v in enumerate(r) if k not in out] for r in rows)
    p.write_bytes((('\ufeff' if bom else '') + f.getvalue()).encode('utf-8')); return len(out)


TEXT = pathlib.Path(__file__).resolve().parent.parent / 'left_out.json'   # {file: [[what stood there, what stands there now], ...]} for the log and the pages of the smaller studies. It is not published, because it holds the answers
ROW = re.compile(r'^\|? ?of 100 professionals,? (?:would do )?better \|.*\n', re.M); PART = re.compile(r'; of 100 professionals,? (?:would do )?better [^;\n]*')   # in tables.txt


def texts(R):
    for f, L in (json.loads(TEXT.read_text(encoding='utf-8')) if TEXT.exists() else {}).items():
        p = R / f; t = p.read_text(encoding='utf-8'); n = 0
        for old, new in L:
            if t.count(old) == 1 and (new not in t or old not in new): t = t.replace(old, new); n += 1
            elif new and new in t or not new and old not in t: continue
            else: raise SystemExit(f'{f}: {t.count(old)} times: {old[:90]}')
        p.write_text(t, encoding='utf-8'); print(f'{f}: {n} places')
    for p in sorted((R / 'fixing-mistakes').rglob('tables.txt')):
        t = p.read_text(encoding='utf-8'); u, a = ROW.subn('', t); u, b = PART.subn('', u); p.write_text(u, encoding='utf-8'); print(f'{p.relative_to(R)}: {a} rows, {b} parts of lines')


if __name__ == '__main__':
    R = pathlib.Path(sys.argv[1]); what = sys.argv[2:] or ['records', 'tables', 'texts']
    if 'records' in what:
        P = [p for a, d in (('jobs', '*/*/*/record.json'), ('repeats', '*/*/record.json'), ('grader-tests', '*/record.json'), ('factory/work', '*/record.json')) for p in (R / a).glob(d)]
        with mp.Pool() as pool: n = sum(pool.imap_unordered(record, P, 50))
        print(f'{len(P):,} records, {n:,} changed')
    if 'tables' in what:
        for a in ('data', 'fixing-mistakes', 'second-opinion-demanding', 'second-opinion-everyday', 'analysis'):
            for p in sorted((R / a).rglob('*.csv')):
                if n := table(p): print(f'{p.relative_to(R)}: {n} columns', flush=True)
            for p in sorted((R / a).rglob('*.json')):
                t = p.read_text(encoding='utf-8'); x = json.loads(t); y = plan(p.name, strip(x, True))
                if y != x: p.write_text(layout(t)(y), encoding='utf-8'); print(f'{p.relative_to(R)}: changed')
    if 'texts' in what: texts(R)
