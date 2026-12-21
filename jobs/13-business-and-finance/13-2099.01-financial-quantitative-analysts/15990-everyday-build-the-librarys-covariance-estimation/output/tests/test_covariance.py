"""Tests for nlq.covariance.

Expected values are worked by hand, taken from Higham (2002), or recomputed
with plain loops that follow the formulas of QL-2026-14 term by term.
"""

import dataclasses
import math

import numpy as np
import pandas as pd
import pytest

from nlq import (
    ConvergenceError,
    CovarianceResult,
    InsufficientDataError,
    InvalidPanelError,
    build_covariance,
    ewma_correlation,
    ewma_volatility,
    nearest_correlation,
    shrinkage_correlation,
)

NAN = np.nan


def frame(**columns):
    """Small panel on consecutive business days."""
    n = len(next(iter(columns.values())))
    return pd.DataFrame(columns, index=pd.bdate_range("2026-01-05", periods=n))


def matrix(values, tickers=None):
    return pd.DataFrame(values, index=tickers, columns=tickers, dtype="float64")


def patchy_panel(rows=150, seed=7):
    """Correlated series with different holidays and one late start."""
    rng = np.random.default_rng(seed)
    common = rng.standard_normal((rows, 1))
    data = 0.01 * (common + rng.standard_normal((rows, 4)))
    data[rng.random((rows, 4)) < 0.05] = NAN
    data[:40, 2] = NAN
    index = pd.bdate_range("2025-09-01", periods=rows)
    return pd.DataFrame(data, index=index, columns=["ZS", "ZM", "RSU", "FCPO"])


def near_copy_panel(rows=150, seed=3):
    """X, a noisy copy of X and their spread, with gaps on different dates.

    The spread is an exact combination of the other two, so the pairwise
    correlation matrix has an eigenvalue near or below zero.
    """
    rng = np.random.default_rng(seed)
    x = 0.01 * rng.standard_normal(rows)
    fx = 0.004 * rng.standard_normal(rows)
    panel = pd.DataFrame(
        {"RS": x, "USDCAD": fx, "RSU": x - fx},
        index=pd.bdate_range("2025-09-01", periods=rows),
    )
    panel.iloc[5:rows:11, 0] = NAN
    panel.iloc[8:rows:13, 1] = NAN
    return panel


# EWMA volatility


def test_volatility_by_hand_with_age_counted_over_missing_rows():
    # Half-life 1, ages 2, 1, 0: the middle row is missing but still ages the
    # first. (0.25 * 0.02^2 + 1 * 0.01^2) / (0.25 + 1) = 1.6e-4.
    got = ewma_volatility(frame(RS=[0.02, NAN, 0.01]), half_life=1, min_obs=2)
    assert got["RS"] == pytest.approx(math.sqrt(1.6e-4), rel=1e-14)


def test_volatility_age_runs_from_the_last_panel_row():
    # ZC misses the last row, so its ages are 2 and 1, against 1 and 0 for a
    # count from its own last return. The ratio of weights is unchanged, so the
    # figure is too: (0.5 * 4 + 1 * 1) / 1.5 = 2 (in units of 1e-4).
    panel = frame(ZC=[0.02, 0.01, NAN], ZS=[0.01, 0.01, 0.01])
    got = ewma_volatility(panel, half_life=1, min_obs=2)
    assert got["ZC"] == pytest.approx(math.sqrt(2e-4), rel=1e-14)
    assert got["ZS"] == pytest.approx(0.01, rel=1e-14)


def test_volatility_does_not_subtract_the_mean():
    got = ewma_volatility(frame(ZC=[0.01] * 5), min_obs=5)
    assert got["ZC"] == pytest.approx(0.01, rel=1e-14)


def test_volatility_names_every_short_series_with_its_count():
    panel = frame(ZC=[0.01] * 5, BFSTL=[NAN] * 3 + [0.01] * 2, ZO=[NAN] * 5)
    with pytest.raises(InsufficientDataError, match=r"BFSTL \(2\), ZO \(0\)"):
        ewma_volatility(panel, min_obs=3)


def test_volatility_reports_weights_that_underflow():
    panel = frame(ZC=[0.01] + [NAN] * 1999, ZS=[0.01] * 2000)
    with pytest.raises(InsufficientDataError, match="no weight.*ZC"):
        ewma_volatility(panel, half_life=1, min_obs=1)


# EWMA correlation


def test_correlation_by_hand_uses_common_rows_only():
    # Rows 0, 2 and 3 are common, with weights 1/8, 1/2, 1 at half-life 1.
    # cross = 2/8 + 1/2 - 1 = -1/4, ZC = 4/8 + 1/2 + 1 = 2,
    # ZS = 1/8 + 1/2 + 1 = 13/8. The 9 in row 1 must not enter the ZC sum.
    panel = frame(ZC=[0.02, 0.09, 0.01, 0.01], ZS=[0.01, NAN, 0.01, -0.01])
    got = ewma_correlation(panel, half_life=1, min_obs=3)
    assert got.loc["ZC", "ZS"] == pytest.approx(-0.25 / math.sqrt(13 / 4), rel=1e-13)
    assert got.loc["ZC", "ZC"] == 1.0


def test_correlation_agrees_with_plain_loops():
    panel = patchy_panel()
    got = ewma_correlation(panel, half_life=30, min_obs=50)
    last = len(panel) - 1
    for a in panel:
        for b in panel:
            ab = aa = bb = 0.0
            for t, (x, y) in enumerate(zip(panel[a], panel[b])):
                if not (math.isnan(x) or math.isnan(y)):
                    w = 0.5 ** ((last - t) / 30)
                    ab, aa, bb = ab + w * x * y, aa + w * x * x, bb + w * y * y
            assert got.loc[a, b] == pytest.approx(ab / math.sqrt(aa * bb), rel=1e-12)


def test_correlation_is_returned_without_repair():
    # Each pair shares two dates, on which the pairs read +1, +1 and -1.
    # That matrix has eigenvalues 2, 2 and -1.
    panel = frame(
        ZW=[0.01, 0.02, 0.01, 0.02, NAN, NAN],
        KE=[0.01, 0.02, NAN, NAN, 0.01, 0.02],
        MWE=[NAN, NAN, 0.01, 0.02, -0.01, -0.02],
    )
    got = ewma_correlation(panel, min_obs=2)
    np.testing.assert_allclose(got, [[1, 1, 1], [1, 1, -1], [1, -1, 1]], atol=1e-14)
    assert np.linalg.eigvalsh(got)[0] == pytest.approx(-1.0)


def test_correlation_names_the_short_pair_with_its_count():
    panel = frame(ZC=[0.01, 0.02, 0.01, NAN], FCPO=[NAN, 0.01, 0.02, 0.01])
    with pytest.raises(InsufficientDataError, match=r"ZC/FCPO \(2\)"):
        ewma_correlation(panel, min_obs=3)


def test_correlation_names_the_short_series_before_its_pairs():
    panel = frame(ZC=[0.01, 0.02, 0.01], BFSTL=[NAN, NAN, 0.01])
    with pytest.raises(InsufficientDataError, match=r"observations: BFSTL \(1\)"):
        ewma_correlation(panel, min_obs=2)


def test_correlation_names_a_series_with_zero_variance():
    panel = frame(ZC=[0.01, 0.02, 0.01], PEG=[0.0, 0.0, 0.0])
    with pytest.raises(InsufficientDataError, match="zero variance.*PEG"):
        ewma_correlation(panel, min_obs=2)


def test_correlation_names_a_pair_with_zero_variance_on_common_dates():
    panel = frame(ZC=[0.0, 0.0, 0.01], ZS=[0.01, 0.02, NAN])
    with pytest.raises(InsufficientDataError, match="ZC has zero weighted.*ZS"):
        ewma_correlation(panel, min_obs=2)


# Shrinkage correlation


def test_shrinkage_by_hand():
    # n = 4, sd 1.1547 and 1.6330. w = (c, 0, 0, c) with c = 3 / (2 sqrt 2), so
    # wbar = c/2, r = 4/3 * c/2 = 1/sqrt 2, var = 4/27 * 4 * (c/2)^2 = 1/6,
    # lambda = (1/6) / (1/2) = 1/3.
    panel = frame(ZC=[0.01, 0.01, -0.01, -0.01], ZS=[0.02, 0.0, 0.0, -0.02])
    corr, lam = shrinkage_correlation(panel, min_obs=4)
    assert lam == pytest.approx(1 / 3, rel=1e-13)
    assert corr.loc["ZC", "ZS"] == pytest.approx(2 / 3 / math.sqrt(2), rel=1e-13)
    assert corr.loc["ZC", "ZC"] == 1.0


def test_shrinkage_subtracts_the_mean_and_drops_incomplete_rows():
    # The hand example again, with ZC moved by a constant and a row added on
    # which only ZC is present.
    panel = frame(ZC=[0.06, 0.06, 0.90, 0.04, 0.04], ZS=[0.02, 0.0, NAN, 0.0, -0.02])
    corr, lam = shrinkage_correlation(panel, min_obs=4)
    assert lam == pytest.approx(1 / 3, rel=1e-12)
    assert corr.loc["ZC", "ZS"] == pytest.approx(2 / 3 / math.sqrt(2), rel=1e-12)


def test_shrinkage_agrees_with_plain_loops():
    panel = patchy_panel()
    corr, lam = shrinkage_correlation(panel, min_obs=50)
    rows = [row for row in panel.to_numpy().tolist() if not any(map(math.isnan, row))]
    n, p = len(rows), panel.shape[1]
    assert n < len(panel) - 40

    mean = [sum(row[i] for row in rows) / n for i in range(p)]
    sd = [
        math.sqrt(sum((row[i] - mean[i]) ** 2 for row in rows) / (n - 1))
        for i in range(p)
    ]
    x = [[(row[i] - mean[i]) / sd[i] for i in range(p)] for row in rows]
    r, noise, signal = {}, 0.0, 0.0
    for i in range(p):
        for j in range(p):
            if i != j:
                w = [xk[i] * xk[j] for xk in x]
                wbar = sum(w) / n
                r[i, j] = n / (n - 1) * wbar
                noise += n / (n - 1) ** 3 * sum((wk - wbar) ** 2 for wk in w)
                signal += r[i, j] ** 2
    assert 0.0 < noise / signal < 1.0
    assert lam == pytest.approx(noise / signal, rel=1e-11)
    for (i, j), rij in r.items():
        assert corr.iloc[i, j] == pytest.approx((1 - lam) * rij, rel=1e-11)


def test_shrinkage_is_capped_at_one():
    # Orthogonal series: every sample correlation is zero.
    panel = frame(ZC=[0.01, 0.01, -0.01, -0.01], HE=[0.01, -0.01, 0.01, -0.01])
    corr, lam = shrinkage_correlation(panel, min_obs=4)
    assert lam == 1.0
    np.testing.assert_array_equal(corr, np.eye(2))


def test_shrinkage_gives_the_complete_row_count():
    panel = frame(ZC=[0.01, NAN, 0.02, 0.01], BFSTL=[NAN, 0.02, 0.01, NAN])
    with pytest.raises(InsufficientDataError, match=r"1 complete rows.*BFSTL \(2\)"):
        shrinkage_correlation(panel, min_obs=2)


def test_shrinkage_names_a_constant_series():
    # PEG moves only on a row that is not complete.
    panel = frame(ZC=[0.01, NAN, 0.02, -0.01], PEG=[0.001, 0.5, 0.001, 0.001])
    with pytest.raises(InsufficientDataError, match="zero variance.*PEG"):
        shrinkage_correlation(panel, min_obs=3)


# Nearest correlation matrix


def test_nearest_matches_higham_2002():
    # The worked example in Higham (2002), published to four decimals.
    bad = matrix([[1, 1, 0], [1, 1, 1], [0, 1, 1]])
    got = nearest_correlation(bad, eig_floor=0.0)
    want = [[1, 0.7607, 0.1573], [0.7607, 1, 0.7607], [0.1573, 0.7607, 1]]
    np.testing.assert_allclose(got, want, atol=5e-5)


def test_nearest_meets_the_floor_by_hand():
    # With all pairs equal to rho the smallest eigenvalue is 1 + 2 rho. By
    # symmetry the nearest matrix is of the same form, so rho = (0.01 - 1) / 2.
    bad = matrix(np.full((3, 3), -0.9) + 1.9 * np.eye(3))
    got = nearest_correlation(bad, eig_floor=0.01)
    want = np.full((3, 3), -0.495) + 1.495 * np.eye(3)
    np.testing.assert_allclose(got, want, atol=1e-9)
    assert np.linalg.eigvalsh(got)[0] == pytest.approx(0.01, abs=1e-8)


def test_nearest_is_nearer_than_any_other_valid_matrix():
    # The nearest point X of a convex set to A is the only one for which
    # <A - X, Z - X> <= 0 at every Z in the set. Clip-and-rescale fails this.
    rng = np.random.default_rng(11)
    noise = np.triu(rng.uniform(-1, 1, (8, 8)), k=1)
    bad = noise + noise.T + np.eye(8)
    floor = 0.05
    got = nearest_correlation(matrix(bad), eig_floor=floor).to_numpy()
    assert np.linalg.eigvalsh(got)[0] >= floor - 1e-8

    values, vectors = np.linalg.eigh(bad)
    clipped = (vectors * np.maximum(values, floor)) @ vectors.T
    scale = np.sqrt(np.diag(clipped))
    clipped = clipped / np.outer(scale, scale)
    blend = 0.9 * clipped + 0.1 * np.eye(8)
    assert np.linalg.eigvalsh(blend)[0] >= floor
    assert np.linalg.norm(got - bad) < np.linalg.norm(blend - bad)

    others = [blend]
    for _ in range(200):
        factor = rng.standard_normal((8, rng.integers(1, 9)))
        factor /= np.linalg.norm(factor, axis=1, keepdims=True)
        others.append((1 - floor) * factor @ factor.T + floor * np.eye(8))
    assert max(np.sum((bad - got) * (z - got)) for z in others) <= 1e-8


def test_nearest_returns_a_good_matrix_unchanged_as_a_copy():
    good = matrix([[1, 0.3], [0.3, 1]], ["ZC", "ZS"])
    got = nearest_correlation(good)
    pd.testing.assert_frame_equal(got, good)
    got.iloc[0, 1] = 0.0
    assert good.iloc[0, 1] == 0.3


def test_nearest_leaves_its_own_output_unchanged():
    once = nearest_correlation(matrix([[1, 1, 0], [1, 1, 1], [0, 1, 1]]))
    pd.testing.assert_frame_equal(nearest_correlation(once), once)


@pytest.mark.parametrize(
    ("bad", "message"),
    [
        (pd.DataFrame(np.ones((2, 3))), "not square"),
        (matrix([[1, 0.2], [0.3, 1]], ["ZC", "ZS"]), "not symmetric.*ZC/ZS"),
        (matrix([[1, NAN], [NAN, 1]], ["ZC", "ZS"]), "missing.*ZC/ZS"),
        (matrix([[1, 0.2], [0.2, 1.1]], ["ZC", "ZS"]), "unit diagonal.*ZS"),
        (
            pd.DataFrame(np.eye(2), index=["ZC", "ZS"], columns=["ZS", "ZC"]),
            "same tickers",
        ),
        (np.eye(2), "DataFrame"),
    ],
)
def test_nearest_says_what_is_wrong_with_its_input(bad, message):
    with pytest.raises(ValueError, match=message):
        nearest_correlation(bad)


def test_nearest_raises_when_out_of_iterations():
    bad = matrix([[1, 1, 0], [1, 1, 1], [0, 1, 1]])
    with pytest.raises(ConvergenceError, match="max_iter=3"):
        nearest_correlation(bad, max_iter=3)


@pytest.mark.parametrize(
    "setting", [{"eig_floor": -0.1}, {"eig_floor": 1.0}, {"tol": 0}, {"max_iter": 0}]
)
def test_nearest_rejects_settings_out_of_range(setting):
    with pytest.raises(ValueError, match=next(iter(setting))):
        nearest_correlation(matrix(np.eye(2)), **setting)


# build_covariance


SHORT = {"min_vol_obs": 30, "min_corr_obs": 30}


def test_build_by_hand():
    # The shrinkage example: correlation 2/3 / sqrt 2. The long half-life makes
    # the volatility weights equal, so the variances are 1e-4 and 2e-4.
    panel = frame(ZC=[0.01, 0.01, -0.01, -0.01], ZS=[0.02, 0.0, 0.0, -0.02])
    got = build_covariance(
        panel,
        method="shrinkage",
        vol_half_life=1e12,
        min_vol_obs=4,
        min_corr_obs=4,
        horizon_days=10,
    )
    want = 10 * np.array([[1e-4, 2e-4 / 3], [2e-4 / 3, 2e-4]])
    np.testing.assert_allclose(got.cov, want, rtol=1e-10)
    np.testing.assert_allclose(got.vol, np.sqrt([1e-4, 2e-4]), rtol=1e-10)
    assert got.shrinkage == pytest.approx(1 / 3)


@pytest.mark.parametrize("method", ["ewma", "shrinkage"])
def test_build_combines_the_public_pieces(method):
    panel = patchy_panel()
    got = build_covariance(
        panel, method=method, lookback=100, vol_half_life=10, corr_half_life=20, **SHORT
    )
    window = panel.iloc[50:]
    vol = ewma_volatility(window, half_life=10, min_obs=30)
    if method == "ewma":
        corr, lam = ewma_correlation(window, half_life=20, min_obs=30), None
    else:
        corr, lam = shrinkage_correlation(window, min_obs=30)
    pd.testing.assert_series_equal(got.vol, vol)
    pd.testing.assert_frame_equal(got.corr, corr)
    assert got.shrinkage == lam
    for a in panel:
        for b in panel:
            assert got.cov.loc[a, b] == pytest.approx(vol[a] * vol[b] * corr.loc[a, b])


def test_build_fills_in_the_diagnostics():
    panel = patchy_panel()
    got = build_covariance(panel, lookback=100, **SHORT)
    assert isinstance(got, CovarianceResult)
    assert got.method == "ewma"
    assert (got.asof, got.window_start) == (panel.index[-1], panel.index[-100])
    assert got.n_rows == 100
    assert got.n_complete_rows == len(panel.iloc[-100:].dropna())
    assert got.min_eig_raw == got.min_eig_final
    assert got.min_eig_raw == pytest.approx(np.linalg.eigvalsh(got.corr)[0])
    assert (got.psd_adjusted, got.frobenius_shift) == (False, 0.0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        got.method = "shrinkage"


def test_build_repairs_the_correlation_and_reports_it():
    panel = near_copy_panel()
    raw = ewma_correlation(panel)
    got = build_covariance(panel, eig_floor=0.01)
    assert got.psd_adjusted is True
    assert got.min_eig_raw == pytest.approx(np.linalg.eigvalsh(raw)[0])
    assert got.min_eig_raw < 0.01
    assert got.min_eig_final == pytest.approx(0.01, abs=1e-8)
    assert got.frobenius_shift == pytest.approx(
        np.sqrt(((got.corr - raw) ** 2).sum().sum())
    )
    np.testing.assert_allclose(np.diag(got.cov), got.vol**2, rtol=1e-12)


def test_build_window_stops_at_asof():
    panel = patchy_panel()
    got = build_covariance(panel, asof=panel.index[119], lookback=80, **SHORT)
    want = build_covariance(panel.iloc[40:120], **SHORT)
    assert (got.asof, got.window_start) == (panel.index[119], panel.index[40])
    pd.testing.assert_frame_equal(got.cov, want.cov)


def test_build_falls_back_to_the_panel_date_before_asof():
    panel = patchy_panel()
    friday = panel.index[panel.index.dayofweek == 4][-1]
    sunday = (friday + pd.Timedelta(days=2)).strftime("%Y-%m-%d")
    assert build_covariance(panel, asof=sunday, **SHORT).asof == friday


def test_build_uses_every_row_when_there_are_fewer_than_lookback():
    panel = patchy_panel()
    got = build_covariance(panel, lookback=10_000, **SHORT)
    assert (got.n_rows, got.window_start) == (len(panel), panel.index[0])


def test_build_counts_only_the_window():
    # RSU has 110 possible rows in the panel but none in the first 40.
    panel = patchy_panel()
    with pytest.raises(InsufficientDataError, match=r"RSU \(\d+\)"):
        build_covariance(panel, asof=panel.index[60], **SHORT)


def test_build_rejects_an_asof_before_the_panel():
    with pytest.raises(InsufficientDataError, match="2020-01-01"):
        build_covariance(patchy_panel(), asof="2020-01-01")


@pytest.mark.parametrize(
    "setting",
    [
        {"method": "garch"},
        {"vol_half_life": 0},
        {"corr_half_life": -1},
        {"lookback": 0},
        {"lookback": 10.5},
        {"horizon_days": 0},
        {"min_vol_obs": 0},
        {"min_corr_obs": 0},
    ],
)
def test_build_names_the_setting_out_of_range(setting):
    with pytest.raises(ValueError, match=next(iter(setting))):
        build_covariance(patchy_panel(), **{**SHORT, **setting})


# Rules that hold for every function that takes a panel


PANEL_FUNCTIONS = [
    lambda p: ewma_volatility(p, min_obs=30),
    lambda p: ewma_correlation(p, min_obs=30),
    lambda p: shrinkage_correlation(p, min_obs=30)[0],
    lambda p: build_covariance(p, **SHORT).cov,
    lambda p: build_covariance(p, method="shrinkage", **SHORT).cov,
]


@pytest.mark.parametrize("function", PANEL_FUNCTIONS)
def test_panel_layout_is_checked(function):
    with pytest.raises(InvalidPanelError, match="sorted"):
        function(patchy_panel().iloc[::-1])


@pytest.mark.parametrize("function", PANEL_FUNCTIONS)
def test_input_is_left_alone_and_ticker_order_is_kept(function):
    panel = patchy_panel()
    before = panel.copy(deep=True)
    got = function(panel)
    pd.testing.assert_frame_equal(panel, before)
    assert list(got.index) == ["ZS", "ZM", "RSU", "FCPO"]
    if isinstance(got, pd.DataFrame):
        assert list(got.columns) == list(got.index)
        np.testing.assert_array_equal(got, got.T)


@pytest.mark.parametrize("function", [ewma_volatility, ewma_correlation])
def test_half_life_must_be_positive(function):
    with pytest.raises(ValueError, match="half_life"):
        function(patchy_panel(), half_life=0)
