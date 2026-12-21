"""
Kettleson Lake creel survey: estimators.

2026 method, for month m and watch k (watch = part of the day, 1 to 5):

    boat-hours   B = sum  C[m,k] * rho[k]
    walleye      H = sum  C[m,k] * rho[k] * R[m,k]

    C    angling boat-hours of landing boats, from the three cameras (known, all days)
    rho  boats counted on the lake per camera boat out at the same time
         = sum w*y / sum w*c over counts
    R    walleye kept per boat-hour: mean over boats of fish kept in the last hour / that
         hour (or the whole trip if shorter), boats with at least half an hour in;
         shifts weighted by w * camera boats in the watch
    w    1 / selection probability

rho is fitted by watch over the season; R by month and part of day (06-17, 17-20, 20-24; the
last break is 19:00 from Aug 29). League nights and the Classic have their own cells.
The variance is linearised and summed by shift: the shift is the sampling unit.
"""
import numpy as np
import kl_schedule as ks

NDAY = ks.NDAY
MIN_HOURS = 0.5
CL = ks.IDX[ks.CLASSIC]
# columns
C_SID, C_D, C_K, C_W, C_Y, C_C = range(6)
I_SID, I_D, I_K, I_W, I_KEPT, I_HRS, I_PARTY, I_CB, I_LAST = range(9)


def rho_cell(d, k, league=None, classic=CL):
    league = ks.ISLEAGUE if league is None else league
    d, k = np.asarray(d, int), np.asarray(k, int)
    return np.where((d == classic) & (k <= 3), 50, k + 100 * (league[d] & (k >= 4)))


def rate_cell(d, k, month=None, league=None, classic=CL):
    month = ks.MONTH if month is None else month
    b = rho_cell(d, k, league, classic)
    part = np.where(np.asarray(k, int) <= 3, 1, k)          # 1 = daytime to 17:00, 4, 5
    return np.where(b >= 100, 1000 + b, np.where(b >= 50, 1050, 10 * month[np.asarray(d, int)] + part))


def lever(a, sid):
    """
    sqrt(1 - h), where h is the shift's share of its cell's weight. Dividing a residual by it
    makes up for the cell mean having been fitted to the same few shifts.
    """
    _, j = np.unique(sid, return_inverse=True)
    return np.sqrt(np.maximum(1 - np.bincount(j, a)[j] / a.sum(), 0.2))


def estimate(C, cn, iv, month=None, league=None, classic=CL, domain=None, minh=MIN_HOURS):
    """
    C: days x 5 camera boat-hours. cn: counts. iv: interviews.
    domain: days x 5 share of C to add up (default: everything).
    Returns {name: (estimate, se)} for B, A (angler-hours), H and H_<month>.
    """
    month = ks.MONTH if month is None else month
    D, K = np.meshgrid(np.arange(len(C)), np.arange(1, 6), indexing="ij")
    rc = rho_cell(D, K, league, classic)
    tc = rate_cell(D, K, month, league, classic)
    Cd = C if domain is None else C * domain
    crc = rho_cell(cn[:, C_D], cn[:, C_K], league, classic)
    sids = np.unique(np.r_[cn[:, C_SID], iv[:, I_SID]]).astype(int)
    pos = {s: i for i, s in enumerate(sids)}
    months = np.unique(month)
    nt = 1 + len(months)
    MM = np.stack([np.ones_like(D, bool)] + [month[D] == m for m in months])      # targets

    # boats on the lake per camera boat
    rho, ures = {}, {}
    allr = (cn[:, C_W] * cn[:, C_Y]).sum() / (cn[:, C_W] * cn[:, C_C]).sum()
    for x in np.unique(rc):
        g = crc == x
        wc = cn[g, C_W] * cn[g, C_C]
        if wc.sum() <= 0:
            rho[x], ures[x] = allr, (np.empty(0, int), np.empty(0))
            continue
        rho[x] = (cn[g, C_W] * cn[g, C_Y]).sum() / wc.sum()
        e = cn[g, C_W] * (cn[g, C_Y] - rho[x] * cn[g, C_C]) / wc.sum() / lever(wc, cn[g, C_SID])
        ures[x] = (np.array([pos[int(s)] for s in cn[g, C_SID]]), e)

    def total(val, ok):
        """Sum of C * rho * mean(val) with its variance, for every target."""
        est, U = np.zeros(nt), np.zeros((nt, len(sids)))
        if val is None:
            cells = {x: {0: 1.0} for x in rho}
            Rbar = None
        else:
            v, r = iv[ok], val[ok]
            # one record per shift and watch: mean over boats
            key = v[:, I_SID].astype(int) * 10 + v[:, I_K].astype(int)
            uk, inv = np.unique(key, return_inverse=True)
            m = np.bincount(inv)
            rb = np.bincount(inv, r) / m
            first = np.zeros(len(uk), int)
            first[inv[::-1]] = np.arange(len(v))[::-1]
            q = v[first]
            a = q[:, I_W] * np.maximum(q[:, I_CB], 1e-6)
            kk = q[:, I_K].astype(int)
            cell = rate_cell(q[:, I_D], q[:, I_K], month, league, classic)
            sp = np.array([pos[int(s)] for s in q[:, I_SID]])
        for x in rho:
            mx = rc == x
            if val is None:
                cm = (MM * (Cd * mx)).sum((1, 2))
                est += rho[x] * cm
                np.add.at(U.T, ures[x][0], np.outer(ures[x][1], cm))
                continue
            CR = np.zeros(nt)
            for y in np.unique(tc[mx]):
                cm = (MM * (Cd * (mx & (tc == y)))).sum((1, 2))
                h = cell == y
                watch = int(K[mx & (tc == y)][0])
                hk = kk <= 3 if watch <= 3 else kk == watch
                if not hk.any():                         # watch never worked (2025 evenings)
                    if cm.any():
                        raise ValueError(f"no interviews in watch {watch}")
                    continue
                big = (a[hk] * rb[hk]).sum() / a[hk].sum()
                if len(np.unique(sp[h])) >= 2:
                    R = (a[h] * rb[h]).sum() / a[h].sum()
                    e = a[h] * (rb[h] - R) / a[h].sum() / lever(a[h], sp[h])
                    np.add.at(U.T, sp[h], np.outer(e, cm * rho[x]))
                elif h.any():                            # lone shift: spread about the watch mean
                    R = (a[h] * rb[h]).sum() / a[h].sum()
                    np.add.at(U.T, sp[h], np.outer(a[h] / a[h].sum() * (rb[h] - big), cm * rho[x]))
                else:                                    # nobody there: season mean of the watch
                    R = big
                    e = a[hk] * (rb[hk] - big) / a[hk].sum() / lever(a[hk], sp[hk])
                    np.add.at(U.T, sp[hk], np.outer(e, cm * rho[x]))
                est += rho[x] * R * cm
                CR += R * cm
            np.add.at(U.T, ures[x][0], np.outer(ures[x][1], CR))
        return est, np.sqrt((U**2).sum(1)), U

    out = {}
    e, s, U = total(None, None)
    out["B"] = (e[0], s[0])
    for j, m in enumerate(months):
        out[f"B_{m}"] = (e[j + 1], s[j + 1])
    e, s, U = total(iv[:, I_PARTY], np.ones(len(iv), bool))
    out["A"] = (e[0], s[0])
    # S: kept so far / hours so far (the 2025 question). H: kept in the last hour / that hour,
    # which needs no assumption about when in the trip the fish come. H is the 2026 estimate.
    ok = iv[:, I_HRS] >= minh
    e, s, U = total(iv[:, I_KEPT] / iv[:, I_HRS], ok)
    res = {"S": (e, s)}
    if iv.shape[1] > I_LAST:
        e2, s2, U2 = total(iv[:, I_LAST] / np.minimum(iv[:, I_HRS], 1.0), ok)
        res["H"] = (e2, s2)
        if e[0] > 0 and e2[0] > 0:                       # are the two telling the same story?
            out["check"] = (e2[0] / e[0], e2[0] / e[0] * np.sqrt(((U2[0] / e2[0] - U[0] / e[0]) ** 2).sum()))
    for name, (e, s) in res.items():
        out[name] = (e[0], s[0])
        for j, m in enumerate(months):
            out[f"{name}_{m}"] = (e[j + 1], s[j + 1])
    out["rho"] = rho
    return out


def report_2025(y, y_we, kept, hrs, party, n_wd=97, n_we=45):
    """
    The published 2025 method (report TIF-25-18, section 2): mean count x 14 h x days
    by day type; total kept / total angler-hours; counts and interviews treated
    as independent observations.
    """
    B = vB = 0.0
    for sel, N in ((~y_we, n_wd), (y_we, n_we)):
        v = y[sel]
        B += v.mean() * 14 * N
        vB += (14 * N) ** 2 * v.var(ddof=1) / len(v)
    p = party.mean()
    ah = hrs * party
    r = kept.sum() / ah.sum()
    n = len(kept)
    vr = n / (n - 1) * ((kept - r * ah) ** 2).sum() / ah.sum() ** 2
    H = B * p * r
    rse = np.sqrt(vB / B**2 + vr / r**2)
    return dict(B=(B, np.sqrt(vB)), A=(B * p, np.sqrt(vB) * p), H=(H, H * rse), rate=(r, np.sqrt(vr)))
