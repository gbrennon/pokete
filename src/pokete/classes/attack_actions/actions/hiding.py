"""Contains the HidingAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class HidingAction(AttackAction):
    """Hiding attack action - increases self's defense by 2."""

    @property
    def name(self) -> str:
        return "hiding"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Increase self's defense by 2."""
        obj.defense += 2


# Register the action instance
AttackActionRegistry.register(HidingAction())
