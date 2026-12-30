"""Row-major occupancy snapshot at observation time."""

from dataclasses import dataclass
from typing import TypedDict, final

from robocell_core.model.grid import Grid


@final
class _Snapshot(TypedDict):
    """Field names and types of the detached snapshot."""

    grid: Grid
    cells: tuple[int, ...]


@final
@dataclass(frozen=True, slots=True)
class Map:
    """Row-major occupancy snapshot at observation time."""

    _grid: Grid
    _cells: tuple[int, ...]

    def __call__(self) -> _Snapshot:
        """Publish a detached view of the value."""
        return {"grid": self._grid, "cells": self._cells}
