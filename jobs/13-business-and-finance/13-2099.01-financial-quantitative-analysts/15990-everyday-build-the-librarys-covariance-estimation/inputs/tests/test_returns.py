"""Tests for nlq.returns. Expected values are worked by hand."""

import numpy as np
import pandas as pd
import pytest

from nlq import InvalidPanelError, log_returns, roll_adjusted_returns

IDX = pd.to_datetime(["2026-06-08", "2026-06-09", "2026-06-10", "2026-06-11"])


def test_log_returns_bridge_a_closed_day():
    px = pd.DataFrame({"RS": [700.0, np.nan, 707.0, 700.0]}, index=IDX)
    got = log_returns(px)["RS"]
    assert got.isna().tolist() == [True, True, False, False]
    assert got.iloc[2] == pytest.approx(np.log(1.01))
    assert got.iloc[3] == pytest.approx(-np.log(1.01))


def test_log_returns_leave_the_input_alone():
    px = pd.DataFrame({"RS": [700.0, np.nan, 707.0, 700.0]}, index=IDX)
    before = px.copy(deep=True)
    log_returns(px)
    pd.testing.assert_frame_equal(px, before)


def test_log_returns_reject_non_positive_prices():
    px = pd.DataFrame({"CL": [10.0, 5.0, -37.63, 10.0]}, index=IDX)
    with pytest.raises(InvalidPanelError, match="above zero"):
        log_returns(px)


def test_roll_gap_does_not_enter_the_return():
    # Roll from N26 to U26 at the close of 9 June. U26 trades 10c over N26.
    px = pd.DataFrame(
        {"ZCN26": [400.0, 404.0, 404.0, 404.0], "ZCU26": [410.0, 414.0, 418.14, 418.14]},
        index=IDX,
    )
    held = pd.Series(["ZCN26", "ZCU26", "ZCU26", "ZCU26"], index=IDX)
    got = roll_adjusted_returns(px, held)
    assert np.isnan(got.iloc[0])
    assert got.iloc[1] == pytest.approx(np.log(1.01))
    assert got.iloc[2] == pytest.approx(np.log(1.01))
    assert got.iloc[3] == pytest.approx(0.0)


def test_unknown_contract_is_reported():
    px = pd.DataFrame({"ZCN26": [400.0, 404.0, 404.0, 404.0]}, index=IDX)
    held = pd.Series(["ZCN26", "ZCZ26", "ZCZ26", "ZCZ26"], index=IDX)
    with pytest.raises(InvalidPanelError, match="ZCZ26"):
        roll_adjusted_returns(px, held)
