"""Public data matched to O*NET 31.0 task statements. Reads nothing from the experiment's results.
usage: python3 externals.py <dir with aei/ and parquet files> <gpts-are-gpts/data>  ->  ext/externals.csv, ext/occ_external.csv, ext/mertens_table2.csv
Sources: Anthropic Economic Index, release of 2026-03-24 (data of 5-12 February 2026; CC BY); Eloundou et al. 2024 replication files (MIT); Mertens et al. 2026, arXiv:2604.01363v3, Table 2 (typed in from the PDF)."""
import json, re, sys, pathlib, pandas as pd, numpy as np
H = pathlib.Path(__file__).resolve().parent; E = H / 'ext'; X, G = map(pathlib.Path, sys.argv[1:3])
D = json.load(open('/mnt/shared/data/onet31.json')); S = json.load(open('/mnt/shared/data/task_sort.json'))
n = lambda s: re.sub(r'[^a-z0-9]+', ' ', str(s).lower()).strip()
T = pd.DataFrame([dict(id=int(t['id']), occ=t['occ'], text=t['text'], key=n(t['text']), cls=(S.get(str(t['id'])) or {}).get('cls')) for t in D['tasks']])
# Eloundou et al.: by task id where the text still agrees, otherwise by text
L = pd.read_csv(G / 'full_labelset.tsv', sep='\t'); L['id'] = L['Task ID'].astype(int); L['key'] = L['Task'].map(n); L['occ'] = L['O*NET-SOC Code']
num = dict(E0=0., E1=1., E2=.5, E3=.5); c = ['gpt4_exposure', 'human_exposure_agg', 'gpt4_automation', 'automation']
a = T.merge(L[['id', 'key'] + c], on=['id', 'key'], how='left'); b = T.merge(L.drop_duplicates(['occ', 'key'])[['occ', 'key'] + c], on=['occ', 'key'], how='left')
for k in c: T[k] = a[k].values; T[k] = T[k].where(T[k].notna(), b[k].values)
T['beta_gpt4'] = T.gpt4_exposure.map(num); T['beta_human'] = T.human_exposure_agg.map(num)
# Anthropic Economic Index: statements are matched by text, so two occupations with the same statement share a value
for k in ('web', 'api'):
    d = pd.read_parquet(X / f'aei_{k}_onet.parquet'); q = d[d.facet.eq('onet_task') & d.variable.eq('onet_task_count')]; T[f'{k}_n'] = T.key.map(q.assign(key=q.cluster_name.map(n)).groupby('key').value.sum())
    q = d[d.facet.eq('onet_task::task_success') & d.variable.eq('onet_task_task_success_count')].copy(); q[['t', 'r']] = q.cluster_name.str.rsplit('::', n=1, expand=True); p = q.assign(key=q.t.map(n)).pivot_table(index='key', columns='r', values='value', aggfunc='sum').fillna(0)
    for r in ('yes', 'no', 'not_classified'): T[f'{k}_{r}'] = T.key.map(p[r]) if r in p else np.nan
    q = d[d.facet.eq('onet_task::human_only_time') & d.variable.eq('onet_task_human_only_time_mean')].copy(); q['key'] = q.cluster_name.str.rsplit('::', n=1).str[0].map(n); T[f'{k}_human_hours'] = T.key.map(q.groupby('key').value.mean())
y = T[['web_yes', 'api_yes']].fillna(0).sum(axis=1); m = T[['web_no', 'api_no']].fillna(0).sum(axis=1); T['use_n'] = y + m; T['use_success'] = (y / (y + m)).where(y + m > 0)
P = pd.read_csv(X / 'aei/labor_market_impacts/task_penetration.csv'); T['penetration'] = T.key.map(P.assign(key=P.task.map(n)).groupby('key').penetration.max())
T.drop(columns='key').to_csv(E / 'externals.csv', index=False)
O = pd.read_csv(G / 'occ_level.csv').rename(columns={'O*NET-SOC Code': 'occ'}); O.to_csv(E / 'occ_external.csv', index=False)
M = """Personal Care and Service|39|1770|65.5|2.9|-0.39|0.11
Architecture and Engineering|17|2725|55.1|21.3|-0.34|0.08
Computer and Mathematical|15|5755|55.6|20.2|-0.29|0.06
Management|11|6510|56.0|16.8|-0.28|0.06
Life, Physical, and Social Science|19|3750|54.8|16.3|-0.24|0.07
Community and Social Service|21|2015|61.5|11.2|-0.24|0.11
Sales and Related|41|2965|62.6|4.8|-0.18|0.08
Arts, Design, Entertainment, Sports, and Media|27|3955|57.4|14.1|-0.18|0.06
Business and Financial Operations|13|5925|55.6|13.7|-0.18|0.06
Protective Service|33|925|64.9|5.8|-0.15|0.12
Educational Instruction and Library|25|6050|61.0|7.5|-0.15|0.06
Office and Administrative Support|43|5680|63.9|3.2|-0.14|0.07
Transportation and Material Moving|53|1110|66.0|1.4|-0.10|0.14
Healthcare Practitioners and Technical|29|5235|64.9|3.8|-0.06|0.07
Construction and Extraction|47|665|68.4|12.1|-0.04|0.18
Production|51|1425|67.9|3.3|-0.03|0.14
Food Preparation and Serving Related|35|1275|64.8|2.4|-0.01|0.12
Healthcare Support|31|1060|68.0|1.3|0.05|0.18
Installation, Maintenance, and Repair|49|920|69.0|5.1|0.06|0.19
Building and Grounds Cleaning and Maintenance|37|355|66.8|6.6|0.07|0.25
Legal|23|600|49.8|10.1|0.07|0.20
Farming, Fishing, and Forestry|45|175|68.0|4.5|0.21|0.43"""
M = pd.DataFrame([r.split('|') for r in M.splitlines()], columns='family soc2 n success hours slope se'.split()); M.to_csv(E / 'mertens_table2.csv', index=False)
C = T[T.cls.eq('computer')]; print('statements', len(T), 'computer', len(C)); print('computer statements with: GPT-4 exposure', C.beta_gpt4.notna().sum(), '| human exposure', C.beta_human.notna().sum(), '| any Claude use', (C.web_n.fillna(0) + C.api_n.fillna(0) > 0).sum(), '| success rate from 50+ rated', (C.use_n >= 50).sum(), '| 100+', (C.use_n >= 100).sum(), '| penetration', C.penetration.notna().sum())
print('GPT-4 exposure by class'); print(pd.crosstab(T.cls, T.gpt4_exposure, normalize='index').round(3)); print('use success: mean', round(C.use_success[C.use_n >= 50].mean(), 3), 'sd', round(C.use_success[C.use_n >= 50].std(), 3)); print('family sums', M.n.astype(int).sum())
