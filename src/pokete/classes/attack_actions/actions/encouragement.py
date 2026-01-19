"""Contains the EncouragementAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class EncouragementAction(AttackAction):
    """Encouragement attack action - buffs all team Poketes' attack by 2."""

    @property
    def name(self) -> str:
        return "encouragement"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Increase attack by 2 for all Poketes on the same team."""
        for poke in next(
            prov for prov in providers if prov.curr == obj
        ).pokes[:6]:
            poke.atc += 2


# Register the action instance
AttackActionRegistry.register(EncouragementAction())
