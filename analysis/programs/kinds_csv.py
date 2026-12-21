"""kinds.csv from the run's codes (results2/kinds.json: e<id> or h<id> -> kind). usage: kinds_csv.py <data dir>; lists finished tasks without a code"""
import csv, json, pathlib, sys
X = pathlib.Path(sys.argv[1]); K = json.load(open('/mnt/shared/results2/kinds.json')); ex = X / 'kinds_extra.json'; K = {**(json.loads(ex.read_text()) if ex.exists() else {}), **K}; L = dict(e='everyday', h='hard'); rows = [[int(k[1:]), L[k[0]], v] for k, v in K.items()]
with open(X / 'kinds.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['id', 'layer', 'kind']); w.writerows(sorted(rows))
have = {(r[0], r[1]) for r in rows}; need = {(int(r['id']), r['layer']) for r in csv.DictReader(open(X / 'pieces.csv')) if r['variant'] == 'careful' and r['grading'] == '1'}; miss = sorted(need - have); (X / 'kinds_missing.json').write_text(json.dumps(miss)); print(len(rows), 'codes;', len(miss), 'finished tasks without one')
