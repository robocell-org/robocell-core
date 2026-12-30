"""World-aligned map bounds in cells and metres per cell."""

from dataclasses import dataclass
from typing import TypedDict, final

from robocell_core.model.point import Point


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    origin: Point
    width: int
    height: int
    resolution: float


@final
@dataclass(frozen=True, slots=True)
class Grid:
    """World-aligned map bounds in cells and metres per cell."""

    _origin: Point
    _width: int
    _height: int
    _resolution: float

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {
            "origin": self._origin,
            "width": self._width,
            "height": self._height,
            "resolution": self._resolution,
        }
