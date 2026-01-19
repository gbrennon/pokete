"""Contains the HeartTouchAction class"""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class HeartTouchAction(AttackAction):
    """Heart touch attack action - decreases enemy defense by 4."""

    @property
    def name(self) -> str:
        return "heart_touch"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Decrease enemy's defense by 4."""
        enem.defense -= 4


# Register the action instance
AttackActionRegistry.register(HeartTouchAction())
