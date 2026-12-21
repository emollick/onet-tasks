"""Three severe price paths, set by hand, run through the same daily calculation. python scenarios.py <inputs> <output folder>"""
import sys, json, numpy as np, pandas as pd
from dataclasses import replace
import liquidity as lq, price_model as pm
from run_all import STRUCT, BASE, REC, BANK, book, d

n = len(d); i = lambda s: int(np.searchsorted(d, pd.Timestamp(s)))


def path(pts):
    """Straight line in logs between dated index points."""
    x = [i(a) for a, _ in pts]; y = np.log([b for _, b in pts]); return np.exp(np.interp(np.arange(n), x, y))[:, None].astype(np.float32)


def make(W, C, S, margin):
    R = {"W": path(W), "C": path(C), "S": path(S)}
    R["Cn"] = R["C"] ** .80; R["Sn"] = R["S"] ** .90
    m = np.interp(np.arange(n), [i(a) for a, _ in margin], [b for _, b in margin])[:, None].astype(np.float32)
    for g in "WCS": R["v" + g] = m           # exchange rate = today's x price x this factor
    return R


SC = {
 "1. Spring wheat spike": dict(
    text="Wheat up 60% in three weeks from February 22, corn up 20%, soybeans up 15%. Prices stay there until June. Exchange raises margins again on top of price. Members write 1.7 million bushels over plan while it happens, as in spring 2022.",
    R=make([("2026-10-16", 1), ("2027-02-22", 1), ("2027-03-15", 1.6), ("2027-06-18", 1.6), ("2027-08-31", 1.35)],
           [("2026-10-16", 1), ("2027-02-22", 1), ("2027-03-15", 1.2), ("2027-06-18", 1.2), ("2027-08-31", 1.1)],
           [("2026-10-16", 1), ("2027-02-22", 1), ("2027-03-15", 1.15), ("2027-06-18", 1.15), ("2027-08-31", 1.05)],
           [("2026-10-16", 1), ("2027-02-22", 1), ("2027-03-15", 1.6), ("2027-05-01", 1.3), ("2027-08-31", 1.2)]),
    surge=1700., sd=("2027-02-23", "2027-03-16")),
 "2. Dry spring, all grains": dict(
    text="A drought builds from April 12 to June 11: wheat up 50%, corn up 40%, soybeans up 25%. New-crop contracts are near their largest when prices peak.",
    R=make([("2026-10-16", 1), ("2027-04-12", 1), ("2027-06-11", 1.5), ("2027-07-16", 1.45), ("2027-08-31", 1.3)],
           [("2026-10-16", 1), ("2027-04-12", 1), ("2027-06-11", 1.4), ("2027-07-16", 1.5), ("2027-08-31", 1.35)],
           [("2026-10-16", 1), ("2027-04-12", 1), ("2027-06-11", 1.25), ("2027-07-16", 1.3), ("2027-08-31", 1.2)],
           [("2026-10-16", 1), ("2027-04-12", 1), ("2027-06-11", 1.4), ("2027-08-31", 1.3)]), surge=0., sd=None),
 "3. Winter rally with full bins": dict(
    text="All three grains rise 40% between November 20 and January 8, when we own the most grain and have just paid the deferred contracts. Prices hold to March, then ease.",
    R=make([("2026-10-16", 1), ("2026-11-20", 1), ("2027-01-08", 1.4), ("2027-03-12", 1.4), ("2027-05-28", 1.2), ("2027-08-31", 1.1)],
           [("2026-10-16", 1), ("2026-11-20", 1), ("2027-01-08", 1.4), ("2027-03-12", 1.4), ("2027-05-28", 1.2), ("2027-08-31", 1.1)],
           [("2026-10-16", 1), ("2026-11-20", 1), ("2027-01-08", 1.4), ("2027-03-12", 1.4), ("2027-05-28", 1.2), ("2027-08-31", 1.1)],
           [("2026-10-16", 1), ("2026-11-20", 1), ("2027-01-08", 1.3), ("2027-08-31", 1.1)]), surge=0., sd=None)}


def run():
    out = {}
    T = book.term; dt = d[T]
    for nm, s in SC.items():
        out[nm] = dict(text=s["text"], rows={}, path={})
        # with the stop rule on, the extra bushels are refused once Excess Availability is under the line
        for lab, p in {"Renewal only, $130M": BASE, "Kevin: Option A to $165M": STRUCT["Kevin: Option A to $165M"], "All the bank offers, nothing on our side": BANK, "Recommended": REC}.items():
            if s["surge"]: p = replace(p, surge=s["surge"], surge_days=(i(s["sd"][0]), i(s["sd"][1])))
            z = lq.evaluate(book, s["R"], p, True); ea = z["ea"][T][:, 0]; k = ea.argmin(); br = ea < 5000
            out[nm]["rows"][lab] = dict(low=float(ea[k]), date=str(dt[k].date()), first=str(dt[br.argmax()].date()) if br.any() else None, days=int(br.sum()),
                                        loan=float(z["loan"][T][:, 0].max()), side="Commitment" if z["ea_c"][T][k, 0] < z["ea_b"][T][k, 0] else "Borrowing Base",
                                        fwd=float(z["dfw"][T][k, 0]), B=float(np.ravel(z["B"])[-n:][T][k]) if p.optB else 0., turned=float(np.ravel(z["cut"])[0]),
                                        calls=float(z["opt"][T][k, 0]) if p.calls else 0.)
            out[nm]["path"][lab] = [float(v) for v in z["ea"][:, 0]]
        out[nm]["W"] = s["R"]["W"][:, 0].tolist(); out[nm]["C"] = s["R"]["C"][:, 0].tolist(); out[nm]["S"] = s["R"]["S"][:, 0].tolist(); out[nm]["m"] = s["R"]["vW"][:, 0].tolist()
    out["dates"] = [str(x.date()) for x in d]
    return out


if __name__ == "__main__":
    o = run(); json.dump(o, open(sys.argv[2] + "/scenarios.json", "w"), indent=1)
    for k, v in o.items():
        if k != "dates":
            print(k); print(pd.DataFrame(v["rows"]).T.to_string())
