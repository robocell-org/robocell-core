"""All information available to the controller at a tick."""

from dataclasses import dataclass
from typing import Literal, TypedDict, final, override

from robocell_core.model.occupancy import Map
from robocell_core.model.pose import Pose
from robocell_core.model.samples import Samples
from robocell_core.model.tag import Tag


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    time: float
    pose: Pose
    map: Map
    samples: Samples


@final
@dataclass(frozen=True, slots=True)
class Observation(Tag):
    """All information available to the controller at a tick."""

    _time: float
    _pose: Pose
    _map: Map
    _samples: Samples

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {
            "time": self._time,
            "pose": self._pose,
            "map": self._map,
            "samples": self._samples,
        }

    @override
    def kind(self) -> Literal["observation"]:
        """Identify the payload in the event stream."""
        return "observation"
