"""Motion bounds supplied by the application or backend."""

from dataclasses import dataclass
from math import isfinite
from typing import TypedDict, final


@final
class _Snapshot(TypedDict):
    """Maximum forward speed, yaw rate and yaw acceleration in SI units."""

    linear: float
    angular: float
    acceleration: float


@final
@dataclass(frozen=True, slots=True)
class Limits:
    """Positive magnitudes used for command validation and turn planning."""

    _linear: float
    _angular: float
    _acceleration: float

    def __call__(self) -> _Snapshot:
        """Validate the profile before publishing its detached snapshot."""
        for bound in (self._linear, self._angular, self._acceleration):
            if not isfinite(bound) or bound <= 0:
                message = "Motion limits must be finite and positive"
                raise ValueError(message)
        return {
            "linear": self._linear,
            "angular": self._angular,
            "acceleration": self._acceleration,
        }
