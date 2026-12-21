"""Checks on the July 2026 files. Skipped unless CALICO_INPUTS is set."""
import numpy as np
import pandas as pd
import pytest

import calico_curves as cc
from calico_curves import bridge
from calico_curves.backtest import backtest


@pytest.fixture(scope="module")
def fitted(real):
    m = cc.fit(real["tape"], real["cfg"]["asof"])
    return m, m.project(real["notes"], real["cfg"]["asof"])


def test_every_note_has_one_outcome(real):
    o = cc.outcomes(real["tape"])
    n = o["OUTCOME"].value_counts()
    assert n.sum() == 14960
    t = real["tape"]
    ever = t["PAY_HIST"].str.contains("[45X]")                     # independent count from the strings
    assert n["Gross default"] == ever.sum() == 1616
    assert n["Open"] == 8775 and n["Scheduled maturity"] == 380 and n["Voluntary prepayment"] == 4189


def test_pool_ties_to_the_term_summary(real):
    p, n = real["pool"], real["notes"]
    assert len(n) == 3052 and p["CUTOFF_BAL"].sum() == pytest.approx(56819312.08, abs=.005)
    s = n.groupby("DEV_CD")["CUR_BAL"].sum()
    assert s["LMV"] == pytest.approx(19988233.24, abs=.005) and s["SPR"] == pytest.approx(21625739.28, abs=.005)


def test_current_tool_is_reproduced(real):
    path = dict(bridge.tool_paths(real["tape"], real["notes"], real["cfg"]["asof"]))["tool"]
    assert path.sum() == pytest.approx(11451275.643769, abs=1)
    filed = pd.read_excel(real["folder"] / real["cfg"]["tool_results"], sheet_name="Pool 2026-B").set_index("DEV_CD").iloc[:, 1]
    got = pd.Series(path.sum(1)).groupby(real["notes"]["DEV_CD"].to_numpy()).sum()
    np.testing.assert_allclose(got, filed[got.index].astype(float), atol=1)


def test_pool_projection_basics(fitted):
    m, p = fitted
    assert (p.total["gross_default"][:3] == 0).all() and p.total["gross_default"][3] > 0
    assert [s.label for s in m.shifts] == ["LMV step from 2024-01"]
    assert p.total["gross_default"].sum() / p.total.attrs["opening_balance"] == pytest.approx(0.1780, abs=5e-4)


def test_backtest_total_is_inside_its_interval(real):
    t, _, d = backtest(real["tape"], "2024-07-31", 24, draws=200)
    r = t.set_index("Developer").loc["Total"]
    assert r["90% low"] <= r["Actual defaults"] <= r["90% high"]
    assert [s.dev for s in d["model"].shifts] == ["LMV"]


def test_whole_book_projects(real, fitted):
    T = fitted[0].project(real["tape"], real["cfg"]["asof"]).total
    book = real["tape"].loc[real["tape"]["LIQ_CD"].isna(), "CUR_BAL"].sum()
    assert T.attrs["opening_balance"] + T.attrs["already_defaulted_balance"] == pytest.approx(book)
    assert T.attrs["already_defaulted"] == 65
