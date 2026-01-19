"""Contains the BroodingAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class BroodingAction(AttackAction):
    """Brooding attack action - heals self by 2 HP if not at full health."""

    @property
    def name(self) -> str:
        return "brooding"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Heal self by 2 HP if not at full health."""
        obj.hp += 2 if obj.hp + 2 <= obj.full_hp else 0


# Register the action instance
AttackActionRegistry.register(BroodingAction())
