"""An observed marker and its world position."""

from dataclasses import dataclass
from typing import TypedDict, final

from robocell_core.model.point import Point


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    id: str
    position: Point


@final
@dataclass(frozen=True, slots=True)
class Detection:
    """An observed marker and its world position."""

    _id: str
    _position: Point

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"id": self._id, "position": self._position}
