"""Depth measurements captured together."""

from dataclasses import dataclass
from typing import Literal, TypedDict, final, override

from robocell_core.model.ray import Ray
from robocell_core.model.stamp import Stamp
from robocell_core.model.tag import Tag


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    stamp: Stamp
    rays: tuple[Ray, ...]


@final
@dataclass(frozen=True, slots=True)
class Scan(Tag):
    """Depth measurements captured together."""

    _stamp: Stamp
    _rays: tuple[Ray, ...]

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"stamp": self._stamp, "rays": self._rays}

    @override
    def kind(self) -> Literal["scan"]:
        """Identify the payload in the event stream."""
        return "scan"
