"""Estimates recover known values; projections match hand arithmetic and brute force."""
import numpy as np
import pandas as pd
import pytest
import statsmodels.api as sm

import calico_curves as cc
from calico_curves import tape as tp
from calico_curves.hazards import fit_cloglog
from calico_curves.simulate import DefaultEngine, simulate
from conftest import ASOF, TRUTH, cll, make_tape, rate


def test_cloglog_matches_statsmodels():
    rng = np.random.default_rng(3)
    X = np.column_stack([np.ones(5000), rng.normal(size=5000), rng.integers(0, 2, 5000)])
    y = (rng.random(5000) < cll(X @ [-2.5, .4, -.3])).astype(float)
    g = rng.integers(0, 900, 5000)
    fam = sm.families.Binomial(sm.families.links.CLogLog())
    a = sm.GLM(y, X, family=fam).fit(tol=1e-12)
    b, V, ll = fit_cloglog(X, y)
    np.testing.assert_allclose(b, a.params, atol=1e-6)
    assert ll == pytest.approx(a.llf, abs=1e-6)
    np.testing.assert_allclose(np.sqrt(np.diag(V)), a.bse, rtol=1e-4)
    Vc = fit_cloglog(X, y, g)[1]
    c = sm.GLM(y, X, family=fam).fit(cov_type="cluster", cov_kwds={"groups": g})
    np.testing.assert_allclose(np.sqrt(np.diag(Vc)), c.bse, rtol=0.02)


def test_recovers_the_rates_the_tape_was_made_with(sim_model):
    h = sim_model.hazards["miss"]
    est, se = dict(zip(h.names, h.coef)), dict(zip(h.names, h.se))
    sign = 1 if sim_model.base_dev == "AAA" else -1
    dev = next(n for n in h.names if n.startswith("Developer"))
    for name, true in ((dev, sign * TRUTH["BBB"]), ("Score, per +50 points", TRUTH["score50"]), ("No US score (vs score 700)", TRUTH["noscore"]),
                       ("Down payment, per +10 points", 0), ("Log term / 120", 0), ("BBB step from 2024-07", TRUTH["step"])):
        assert abs(est[name] - true) < 3 * se[name], name
    for k, t in (("1", TRUTH["roll1"]), ("2", TRUTH["roll2"]), ("3", (1 - TRUTH["cure3"], TRUTH["cure3"]))):
        v = sim_model.roll[k]
        np.testing.assert_allclose(v / v.sum(), t, atol=3.5 * np.sqrt(.25 / v.sum()))
    x, n = sim_model.buybacks["BBB"]
    assert x / n == pytest.approx(TRUTH["buyback"]["BBB"], abs=3 * np.sqrt(.25 / n)) and sim_model.buybacks["AAA"][0] == 0


def test_step_is_found_when_present_and_not_when_absent(sim_model, tmp_path):
    assert [s.dev for s in sim_model.shifts] == ["BBB"]
    assert abs(sim_model.shifts[0].start - (2024 * 12 + 6)) <= 3
    p = tmp_path / "flat.csv"
    make_tape(n=3000, seed=5).to_csv(p, index=False)
    assert cc.fit(cc.load_tape(p), "2026-03-31").shifts == []


def set_flat(model, miss, prepay=0.0, upgrade=0.0):
    """Copy of a model with constant monthly rates, for hand arithmetic."""
    import copy
    m = copy.deepcopy(model)
    m.shifts = []
    for k, p in (("miss", miss), ("prepay", prepay), ("upgrade", upgrade)):
        h = m.hazards[k]
        h.coef = np.zeros_like(h.coef)
        h.coef[0] = np.log(-np.log1p(-p)) if p else -40
    m.roll = {"1": np.array([0., 1, 0]), "2": np.array([0., 1, 0]), "3": np.array([1., 0])}
    return m


def one_note(status="C", mob=10, **k):
    end = pd.Timestamp("2026-03-31")
    orig = (end - pd.DateOffset(months=mob)).replace(day=10)
    st = "C12345".index(status[-1])
    bal = float(tp.scheduled_balance(20000, 14.99, 120, mob - st))
    d = dict(LOAN_ID=1, OBLIGOR_ID="A", DEV_CD="AAA", ORIG_DT=orig, PURCH_DT=end - pd.offsets.MonthEnd(len(status) - 1), ORIG_BAL=20000,
             NOTE_RATE=14.99, TERM_MOS=120, DOWN_PCT=10.0, FICO_ORIG=700, CUR_BAL=bal, LIQ_CD=None, LIQ_DT=pd.NaT, LIQ_BAL=np.nan, PAY_HIST=status)
    d.update(k)
    return pd.DataFrame([d])


def test_default_timing_and_dollars_by_hand(sim_model):
    """2% miss, all roll to default: month 4 is 2%, month 5 is 2% x 98%, at the last paid balance."""
    T = set_flat(sim_model, .02).project(one_note(mob=10), "2026-03-31", 12).total
    np.testing.assert_allclose(T["default_count"][:6], [0, 0, 0, .02, .02 * .98, .02 * .98 ** 2], atol=1e-12)
    b = lambda k: float(tp.scheduled_balance(20000, 14.99, 120, k))
    assert T["gross_default"][3] == pytest.approx(.02 * b(10))         # missed months 11-14, last paid 10
    assert T["gross_default"][4] == pytest.approx(.02 * .98 * b(11))


def test_prepayment_dollars_by_hand(sim_model):
    T = set_flat(sim_model, 0, prepay=.01, upgrade=.005).project(one_note(mob=10), "2026-03-31", 2).total
    b = lambda k: float(tp.scheduled_balance(20000, 14.99, 120, k))
    np.testing.assert_allclose(T["voluntary_prepayment"], [.015 * b(10), .985 * .015 * b(11)])
    assert T["scheduled_principal"][0] == pytest.approx(.985 * (b(10) - b(11)))


def test_starting_status_matters(sim_model):
    m = set_flat(sim_model, .02)
    for s, month in (("CC1", 3), ("C12", 2), ("123", 1)):
        c = m.project(one_note("C" + s), "2026-03-31", 6).total["default_count"].to_numpy()
        assert np.flatnonzero(c)[0] + 1 == month and c[month - 1] == pytest.approx(1)
    done = m.project(one_note("C1234C"), "2026-03-31", 6).total
    assert done["default_count"].sum() == 0 and done.attrs["already_defaulted"] == 1 and done.attrs["already_defaulted_balance"] > 0


def test_all_money_is_accounted_for(sim, sim_model):
    for k in ({}, {"buyback": True}, {"shift_path": {"BBB": ("fade", 12)}}):
        p = sim_model.project(sim, "2026-03-31", **k)
        T = p.total
        out = T[["gross_default", "voluntary_prepayment", "scheduled_principal", "developer_buyback"]].sum(axis=1).cumsum()
        np.testing.assert_allclose(T.attrs["opening_balance"] - out, T["ending_balance"], atol=0.01)
    n = p.by_note.groupby("month")["gross_default"].sum().to_numpy()
    np.testing.assert_allclose(n, T["gross_default"], rtol=1e-9)


def test_recursion_matches_brute_force(sim_model):
    """Walk 60,000 copies of one note through the fitted rates and compare shares."""
    d = one_note(mob=100)
    prep = sim_model.prepare(d, "2026-03-31")
    parts = sim_model._design(prep, prep["MOB0"].to_numpy(), ASOF, 24, None)
    r = [sim_model._rates(h, h.coef, parts)[0] for h in (sim_model.hazards[k] for k in ("miss", "prepay", "upgrade"))]
    rng = np.random.default_rng(9)
    n = 60000
    st, res = np.zeros(n, int), np.zeros((3, 24))
    for j in range(24):
        mob, u, new = 101 + j, rng.random(n), st.copy()
        c = st == 0
        live = mob < 120
        new[c & (u < r[0][j])] = 1
        hi = r[0][j] + (r[1][j] + r[2][j]) * live
        gone = c & (u >= r[0][j]) & (u < hi)
        mat = c & (u >= hi) & (not live)
        new[gone], new[mat] = -2, -3
        for s in (1, 2):
            q = np.cumsum(sim_model.roll[str(s)] / sim_model.roll[str(s)].sum())
            x = st == s
            new[x & (u >= q[0]) & (u < q[1])] = s + 1
            new[x & (u >= q[1])] = 0
        q = sim_model.roll["3"][0] / sim_model.roll["3"].sum()
        new[(st == 3) & (u < q)] = -1
        new[(st == 3) & (u >= q)] = 0
        for s in (0, 1, 2, 3):
            new[(new == s) & (mob - s >= 120)] = -3
        st = new
        res[:, j] = [(st == -1).mean(), (st == -2).mean(), (st == -3).mean()]
    p = sim_model.project(d, "2026-03-31", 24)
    P = sim_model._probabilities(prep, prep["MOB0"].to_numpy(), ASOF, np.zeros(1, int), 24, {})[0]
    se = 4 * np.sqrt(.25 / n)
    assert abs(p.total["default_count"].sum() - res[0, -1]) < se
    assert abs((P["pre"] + P["upg"]).sum() - res[1, -1]) < se
    assert abs(P["mat"].sum() - res[2, -1]) < se


def true_default_share(dev, fico, term, horizon, n, rng):
    """Default share of new notes walked with the simulator's own rates."""
    st = np.zeros(n, int)
    miss, pre = rate(dev, fico, ASOF + 1, 2024 * 12 + 6), cll(TRUTH["prepay"]) + cll(TRUTH["upgrade"])
    for mob in range(1, horizon + 1):
        u, new = rng.random(n), st.copy()
        new[(st == 0) & (u < miss)] = 1
        if mob < term:
            new[(st == 0) & (u >= miss) & (u < miss + pre)] = -2
        else:
            new[(st == 0) & (u >= miss)] = -2
        for s in (1, 2):
            a, b, _ = TRUTH[f"roll{s}"]
            new[(st == s) & (u >= a) & (u < a + b)], new[(st == s) & (u >= a + b)] = s + 1, 0
        new[(st == 3) & (u >= TRUTH["cure3"])], new[(st == 3) & (u < TRUTH["cure3"])] = -1, 0
        st = new
    return (st == -1).mean()


@pytest.mark.parametrize("dev, fico", [("AAA", 720), ("BBB", 660)])
def test_end_to_end_curve_is_close_to_the_truth(sim_model, dev, fico):
    """From tape to curve, through late entry, buy-backs, old charge-off policy and the step."""
    c = sim_model.curve(pd.DataFrame([dict(DEV_CD=dev, FICO_ORIG=fico, DOWN_PCT=10, TERM_MOS=120)]), 60)
    truth = true_default_share(dev, fico, 120, 60, 100000, np.random.default_rng(2))
    assert c["cum_default"].iloc[-1] == pytest.approx(truth, rel=0.12)


def test_curve_shape_and_limits(sim_model):
    ref = pd.DataFrame([dict(DEV_CD="AAA", FICO_ORIG=0, DOWN_PCT=20, TERM_MOS=84)], index=["X"])
    c = sim_model.curve(ref, 120)
    assert list(c.columns) == ["NOTE", "MOB", "cum_default", "cum_prepayment"] and len(c) == 121
    assert (c["cum_default"].iloc[:4] == 0).all() and c["cum_default"].iloc[4] > 0
    assert (c[["cum_default", "cum_prepayment"]].diff().iloc[1:] >= 0).all().all()
    assert (c["cum_default"] + c["cum_prepayment"] < 1).all()
    assert c["cum_prepayment"].iloc[84:].nunique() == 1


def test_bad_requests_are_refused(sim_model):
    good = dict(DEV_CD="AAA", FICO_ORIG=700, DOWN_PCT=10, TERM_MOS=120)
    with pytest.raises(cc.TapeError, match="no history for developer"):
        sim_model.curve(pd.DataFrame([{**good, "DEV_CD": "NEW"}]), 12)
    with pytest.raises(cc.TapeError, match="FICO_ORIG"):
        sim_model.curve(pd.DataFrame([{**good, "FICO_ORIG": 12}]), 12)
    with pytest.raises(TypeError, match="unknown scenario"):
        sim_model.curve(pd.DataFrame([good]), 12, stress=2)


def test_fast_engine_and_simulation_agree_with_projection(sim, sim_model):
    book = sim[sim["LIQ_CD"].isna()].iloc[:600]
    p = sim_model.project(book, "2026-03-31", 36)
    d = sim_model.prepare(book, "2026-03-31")
    e = DefaultEngine(sim_model, d, ASOF, 36, {})({k: h.coef for k, h in sim_model.hazards.items()}, sim_model.roll)
    np.testing.assert_allclose(e, p.flows["default_count"], atol=1e-6)
    s = simulate(sim_model, book, "2026-03-31", 36, draws=300, seed=4)
    assert s["dollars"][:, -1].mean() == pytest.approx(p.total["gross_default"].sum(), rel=0.06)
    again = simulate(sim_model, book, "2026-03-31", 36, draws=300, seed=4)
    np.testing.assert_array_equal(s["dollars"], again["dollars"])
