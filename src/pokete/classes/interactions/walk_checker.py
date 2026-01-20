"""Walk checking capability for NPCs.

This module follows the Tell, Don't Ask principle by providing behavior methods
that accept configuration as parameters. The WalkChecker class validates whether
a walk path is clear of solid obstacles.

Pythonic Design Note:
    We use Protocol from typing instead of ABC with 'Interface' suffix.
    Python's Protocol provides structural subtyping (duck typing) which is
    more idiomatic in Python than Java-style interfaces.
"""

import logging
from dataclasses import dataclass
from typing import Protocol, runtime_checkable

import scrap_engine as se


@dataclass(frozen=True)
class WalkCheckerConfig:
    """Immutable configuration for walk checking.

    Using a frozen dataclass ensures immutability and makes the intent clear:
    to change the configuration, create a new instance.
    """
    x: int
    y: int
    map_obj: se.Map
    name: str


@runtime_checkable
class CanCheckWalk(Protocol):
    """Protocol for objects that can check if walking is possible.

    This protocol follows Python's duck typing philosophy - any object
    that has a can_walk_to method with the correct signature is considered
    compatible, without needing explicit inheritance.
    """

    def can_walk_to(self, config: WalkCheckerConfig, target_x: int, target_y: int) -> bool:
        """Check whether a walk to a point is possible.

        Args:
            config: Configuration containing current position, map, and name
            target_x: Target X-coordinate
            target_y: Target Y-coordinate

        Returns:
            bool: Whether the walk is possible
        """
        ...


class WalkChecker:
    """Concrete implementation for checking walk paths.

    This class follows the Tell, Don't Ask principle by accepting all
    required data as method parameters rather than storing mutable state.
    """

    def can_walk_to(self, config: WalkCheckerConfig, target_x: int, target_y: int) -> bool:
        """Check whether the NPC can walk to a point or not.

        Args:
            config: Configuration containing current position, map, and name
            target_x: Target X-coordinate
            target_y: Target Y-coordinate

        Returns:
            bool: Whether the walk is possible
        """
        vec = se.Line(" ", target_x - config.x, target_y - config.y)
        ret = not any([any(j.state == "solid"
                           for j in
                           config.map_obj.obmap[i.ry + config.y][i.rx + config.x])
                       for i in vec.obs][1:])
        logging.info("[NPC][%s] %s walk check to (%d|%d)",
                     config.name, 'Succeeded' if ret else 'Failed', target_x, target_y)
        return ret
