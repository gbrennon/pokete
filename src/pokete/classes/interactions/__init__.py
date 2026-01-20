"""Interactions package for map interactions.

This package provides components for NPC and entity interactions on the game map.
It follows SOLID principles and Pythonic design patterns:

- Single Responsibility Principle (SRP): Each component handles one responsibility
- Protocol-based typing: Using Python's Protocol for structural subtyping (duck typing)
- Dependency Injection (DI): Components are injected for testability
- Tell, Don't Ask: Pass data to methods instead of using getters/setters
- Immutable Configuration: Frozen dataclasses for configuration objects

Pythonic Design Note:
    We use Protocol from typing instead of ABC with 'Interface' suffix.
    The naming convention uses 'Can' prefix (e.g., CanDisplayText, CanWalk)
    which is more Pythonic than Java-style 'Interface' suffix.
"""

from .multi_text_choose_box import MultiTextChooseBox
from .interactor import Interactor
from .interactor_interface import InteractorInterface
from .text_display import TextDisplay, CanDisplayText, TextDisplayConfig
from .walk_checker import WalkChecker, CanCheckWalk, WalkCheckerConfig
from .walker import Walker, CanWalk, WalkerConfig
from .exclamation import Exclamation, CanShowExclamation, ExclamationConfig

__all__ = [
    "MultiTextChooseBox",
    "Interactor",
    "InteractorInterface",
    "TextDisplay",
    "CanDisplayText",
    "TextDisplayConfig",
    "WalkChecker",
    "CanCheckWalk",
    "WalkCheckerConfig",
    "Walker",
    "CanWalk",
    "WalkerConfig",
    "Exclamation",
    "CanShowExclamation",
    "ExclamationConfig",
]
