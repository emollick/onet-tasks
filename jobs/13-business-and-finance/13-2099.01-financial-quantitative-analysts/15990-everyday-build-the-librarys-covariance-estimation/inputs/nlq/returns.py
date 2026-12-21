"""Return construction for futures and FX series.

The panels these functions produce are the standard input to the rest of the
library: log returns in decimal form, dates in rows, tickers in columns, NaN on
days when a series did not settle. The first return after a closed day runs
from the last settlement before it, so it covers more than one calendar day.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from ._common import InvalidPanelError, check_panel

__all__ = ["log_returns", "roll_adjusted_returns"]


def log_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Settlement-to-settlement log returns, skipping closed days.

    Parameters
    ----------
    prices : DataFrame
        Date x ticker settlements. NaN marks a closed day.

    Returns
    -------
    DataFrame
        Same shape as ``prices``. The first settlement of each series and
        every closed day are NaN.

    Raises
    ------
    InvalidPanelError
        Bad panel layout, or a settlement at or below zero.

    Examples
    --------
    >>> idx = pd.to_datetime(["2026-06-10", "2026-06-11", "2026-06-12"])
    >>> px = pd.DataFrame({"ZC": [400.0, np.nan, 404.0]}, index=idx)
    >>> round(log_returns(px)["ZC"].iloc[-1], 6)
    0.00995
    """
    px = check_panel(prices, "prices")
    if (px <= 0.0).to_numpy().any():
        raise InvalidPanelError("prices must be above zero to take logs")
    previous = px.ffill().shift(1)
    return np.log(px / previous)


def roll_adjusted_returns(settlements: pd.DataFrame, held: pd.Series) -> pd.Series:
    """Log returns of a rolled futures position, free of roll jumps.

    The return on day t is taken on the contract held at the previous
    settlement, so the price gap between the old and new contract never
    enters the series.

    Parameters
    ----------
    settlements : DataFrame
        Date x contract settlements for one commodity, e.g. columns
        ``ZCN26``, ``ZCU26``. NaN marks no settlement.
    held : Series
        Contract code held at the close of each date, after any roll done
        that day. Same index as ``settlements``.

    Returns
    -------
    Series
        Log returns indexed by date. NaN on the first date and on days when
        the held contract did not settle.

    Raises
    ------
    InvalidPanelError
        Bad panel layout, mismatched index, or an unknown contract code.
    """
    px = check_panel(settlements, "settlements")
    if not held.index.equals(px.index):
        raise InvalidPanelError("held must share the settlements index")
    unknown = sorted(set(held) - set(px.columns))
    if unknown:
        raise InvalidPanelError(f"held names contracts with no settlements: {unknown}")

    column = px.columns.get_indexer(held)
    row = np.arange(len(px))
    by_contract = log_returns(px).to_numpy()
    out = np.full(len(px), np.nan)
    out[1:] = by_contract[row[1:], column[:-1]]
    return pd.Series(out, index=px.index, name="return")
