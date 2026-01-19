"""Contains the SuckerAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class SuckerAction(AttackAction):
    """Sucker attack action - drains 1 HP from enemy and heals self."""

    @property
    def name(self) -> str:
        return "sucker"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Drain 1 HP from enemy and heal self by 1 if not at full health."""
        enem.hp -= 1
        obj.hp += 1 if obj.hp + 1 <= obj.full_hp else 0


# Register the action instance
AttackActionRegistry.register(SuckerAction())
