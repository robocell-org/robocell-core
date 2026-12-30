"""Values exchanged with a policy at decision time."""

from typing import Protocol

from robocell_core.model.action import Action
from robocell_core.model.command import Command
from robocell_core.model.detection import Detection
from robocell_core.model.diagnostics import Diagnostics
from robocell_core.model.forecast import Forecast
from robocell_core.model.frame import Frame
from robocell_core.model.grid import Grid
from robocell_core.model.observation import Observation
from robocell_core.model.occupancy import Map
from robocell_core.model.point import Point
from robocell_core.model.pose import Pose
from robocell_core.model.prediction import Prediction
from robocell_core.model.ray import Ray
from robocell_core.model.samples import Samples
from robocell_core.model.scan import Scan
from robocell_core.model.stamp import Stamp
from robocell_core.model.tag import Tag

__all__ = [
    "Action",
    "Command",
    "Detection",
    "Diagnostics",
    "Forecast",
    "Frame",
    "Grid",
    "Map",
    "Observation",
    "Point",
    "Policy",
    "Pose",
    "Prediction",
    "Ray",
    "Samples",
    "Scan",
    "Stamp",
    "Tag",
]


class Policy(Protocol):
    """External decision policy operating on delivered observations."""

    def reset(self) -> None:
        """Start a new trial."""
        ...

    def step(self, observation: Observation) -> Command | Action:
        """Choose the next command."""
        ...
