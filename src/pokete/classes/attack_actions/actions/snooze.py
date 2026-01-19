"""Contains the SnoozeAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class SnoozeAction(AttackAction):
    """Snooze attack action - debuffs enemy's miss chance, attack, and defense."""

    @property
    def name(self) -> str:
        return "snooze"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Increase enemy miss chance by 0.5, decrease attack and defense by 1."""
        enem.miss_chance += 0.5
        enem.atc -= 1
        enem.defense -= 1


# Register the action instance
AttackActionRegistry.register(SnoozeAction())
