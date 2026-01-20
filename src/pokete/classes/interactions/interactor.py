"""Refactored Interactor using composition pattern and Tell, Don't Ask principle.

This module provides the Interactor class which delegates its responsibilities
to specialized components:
- TextDisplay: handles text display on the map
- WalkChecker: validates walk paths
- Walker: handles NPC movement
- Exclamation: shows exclamation marks

Design Principles Applied:
- Single Responsibility Principle (SRP): Each component handles one responsibility
- Protocol-based typing: Using Python's Protocol for structural subtyping
- Dependency Injection (DI): Components are injected for testability
- Tell, Don't Ask: Pass data to methods instead of using getters/setters
- Immutable Configuration: Use frozen dataclasses for configuration objects

Pythonic Design Note:
    We use Protocol from typing instead of ABC with 'Interface' suffix.
    Python's Protocol provides structural subtyping (duck typing) which is
    more idiomatic in Python than Java-style interfaces.
"""

from abc import ABC, abstractmethod

import scrap_engine as se

from pokete.base.context import Context
from .interactor_interface import InteractorInterface
from .text_display import TextDisplay, CanDisplayText, TextDisplayConfig
from .walk_checker import WalkChecker, CanCheckWalk, WalkCheckerConfig
from .walker import Walker, CanWalk, WalkerConfig
from .exclamation import Exclamation, CanShowExclamation, ExclamationConfig


class Interactor(InteractorInterface, ABC):
    """Interactor for map interactions using composition.

    This class uses composition to delegate responsibilities to specialized
    components, following the Single Responsibility Principle and
    Tell, Don't Ask principle.

    Subclasses must implement:
        - set(x, y): Set the position of the entity

    Subclasses must have these attributes:
        - x: int - X-coordinate
        - y: int - Y-coordinate
        - ctx: Context - Game context
        - map: se.Map - The map object
        - name: str - Entity name (for logging)
    """
    x: int
    y: int
    ctx: Context
    map: se.Map
    name: str

    _text_display: CanDisplayText | None = None
    _walk_checker: CanCheckWalk | None = None
    _walker: CanWalk | None = None
    _exclamation: CanShowExclamation | None = None

    @abstractmethod
    def set(self, x: int, y: int) -> None:
        """Set the position of the entity.

        Args:
            x: New X-coordinate
            y: New Y-coordinate
        """
        pass

    def _get_text_display(self) -> CanDisplayText:
        """Get or create the text display component.

        Uses lazy initialization for the component.
        """
        if self._text_display is None:
            self._text_display = TextDisplay()
        return self._text_display

    def _get_walk_checker(self) -> CanCheckWalk:
        """Get or create the walk checker component.

        Uses lazy initialization for the component.
        """
        if self._walk_checker is None:
            self._walk_checker = WalkChecker()
        return self._walk_checker

    def _get_walker(self) -> CanWalk:
        """Get or create the walker component.

        Uses lazy initialization and dependency injection of walk checker.
        """
        if self._walker is None:
            self._walker = Walker(self._get_walk_checker())
        return self._walker

    def _get_exclamation(self) -> CanShowExclamation:
        """Get or create the exclamation component.

        Uses lazy initialization for the component.
        """
        if self._exclamation is None:
            self._exclamation = Exclamation()
        return self._exclamation

    def text(self, text: list[str]) -> None:
        """Display text on movemap.

        Args:
            text: List of text strings to display
        """
        config = TextDisplayConfig(x=self.x, y=self.y, ctx=self.ctx)
        self._get_text_display().display_at(config, text)

    def check_walk(self, _x: int, _y: int) -> bool:
        """Check whether the NPC can walk to a point or not.

        Args:
            _x: Target X-coordinate
            _y: Target Y-coordinate

        Returns:
            bool: Whether the walk is possible
        """
        config = WalkCheckerConfig(x=self.x, y=self.y, map_obj=self.map, name=self.name)
        return self._get_walk_checker().can_walk_to(config, _x, _y)

    def walk_point(self, _x: int, _y: int) -> bool:
        """Walk the NPC to a certain point.

        Args:
            _x: Target X-coordinate
            _y: Target Y-coordinate

        Returns:
            bool: Whether the walk succeeded
        """
        config = WalkerConfig(
            x=self.x,
            y=self.y,
            map_obj=self.map,
            name=self.name,
            set_position=self.set
        )
        return self._get_walker().walk_to(config, _x, _y)

    def exclamate(self) -> None:
        """Show the exclamation mark on top of the entity."""
        config = ExclamationConfig(x=self.x, y=self.y)
        self._get_exclamation().show_at(config)
