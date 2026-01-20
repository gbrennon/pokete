"""Walking capability for NPCs.

This module follows the Tell, Don't Ask principle by providing behavior methods
that accept configuration as parameters. The Walker class handles NPC movement
to target points on the map.

Pythonic Design Note:
    We use Protocol from typing instead of ABC with 'Interface' suffix.
    Python's Protocol provides structural subtyping (duck typing) which is
    more idiomatic in Python than Java-style interfaces.
"""

import time
from dataclasses import dataclass
from typing import Callable, Protocol, runtime_checkable

import scrap_engine as se

from pokete.release import SPEED_OF_TIME
from .walk_checker import WalkChecker, CanCheckWalk, WalkCheckerConfig
from .. import movemap as mvp


@dataclass(frozen=True)
class WalkerConfig:
    """Immutable configuration for walking.

    Using a frozen dataclass ensures immutability and makes the intent clear:
    to change the configuration, create a new instance.
    """
    x: int
    y: int
    map_obj: se.Map
    name: str
    set_position: Callable[[int, int], None]


@runtime_checkable
class CanWalk(Protocol):
    """Protocol for objects that can walk to a target position.

    This protocol follows Python's duck typing philosophy - any object
    that has a walk_to method with the correct signature is considered
    compatible, without needing explicit inheritance.
    """

    def walk_to(self, config: WalkerConfig, target_x: int, target_y: int) -> bool:
        """Walk to a certain point.

        Args:
            config: Configuration containing current position, map, name, and position setter
            target_x: Target X-coordinate
            target_y: Target Y-coordinate

        Returns:
            bool: Whether the walk succeeded
        """
        ...


class Walker:
    """Concrete implementation for walking NPCs to points.

    This class follows the Tell, Don't Ask principle by accepting all
    required data as method parameters rather than storing mutable state.
    It uses composition with WalkChecker through dependency injection.
    """

    def __init__(self, walk_checker: CanCheckWalk | None = None):
        """Initialize walker with optional walk checker.

        Args:
            walk_checker: Optional walk checker for dependency injection.
                          If not provided, a default WalkChecker will be used.
        """
        self._walk_checker = walk_checker or WalkChecker()

    def walk_to(self, config: WalkerConfig, target_x: int, target_y: int) -> bool:
        """Walk the NPC to a certain point.

        Args:
            config: Configuration containing current position, map, name, and position setter
            target_x: Target X-coordinate
            target_y: Target Y-coordinate

        Returns:
            bool: Whether the walk succeeded
        """
        walk_checker_config = WalkCheckerConfig(
            x=config.x,
            y=config.y,
            map_obj=config.map_obj,
            name=config.name
        )

        if not self._walk_checker.can_walk_to(walk_checker_config, target_x, target_y):
            return False

        vec = se.Line(" ", target_x - config.x, target_y - config.y)
        for i in vec.obs:
            config.set_position(i.rx + config.x, i.ry + config.y)
            mvp.movemap.full_show()
            time.sleep(SPEED_OF_TIME * 0.2)
        return True
