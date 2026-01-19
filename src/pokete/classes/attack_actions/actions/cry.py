"""Contains the CryAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class CryAction(AttackAction):
    """Cry attack action - increases enemy miss chance by 1."""

    @property
    def name(self) -> str:
        return "cry"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Increase enemy's miss chance by 1."""
        enem.miss_chance += 1


# Register the action instance
AttackActionRegistry.register(CryAction())
