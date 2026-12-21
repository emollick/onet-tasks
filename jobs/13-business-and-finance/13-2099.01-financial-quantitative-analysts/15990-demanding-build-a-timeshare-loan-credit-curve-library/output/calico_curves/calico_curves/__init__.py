"""Credit curve library for timeshare notes (QL-07). See README.md."""
from .model import CurveModel, Projection, fit
from .tape import TapeError, load_tape, outcomes, snapshot

__all__ = ["load_tape", "fit", "CurveModel", "Projection", "snapshot", "outcomes", "TapeError"]
__version__ = "1.0.0"
