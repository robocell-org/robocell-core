"""Predicted target position at an absolute simulation time."""

from dataclasses import dataclass
from typing import TypedDict, final

from robocell_core.model.point import Point


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    time: float
    position: Point


@final
@dataclass(frozen=True, slots=True)
class Forecast:
    """Predicted target position at an absolute simulation time."""

    _time: float
    _position: Point

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"time": self._time, "position": self._position}
