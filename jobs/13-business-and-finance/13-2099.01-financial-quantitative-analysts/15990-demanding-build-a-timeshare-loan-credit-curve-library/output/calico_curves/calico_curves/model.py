"""Estimation (``fit``) and use (``CurveModel.curve``, ``CurveModel.project``)."""
from __future__ import annotations

import warnings
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from . import tape as tp
from .hazards import KNOTS, Hazard, cloglog, fit_cloglog, scan_statistic, spline_basis

COVARIATES = ["DEV_CD", "FICO_ORIG", "DOWN_PCT", "TERM_MOS"]
MIN_EVENTS = 10          # a developer with fewer events in a hazard is pooled with the base


@dataclass
class Shift:
    """A lasting change in one developer's missed-payment rate from calendar month START."""
    dev: str
    start: int
    statistic: float = np.nan
    critical: float = np.nan

    @property
    def label(self):
        return f"{self.dev} step from {self.start // 12}-{self.start % 12 + 1:02d}"


def _static(df, devs, vintages=(), orig_year=None):
    """Note-level columns: developer, score, no-score flag, down payment, term."""
    fico = df["FICO_ORIG"].to_numpy(float)
    none = fico == 0
    cols = {"Intercept": np.ones(len(df))}
    for d in devs:
        cols[f"Developer {d}"] = (df["DEV_CD"] == d).to_numpy(float)
    cols["Score, per +50 points"] = np.where(none, 0.0, (fico - 700) / 50)
    cols["No US score (vs score 700)"] = none.astype(float)
    cols["Down payment, per +10 points"] = (df["DOWN_PCT"].to_numpy(float) - 10) / 10
    cols["Log term / 120"] = np.log(df["TERM_MOS"].to_numpy(float) / 120)
    for dev, y0, y1 in vintages:
        cols[f"{dev} originated {y0}-{y1}"] = ((df["DEV_CD"] == dev).to_numpy() & (orig_year >= y0)
                                               & (orig_year <= y1)).astype(float)
    return cols


def fit(tape: pd.DataFrame, asof, *, shifts="auto", vintages=(), knots=KNOTS, scan_seed=20260731,
        scan_level=0.01, min_window=3) -> "CurveModel":
    """Estimate default and prepayment behaviour from the tape as known at ``asof``.

    What is estimated
        * the monthly chance that a current note misses a payment (by MOB, score, down
          payment, term and developer), that its obligor pays it off early, and that it is
          paid off through a developer upgrade: three complementary log-log hazards;
        * what late notes do next (stay, fall further behind, cure): constant shares;
        * gross default, reached at the first month-end 120 days past due.

    Assumptions
        * Nothing is known about a note before its purchase month, so it enters the risk
          set the month after purchase (late entry).
        * A developer buy-back of a 90-day-late note is not a payoff. The note is
          censored in the 90-day status, so its default risk is that of other notes in
          that status. The buy-back share is kept separately and is off by default.
        * Refreshed scores are not used: refresh stops when a note leaves, so they are
          not comparable between survivors and removed notes.
        * No general calendar-time trend. A lasting step in one developer's
          missed-payment rate is added when the data require it.

    Parameters
    ----------
    shifts : "auto", None or list of (developer, "YYYY-MM")
        "auto" scans each developer for a lasting step (see ``find_shifts``). A list
        imposes steps; None fits without any.
    vintages : list of (developer, first year, last year)
        Adds a missed-payment adjustment for those origination years. For testing a
        vintage explanation against a step; not used in the base case.
    scan_level : chance of a false step anywhere in the scan when nothing changed.
    min_window : fewest months of data after a step before it can be called.
    """
    known = tp.snapshot(tape, asof).reset_index(drop=True)
    a = tp.asof_month(asof)
    tr = tp.transitions(known)
    out = tp.outcomes(known)
    codes = pd.factorize(known["OBLIGOR_ID"])[0]
    cur = tr[tr["FROM"] == "C"].reset_index(drop=True)
    exposure = cur.merge(known["DEV_CD"].rename("DEV"), left_on="row", right_index=True)["DEV"].value_counts()
    if not len(exposure):
        raise ValueError("no note-months to fit on")
    base = exposure.index[0]
    devs_all = sorted(d for d in exposure.index if d != base)

    frame = known.loc[cur["row"], COVARIATES].reset_index(drop=True)
    cal, mob = cur["CAL"].to_numpy(), cur["MOB"].to_numpy()
    before_term = mob < frame["TERM_MOS"].to_numpy()
    spl = spline_basis(mob, knots)
    oy = known["ORIG_DT"].dt.year.to_numpy()[cur["row"]]
    cluster = codes[cur["row"].to_numpy()]

    def run(name, y, rows, steps):
        ev = frame["DEV_CD"][rows & y].value_counts()
        devs = [d for d in devs_all if ev.get(d, 0) >= MIN_EVENTS]
        cols = _static(frame, devs, vintages if name == "Missed payment" else (), oy)
        for s in steps:
            cols[s.label] = ((frame["DEV_CD"] == s.dev).to_numpy() & (cal >= s.start)).astype(float)
        X = np.column_stack([np.column_stack(list(cols.values())), spl])[rows]
        names = list(cols) + [f"MOB spline {j + 1}" for j in range(spl.shape[1])]
        yy = y[rows].astype(float)
        b, V, ll = fit_cloglog(X, yy, cluster[rows])
        tev = {n: int(yy[X[:, j] != 0].sum()) for j, n in enumerate(names)}
        h = Hazard(name, names, b, V, int(yy.sum()), int(len(yy)), ll, tev)
        return h, X @ b

    everything = np.ones(len(cur), bool)
    miss = (cur["TO"] == "1").to_numpy()
    scan_log = []
    if shifts == "auto":
        steps = []
        while len(steps) < 2 * len(exposure):
            h, eta = run("Missed payment", miss, everything, steps)
            found, log = find_shifts(frame["DEV_CD"].to_numpy(), cal, miss, cloglog(eta), steps,
                                     a, scan_level, min_window, scan_seed)
            scan_log += log
            if found is None:
                break
            steps.append(found)
    else:
        steps = [s if isinstance(s, Shift) else Shift(s[0], _ym(s[1])) for s in (shifts or [])]
        steps = [s for s in steps if s.start <= a]
        h, eta = run("Missed payment", miss, everything, steps)
    everything_p = cloglog(eta)
    hazards, wobble = {"miss": h}, {"miss": _wobble(frame["DEV_CD"], cal, miss, everything_p)}
    for key, name, code in (("prepay", "Obligor payoff", "PRE"), ("upgrade", "Developer upgrade", "UPG")):
        y = (cur["TO"] == code).to_numpy()
        hazards[key], eta = run(name, y, before_term, [])
        wobble[key] = _wobble(frame["DEV_CD"][before_term], cal[before_term], y[before_term], cloglog(eta))

    late = tr[tr["FROM"] != "C"]
    cnt = late.groupby(["FROM", "TO"]).size()
    roll = {
        "1": np.array([cnt.get(("1", k), 0) for k in ("1", "2", "C")], float),
        "2": np.array([cnt.get(("2", k), 0) for k in ("2", "3", "C")], float),
        "3": np.array([cnt.get(("3", k), 0) for k in ("DEF", "C")], float),
    }
    l3 = late[late["FROM"] == "3"]
    dev3 = known["DEV_CD"].to_numpy()[l3["row"]]
    buy = {d: (int(((dev3 == d) & (l3["TO"] == "BUY")).sum()), int((dev3 == d).sum())) for d in exposure.index}
    events = (pd.DataFrame({"DEV_CD": known["DEV_CD"], "OUTCOME": out["OUTCOME"]})
              .groupby(["DEV_CD", "OUTCOME"]).size().unstack(fill_value=0)
              .reindex(columns=tp.OUTCOMES, fill_value=0))
    events["of which bought back 90+"] = out["BUYBACK"].groupby(known["DEV_CD"]).sum()
    return CurveModel(tp.month_end(a), base, sorted(exposure.index), hazards, roll, buy, steps,
                      tuple(knots), events, scan_log, tuple(vintages), wobble,
                      _monthly_fit(frame["DEV_CD"], cal, oy, miss, everything_p))


def _wobble(dev, cal, y, p):
    """Excess year-to-year variation of a rate (standard deviation, as a fraction).

    Method of moments on developer-year cells: squared misses beyond what Poisson
    counting noise explains, divided by squared expected counts. Zero if none.
    """
    g = pd.DataFrame({"d": np.asarray(dev), "y": cal // 12, "o": y.astype(float), "e": p}).groupby(["d", "y"]).sum()
    g = g[g["e"] >= 5]
    if not len(g):
        return 0.0
    return float(np.sqrt(max(0.0, (((g.o - g.e) ** 2 - g.e).sum()) / (g.e ** 2).sum())))


def _monthly_fit(dev, cal, orig_year, y, p):
    """Current notes, missed payments observed and expected, by developer, month and vintage."""
    g = pd.DataFrame({"DEV_CD": np.asarray(dev), "CAL": cal, "VINTAGE": orig_year, "current": 1, "missed": y.astype(int), "expected": p})
    return g.groupby(["DEV_CD", "CAL", "VINTAGE"]).sum().reset_index()


def _ym(s):
    ts = pd.Timestamp(s)
    return ts.year * 12 + ts.month - 1


def find_shifts(dev, cal, y, p, known_steps, asof_m, level, min_window, seed, n_sim=2000):
    """Look for one more lasting step in any developer's missed-payment rate.

    Monthly observed and model-expected counts are compared for every developer and
    every possible start month (at least 12 months of history before it, ``min_window``
    months after it). The step with the largest likelihood-ratio statistic is accepted
    if it beats the (1 - ``level``) quantile of the same maximum in ``n_sim`` simulated
    histories with no step. Returns (Shift or None, log of the scan).
    """
    rng = np.random.default_rng(seed)
    best, log, sims = None, [], np.zeros(n_sim)
    for d in sorted(set(dev)):
        first = max([s.start for s in known_steps if s.dev == d], default=cal[dev == d].min())
        use = (dev == d) & (cal >= first)
        months = np.arange(first, asof_m + 1)
        o = np.bincount(cal[use] - first, y[use], len(months))
        e = np.bincount(cal[use] - first, p[use], len(months))
        warm = 12 if not any(s.dev == d for s in known_steps) else min_window
        ok = np.zeros(len(months), bool)
        ok[warm:len(months) - min_window + 1] = True
        if not ok.any() or o.sum() == 0:
            continue
        stat = np.where(ok, scan_statistic(o, e), -np.inf)
        sims = np.maximum(sims, np.where(ok, scan_statistic(rng.poisson(e, (n_sim, len(e))), e), -np.inf).max(-1))
        j = int(stat.argmax())
        log.append({"Developer": d, "Best start": f"{months[j] // 12}-{months[j] % 12 + 1:02d}",
                    "LR statistic": float(stat[j]), "Observed after": float(o[j:].sum()),
                    "Expected after at prior level": float(e[j:].sum() * o[:j].sum() / max(e[:j].sum(), 1e-9))})
        if best is None or stat[j] > best.statistic:
            best = Shift(d, int(months[j]), float(stat[j]))
    crit = float(np.quantile(sims, 1 - level))
    for r in log:
        r["Critical value"] = crit
        r["Accepted"] = bool(best and r["LR statistic"] == best.statistic and best.statistic > crit)
    if best is None or best.statistic <= crit:
        return None, log
    best.critical = crit
    return best, log


@dataclass
class Projection:
    """Result of ``CurveModel.project``: ``total`` by month, ``by_note`` by note and month."""
    total: pd.DataFrame
    flows: dict
    notes: pd.DataFrame
    asof: pd.Timestamp

    @property
    def by_note(self) -> pd.DataFrame:
        """Long table, one row per note and month (built on request; large)."""
        n, H = self.flows["gross_default"].shape
        idx = pd.MultiIndex.from_product([self.notes["LOAN_ID"], range(1, H + 1)], names=["LOAN_ID", "month"])
        return pd.DataFrame({k: v.ravel() for k, v in self.flows.items()}, index=idx).reset_index()

    def lifetime(self, by=None) -> pd.DataFrame:
        """Sums over the horizon with cut-off balance, optionally by a note field."""
        d = pd.DataFrame({k: self.flows[k].sum(1) for k in
                          ("gross_default", "voluntary_prepayment", "scheduled_principal", "developer_buyback", "default_count")})
        d.insert(0, "balance", self.notes["BAL0"].to_numpy())
        d.insert(0, "notes", 1)
        g = self.notes[by].to_numpy() if by else np.repeat("Total", len(d))
        return d.groupby(g).sum()


@dataclass
class CurveModel:
    """Fitted model. ``params``, ``events`` and ``shifts`` show what was estimated."""
    asof: pd.Timestamp
    base_dev: str
    developers: list
    hazards: dict
    roll: dict
    buybacks: dict
    shifts: list
    knots: tuple
    events: pd.DataFrame
    scan_log: list = field(default_factory=list)
    vintages: tuple = ()
    wobble: dict = field(default_factory=dict)
    monthly: pd.DataFrame | None = None

    # ------------------------------------------------------------------ estimates
    @property
    def params(self) -> pd.DataFrame:
        """Every estimate with its standard error and the number of events behind it."""
        rows = []
        for h in self.hazards.values():
            for n, b, s in zip(h.names, h.coef, h.se):
                spl = n == "Intercept" or n.startswith("MOB")
                rows.append((h.name, n, b, s, b / s, np.nan if spl else np.exp(b), h.term_events[n]))
        lab = {"1": ("stays 30-59", "30-59 to 60-89", "30-59 to current"),
               "2": ("stays 60-89", "60-89 to 90-119", "60-89 to current"),
               "3": ("90-119 to gross default, if not bought back", "90-119 to current, if not bought back")}
        for k, v in self.roll.items():
            p = v / v.sum()
            for n, q, c in zip(lab[k], p, v):
                rows.append(("Monthly roll rate", n, q, np.sqrt(q * (1 - q) / v.sum()), np.nan, np.nan, int(c)))
        for d, (x, n) in self.buybacks.items():
            if n:
                q = x / n
                rows.append(("Developer buy-back share of 90-119 notes (not used in base case)", d, q,
                             np.sqrt(q * (1 - q) / n), np.nan, np.nan, x))
        return pd.DataFrame(rows, columns=["Block", "Term", "Estimate", "Std. error", "z", "Rate multiplier", "Events"])

    # ------------------------------------------------------------------ mechanics
    def _check_notes(self, d):
        need = [c for c in COVARIATES if c not in d]
        if need:
            raise tp.TapeError(f"loans is missing {', '.join(need)}")
        unknown = sorted(set(d["DEV_CD"]) - set(self.developers))
        if unknown:
            raise tp.TapeError(f"no history for developer(s) {', '.join(map(str, unknown))}; "
                               "set DEV_CD to a fitted developer to price by analogy")
        f = d["FICO_ORIG"]
        if f.isna().any() or not ((f == 0) | f.between(tp.FICO_MIN, tp.FICO_MAX)).all():
            raise tp.TapeError("FICO_ORIG must be 0 (no score) or 300-900")
        if d[["DOWN_PCT", "TERM_MOS"]].isna().any().any() or (d["TERM_MOS"] <= 0).any():
            raise tp.TapeError("DOWN_PCT or TERM_MOS blank or invalid")

    def _design(self, d, mob0, cal0, H, shift_path):
        """Note part, MOB part and step part of the three linear predictors."""
        devs = [x for x in self.developers if x != self.base_dev]
        oy = d["ORIG_DT"].dt.year.to_numpy() if mob0.any() else np.full(len(d), cal0 // 12)
        cols = _static(d, devs, self.vintages, oy)
        steps = []
        for s in self.shifts:
            on = (d["DEV_CD"] == s.dev).to_numpy(float)
            m = np.arange(1, H + 1)
            w = ((cal0 + m) >= s.start).astype(float) * _path(shift_path, s.dev, m)
            steps.append((s.label, on, w))
        grid = spline_basis(np.arange(0, int(mob0.max()) + H + 1), self.knots)
        at = mob0[:, None] + np.arange(1, H + 1)[None, :]
        return cols, steps, grid, at

    @staticmethod
    def _rates(h, coef, parts):
        cols, steps, grid, at = parts
        c = dict(zip(h.names, coef))
        eta = sum(c[n] * v for n, v in cols.items() if n in c)
        m = grid @ np.array([c[n] for n in h.names if n.startswith("MOB")])
        e = eta[:, None] + m[at]
        for lab, on, w in steps:
            if lab in c:
                e = e + c[lab] * on[:, None] * w[None, :]
        return cloglog(e)

    def _forward(self, rates, at, term, status, roll, buy):
        """Exact month-by-month probabilities for each note (no simulation)."""
        h1, hp, hu = rates
        N, H = h1.shape
        S = np.zeros((N, 4))
        S[np.arange(N), np.clip(status, 0, 3)] = (status <= 3).astype(float)
        r1, r2, r3 = (roll[k] / roll[k].sum() for k in "123")
        P = {k: np.zeros((N, H)) for k in ("def", "pre", "upg", "buy", "mat")}
        states = np.zeros((N, H, 4))
        moves = np.zeros((N, H, 6))        # C-C, 1-1, 1-C, 2-2, 2-C, 3-C
        for j in range(H):
            m = at[:, j]
            live = m < term
            a1 = h1[:, j]
            ap, au = hp[:, j] * live, hu[:, j] * live
            stay = np.clip(1 - a1 - ap - au, 0, 1)
            c, s1, s2, s3 = S.T
            keep3 = s3 * (1 - buy)
            P["def"][:, j], P["buy"][:, j] = keep3 * r3[0], s3 * buy
            P["pre"][:, j], P["upg"][:, j] = c * ap, c * au
            mv = np.column_stack([c * stay, s1 * r1[0], s1 * r1[2], s2 * r2[0], s2 * r2[2], keep3 * r3[1]])
            moves[:, j] = mv
            new = np.column_stack([mv[:, 0] + mv[:, 2] + mv[:, 4] + mv[:, 5],
                                   c * a1 + mv[:, 1], s1 * r1[1] + mv[:, 3], s2 * r2[1]])
            for s in range(4):             # every scheduled payment made: paid in full
                done = (m - s) >= term
                P["mat"][:, j] += np.where(done, new[:, s], 0)
                new[:, s] = np.where(done, 0, new[:, s])
            S = new
            states[:, j] = S
        return P, states, moves

    # ------------------------------------------------------------------ public use
    def curve(self, loans: pd.DataFrame, horizon: int, **scenario) -> pd.DataFrame:
        """Cumulative default and voluntary prepayment probability for newly originated notes.

        Each row of ``loans`` is priced as a new note dated at the model's as-of month:
        current at MOB 0, first payment due at MOB 1, with any developer step in force at
        the as-of date carried forward. Probabilities are by note count and compete with
        each other (a note that prepays cannot default later). Needs DEV_CD, FICO_ORIG,
        DOWN_PCT and TERM_MOS. MOB 1 missed payments are extrapolated: a note must be
        current to be bought, so the tape never shows one.

        Returns a long table: NOTE (index label of ``loans``), MOB 0..horizon,
        cum_default, cum_prepayment.
        """
        self._check_notes(loans)
        d = loans.reset_index(drop=True)
        mob0 = np.zeros(len(d), int)
        P = self._probabilities(d, mob0, tp.asof_month(self.asof), np.zeros(len(d), int), horizon, scenario)[0]
        z = np.zeros((len(d), 1))
        cd = np.concatenate([z, np.cumsum(P["def"], 1)], 1)
        cp = np.concatenate([z, np.cumsum(P["pre"] + P["upg"], 1)], 1)
        idx = pd.MultiIndex.from_product([loans.index, range(horizon + 1)], names=["NOTE", "MOB"])
        return pd.DataFrame({"cum_default": cd.ravel(), "cum_prepayment": cp.ravel()}, index=idx).reset_index()

    def _probabilities(self, d, mob0, cal0, status, H, scenario, coefs=None, roll=None, shock=None):
        sc = dict(buyback=False, shift_path=None, miss_mult=1.0, prepay_mult=1.0)
        bad = set(scenario) - set(sc)
        if bad:
            raise TypeError(f"unknown scenario option(s): {', '.join(sorted(bad))}")
        sc.update(scenario)
        parts = self._design(d, mob0, cal0, H, sc["shift_path"])
        coefs = coefs or {k: h.coef for k, h in self.hazards.items()}
        r = [self._rates(self.hazards[k], coefs[k], parts) for k in ("miss", "prepay", "upgrade")]
        r = [np.minimum(r[0] * sc["miss_mult"], 0.9), r[1] * sc["prepay_mult"], r[2] * sc["prepay_mult"]]
        if shock is not None:
            r = [np.minimum(x * s, 0.9) for x, s in zip(r, shock)]
        return self._forward(r, parts[3], d["TERM_MOS"].to_numpy(), status, roll or self.roll,
                             self._buy_rate(d, sc["buyback"]))

    def _buy_rate(self, d, option):
        if option is False or option is None:
            return np.zeros(len(d))
        rate = {k: (x / n if n else 0.0) for k, (x, n) in self.buybacks.items()}
        if isinstance(option, dict):
            rate = {k: option.get(k, 0.0) for k in rate}
        elif option is not True:
            rate = {k: float(option) * (v > 0) for k, v in rate.items()}
        return d["DEV_CD"].map(rate).to_numpy(float)

    def prepare(self, loans: pd.DataFrame, asof) -> pd.DataFrame:
        """Status, MOB and balance of each note at ``asof``, from tape fields.

        With PAY_HIST and PURCH_DT the notes are rolled back to ``asof``; notes not yet
        bought or already removed are dropped. Without PAY_HIST, notes are taken as
        current and never defaulted and CUR_BAL is taken as the balance at ``asof``.
        """
        self._check_notes(loans)
        need = [c for c in ("LOAN_ID", "ORIG_DT", "ORIG_BAL", "NOTE_RATE") if c not in loans]
        if need:
            raise tp.TapeError(f"loans is missing {', '.join(need)}")
        a = tp.asof_month(asof)
        d = loans.reset_index(drop=True)
        if {"PAY_HIST", "PURCH_DT", "LIQ_CD", "LIQ_DT", "LIQ_BAL", "CUR_BAL"} <= set(d.columns):
            d = tp.snapshot(d, asof)
            d = d[d["LIQ_CD"].isna()].reset_index(drop=True)
            st = d["PAY_HIST"].str[-1].replace("C", "0").astype(int).to_numpy()
            prior = d["PAY_HIST"].str.contains("[45]").to_numpy()
        else:
            warnings.warn("no payment history supplied: notes taken as current and never defaulted")
            st, prior = np.zeros(len(d), int), np.zeros(len(d), bool)
            if "CUR_BAL" not in d:
                d["CUR_BAL"] = tp.scheduled_balance(d["ORIG_BAL"], d["NOTE_RATE"], d["TERM_MOS"],
                                                    a - tp.month_number(d["ORIG_DT"]))
        if not len(d):
            raise ValueError("no notes on the book at asof")
        d["MOB0"] = (a - tp.month_number(d["ORIG_DT"])).astype(int)
        if (d["MOB0"] < 0).any():
            raise tp.TapeError("ORIG_DT after asof")
        d["STATUS"], d["PRIOR_DEFAULT"], d["BAL0"] = np.where(prior, 9, st), prior, d["CUR_BAL"].astype(float)
        return d

    def project(self, loans: pd.DataFrame, asof, horizon: int | None = None, **scenario) -> Projection:
        """Expected monthly dollars for a closed set of notes after ``asof``.

        Parameters
        ----------
        loans : notes with tape field names. Pass tape rows so that status is known.
        asof : month-end; projection month 1 is the following month.
        horizon : months; None runs to the last scheduled maturity.
        scenario
            ``buyback`` False (base: no credit for the developers' option), True (at the
            historical share), a number, or {developer: share}.
            ``shift_path`` {developer: ("end", n)} stops a step after n months,
            ("fade", n) fades it to zero over n months; default carries it forward.
            ``miss_mult``, ``prepay_mult`` scale the monthly rates.

        Returns
        -------
        Projection
            ``total`` (one row per month) and ``by_note``: gross_default (balance after
            the last payment received before default), voluntary_prepayment (balance paid
            off, obligor payoffs plus upgrades), scheduled_principal (including catch-up
            and final payments), developer_buyback, ending_balance, default_count.
            Opening balance less the flows equals ending balance. A note that had already
            defaulted by ``asof`` is counted in that earlier default: it has no further
            flows and its balance is in ``total.attrs['already_defaulted_balance']``.
        """
        d = self.prepare(loans, asof)
        live_term = (d["TERM_MOS"] - d["MOB0"]).to_numpy()
        H = int(horizon if horizon is not None else max(live_term.max(), 1))
        P, S, M = self._probabilities(d, d["MOB0"].to_numpy(), tp.asof_month(asof), d["STATUS"].to_numpy(), H, scenario)
        flows = self._dollars(d, P, S, M, H)
        tot = pd.DataFrame({k: v.sum(0) for k, v in flows.items()})
        cal0 = tp.asof_month(asof)
        tot.insert(0, "month_end", [tp.month_end(cal0 + j) for j in range(1, H + 1)])
        tot.insert(0, "month", np.arange(1, H + 1))
        live = ~d["PRIOR_DEFAULT"].to_numpy()
        tot.attrs.update(opening_balance=float(d["BAL0"][live].sum()),
                         already_defaulted_balance=float(d["BAL0"][~live].sum()), already_defaulted=int((~live).sum()))
        return Projection(tot, flows, d, pd.Timestamp(asof))

    def _paid_balance(self, d, H):
        """Function k -> balance (N x H) when the last payment made was ``at - k``."""
        sched = lambda k: tp.scheduled_balance(d["ORIG_BAL"].to_numpy()[:, None], d["NOTE_RATE"].to_numpy()[:, None],
                                               d["TERM_MOS"].to_numpy()[:, None], k)
        st = np.where(d["STATUS"] > 3, 0, d["STATUS"]).astype(int)
        now = sched((d["MOB0"].to_numpy() - st)[:, None])[:, 0]
        scale = np.divide(d["BAL0"].to_numpy(), now, out=np.ones(len(d)), where=now > 0)[:, None]
        at = d["MOB0"].to_numpy()[:, None] + np.arange(1, H + 1)[None, :]
        lags = {k: scale * sched(at - k) for k in range(5)}
        return lags

    def _dollars(self, d, P, S, M, H):
        b = self._paid_balance(d, H)
        sched = (M[:, :, 0] * (b[1] - b[0]) + M[:, :, 1] * (b[2] - b[1]) + M[:, :, 2] * (b[2] - b[0])
                 + M[:, :, 3] * (b[3] - b[2]) + M[:, :, 4] * (b[3] - b[0]) + M[:, :, 5] * (b[4] - b[0]))
        return {
            "gross_default": P["def"] * b[4],
            "voluntary_prepayment": (P["pre"] + P["upg"]) * b[1],
            "scheduled_principal": sched,
            "developer_buyback": P["buy"] * b[4],
            "ending_balance": sum(S[:, :, s] * b[s] for s in range(4)),
            "default_count": P["def"],
        }


def _path(spec, dev, m):
    """Weight (0-1) on a developer's step in each projection month."""
    if not spec or dev not in spec:
        return np.ones(len(m))
    kind, n = spec[dev]
    if kind == "end":
        return (m <= n).astype(float)
    if kind == "fade":
        return np.clip(1 - m / max(n, 1), 0, 1)
    raise ValueError("shift_path must be ('end', n) or ('fade', n)")
