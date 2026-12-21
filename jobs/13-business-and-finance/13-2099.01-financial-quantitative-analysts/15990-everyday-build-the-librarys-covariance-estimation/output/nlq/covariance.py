"""Volatility, correlation and covariance for the futures and FX universe.

Implements specification QL-2026-14, version 1.1. Volatility and correlation
are estimated separately and then combined, because volatility moves faster
than correlation and needs a shorter memory. Two correlation estimates are
offered: exponentially weighted ("ewma") for day-to-day risk, and shrinkage
towards zero correlation ("shrinkage") for hedge ratios and allocation.

Every function takes a panel as produced by ``nlq.returns``. The first return
after a closed day is used as it stands, and a closed day is left out of the
sums rather than counted as a zero return.

Settlement times differ across venues and no correction is made for that here,
so correlations of palm oil and rapeseed with the US contracts read low.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from ._common import (
    ConvergenceError,
    InsufficientDataError,
    check_panel,
    check_positive,
)

__all__ = [
    "CovarianceResult",
    "build_covariance",
    "ewma_correlation",
    "ewma_volatility",
    "nearest_correlation",
    "shrinkage_correlation",
]

_METHODS = ("ewma", "shrinkage")

#: How closely the smallest eigenvalue must meet the floor (spec 3.4).
_EIG_TOL = 1e-8

#: Rounding allowed in the symmetry and unit diagonal of a correlation input.
_INPUT_TOL = 1e-8


@dataclass(frozen=True, eq=False)
class CovarianceResult:
    """What ``build_covariance`` returns.

    Attributes
    ----------
    cov : DataFrame
        Ticker x ticker covariance of log returns over ``horizon_days``, in
        decimal squared.
    corr : DataFrame
        Correlation used in ``cov``, after any repair.
    vol : Series
        One-day volatility by ticker, in decimal form (0.01 is 1% a day).
        Neither annualised nor scaled to the horizon.
    method : str
        "ewma" or "shrinkage".
    asof, window_start : Timestamp
        Last and first dates of the window actually used.
    n_rows : int
        Rows in the window.
    n_complete_rows : int
        Rows of the window on which every series is present.
    shrinkage : float or None
        Shrinkage intensity lambda, 0 to 1. None for "ewma".
    min_eig_raw, min_eig_final : float
        Smallest eigenvalue of the correlation before and after the repair.
    psd_adjusted : bool
        True if the repair changed the matrix.
    frobenius_shift : float
        Frobenius norm of the change made by the repair, 0.0 if none.
    """

    cov: pd.DataFrame
    corr: pd.DataFrame
    vol: pd.Series
    method: str
    asof: pd.Timestamp
    window_start: pd.Timestamp
    n_rows: int
    n_complete_rows: int
    shrinkage: float | None
    min_eig_raw: float
    min_eig_final: float
    psd_adjusted: bool
    frobenius_shift: float


def ewma_volatility(
    returns: pd.DataFrame, *, half_life: float = 42, min_obs: int = 60
) -> pd.Series:
    """Exponentially weighted one-day volatility, zero mean.

    ``vol_i = sqrt( SUM_t w_t r_it^2 / SUM_t w_t )``, summed over the rows
    where ``r_it`` is present, with ``w_t = 0.5 ** (age_t / half_life)``. Age
    is the number of panel rows back from the last row, and counts rows on
    which the series is missing.

    Parameters
    ----------
    returns : DataFrame
        Date x ticker log returns in decimal form. NaN marks a closed day.
        Every row is used; the last row has age 0.
    half_life : float
        Half-life of the weights, in panel rows.
    min_obs : int
        Fewest observations allowed for any series.

    Returns
    -------
    Series
        Daily volatility by ticker, in decimal form, not annualised.

    Raises
    ------
    InvalidPanelError
        Bad panel layout.
    InsufficientDataError
        A series has fewer than ``min_obs`` observations, or all of them are
        so old that their weight is zero in floating point.
    ValueError
        ``half_life`` is not positive, or ``min_obs`` is not a whole number
        of at least 1.

    Examples
    --------
    >>> idx = pd.to_datetime(["2026-06-10", "2026-06-11", "2026-06-12"])
    >>> r = pd.DataFrame({"RS": [0.02, np.nan, 0.01]}, index=idx)
    >>> float(ewma_volatility(r, half_life=1, min_obs=2)["RS"].round(6))
    0.012649
    """
    half_life = check_positive(half_life, "half_life")
    min_obs = _check_count(min_obs, "min_obs")
    panel = check_panel(returns)
    _check_series_counts(panel, min_obs)

    present = panel.notna().to_numpy(dtype="float64")
    values = panel.fillna(0.0).to_numpy()
    weights = _ewma_weights(len(panel), half_life)
    total = weights @ present
    if (total == 0.0).any():
        names = ", ".join(str(t) for t in panel.columns[total == 0.0])
        raise InsufficientDataError(
            f"half_life={half_life:g} leaves no weight on the observations of: {names}"
        )
    return pd.Series(
        np.sqrt(weights @ values**2 / total), index=panel.columns, name="volatility"
    )


def ewma_correlation(
    returns: pd.DataFrame, *, half_life: float = 126, min_obs: int = 120
) -> pd.DataFrame:
    """Exponentially weighted pairwise correlation, zero mean.

    ``corr_ij = SUM_t w_t r_it r_jt / sqrt( SUM_t w_t r_it^2 * SUM_t w_t r_jt^2 )``
    with all three sums over the rows where both returns are present, and
    ``w_t = 0.5 ** (age_t / half_life)`` as in ``ewma_volatility``.

    Pairs are estimated on different sets of dates, so the matrix can have a
    negative eigenvalue. It is returned as estimated; pass it through
    ``nearest_correlation`` before inverting it or using it for a portfolio.

    Parameters
    ----------
    returns : DataFrame
        Date x ticker log returns in decimal form. NaN marks a closed day.
        Every row is used; the last row has age 0.
    half_life : float
        Half-life of the weights, in panel rows.
    min_obs : int
        Fewest observations allowed for any series, and fewest common dates
        allowed for any pair.

    Returns
    -------
    DataFrame
        Ticker x ticker correlations, no units, unit diagonal.

    Raises
    ------
    InvalidPanelError
        Bad panel layout.
    InsufficientDataError
        A series or a pair has fewer than ``min_obs`` observations, or a
        series has zero variance, so that its correlation is undefined.
    ValueError
        ``half_life`` is not positive, or ``min_obs`` is not a whole number
        of at least 1.
    """
    half_life = check_positive(half_life, "half_life")
    min_obs = _check_count(min_obs, "min_obs")
    panel = check_panel(returns)
    _check_series_counts(panel, min_obs)
    tickers = panel.columns

    present = panel.notna().to_numpy(dtype="float64")
    common = present.T @ present
    short = np.argwhere(np.triu(common < min_obs, k=1))
    if len(short):
        listed = ", ".join(
            f"{tickers[i]}/{tickers[j]} ({int(common[i, j])})" for i, j in short
        )
        raise InsufficientDataError(f"fewer than {min_obs} common dates: {listed}")

    values = panel.fillna(0.0).to_numpy()
    _check_variance(tickers, (values == 0.0).all(axis=0), "in the window")

    root = np.sqrt(_ewma_weights(len(panel), half_life))[:, None]
    weighted = root * values
    cross = weighted.T @ weighted
    # square[i, j] is the weighted sum of r_i^2 over the rows shared with j.
    square = (weighted**2).T @ present
    if (square == 0.0).any():
        i, j = np.argwhere(square == 0.0)[0]
        raise InsufficientDataError(
            f"{tickers[i]} has zero weighted variance on the dates it shares with "
            f"{tickers[j]}, so their correlation is undefined"
        )
    corr = np.clip(cross / (np.sqrt(square) * np.sqrt(square.T)), -1.0, 1.0)
    return _as_correlation(corr, tickers)


def shrinkage_correlation(
    returns: pd.DataFrame, *, min_obs: int = 120
) -> tuple[pd.DataFrame, float]:
    """Sample correlation shrunk towards zero correlation.

    Equal weights, on the ``n`` rows where every series is present. With
    ``x_ki`` the return standardised by its sample mean and its sample
    standard deviation (divisor n - 1) and ``w_kij = x_ki * x_kj``::

        wbar_ij = (1/n) SUM_k w_kij
        r_ij    = n/(n-1) * wbar_ij
        var_ij  = n/(n-1)^3 * SUM_k (w_kij - wbar_ij)^2
        lambda  = SUM_{i<>j} var_ij / SUM_{i<>j} r_ij^2, limited to 0 to 1
        corr_ij = (1 - lambda) * r_ij for i <> j, corr_ii = 1

    Parameters
    ----------
    returns : DataFrame
        Date x ticker log returns in decimal form. NaN marks a closed day.
        One short or often-closed series reduces the rows used for all.
    min_obs : int
        Fewest complete rows allowed, at least 2.

    Returns
    -------
    corr : DataFrame
        Ticker x ticker correlations, no units, unit diagonal.
    shrinkage : float
        The intensity lambda: 0 keeps the sample correlation, 1 sets every
        correlation to zero. It is 1 if all sample correlations are zero, and
        for a single ticker.

    Raises
    ------
    InvalidPanelError
        Bad panel layout.
    InsufficientDataError
        Fewer than ``min_obs`` complete rows, or a series is constant on them,
        so that its correlation is undefined.
    ValueError
        ``min_obs`` is not a whole number of at least 2.

    References
    ----------
    Schäfer, J. and Strimmer, K. (2005), "A shrinkage approach to large-scale
    covariance matrix estimation and implications for functional genomics",
    Statistical Applications in Genetics and Molecular Biology 4(1),
    article 32.
    """
    min_obs = _check_count(min_obs, "min_obs", least=2)
    panel = check_panel(returns)
    tickers = panel.columns
    values = panel.dropna().to_numpy()
    n = len(values)
    if n < min_obs:
        counts = panel.count()
        shortest = int(counts.to_numpy().argmin())
        raise InsufficientDataError(
            f"{n} complete rows, {min_obs} needed for shrinkage; the series with "
            f"fewest observations is {tickers[shortest]} ({counts.iloc[shortest]})"
        )
    constant = values.max(axis=0) == values.min(axis=0)
    _check_variance(tickers, constant, "on the complete rows")

    x = (values - values.mean(axis=0)) / values.std(axis=0, ddof=1)
    wbar = x.T @ x / n
    r = n / (n - 1) * wbar
    # SUM_k (w_kij - wbar_ij)^2 = SUM_k w_kij^2 - n * wbar_ij^2
    squares = x**2
    var = n / (n - 1) ** 3 * (squares.T @ squares - n * wbar**2)

    off = ~np.eye(len(tickers), dtype=bool)
    signal = float((r[off] ** 2).sum())
    noise = float(var[off].sum())
    shrinkage = min(max(noise / signal, 0.0), 1.0) if signal > 0.0 else 1.0
    return _as_correlation((1.0 - shrinkage) * r, tickers), shrinkage


def nearest_correlation(
    corr: pd.DataFrame,
    *,
    eig_floor: float = 1e-4,
    tol: float = 1e-10,
    max_iter: int = 500,
) -> pd.DataFrame:
    """Nearest correlation matrix with no eigenvalue below a floor.

    Minimises the Frobenius norm of the change, subject to a unit diagonal
    and a smallest eigenvalue of at least ``eig_floor``. Projects in turn onto
    the two sets, with Dykstra's correction on the eigenvalue step (Higham's
    algorithm 3.3, with the floor in place of zero).

    Parameters
    ----------
    corr : DataFrame
        Ticker x ticker correlations, symmetric with a unit diagonal.
    eig_floor : float
        Smallest eigenvalue allowed, from 0 up to but not including 1. It is
        met to within 1e-8.
    tol : float
        Stop when both the last change in the matrix and the gap between the
        two projections, relative to the norm of the matrix, are at or below
        this.
    max_iter : int
        Iteration limit.

    Returns
    -------
    DataFrame
        The repaired matrix, or an unchanged copy of ``corr`` if it meets the
        floor already.

    Raises
    ------
    ValueError
        ``corr`` is not a square DataFrame with the same tickers on both
        edges, has missing or infinite values, is not symmetric or lacks a
        unit diagonal; or a setting is out of range.
    ConvergenceError
        No convergence within ``max_iter`` iterations.

    References
    ----------
    Higham, N. J. (2002), "Computing the nearest correlation matrix: a problem
    from finance", IMA Journal of Numerical Analysis 22(3), 329-343.

    Examples
    --------
    >>> bad = pd.DataFrame([[1.0, 1.0, 0.0], [1.0, 1.0, 1.0], [0.0, 1.0, 1.0]])
    >>> nearest_correlation(bad, eig_floor=0.0).iloc[0].round(4).tolist()
    [1.0, 0.7607, 0.1573]
    """
    eig_floor = float(eig_floor)
    if not 0.0 <= eig_floor < 1.0:
        raise ValueError(f"eig_floor must be at least 0 and below 1, got {eig_floor}")
    tol = check_positive(tol, "tol")
    max_iter = _check_count(max_iter, "max_iter")
    given = _check_correlation(corr)
    if _min_eig(given) >= eig_floor - _EIG_TOL:
        return corr.astype("float64").copy()

    current = (given + given.T) / 2.0
    correction = np.zeros_like(current)
    for _ in range(max_iter):
        shifted = current - correction
        floored = _floor_eigenvalues(shifted, eig_floor)
        correction = floored - shifted
        previous, current = current, floored.copy()
        np.fill_diagonal(current, 1.0)
        gap = max(
            np.linalg.norm(current - previous), np.linalg.norm(current - floored)
        ) / np.linalg.norm(current)
        if gap <= tol and _min_eig(current) >= eig_floor - _EIG_TOL:
            return _as_correlation(current, corr.columns)
    raise ConvergenceError(
        f"nearest_correlation stopped at max_iter={max_iter} with a relative "
        f"change of {gap:.1e} (tol={tol:g}) and a smallest eigenvalue of "
        f"{_min_eig(current):.6e} (eig_floor={eig_floor:g})"
    )


def build_covariance(
    returns: pd.DataFrame,
    *,
    method: str = "ewma",
    asof: pd.Timestamp | str | None = None,
    lookback: int = 504,
    vol_half_life: float = 42,
    corr_half_life: float = 126,
    min_vol_obs: int = 60,
    min_corr_obs: int = 120,
    eig_floor: float = 1e-4,
    horizon_days: float = 1,
) -> CovarianceResult:
    """Covariance matrix of log returns as of a date.

    ``cov_ij = horizon_days * vol_i * vol_j * corr_ij``. The volatilities are
    those of ``ewma_volatility`` under both methods. The correlation is that
    of ``ewma_correlation`` or ``shrinkage_correlation``, passed through
    ``nearest_correlation``.

    Parameters
    ----------
    returns : DataFrame
        Date x ticker log returns in decimal form. NaN marks a closed day.
        Pass only the tickers wanted in the matrix: under "shrinkage" every
        one of them affects the rows used and lambda.
    method : str
        "ewma" for day-to-day risk, "shrinkage" for hedge ratios and
        allocation.
    asof : Timestamp, str or None
        Last date to use. None means the last date in the panel. If it is not
        a panel date, the last panel date before it applies.
    lookback : int
        Window length in panel rows. All rows are used if there are fewer.
    vol_half_life, corr_half_life : float
        Half-lives in panel rows. ``corr_half_life`` has no effect under
        "shrinkage", which weights its rows equally.
    min_vol_obs : int
        Fewest observations in the window for a volatility.
    min_corr_obs : int
        Fewest observations per series and common dates per pair for "ewma";
        fewest complete rows for "shrinkage".
    eig_floor : float
        Smallest eigenvalue allowed in the correlation.
    horizon_days : float
        Trading days the covariance covers, scaled by the square root of time.

    Returns
    -------
    CovarianceResult
        Covariance, correlation, volatility and diagnostics, in the caller's
        ticker order.

    Raises
    ------
    InvalidPanelError
        Bad panel layout.
    InsufficientDataError
        No panel date on or before ``asof``; too few observations, common
        dates or complete rows in the window; or a series with zero variance.
    ConvergenceError
        The correlation could not be repaired within the iteration limit.
    ValueError
        Unknown method, or a setting out of range.

    Examples
    --------
    Dollar volatility of a book over one day, with ``exposure_usd`` a Series
    of signed US dollar exposures indexed by ticker::

        res = build_covariance(returns[list(exposure_usd.index)])
        usd_vol = np.sqrt(exposure_usd @ res.cov @ exposure_usd)
    """
    if method not in _METHODS:
        raise ValueError(f"method must be one of {_METHODS}, got {method!r}")
    lookback = _check_count(lookback, "lookback")
    vol_half_life = check_positive(vol_half_life, "vol_half_life")
    corr_half_life = check_positive(corr_half_life, "corr_half_life")
    min_vol_obs = _check_count(min_vol_obs, "min_vol_obs")
    min_corr_obs = _check_count(min_corr_obs, "min_corr_obs")
    horizon_days = check_positive(horizon_days, "horizon_days")
    panel = check_panel(returns)
    if asof is not None:
        panel = panel.loc[panel.index <= pd.Timestamp(asof)]
        if panel.empty:
            raise InsufficientDataError(f"returns has no date on or before asof={asof}")
    window = panel.iloc[-lookback:]

    vol = ewma_volatility(window, half_life=vol_half_life, min_obs=min_vol_obs)
    shrinkage = None
    if method == "ewma":
        raw = ewma_correlation(window, half_life=corr_half_life, min_obs=min_corr_obs)
    else:
        raw, shrinkage = shrinkage_correlation(window, min_obs=min_corr_obs)
    corr = nearest_correlation(raw, eig_floor=eig_floor)
    shift = float(np.linalg.norm(corr.to_numpy() - raw.to_numpy()))

    daily = vol.to_numpy()
    cov = horizon_days * np.outer(daily, daily) * corr.to_numpy()
    return CovarianceResult(
        cov=pd.DataFrame(cov, index=corr.index, columns=corr.columns),
        corr=corr,
        vol=vol,
        method=method,
        asof=window.index[-1],
        window_start=window.index[0],
        n_rows=len(window),
        n_complete_rows=int(window.notna().all(axis=1).sum()),
        shrinkage=shrinkage,
        min_eig_raw=_min_eig(raw.to_numpy()),
        min_eig_final=_min_eig(corr.to_numpy()),
        psd_adjusted=shift > 0.0,
        frobenius_shift=shift,
    )


def _ewma_weights(n_rows: int, half_life: float) -> np.ndarray:
    """Weights 0.5 ** (age / half_life), oldest row first, last row 1."""
    age = np.arange(n_rows - 1, -1, -1, dtype="float64")
    return 0.5 ** (age / half_life)


def _as_correlation(values: np.ndarray, tickers: pd.Index) -> pd.DataFrame:
    """Label a correlation array, removing rounding from symmetry and diagonal."""
    out = (values + values.T) / 2.0
    np.fill_diagonal(out, 1.0)
    return pd.DataFrame(out, index=tickers, columns=tickers)


def _min_eig(matrix: np.ndarray) -> float:
    """Smallest eigenvalue of a symmetric matrix."""
    return float(np.linalg.eigvalsh(matrix)[0])


def _floor_eigenvalues(matrix: np.ndarray, eig_floor: float) -> np.ndarray:
    """Nearest symmetric matrix with no eigenvalue below ``eig_floor``."""
    values, vectors = np.linalg.eigh(matrix)
    out = (vectors * np.maximum(values, eig_floor)) @ vectors.T
    return (out + out.T) / 2.0


def _check_count(value: int, name: str, *, least: int = 1) -> int:
    """Return ``value`` as an int, or raise ValueError if below ``least``."""
    number = float(value)
    if not (number.is_integer() and number >= least):
        raise ValueError(
            f"{name} must be a whole number of at least {least}, got {value}"
        )
    return int(number)


def _check_series_counts(panel: pd.DataFrame, min_obs: int) -> None:
    """Raise if any series has fewer than ``min_obs`` observations."""
    counts = panel.count()
    short = counts[counts < min_obs]
    if len(short):
        listed = ", ".join(f"{ticker} ({count})" for ticker, count in short.items())
        raise InsufficientDataError(f"fewer than {min_obs} observations: {listed}")


def _check_variance(tickers: pd.Index, flat: np.ndarray, where: str) -> None:
    """Raise if any series is flagged as having zero variance."""
    if flat.any():
        names = ", ".join(str(t) for t in tickers[flat])
        raise InsufficientDataError(
            f"zero variance {where}, so correlation is undefined: {names}"
        )


def _check_correlation(corr: pd.DataFrame) -> np.ndarray:
    """Check the layout of a correlation matrix and return its values."""
    if not isinstance(corr, pd.DataFrame):
        raise ValueError(f"corr must be a DataFrame, got {type(corr).__name__}")
    rows, cols = corr.shape
    if rows != cols or rows == 0:
        raise ValueError(f"corr is not square: {rows} rows, {cols} columns")
    if not corr.index.equals(corr.columns):
        raise ValueError("corr must have the same tickers, in one order, on both edges")
    values = corr.to_numpy(dtype="float64")

    def first_pair(bad: np.ndarray) -> str:
        i, j = np.argwhere(bad)[0]
        return f"{corr.index[i]}/{corr.columns[j]}"

    if not np.isfinite(values).all():
        pair = first_pair(~np.isfinite(values))
        raise ValueError(f"corr has missing or infinite values, first at {pair}")
    uneven = np.abs(values - values.T) > _INPUT_TOL
    if uneven.any():
        raise ValueError(f"corr is not symmetric, first at {first_pair(uneven)}")
    off_unit = np.abs(np.diag(values) - 1.0) > _INPUT_TOL
    if off_unit.any():
        ticker = corr.index[int(np.argmax(off_unit))]
        raise ValueError(f"corr does not have a unit diagonal, first at {ticker}")
    return values
