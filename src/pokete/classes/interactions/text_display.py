"""Text display capability for map interactions.

This module follows the Tell, Don't Ask principle by providing behavior methods
instead of getters/setters. The TextDisplay class encapsulates text display
logic and provides a method to display text at a specific location with context.

Pythonic Design Note:
    We use Protocol from typing instead of ABC with 'Interface' suffix.
    Python's Protocol provides structural subtyping (duck typing) which is
    more idiomatic in Python than Java-style interfaces.
"""

from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from pokete.base.context import Context
from .. import movemap as mvp


@dataclass(frozen=True)
class TextDisplayConfig:
    """Immutable configuration for text display position and context.

    Using a frozen dataclass ensures immutability and makes the intent clear:
    to change the configuration, create a new instance.
    """
    x: int
    y: int
    ctx: Context


@runtime_checkable
class CanDisplayText(Protocol):
    """Protocol for objects that can display text on the map.

    This protocol follows Python's duck typing philosophy - any object
    that has a display_at method with the correct signature is considered
    compatible, without needing explicit inheritance.
    """

    def display_at(self, config: TextDisplayConfig, text: list[str]) -> None:
        """Display text at the specified location with context.

        Args:
            config: Configuration containing position and context
            text: List of text strings to display
        """
        ...


class TextDisplay:
    """Concrete implementation for displaying text on movemap.

    This class follows the Tell, Don't Ask principle by accepting all
    required data as method parameters rather than storing mutable state.
    """

    def display_at(self, config: TextDisplayConfig, text: list[str]) -> None:
        """Display text on movemap at the specified location.

        Args:
            config: Configuration containing position and context
            text: List of text strings to display
        """
        mvp.movemap.text(config.ctx, config.x, config.y, text)
