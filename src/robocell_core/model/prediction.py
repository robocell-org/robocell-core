"""Predicted path and its support at the decision time."""

from dataclasses import dataclass
from typing import TypedDict, final

from robocell_core.model.forecast import Forecast
from robocell_core.model.point import Point


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    path: tuple[Point, ...]
    forecasts: tuple[Forecast, ...]
    validated: bool
    exhausted: bool


@final
@dataclass(frozen=True, slots=True)
class Prediction:
    """Predicted path and its support at the decision time."""

    _path: tuple[Point, ...]
    _forecasts: tuple[Forecast, ...]
    _validated: bool
    _exhausted: bool

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {
            "path": self._path,
            "forecasts": self._forecasts,
            "validated": self._validated,
            "exhausted": self._exhausted,
        }
