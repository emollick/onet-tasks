"""Shared constants, exceptions and input checks."""

from __future__ import annotations

import numpy as np
import pandas as pd

#: Trading days per year used for every annualisation in the library.
TRADING_DAYS: int = 252


class NLQError(Exception):
    """Base class for all errors raised on purpose by nlq."""


class InvalidPanelError(NLQError, ValueError):
    """The input panel breaks one of the library's layout rules."""


class InsufficientDataError(NLQError, ValueError):
    """There are too few observations to compute the requested estimate."""


class ConvergenceError(NLQError, RuntimeError):
    """An iterative routine stopped at its iteration limit."""


def check_panel(panel: pd.DataFrame, name: str = "returns") -> pd.DataFrame:
    """Check a date x ticker panel and return it as a float copy.

    Parameters
    ----------
    panel : DataFrame
        Dates in the index, one column per ticker. NaN marks a day on which
        the series did not settle.
    name : str
        How to refer to the panel in error messages.

    Returns
    -------
    DataFrame
        A float64 copy. The caller's object is never modified.

    Raises
    ------
    InvalidPanelError
        Not a DataFrame, empty, index not a strictly increasing
        DatetimeIndex, duplicate tickers, or infinite values.
    """
    if not isinstance(panel, pd.DataFrame):
        raise InvalidPanelError(f"{name} must be a DataFrame, got {type(panel).__name__}")
    if panel.empty:
        raise InvalidPanelError(f"{name} is empty")
    if not isinstance(panel.index, pd.DatetimeIndex):
        raise InvalidPanelError(f"{name} must have a DatetimeIndex")
    if not (panel.index.is_monotonic_increasing and panel.index.is_unique):
        raise InvalidPanelError(f"{name} dates must be sorted and unique")
    if not panel.columns.is_unique:
        dupes = sorted(set(panel.columns[panel.columns.duplicated()]))
        raise InvalidPanelError(f"{name} has duplicate tickers: {dupes}")
    out = panel.astype("float64")
    if np.isinf(out.to_numpy()).any():
        raise InvalidPanelError(f"{name} contains infinite values")
    return out.copy()


def check_positive(value: float, name: str) -> float:
    """Return ``value`` as a float, or raise ValueError if it is not > 0."""
    value = float(value)
    if not (np.isfinite(value) and value > 0.0):
        raise ValueError(f"{name} must be a positive number, got {value}")
    return value
