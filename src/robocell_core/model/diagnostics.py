"""Optional controller evidence for the evaluator."""

from dataclasses import dataclass
from typing import Literal, TypedDict, final, override

from robocell_core.model.prediction import Prediction
from robocell_core.model.tag import Tag


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    mode: str
    id: str
    predictions: tuple[Prediction, ...]


@final
@dataclass(frozen=True, slots=True)
class Diagnostics(Tag):
    """Optional controller evidence for the evaluator."""

    _mode: str
    _id: str
    _predictions: tuple[Prediction, ...] = ()

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {
            "mode": self._mode,
            "id": self._id,
            "predictions": self._predictions,
        }

    @override
    def kind(self) -> Literal["diagnostics"]:
        """Identify the payload in the event stream."""
        return "diagnostics"
