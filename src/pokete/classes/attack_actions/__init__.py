"""
Attack Actions Module

This module contains the AttackAction interface and all concrete implementations
for attack actions that can be performed during a Pokete battle.

Each attack action follows the Strategy pattern where:
- AttackAction is the abstract interface (ABC)
- Each concrete class implements a specific attack action behavior
- The registry provides dynamic lookup by action name
"""

from .interface import AttackAction
from .registry import AttackActionRegistry

# Import all action classes to register them
from .actions import (
    CryAction,
    EyePickAction,
    ChocerAction,
    SnoozeAction,
    PolitureAction,
    BarkHardeningAction,
    DickEnergyAction,
    HidingAction,
    BroodingAction,
    HeartTouchAction,
    SuperSuckerAction,
    SuckerAction,
    RainDanceAction,
    EncouragementAction,
)

__all__ = [
    "AttackAction",
    "AttackActionRegistry",
    "CryAction",
    "EyePickAction",
    "ChocerAction",
    "SnoozeAction",
    "PolitureAction",
    "BarkHardeningAction",
    "DickEnergyAction",
    "HidingAction",
    "BroodingAction",
    "HeartTouchAction",
    "SuperSuckerAction",
    "SuckerAction",
    "RainDanceAction",
    "EncouragementAction",
]
