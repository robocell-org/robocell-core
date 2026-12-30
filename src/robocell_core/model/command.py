"""Requested forward speed and yaw rate."""

from dataclasses import dataclass
from typing import Literal, TypedDict, final, override

from robocell_core.model.tag import Tag


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    linear: float
    angular: float


@final
@dataclass(frozen=True, slots=True)
class Command(Tag):
    """Requested forward speed and yaw rate."""

    _linear: float
    _angular: float

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"linear": self._linear, "angular": self._angular}

    @override
    def kind(self) -> Literal["command"]:
        """Identify the payload in the event stream."""
        return "command"
