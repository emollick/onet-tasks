"""Plain counts from the exports for the 'What the data say' sheet. No modelling."""
import pandas as pd
import data
def facts(D):
    a, l, p = D['a'], D['l'], D['p']; F = {}
    c = pd.read_excel(D['tracker'], sheet_name='Case log', skiprows=3)
    c.columns = ['case', 'rid', 'stay', 'wing', 'col', 'post', 'by', 'dsa', 'cnt', 'status', 'clr']
    c = c[c.case.astype(str).str.startswith('CA-')]
    fd = l[l.pos].groupby('rid').d.min(); ft = l[l.pos].groupby('rid').col.min()
    c['first'] = c.col == c.rid.map(fd); c['mon'] = pd.to_datetime(c.col).dt.to_period('M'); ih = c[c.cnt == 'In-house']
    cl = c[c.status == 'Cleared']; n = k = 0
    for r in cl.itertuples():
        s = l[(l.rid == r.rid) & (l.col > r.clr+pd.Timedelta(days=1))]
        if len(s): n += 1; k += bool(s.pos.any())
    z = l[l.col > l.rid.map(ft)]; age = (z.d-z.rid.map(fd)).dt.days
    sh = lambda m: f'{z.pos[m].mean():.0%} of {int(m.sum())}'
    F['Do residents clear it?'] = [['Cases closed as Cleared in the log', len(cl)], ['Of those, swabbed again later', n], ['Of those, tested Detected again', k], ['Repeat swabs on residents already known to carry it', len(z)],
        ['Share Detected, all repeat swabs', f'{z.pos.mean():.0%}'], ['Share Detected, first 90 days after the first positive', sh(age <= 90)], ['Share Detected, more than 90 days after', sh(age > 90)], ['Share Detected, more than 180 days after', sh(age > 180)]]
    sv = l[l.reason == 'UNIT SURVEY'].groupby(l.d.dt.to_period('M')).d.nunique(); g = ih.groupby(['mon', 'first']).size().unstack(fill_value=0)
    rows = [['Month', 'In-house cases on the Monthly tab', 'New to the list', 'Counted before', 'Unit surveys']]
    for m in g.index: rows.append([m.strftime('%b %Y'), int(g.loc[m].sum()), int(g.loc[m, True]), int(g.loc[m, False]), int(sv.get(m, 0))])
    per = lambda a_, b: (lambda ms: (int(g.reindex(ms).sum().sum()), int(g.reindex(ms)[True].sum()), int(g.reindex(ms)[False].sum()), int(sv.reindex(ms).sum())))(list(pd.period_range(a_, b, freq='M')))
    P1, P2 = per('2026-03', '2026-05'), per('2026-07', '2026-09')
    rows += [['March to May 2026 total', *P1], ['July to September 2026 total', *P2], ['In-house cases per survey, March to May 2026', round(P1[0]/P1[3], 1)], ['In-house cases per survey, July to September 2026', round(P2[0]/P2[3], 1)], ['All in-house cases logged', len(ih), int(ih['first'].sum()), int((~ih['first']).sum())]]
    F['The Monthly tab, taken apart'] = rows
    new = a[(a.type == 'New') & (a.adm >= D['start'])]; j = new.merge(l, on='rid'); j = j[(j.d >= j.adm) & (j.d <= j.adm+pd.Timedelta(days=1))].sort_values('d').drop_duplicates('rid')
    nm = {0: 'Lakebluff', 1: 'St. Casimir or Harwood', 2: 'Other hospital / home'}; rows = [['New admissions since Oct 1, 2025', 'Bluff', 'River']]
    for s in nm: rows.append([nm[s]]+[int(((new.wing == w) & (new.src.map(data.SRC) == s)).sum()) for w in data.WINGS])
    for s in nm: rows.append([f'{nm[s]}: Detected, of those swabbed within a day of arrival']+[f"{int(q.pos.sum())} of {len(q)}" for w in data.WINGS for q in [j[(j.wing == w) & (j.src.map(data.SRC) == s)]]])
    F['Who comes in, and who comes in with it'] = rows
    last = D['last']; inn = a[(a.adm <= last) & a.dis.isna()]; ev = set(fd.index); up = set(p[p.down.isna()].rid); wg = lambda w: set(inn[inn.wing == w].rid)
    F[f'Known carriers and signs, {last:%B %d, %Y}'] = [['In the building', 'Bluff', 'River'], ['Residents']+[len(wg(w)) for w in data.WINGS], ['Have ever tested Detected']+[len(ev & wg(w)) for w in data.WINGS], ['Have a sign up']+[len(up & wg(w)) for w in data.WINGS]]
    neg = l[~l.pos].groupby('rid').col.min(); w0 = a.drop_duplicates('rid').set_index('rid').wing; f = fd.index[(neg.reindex(fd.index) < ft)]
    m = lambda w, a_, b: int(sum(1 for r in f if w0[r] == w and pd.Timestamp(a_) <= fd[r] <= pd.Timestamp(b)))
    F['First-time positives with an earlier Not Detected here'] = [['Period', 'Bluff', 'River'], ['October 14, 2025 to June 7, 2026 (34 weeks, 16 surveys)', m('Bluff', '2025-10-14', '2026-06-07'), m('River', '2025-10-14', '2026-06-07')], [f'June 8, 2026 to {last:%B %d, %Y}', m('Bluff', '2026-06-08', last), m('River', '2026-06-08', last)]]
    return F
