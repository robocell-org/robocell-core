"""A planar position in metres."""

from dataclasses import dataclass
from typing import TypedDict, final


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    x: float
    y: float


@final
@dataclass(frozen=True, slots=True)
class Point:
    """A planar position in metres."""

    _x: float
    _y: float

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"x": self._x, "y": self._y}
