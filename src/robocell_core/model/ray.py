"""Depth evidence along one sensor-relative bearing."""

from dataclasses import dataclass
from typing import Literal, TypedDict, final


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    angle: float
    distance: float
    status: Literal["hit", "miss", "blind", "invalid"]


@final
@dataclass(frozen=True, slots=True)
class Ray:
    """Depth evidence along one sensor-relative bearing."""

    _angle: float
    _distance: float
    _status: Literal["hit", "miss", "blind", "invalid"]

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {
            "angle": self._angle,
            "distance": self._distance,
            "status": self._status,
        }
