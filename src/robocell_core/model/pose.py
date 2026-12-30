"""A planar position and heading in radians."""

from dataclasses import dataclass
from typing import TypedDict, final


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    x: float
    y: float
    yaw: float


@final
@dataclass(frozen=True, slots=True)
class Pose:
    """A planar position and heading in radians."""

    _x: float
    _y: float
    _yaw: float

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"x": self._x, "y": self._y, "yaw": self._yaw}
