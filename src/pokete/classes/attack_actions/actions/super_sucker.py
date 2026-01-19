"""Contains the SuperSuckerAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class SuperSuckerAction(AttackAction):
    """Super sucker attack action - drains 2 HP from enemy and heals self."""

    @property
    def name(self) -> str:
        return "super_sucker"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Drain 2 HP from enemy and heal self by 2 if not at full health."""
        enem.hp -= 2
        obj.hp += 2 if obj.hp + 2 <= obj.full_hp else 0


# Register the action instance
AttackActionRegistry.register(SuperSuckerAction())
