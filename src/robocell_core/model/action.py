"""A command accompanied by controller diagnostics."""

from dataclasses import dataclass
from typing import Literal, TypedDict, final, override

from robocell_core.model.command import Command
from robocell_core.model.diagnostics import Diagnostics
from robocell_core.model.tag import Tag


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    command: Command
    diagnostics: Diagnostics


@final
@dataclass(frozen=True, slots=True)
class Action(Tag):
    """A command accompanied by controller diagnostics."""

    _command: Command
    _diagnostics: Diagnostics

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"command": self._command, "diagnostics": self._diagnostics}

    @override
    def kind(self) -> Literal["action"]:
        """Identify the payload in the event stream."""
        return "action"
