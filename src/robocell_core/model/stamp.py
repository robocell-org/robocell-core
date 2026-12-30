"""Simulation timestamps and estimated sensor pose at capture."""

from dataclasses import dataclass
from typing import TypedDict, final

from robocell_core.model.pose import Pose


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    captured: float
    delivered: float
    pose: Pose


@final
@dataclass(frozen=True, slots=True)
class Stamp:
    """Simulation timestamps and estimated sensor pose at capture."""

    _captured: float
    _delivered: float
    _pose: Pose

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {
            "captured": self._captured,
            "delivered": self._delivered,
            "pose": self._pose,
        }
