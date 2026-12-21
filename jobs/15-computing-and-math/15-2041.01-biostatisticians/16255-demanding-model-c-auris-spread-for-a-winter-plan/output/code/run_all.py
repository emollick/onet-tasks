"""Run this one:   python run_all.py <folder with the exports> <folder for results>  [--quick]
Reads the exports, fits the model, runs every option, writes results.pkl, the CSV tables and (via workbook.py) the workbook."""
import os, sys, pickle, itertools, json
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, pandas as pd
import data, model, project as pj, config as C

def q(v, p=(5, 50, 95)): return [float(x) for x in np.percentile(v, p)]

def merge(ch): return dict(names=ch[0]['names'], draws=np.vstack([c['draws'] for c in ch]), how=np.vstack([c['how'] for c in ch]),
                           cs=np.vstack([c['cs'] for c in ch]), chains=[c['draws'] for c in ch], N=ch[0]['N'])
def fit_all(B, iters, burn, thin, chains, **kw):
    return merge([model.fit(B, iters, burn, thin, seed=s+1, **kw) for s in range(chains)])

def routes(D, B, fit):
    """Where the carriers came from, and what happened before and after June 8."""
    w = np.array([r['w'] for r in B['R']]); et = np.array([r['etype'] for r in B['R']]); tb = B['tb']; out = {}
    for wi, name in enumerate(data.WINGS):
        h, cs = fit['how'][:, w == wi], fit['cs'][:, w == wi]; e = et[w == wi]
        imp = ((h == 0) & (e < 3)).sum(1); lb = ((h == 0) & (e == 0)).sum(1); hosp = (h == 2).sum(1); inh = (h == 1).sum(1)
        out[name] = dict(start=((h == 0) & (e >= 3)).sum(1), lakebluff=lb, other_new=imp-lb, hospital_trip=hosp, inhouse=inh,
                         inhouse_share=inh/np.maximum(inh+imp+hosp, 1), lb_share=lb/np.maximum(inh+imp+hosp, 1),
                         pre=((h == 1) & (cs <= tb)).sum(1), post=((h == 1) & (cs > tb)).sum(1))
    # carrier-days with and without a sign, and daily true prevalence
    T = B['T']; nd = len(fit['cs']); prev = np.zeros((nd, T, 2)); on = np.zeros((nd, 2)); tot = np.zeros((nd, 2)); clr = np.zeros((nd, 2)); sus = np.zeros((nd, 2, 2))
    days = np.arange(T)
    for i, r in enumerate(B['R']):
        c = fit['cs'][:, i][:, None] <= days[None, :]; m = c & r['pres'][None, :]; prev[:, :, r['w']] += m
        fpos = r['sd'][r['sp']].min() if r['sp'].any() else 10**6
        L = days >= 13                      # from the first survey on
        tot[:, r['w']] += m[:, L].sum(1); on[:, r['w']] += (m & r['prec'])[:, L].sum(1)
        s = (~c) & r['pres'][None, :]; sus[:, r['w'], 0] += s[:, :tb].sum(1); sus[:, r['w'], 1] += s[:, tb:].sum(1)
        was = np.zeros(T, bool)
        if r['prec'].any(): was[np.argmax(r['prec']):] = True
        clr[:, r['w']] += (m & was & ~r['prec'])[:, L].sum(1)
    return out, dict(prev=prev, N=fit['N'], listed=on/tot, dropped=clr/tot, sus=sus)

SINGLE = {'Nothing new': {}, '1. Every-other-week surveys, both wings': dict(surveys='both'), '1. Every-other-week surveys, Bluff': dict(surveys='Bluff'),
          '1. Every-other-week surveys, River': dict(surveys='River'), '2. Dedicated carrier team, Bluff': dict(team=1),
          '3. Upgraded cleaning, Bluff': dict(clean='Bluff'), '3. Upgraded cleaning, River': dict(clean='River'), '3. Upgraded cleaning, both wings': dict(clean='both'),
          '4. CHG bathing (no proven C. auris effect)': dict(chg=1), '5. Precautions from the door': dict(door=1), '6. Pause Lakebluff referrals': dict(pause=1),
          'Rule change: once Detected, stays on precautions': dict(rule=1)}
PLAN = dict(team=1, rule=1); PLAN_NAME = 'PLAN: dedicated team on Bluff + rule change'

def combo_name(o):
    if not o: return 'Nothing new'
    n = []
    if o.get('team'): n.append('Team')
    if o.get('rule'): n.append('Rule change')
    if o.get('clean'): n.append('Cleaning '+o['clean'])
    if o.get('surveys'): n.append('Surveys '+o['surveys'])
    if o.get('door'): n.append('Door')
    return ' + '.join(n)

def score(D, B, fit, F, o, S, **kw):
    r = pj.run(D, B, fit, F, o, S=S, **kw); d = r['days']; ix = lambda x: d.get_loc(pd.Timestamp(x)); win = d >= C.PLAN_FROM
    pc = lambda x: 100*r['det'][:, ix(x)].sum(1)/np.maximum(r['swabs'][:, ix(x)].sum(1), 1)
    c = pj.cost(D, r, o); tot = sum(c.values())+np.zeros(S); p = pc('2027-03-30')
    res = dict(opts=o, mar=q(p), mar_mean=p.mean(), p10=float((p < 10).mean()), truepct=q(100*r['carriers'][:, ix('2027-03-30')].sum(1)/r['census'][:, ix('2027-03-30')].sum(1)),
               carB=q(r['carriers'][:, ix('2027-03-30'), 0]), carR=q(r['carriers'][:, ix('2027-03-30'), 1]), carB_mean=r['carriers'][:, ix('2027-03-30'), 0].mean(),
               pickB=q(r['pickups'][:, win, 0].sum(1)), pickR=q(r['pickups'][:, win, 1].sum(1)), pickB_mean=r['pickups'][:, win, 0].sum(1).mean(), pickR_mean=r['pickups'][:, win, 1].sum(1).mean(),
               imp_mean=r['imports'][:, win].sum((1, 2)).mean(), listed_mean=r['listed'][:, win].sum(2).mean(), listed=q(r['listed'][:, win].sum(2).mean(1)),
               cost={k: float(np.mean(v)) for k, v in c.items()}, total=q(tot), total_mean=float(tot.mean()), over=float((tot > C.BUDGET).mean()), census=r['census'][:, win].mean((0, 1)).tolist())
    res['sims'] = dict(p=p, pickB=r['pickups'][:, win, 0].sum(1), pickR=r['pickups'][:, win, 1].sum(1))
    return res, r

def weekly(r):
    d = r['days']; T = []
    for j in range(6, len(d), 7):
        row = dict(week_ending=d[j])
        wk = slice(j-6, j+1)
        for wi, w in enumerate(data.WINGS):
            row[f'{w} carriers'] = q(r['carriers'][:, j, wi]); row[f'{w} % carriers'] = q(100*r['carriers'][:, j, wi]/np.maximum(r['census'][:, j, wi], 1))
            row[f'{w} pickups'] = [float(r['pickups'][:, wk, wi].sum(1).mean())]+q(r['pickups'][:, wk, wi].sum(1))[::2]
        row['Building % carriers'] = q(100*r['carriers'][:, j].sum(1)/r['census'][:, j].sum(1)); row['On precautions'] = q(r['listed'][:, j].sum(1))
        T.append(row)
    S = []
    for x in C.MONTHLY+C.EXTRA:
        if x in d and r['swabs'][:, d.get_loc(x)].sum() > 0:
            i = d.get_loc(x); S.append(dict(date=x, pct=q(100*r['det'][:, i].sum(1)/np.maximum(r['swabs'][:, i].sum(1), 1)), bluff=q(r['det'][:, i, 0]), river=q(r['det'][:, i, 1])))
    return T, sorted(S, key=lambda s: s['date'])

if __name__ == '__main__':
    inp, outd = sys.argv[1], sys.argv[2]; quick = '--quick' in sys.argv; os.makedirs(outd, exist_ok=True)
    S = 1000 if quick else 4000; D = data.load(inp); B = data.build(D); R = dict(last=D['last'], quick=quick)
    live = C.PLAN_LIVE_FROM is not None and D['last'] > C.PLAN_LIVE_FROM
    kw = dict(plan_day=(C.PLAN_LIVE_FROM-D['start']).days) if live else {}
    ck = os.path.join(outd, 'fit.pkl')
    if '--reuse-fit' in sys.argv and os.path.exists(ck): fit = pickle.load(open(ck, 'rb'))
    else:
        fit = fit_all(B, *((900, 300, 2, 2) if quick else (5000, 1000, 4, 4)), **kw); pickle.dump(fit, open(ck, 'wb'))
    R['params'] = {n: dict(mean=float(v.mean()), q=q(v, (2.5, 50, 97.5))) for n, v in zip(fit['names'], fit['draws'].T)}
    R['rhat'] = dict(zip(fit['names'], model.rhat(fit['chains']).round(3).tolist())); R['ess'] = dict(zip(fit['names'], model.ess(fit['chains']).round(0).tolist()))
    R['rr_draws'] = fit['draws'][:, 2]; R['routes'], R['hist'] = routes(D, B, fit)
    F = pj.flows(D); R['flows'] = F
    surv = D['l'][D['l'].reason == 'UNIT SURVEY'].merge(D['a'].drop_duplicates('rid')[['rid', 'wing']], on='rid')
    R['surveys'] = surv.groupby(['d', 'wing']).pos.agg(['size', 'sum']).unstack()
    print({k: [round(x, 3) for x in v['q']] for k, v in R['params'].items()}, '\nworst Rhat', max(v for k, v in R['rhat'].items() if R['params'][k]['q'][0] != R['params'][k]['q'][2]), flush=True)
    R['score'] = {}; R['weekly'] = {}
    for n, o in list(SINGLE.items())+[(PLAN_NAME, PLAN)]:
        R['score'][n], r = score(D, B, fit, F, o, S); R['weekly'][n] = weekly(r)
        if n == 'Nothing new': base = r
        if o == PLAN: plan = r
        s = R['score'][n]; print(f"{n:52s} Mar30 {s['mar'][1]:.0f}% ({s['mar'][0]:.0f}-{s['mar'][2]:.0f})  P<10 {s['p10']:.3f}  Bluff pickups {s['pickB_mean']:.1f}  River {s['pickR_mean']:.1f}  ${s['total_mean']:,.0f}", flush=True)
    # what would the January survey look like if the plan were on paper only (every carrier spreading as today)?
    w = base['days'] >= C.PLAN_FROM; inn = base['carriers'][:, w].sum(1)
    share = [(np.minimum(base['listed'], base['carriers'])[:, w, i].sum(1)/np.maximum(base['carriers'][:, w, i].sum(1), 1)).mean() for i in (0, 1)]
    R['share_listed_now'] = share
    R['score']['Plan on paper only'], fail = score(D, B, fit, F, PLAN, S, as_today=share, seed=8); R['weekly']['Plan on paper only'] = weekly(fail)
    R['score']['Bound: all spread stops Nov 2'], z = score(D, B, fit, F, dict(rule=1), S, zero_spread=True); R['weekly']['Bound: all spread stops Nov 2'] = weekly(z)
    R['score']['Bound: all spread stops and Lakebluff paused'], _ = score(D, B, fit, F, dict(rule=1, pause=1), S, zero_spread=True)
    jan = {}
    for n, r in dict(plan=plan, fail=fail, nothing=base).items():
        d = r['days']; j = d.get_loc(pd.Timestamp('2027-01-26')) if pd.Timestamp('2027-01-26') in d else None
        if j is None: continue
        sel = (d >= '2026-11-30') & (d <= '2027-01-26')
        jan[n] = dict(pct=100*r['det'][:, j].sum(1)/r['swabs'][:, j].sum(1), detB=r['det'][:, j, 0], swB=r['swabs'][:, j, 0], detR=r['det'][:, j, 1],
                      convB=r['conv'][:, sel, 0].sum(1), convJan=r['conv'][:, j, 0], listed=r['listed'][:, j].sum(1), listedB=r['listed'][:, j, 0])
    R['jan'] = jan
    R['combos'] = []
    if not live and not quick:
        for t, ru, cl, su, do in itertools.product([0, 1], [0, 1], [None, 'Bluff', 'River', 'both'], [None, 'Bluff', 'River', 'both'], [0, 1]):
            o = {k: v for k, v in dict(team=t, rule=ru, clean=cl, surveys=su, door=do).items() if v}; s, _ = score(D, B, fit, F, o, 2000); s.pop('sims'); s['name'] = combo_name(o); R['combos'].append(s)
        print('combos done', flush=True)
        R['sens'] = {}
        alt = {'SEWLIC middle values, as fitted': {}, 'Team works at the low end (60%)': dict(team=.60), 'Team works at the high end (85%)': dict(team=.85),
               'Gowns and gloves at the low end (30%)': dict(precautions=.30), 'Gowns and gloves at the high end (60%)': dict(precautions=.60),
               'Cleaning at the low end (5%)': dict(clean=.05), 'Cleaning at the high end (35%)': dict(clean=.35)}
        for n, fx in alt.items():
            R['sens'][n] = {}
            for k, o in {'Nothing new': {}, 'Plan': PLAN, 'Next best without the team': dict(rule=1, clean='both', surveys='both'), 'Team + Bluff cleaning, no rule change': dict(team=1, clean='Bluff')}.items():
                s, _ = score(D, B, fit, F, dict(o, fix=fx), 2000); s.pop('sims'); R['sens'][n][k] = s
        R['chg44'], _ = score(D, B, fit, F, dict(chg=1, chg_effect=.44), S); R['plan_chg44'], _ = score(D, B, fit, F, dict(PLAN, chg=1, chg_effect=.44), S)
        R['extras'] = {}
        for n, o in {'Plan + Bluff cleaning, Feb 1 to Mar 31': dict(PLAN, clean='Bluff', clean_from='2027-02-01'), 'Plan + Bluff cleaning, Nov 2 to Dec 31': dict(PLAN, clean='Bluff', clean_to=pd.Timestamp('2026-12-31'))}.items():
            R['extras'][n], _ = score(D, B, fit, F, o, S)
    for k in R['score'].values(): k.pop('sims', None)
    pickle.dump(R, open(os.path.join(outd, 'results.pkl'), 'wb'))
    import workbook; workbook.build(R, D, B, os.path.join(outd, 'MBC_Cauris_model_workbook.xlsx'))
