"""Contains the BarkHardeningAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class BarkHardeningAction(AttackAction):
    """Bark hardening attack action - increases self's defense by 1."""

    @property
    def name(self) -> str:
        return "bark_hardening"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Increase self's defense by 1."""
        obj.defense += 1


# Register the action instance
AttackActionRegistry.register(BarkHardeningAction())
