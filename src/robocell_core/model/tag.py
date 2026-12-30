"""Discriminate event payloads without inspecting their Python classes."""

from typing import Protocol


class Tag(Protocol):
    """Identify a payload independently of its representation."""

    def kind(self) -> str:
        """Return the domain tag."""
        ...
