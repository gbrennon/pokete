"""Contains the ChocerAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class ChocerAction(AttackAction):
    """Chocer attack action - decreases enemy attack by 1."""

    @property
    def name(self) -> str:
        return "chocer"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Decrease enemy's attack by 1."""
        enem.atc -= 1


# Register the action instance
AttackActionRegistry.register(ChocerAction())
