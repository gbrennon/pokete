"""Contains the DickEnergyAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class DickEnergyAction(AttackAction):
    """Dick energy attack action - increases self's attack by 2."""

    @property
    def name(self) -> str:
        return "dick_energy"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Increase self's attack by 2."""
        obj.atc += 2


# Register the action instance
AttackActionRegistry.register(DickEnergyAction())
