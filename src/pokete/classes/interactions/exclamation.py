"""Exclamation display capability for NPCs.

This module follows the Tell, Don't Ask principle by providing behavior methods
that accept configuration as parameters. The Exclamation class shows exclamation
marks above entities on the map.

Pythonic Design Note:
    We use Protocol from typing instead of ABC with 'Interface' suffix.
    Python's Protocol provides structural subtyping (duck typing) which is
    more idiomatic in Python than Java-style interfaces.
"""

import time
from dataclasses import dataclass
from typing import Protocol, runtime_checkable

import scrap_engine as se

from pokete.release import SPEED_OF_TIME
from .. import movemap as mvp


@dataclass(frozen=True)
class ExclamationConfig:
    """Immutable configuration for exclamation display.

    Using a frozen dataclass ensures immutability and makes the intent clear:
    to change the configuration, create a new instance.
    """
    x: int
    y: int


@runtime_checkable
class CanShowExclamation(Protocol):
    """Protocol for objects that can show exclamation marks.

    This protocol follows Python's duck typing philosophy - any object
    that has a show_at method with the correct signature is considered
    compatible, without needing explicit inheritance.
    """

    def show_at(self, config: ExclamationConfig) -> None:
        """Show an exclamation mark at the specified position.

        Args:
            config: Configuration containing position
        """
        ...


class Exclamation:
    """Concrete implementation for showing exclamation marks.

    This class follows the Tell, Don't Ask principle by accepting all
    required data as method parameters rather than storing mutable state.
    """

    def show_at(self, config: ExclamationConfig) -> None:
        """Show the exclamation mark on top of the entity.

        Args:
            config: Configuration containing position
        """
        exclamation = se.Object("!")
        try:
            exclamation.add(mvp.movemap, config.x - mvp.movemap.x,
                            config.y - 1 - mvp.movemap.y)
        except se.CoordinateError:
            pass
        mvp.movemap.show()
        time.sleep(SPEED_OF_TIME * 1)
        exclamation.remove()
