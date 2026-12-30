"""One camera exposure, including exposures without detections."""

from dataclasses import dataclass
from typing import Literal, TypedDict, final, override

from robocell_core.model.detection import Detection
from robocell_core.model.stamp import Stamp
from robocell_core.model.tag import Tag


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    stamp: Stamp
    detections: tuple[Detection, ...]


@final
@dataclass(frozen=True, slots=True)
class Frame(Tag):
    """One camera exposure, including exposures without detections."""

    _stamp: Stamp
    _detections: tuple[Detection, ...]

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"stamp": self._stamp, "detections": self._detections}

    @override
    def kind(self) -> Literal["frame"]:
        """Identify the payload in the event stream."""
        return "frame"
