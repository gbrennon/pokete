"""Contains the EyePickAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class EyePickAction(AttackAction):
    """Eye pick attack action - increases enemy miss chance by 2."""

    @property
    def name(self) -> str:
        return "eye_pick"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Increase enemy's miss chance by 2."""
        enem.miss_chance += 2


# Register the action instance
AttackActionRegistry.register(EyePickAction())
