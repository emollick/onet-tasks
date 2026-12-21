"""Step 2 of 3. Fit the transmission model.

Every resident is either clear or a carrier. A carrier got it one of four ways: already had it
when the records start, came in with it as a new admission, picked it up on the wing, or picked it up
on a hospital trip. Carriage is permanent (see workbook, 'What the data say').
Daily risk to a resident without it, on wing w:
    beta_w  x  bundle effect (from Jun 8)  x  [carriers off precautions + (1 - e) x carriers on precautions] / residents
The date each carrier picked it up is not observed. It is imputed with a Gibbs sampler together with all
other unknowns, using every swab (positive or negative) and the swab's estimated miss rate."""
import numpy as np, time
TINY = 1e-7   # keeps an in-house pickup with no carrier in sight from being impossible

def log1mexp(x):
    return np.log(-np.expm1(-x))

def fit(B, n_iter=4000, burn=1000, thin=4, seed=1, prec_prior=(18.9, 23.1), bundle_sd=0.5,
        estimate_bg=False, plan_day=None, verbose=True):
    rng = np.random.default_rng(seed); R = B['R']; T = B['T']; tb = B['tb']; n = len(R)
    N = np.zeros((2, T)); [np.add.at(N[r['w']], np.where(r['pres'])[0], 1) for r in R]
    N1 = np.maximum(N, 1)
    post = np.arange(T) >= tb
    live = np.arange(T) >= (T if plan_day is None else plan_day)   # only used once the winter plan is running
    par = dict(bB=.03, bR=.03, phi=1., e=.45, se=.8, q=.05, bg=TINY, plan=1.)
    pi = np.array([.2, .05, .05, .3, .05])     # Lakebluff, acute hosp, other, Bluff at start, River at start
    # ---- candidate table for each resident (fixed structure)
    for r in R:
        days = np.where(r['pres'])[0]
        # opportunities in time order: in-house days and hospital gaps
        opp = [(d, 0, d+1) for d in days] + [(g0-.5, 1, g1) for g0, g1 in r['gaps']]
        opp.sort(); r['ot'] = np.array([o[1] for o in opp], int); r['od'] = np.array([int(o[0]) if o[1]==0 else -1 for o in opp], int)
        r['cs'] = np.r_[r['entry'], [o[2] for o in opp], T+1].astype(int)      # day carriage starts, per candidate
        r['inh'] = r['ot'] == 0; r['dd'] = r['od'][r['inh']]
        fp = r['sd'][r['sp']].min() if r['sp'].any() else None
        r['np'] = int(r['sp'].sum())
        neg = r['sd'][~r['sp']]
        r['nn'] = (neg[None, :] >= r['cs'][:, None]).sum(1) if len(neg) else np.zeros(len(r['cs']), int)
        r['ok'] = np.ones(len(r['cs']), bool) if fp is None else r['cs'] <= fp
        r['k'] = 0 if fp is not None else len(r['cs'])-1
        r['pf'] = r['pres'].astype(float)
    Con = np.zeros((2, T)); Coff = np.zeros((2, T)); Ssur = np.zeros((2, T)); Acq = np.zeros((2, T))
    def apply(r, k, sgn):
        s = r['cs'][k]; w = r['w']
        if s < T:
            Con[w, s:] += sgn*r['prec'][s:]; Coff[w, s:] += sgn*(r['pres'][s:] & ~r['prec'][s:])
        # susceptible days: present days before the pickup; day of pickup counted in Acq
        if k == 0: return
        if k == len(r['cs'])-1: Ssur[w] += sgn*r['pf']; return
        o = k-1
        if r['ot'][o] == 0:
            d = r['od'][o]; Ssur[w, :d] += sgn*r['pf'][:d]; Acq[w, d] += sgn
        else:
            g = s; Ssur[w, :g] += sgn*r['pf'][:g]
    for r in R: apply(r, r['k'], +1)
    beta = lambda: np.array([par['bB'], par['bR']])
    def lam(p):
        b = np.array([p['bB'], p['bR']])[:, None]*np.where(post, p['phi'], 1.)*np.where(live, p['plan'], 1.)
        return b*(Coff + (1-p['e'])*Con)/N1 + p['bg']
    def ll(p):
        L = lam(p); return -(L*Ssur).sum() + (Acq*np.where(Acq > 0, log1mexp(L), 0)).sum()
    a0, b0 = prec_prior
    def lp(p):
        return (-.5*((np.log(p['bB'])-np.log(.03))/1.5)**2 - .5*((np.log(p['bR'])-np.log(.03))/1.5)**2
                - .5*(np.log(p['phi'])/bundle_sd)**2 - .5*(np.log(p['plan'])/.5)**2 + a0*np.log(p['e']) + b0*np.log(1-p['e'])   # on logit scale
                + (-.5*((np.log(p['bg'])-np.log(1e-4))/1.5)**2 if estimate_bg else 0))
    keys = ['bB', 'bR', 'phi', 'e'] + (['bg'] if estimate_bg else []) + (['plan'] if plan_day is not None else []); step = dict(bB=.3, bR=.6, phi=.35, e=.35, bg=1., plan=.4)
    acc = {k: 0 for k in keys}; tot = 0
    out = []; states = []; t0 = time.time()
    for it in range(n_iter):
        # ---- 1. where/when each carrier picked it up
        blog = beta()[:, None]*np.where(post, par['phi'], 1.)*np.where(live, par['plan'], 1.)
        l1s = np.log(1-par['se']); lq = np.log(par['q']); l1q = np.log1p(-par['q'])
        for i in rng.permutation(n):
            r = R[i]; w = r['w']; apply(r, r['k'], -1)
            L0 = blog[w]*(Coff[w] + (1-par['e'])*Con[w])/N1[w] + par['bg']
            wi = blog[w]*np.where(r['prec'], 1-par['e'], 1.)*r['pf']/N1[w]     # extra risk if r is a carrier that day
            G = -wi*Ssur[w]
            ac = Acq[w] > 0
            if ac.any(): G[ac] += Acq[w][ac]*(log1mexp(L0[ac]+wi[ac]) - log1mexp(L0[ac]))
            tail = np.r_[np.cumsum(G[::-1])[::-1], 0, 0]                        # effect on others from day s on
            m = len(r['ot']); h = np.empty(m); g = np.empty(m)
            h[r['inh']] = -L0[r['dd']]; g[r['inh']] = log1mexp(L0[r['dd']])
            h[~r['inh']] = l1q; g[~r['inh']] = lq
            H = np.r_[0, np.cumsum(h)]
            lw = np.empty(m+2); p0 = pi[r['etype']]
            lw[0] = np.log(p0); lw[1:m+1] = np.log1p(-p0) + H[:m] + g; lw[m+1] = np.log1p(-p0) + H[m]
            lw += tail[np.minimum(r['cs'], T)] + r['nn']*l1s
            lw[~r['ok']] = -np.inf
            pr = np.exp(lw - lw.max()); c = np.cumsum(pr)
            r['k'] = int(np.searchsorted(c, rng.random()*c[-1])); apply(r, r['k'], +1)
        # ---- 2. transmission parameters (random-walk Metropolis)
        cur = ll(par)+lp(par)
        for _ in range(8):
            for k in keys:
                q = dict(par); z = rng.normal()*step[k]
                if k == 'e': x = np.log(par['e']/(1-par['e']))+z; q['e'] = 1/(1+np.exp(-x))
                else: q[k] = par[k]*np.exp(z)
                new = ll(q)+lp(q); tot += (k == keys[0])
                if np.log(rng.random()) < new-cur: par = q; cur = new; acc[k] += 1
        # ---- 3. proportions (conjugate)
        a = np.zeros(5); b = np.zeros(5); tp = fn = gq = gn = 0
        for r in R:
            c0 = r['k'] == 0; a[r['etype']] += c0; b[r['etype']] += not c0
            tp += r['np']; fn += r['nn'][r['k']]
            if not c0 and len(r['gaps']):
                o = r['k']-1; seen = (~r['inh'][:min(o+1, len(r['ot']))]).sum(); hit = o < len(r['ot']) and r['ot'][o] == 1
                gq += hit; gn += seen-hit
        pi = rng.beta(1+a, np.array([1, 1, 1, 1, 1])+b); par['se'] = rng.beta(1+tp, 1+fn); par['q'] = rng.beta(1+gq, 9+gn)
        if it >= burn and (it-burn) % thin == 0:
            how = np.array([0 if r['k'] == 0 else 3 if r['k'] == len(r['cs'])-1 else 2 if r['ot'][r['k']-1] else 1 for r in R])
            cs = np.array([min(r['cs'][r['k']], T+1) for r in R])
            out.append([par['bB'], par['bR'], par['phi'], par['e'], par['se'], par['q'], *pi, par['bg'], par['plan'], cur]); states.append((how, cs))
        if verbose and it % 500 == 0: print(f'  chain {seed} iter {it} {time.time()-t0:.0f}s', {k: round(v, 3) for k, v in par.items()}, flush=True)
    names = ['beta_Bluff', 'beta_River', 'bundle_RR', 'precaution_eff', 'swab_sens', 'p_hosp_trip', 'p_Lakebluff', 'p_AcuteHosp',
             'p_OtherHome', 'p_start_Bluff', 'p_start_River', 'background', 'plan_RR', 'loglik']
    return dict(names=names, draws=np.array(out), how=np.array([s[0] for s in states], np.int8),
                cs=np.array([s[1] for s in states], np.int16), acc={k: v/tot for k, v in acc.items()}, N=N)

def rhat(chains):
    x = np.stack(chains); m, n, k = x.shape; h = n//2; x = np.concatenate([x[:, :h], x[:, h:2*h]]); n = h
    W = x.var(1, ddof=1).mean(0); Bv = n*x.mean(1).var(0, ddof=1); return np.sqrt(((n-1)/n*W+Bv/n)/np.where(W > 0, W, 1))
def ess(chains):
    x = np.stack(chains); m, n, k = x.shape; r = []
    for j in range(k):
        y = x[:, :, j]-x[:, :, j].mean(1, keepdims=True); v = (y**2).mean()
        if v == 0: r.append(np.nan); continue
        s = 1.
        for lag in range(1, n//2):
            rho = (y[:, lag:]*y[:, :-lag]).mean()/v
            if rho < .05: break
            s += 2*rho
        r.append(m*n/s)
    return np.array(r)
