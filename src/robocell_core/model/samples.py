"""Only measurements newly delivered at a tick."""

from dataclasses import dataclass
from typing import TypedDict, final

from robocell_core.model.frame import Frame
from robocell_core.model.scan import Scan


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    frames: tuple[Frame, ...]
    scans: tuple[Scan, ...]


@final
@dataclass(frozen=True, slots=True)
class Samples:
    """Only measurements newly delivered at a tick."""

    _frames: tuple[Frame, ...] = ()
    _scans: tuple[Scan, ...] = ()

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"frames": self._frames, "scans": self._scans}
