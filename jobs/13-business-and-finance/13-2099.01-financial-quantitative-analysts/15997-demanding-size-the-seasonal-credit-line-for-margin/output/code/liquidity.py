"""
Daily Excess Availability under the credit agreement, for every price path. $ thousands, thousand bushels.

Loan today = planned loan + everything a price change does to it:
   grain bought and receivables booked at the new price, the change in the margin requirement, and the cash paid to
   Pershing Road on futures sold against grain we have contracted but do not own yet (less what our own
   fixed-price sales bring back).
Borrowing Base today = 85% inventory + 80% receivables + 90% hedge account - producer payables. Forward contracts: nil.
Excess Availability = lesser of (Commitment, Borrowing Base) - loans - letters of credit.
"""
import numpy as np, pandas as pd, openpyxl
from dataclasses import dataclass, replace
from price_model import days, ASOF, b76, DISC

RATE = {"W": 1.815, "C": 1.155, "S": 2.310}     # Pershing Road requirement, $ thousand per contract
DECK = {"W": {"Dec": 5.625, "Mar": 5.7975, "May": 5.91, "Jul": 6.0225, "Sep": 6.145},
        "C": {"Dec": 4.3825, "Mar": 4.5275, "May": 4.615, "Jul": 4.67, "Sep": 4.6025},
        "S": {"Nov": 10.425, "Jan": 10.5775, "Mar": 10.685, "May": 10.8, "Jul": 10.8875}}
NEW0 = {"W": 6.0225, "C": 4.6575, "S": 10.735}   # new-crop month: Jul, Dec, Nov 2027
NEWAVG = {"W": 5.9375, "C": 4.6275, "S": 10.685} # average futures price of new-crop contracts already on the books (listing)
TERM = (pd.Timestamp("2026-12-01"), pd.Timestamp("2027-08-31"))


def _sheet(path, sheet, ncol, a=5, b=51):
    ws = openpyxl.load_workbook(path)[sheet]
    return [[ws.cell(r, c).value for c in range(1, ncol + 1)] for r in range(a, b + 1)]


def load_plan(folder):
    P, C = folder + "FY27_position_plan_v4.xlsx", folder + "FY27_seasonal_cash_plan.xlsx"
    cols = {"W": ["wk", "own", "old", "wr", "dl", "new", "sal", "_", "__", "dp"],
            "C": ["wk", "own", "milo", "old", "wr", "dl", "new", "sal", "_", "__", "dp"],
            "S": ["wk", "own", "old", "wr", "dl", "new", "sal", "_", "__", "dp"]}
    tab = {}
    for g, s in (("W", "Wheat"), ("C", "Corn & milo"), ("S", "Soybeans")):
        t = pd.DataFrame(_sheet(P, s, len(cols[g])), columns=cols[g]).drop(columns=["_", "__"])
        t[["wr", "dl"]] = t[["wr", "dl"]].fillna(0).astype(float)
        new = [float(t.new.iloc[0])]
        for i in range(1, len(t)):
            new.append(new[-1] + t.wr[i] - t.dl[i])
        t["new"] = new
        tab[g] = t
    k = pd.DataFrame(_sheet(C, "Weekly", 12), columns=["wk", "iW", "iC", "iM", "iS", "inv", "rec", "hed", "pay", "wc", "loan", "lc"])
    k["inv"] = k.iW + k.iC + k.iM + k.iS
    k.loc[0, "hed"] -= 318                     # Oct 16 excess swept next day
    k.loc[0, "wc"] -= 318
    k["loan"] = k.inv + k.rec + k.hed - k.pay - k.wc
    k["wk"] = pd.to_datetime(k.wk)
    return tab, k


def hedge_month(d):
    """$/bu of the month the owned grain is hedged in, by day, October 16 prices."""
    st = pd.to_datetime(["2026-10-16", "2026-10-23", "2026-11-20", "2026-12-18", "2027-02-19", "2027-04-23", "2027-06-18"])
    ix = np.searchsorted(st.values, d.values, side="right") - 1
    hm = {"W": ["Dec", "Dec", "Mar", "Mar", "May", "Jul", "Sep"], "C": ["Dec", "Dec", "Mar", "Mar", "May", "Jul", "Sep"],
          "S": ["Nov", "Jan", "Jan", "Mar", "May", "Jul", "Jul"]}
    return {g: np.array([DECK[g][hm[g][i]] for i in ix]) for g in "WCS"}


@dataclass(frozen=True)
class Policy:
    name: str = "Renewal only"
    commitment: float = 130000.
    optB: bool = False
    lost_share: float = 2 / 3
    optC: float = 0.
    presale: float = 0.                 # new-crop wheat sold at fixed price by Oct 30, thousand bu, Jul-Aug shipment
    wheat_cap: float = 11000.           # total new-crop wheat contracts written
    stop_at: float = 0.                 # stop writing new-crop wheat while last night's Excess Availability is below this
    surge: float = 0.                   # extra new-crop wheat written over plan (scenario)
    surge_days: tuple = (0, 0)
    calls: tuple = ()                   # (strike $/bu, contracts, premium $/bu, implied-vol curve)
    displace: float = 1.0               # share of July-August normal-run sales replaced by the presale as it ships
    timing: bool = True                 # bank posts the hedge account at last night's close, before this morning's wire
    margin_moves: bool = True
    minexc: float = 5000.
    b_share: float = .60
    b_cap: float = 12000.
    c_in_base: bool = True              # hedge account still counts in the Borrowing Base when Option C is in place


class Book:
    def __init__(self, folder, d):
        self.tab, self.k = load_plan(folder)
        self.d = d
        wk = self.k.wk.values.astype("datetime64[D]").astype(float); self.x = d.values.astype("datetime64[D]").astype(float)
        self.wkx = wk
        ip = lambda v: np.interp(self.x, wk, np.asarray(v, float))[:, None].astype(np.float32)
        self.ip = ip
        k = self.k
        self.inv = {g: ip(k[c]) for g, c in (("W", "iW"), ("C", "iC"), ("M", "iM"), ("S", "iS"))}
        self.rec, self.hed, self.pay, self.loan, self.lc = (ip(k[c]) for c in ("rec", "hed", "pay", "loan", "lc"))
        self.q = {g: {c: ip(self.tab[g][c]) for c in ("own", "old", "new", "sal")} for g in "WCS"}
        self.q["C"]["milo"] = ip(self.tab["C"].milo)
        self.f0 = {g: v[:, None].astype(np.float32) for g, v in hedge_month(d).items()}
        self.term = (d >= TERM[0]) & (d <= TERM[1])
        # last business day of each month
        s = pd.Series(range(len(d)), index=d); self.me = s.groupby(d.to_period("M")).last().values[:-1]

    def writes(self, pol):
        """New-crop contracts written per business day, by grain."""
        n = len(self.d); out = {}
        for g in "WCS":
            t = self.tab[g]; w = np.zeros(n)
            for i in range(1, len(t)):
                m = (self.x > self.wkx[i - 1]) & (self.x <= self.wkx[i])
                if m.any(): w[m] = t.wr[i] / m.sum()
            out[g] = w
        w = out["W"]; start = self.tab["W"].new[0]
        if pol.surge: w[pol.surge_days[0]:pol.surge_days[1]] += pol.surge / (pol.surge_days[1] - pol.surge_days[0])
        cum = np.minimum(start + np.cumsum(w), pol.wheat_cap + (pol.surge if pol.wheat_cap >= 11000 else 0))   # a limit, once set, holds in a surge
        out["W"] = np.diff(np.r_[start, cum])
        return out

    def delivered_share(self, g):
        t = self.tab[g]; c = np.cumsum(t.dl.values)
        tot = {"W": 11000.}.get(g, None)
        return np.interp(self.x, self.wkx, c / tot) if tot else np.interp(self.x, self.wkx, c / 6450.) if g == "C" else np.zeros(len(self.x))


def trailing(R, n=20):
    """Average index over the last n business days (before Oct 16 = 1)."""
    c = np.cumsum(np.vstack([np.ones((n, R.shape[1]), np.float32), R]), axis=0, dtype=np.float64)
    return ((c[n:] - c[:-n]) / n).astype(np.float32)


def option_value(F, K, days_left, curve):
    """Long call, $/bu. Uses the October 16 vol curve by standardised distance from the money; no vol bonus."""
    T = np.maximum(days_left, 0)[:, None] / 365.
    zc, ivc = curve
    with np.errstate(all="ignore"):
        z = np.log(K / F) / np.sqrt(np.maximum(T, 1e-6))
        v = np.interp(z, zc, ivc)
        val = np.where(T > 0, b76(F, K, np.maximum(T, 1e-6), v, DISC, 1), np.maximum(F - K, 0))
    return np.maximum(val, np.maximum(F - K, 0)).astype(np.float32)


def evaluate(book, R, pol, full=False, _mask=None):
    b, d = book, book.d
    n, N = R["W"].shape
    if pol.stop_at and _mask is None:
        # the stop depends on Excess Availability, which depends (a little) on the stop: three passes settle it
        for _ in range(3):
            ea0 = evaluate(book, R, pol, True, _mask if _mask is not None else np.ones((n, N), bool))["ea"]
            _mask = np.vstack([np.ones((1, N), bool), ea0[:-1] >= pol.stop_at])
        return evaluate(book, R, pol, full, _mask)
    new = {"W": R["W"], "C": R["Cn"], "S": R["Sn"]}
    wr = b.writes(pol)
    dInv = b.inv["W"] * 0
    base_inv = b.inv["W"] + b.inv["C"] + b.inv["M"] + b.inv["S"]
    # wheat turned away (or taken on) changes what we own after harvest: two bushels in three leave, one comes in on a basis contract
    W_ = {g: wr[g][:, None] for g in "WCS"}
    if _mask is not None:
        W_["W"] = W_["W"] * _mask
    cut = b.tab["W"].wr.sum() - W_["W"].sum(0, keepdims=True)
    dOwn = (-np.where(cut > 0, cut * pol.lost_share, cut) * b.delivered_share("W")[:, None]).astype(np.float32)
    base_inv = base_inv + dOwn * (b.f0["W"] - .22)
    for g in "WCS":
        q = b.q[g]["own"] + (b.q["C"]["milo"] if g == "C" else 0) + (dOwn if g == "W" else 0)
        dInv = dInv + q * b.f0[g] * (R[g] - 1)
    invr = 1 + dInv / base_inv
    dRec = b.rec * (invr - 1)
    net_contracts = {}
    Gnew = np.zeros((n, N), np.float32); Gsale = np.zeros((n, N), np.float32); Gold = np.zeros((n, N), np.float32); booked = 0.
    elig = np.zeros((n, N), np.float32)        # unrealized gain on purchase contracts by day, for Option B month ends
    for g in "WCS":
        tr = trailing(R[g])
        o = b.q[g]["old"] * b.f0[g] * (R[g] - tr); s = b.q[g]["sal"] * b.f0[g] * (R[g] - tr)
        Gold += o; Gsale += s
        w = W_[g]; start = b.tab[g].new[0]
        left = (1 - b.delivered_share(g))[:, None]
        cw = start + np.cumsum(w, 0)
        cost = start + np.cumsum(w * new[g], 0)                  # bushels x index when written
        gain = (NEW0[g] * (cw * new[g] - cost) * left).astype(np.float32)
        bk = start * (NEW0[g] - NEWAVG[g]) * left                # gain already booked at Oct 16 (in planned working capital)
        Gnew += gain
        elig += (o + (gain + bk) * b.elig180(g)).astype(np.float32)
        net_contracts[g] = (b.q[g]["own"] + (b.q["C"]["milo"] if g == "C" else dOwn if g == "W" else 0) + b.q[g]["old"] + cw * left - b.q[g]["sal"]) / 5
    # presale of new-crop wheat: hedged long, so it takes futures off
    ps = 0.
    if pol.presale:
        i0, i1 = np.searchsorted(d, pd.Timestamp("2026-10-20")), np.searchsorted(d, pd.Timestamp("2026-10-31"))
        sold = np.zeros(n); sold[i0:i1] = pol.presale / (i1 - i0)
        ship = np.clip((b.x - np.datetime64("2027-06-30").astype("datetime64[D]").astype(float)) / 62, 0, 1)[:, None]
        # normal-run sales in July-August shrink by the presold share; counted from June 11 when they start to build
        extra = np.maximum(b.q["W"]["sal"] - 684., 0) * (b.x[:, None] > np.datetime64("2027-06-04").astype("datetime64[D]").astype(float))
        left = pol.presale * (1 - ship); netadd = np.maximum(left - extra * min(1., pol.displace * pol.presale / 2500.), 0)
        frac = np.cumsum(sold)[:, None] / pol.presale
        avg = np.cumsum(sold[:, None] * R["W"], 0) / np.maximum(np.cumsum(sold), 1e-9)[:, None]
        ps = (netadd * frac * NEW0["W"] * (R["W"] - avg)).astype(np.float32)
        Gsale = Gsale + ps
        net_contracts["W"] = net_contracts["W"] - netadd * frac / 5
    # margin requirement
    req = np.zeros((n, N), np.float32)
    for g in "WCS":
        mult = 1.0
        if pol.margin_moves:
            mult = np.clip(R[g] * R["v" + g], 1.0, 3.0)
        req += (np.maximum(net_contracts[g], 0) * RATE[g] * mult).astype(np.float32)
    opt = 0.; prem = 0.
    if pol.calls:
        K, nc, p0, curve = pol.calls
        left = (pd.Timestamp("2027-06-25") - d).days.values
        j = np.searchsorted(d, pd.Timestamp("2026-10-26"))
        opt = nc * 5 * option_value(NEW0["W"] * R["W"], K, left, curve); opt[:j] = 0
        prem = np.zeros((n, 1), np.float32); prem[j:] = nc * 5 * p0
    dfw = Gnew + Gold - Gsale                                    # cash sent to Pershing for grain not yet owned, net
    # C draw: deposits plus settlements on open hedges
    c = np.minimum(pol.optC, np.maximum(req + np.maximum(dfw, 0), 0)) if pol.optC else 0.
    loan = b.loan + dOwn * (b.f0["W"] - .22) + dInv + dRec + (req - b.hed) + dfw - opt + prem - c
    bb = .85 * (base_inv + dInv) + .8 * (b.rec + dRec) + (.9 if (pol.c_in_base or not pol.optC) else 0.) * req - b.pay
    B = 0.
    if pol.optB:
        B = np.zeros((n, N), np.float32)
        # net of unrealized losses on our own fixed-price sales
        v = np.clip(pol.b_share * (elig - Gsale), 0, pol.b_cap)
        me = b.me
        for a, e in zip(me, np.r_[me[1:], n - 1]):
            B[a + 1:e + 1] = v[a]
        bb = bb + B
    tim = 0.
    if pol.timing:
        # settled position at last night's close; today's base still carries last night's account balance
        dreq = np.diff(req, axis=0, prepend=req[:1])
        pnl = -sum((np.vstack([net_contracts[g][:1], net_contracts[g][:-1]]) * 5 * b.f0[g] *
                   np.diff(R[g], axis=0, prepend=R[g][:1])) for g in "WCS")
        if pol.calls:
            pnl = pnl + np.diff(opt, axis=0, prepend=opt[:1]); pnl[j] = 0
        tim = (.9 * (pnl - dreq)).astype(np.float32)
    use = loan + b.lc
    ea_c = pol.commitment - use
    ea_b = bb + tim - use
    ea = np.minimum(ea_c, ea_b)
    if not full:
        return ea[b.term].min(0)
    return dict(ea=ea, ea_c=ea_c, ea_b=ea_b, loan=loan, bb=bb, B=B, C=c, req=req, dfw=dfw, dInv=dInv, dRec=dRec, opt=opt, tim=tim, use=use, cut=cut, Gsale=Gsale, Gnew=Gnew)


def _elig180(self, g):
    """Share of open new-crop contracts whose delivery falls within 180 days of each day (used at month ends)."""
    if not hasattr(self, "_e"):
        self._e = {}
    if g in self._e: return self._e[g]
    lim = self.x + 180
    if g == "W":
        t = self.tab["W"]; cum = np.r_[np.cumsum(t.dl.values) / 11000.]
        s = np.interp(lim, self.wkx, cum); done = np.interp(self.x, self.wkx, cum)
    else:
        mix = {"C": [124, 192, 144], "S": [66, 54, 0]}[g]           # delivery months in the contract listing, Sep / Oct / Nov 2027
        e = np.array(["2027-08-31", "2027-09-30", "2027-10-31", "2027-11-30"], "datetime64[D]").astype(float)
        s = np.interp(lim, e, np.r_[0, np.cumsum(mix) / np.sum(mix)]); done = 0
    out = np.where(done < 1, (s - done) / np.maximum(1 - done, 1e-9), 0)
    self._e[g] = np.clip(out, 0, 1)[:, None]
    return self._e[g]


Book.elig180 = _elig180
