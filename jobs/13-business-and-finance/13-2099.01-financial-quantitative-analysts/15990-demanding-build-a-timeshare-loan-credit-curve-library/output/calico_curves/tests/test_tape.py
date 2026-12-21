"""Outcome rules checked on notes worked out by hand, and tapes that must be refused."""
import numpy as np
import pandas as pd
import pytest

import calico_curves as cc
from calico_curves import tape as tp

COLS = ["LOAN_ID", "OBLIGOR_ID", "DEV_CD", "RESORT_CD", "PURCH_POOL", "ORIG_DT", "PURCH_DT", "ORIG_BAL", "NOTE_RATE", "TERM_MOS", "DOWN_PCT",
        "FICO_ORIG", "FICO_RFSH", "RFSH_DT", "RES_CTRY", "CUR_BAL", "LIQ_CD", "LIQ_DT", "LIQ_BAL", "PAY_HIST"]


def note(i, orig, buy, hist, code="", when="", bal=0.0, cur=0.0, term=120):
    return [i, f"OB{i}", "SPR", "R", "SPR-B2401", orig, buy, 20000, 14.99, term, 15.0, 700, "", "", "US", cur, code, when, bal, hist]


def sched(k, term=120):
    i = .1499 / 12
    return round(20000 * ((1 + i) ** term - (1 + i) ** k) / ((1 + i) ** term - 1), 2)


@pytest.fixture()
def hand(tmp_path):
    rows = [
        note(1, "2025-01-10", "2025-03-20", "CC1234CC", cur=sched(9)),                                        # default Aug 25 (MOB 7), then cured
        note(2, "2025-01-10", "2025-03-20", "CC123X", "CO", "2025-08-31", sched(3)),                         # charge-off at 120 days
        note(3, "2025-01-10", "2025-03-20", "CC123P", "PIFD", "2025-08-04", sched(3)),                       # developer buy-back at 90+
        note(4, "2025-01-10", "2025-03-20", "CCCP", "PIFD", "2025-06-04", sched(4)),                         # upgrade
        note(5, "2025-01-10", "2025-03-20", "CC1CP", "PIFO", "2025-07-04", sched(5)),                        # obligor prepayment
        note(6, "2015-07-10", "2025-03-20", "CCCCP", "PIFO", "2025-07-04", sched(119)),                      # final payment, MOB 120
        note(7, "2015-07-10", "2025-03-20", "CCCP", "PIFO", "2025-06-04", sched(118)),                       # one month early, MOB 119
        note(8, "2025-01-10", "2025-03-20", "CC12345P", "PIFO", "2025-10-04", sched(3)),                     # paid off after default
        note(9, "2025-01-10", "2025-03-20", "CCCCCC1C", cur=sched(9)),                                        # open
    ]
    d = pd.DataFrame(rows, columns=COLS)
    d.loc[[0, 8], "PAY_HIST"] = ["CC1234C", "CCCCC1C"]                  # both open at Sep 2025
    d.loc[[0, 8], "CUR_BAL"] = sched(8)
    d.loc[7, ["PAY_HIST", "LIQ_DT"]] = ["CC1234P", "2025-09-04"]
    p = tmp_path / "t.csv"
    d.to_csv(p, index=False)
    return p


def test_outcome_of_each_hand_note(hand):
    t = cc.load_tape(hand)
    assert t.attrs["asof"] == pd.Timestamp("2025-09-30")
    o = cc.outcomes(t)
    D, V, M, O = tp.OUTCOMES
    assert o["OUTCOME"].tolist() == [D, D, O, V, V, M, V, D, O]
    assert o["BUYBACK"].tolist() == [False, False, True] + [False] * 6
    assert o["OUT_MOB"].iloc[:2].tolist() == [7, 7]                     # Aug 2025 is seven months after Jan 2025
    # Gross Default Amount: four payments missed (May-Aug), last payment was the third
    np.testing.assert_allclose(o["OUT_BAL"].iloc[:2], sched(3), atol=0.01)


def test_risk_set_starts_after_purchase_and_stops_at_default(hand):
    t = cc.load_tape(hand)
    x = tp.transitions(t)
    assert x[x["row"] == 0][["MOB", "FROM", "TO"]].values.tolist() == [[3, "C", "C"], [4, "C", "1"], [5, "1", "2"], [6, "2", "3"], [7, "3", "DEF"]]
    assert x[x["row"] == 2]["TO"].iloc[-1] == "BUY"
    assert x[x["row"] == 5]["TO"].iloc[-1] == "MAT"
    assert x[x["row"] == 7]["TO"].tolist().count("DEF") == 1 and "PRE" not in set(x[x["row"] == 7]["TO"])


def test_level_pay_balance():
    assert tp.scheduled_balance(20000, 14.99, 120, 0) == pytest.approx(20000)
    assert tp.scheduled_balance(20000, 14.99, 120, 120) == pytest.approx(0, abs=1e-6)
    i = .1499 / 12
    pay = 20000 * i / (1 - (1 + i) ** -120)
    assert tp.scheduled_balance(20000, 14.99, 120, 1) == pytest.approx(20000 * (1 + i) - pay)


@pytest.mark.parametrize("change, message", [
    (lambda d: d.drop(columns="PAY_HIST"), "missing column"),
    (lambda d: pd.concat([d, d.iloc[:1]]), "duplicate LOAN_ID"),
    (lambda d: d.assign(PAY_HIST=d["PAY_HIST"].str.replace("1", "Z")), "PAY_HIST"),
    (lambda d: d.assign(PAY_HIST=d["PAY_HIST"].str[1:]), "PAY_HIST length"),
    (lambda d: d.assign(LIQ_CD=d["LIQ_CD"].replace("CO", "ZZ")), "unknown LIQ_CD"),
    (lambda d: d.assign(LIQ_CD=d["LIQ_CD"].replace("CO", "PIFO")), "contradicts LIQ_CD"),
    (lambda d: d.assign(FICO_ORIG=45), "FICO_ORIG"),
    (lambda d: d.assign(ORIG_DT="07/31/2026"), "not a valid date"),
    (lambda d: d.iloc[:0], "no rows"),
])
def test_unusable_tapes_are_refused(hand, tmp_path, change, message):
    p = tmp_path / "bad.csv"
    change(pd.read_csv(hand, keep_default_na=False)).to_csv(p, index=False)
    with pytest.raises(cc.TapeError, match=message):
        cc.load_tape(p)


def test_snapshot_and_fit_see_nothing_later(sim):
    """Scrambling everything after the as-of date must not change the fit."""
    asof, a = "2024-09-30", 2024 * 12 + 8
    t = sim.copy()
    rng = np.random.default_rng(0)
    for i in t.index[(tp.month_number(t["PURCH_DT"]) <= a)]:
        k = int(a - tp.month_number([t.at[i, "PURCH_DT"]])[0]) + 1
        if len(t.at[i, "PAY_HIST"]) > k and pd.isna(t.at[i, "LIQ_CD"]):
            t.at[i, "PAY_HIST"] = t.at[i, "PAY_HIST"][:k] + "".join(rng.choice(list("C123"), len(t.at[i, "PAY_HIST"]) - k))
    m1, m2 = cc.fit(sim, asof), cc.fit(t, asof)
    pd.testing.assert_frame_equal(m1.params, m2.params)
    s = cc.snapshot(sim, asof)
    assert (s["LIQ_DT"].dropna() <= pd.Timestamp(asof)).all() and (s["PURCH_DT"] <= pd.Timestamp(asof)).all()
    tp._check(s)


def test_asof_must_be_month_end_and_on_the_tape(sim):
    with pytest.raises(ValueError, match="month-end"):
        cc.fit(sim, "2026-03-15")
    with pytest.raises(ValueError, match="after the tape date"):
        cc.fit(sim, "2027-03-31")
