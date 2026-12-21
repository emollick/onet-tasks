"""nlq - Norquist-Lowry quantitative library.

Public names are re-exported here. Anything not listed in ``__all__`` is
internal and may change without notice.
"""

from ._common import (
    TRADING_DAYS,
    ConvergenceError,
    InsufficientDataError,
    InvalidPanelError,
    NLQError,
)
from .covariance import (
    CovarianceResult,
    build_covariance,
    ewma_correlation,
    ewma_volatility,
    nearest_correlation,
    shrinkage_correlation,
)
from .returns import log_returns, roll_adjusted_returns

__version__ = "1.8.0"

__all__ = [
    "TRADING_DAYS",
    "ConvergenceError",
    "CovarianceResult",
    "InsufficientDataError",
    "InvalidPanelError",
    "NLQError",
    "build_covariance",
    "ewma_correlation",
    "ewma_volatility",
    "log_returns",
    "nearest_correlation",
    "roll_adjusted_returns",
    "shrinkage_correlation",
]
