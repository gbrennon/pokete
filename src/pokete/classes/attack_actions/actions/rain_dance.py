"""Contains the RainDanceAction class"""

from __future__ import annotations

import time
from typing import TYPE_CHECKING

from ..interface import AttackAction
from ..registry import AttackActionRegistry
from ...weather import Weather

if TYPE_CHECKING:
    from ...poke import Poke
    from ...fight.providers import Provider


class RainDanceAction(AttackAction):
    """Rain dance attack action - changes the weather to rain."""

    @property
    def name(self) -> str:
        return "rain_dance"

    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Change the weather to rain and display a message."""
        providers[0].map.weather = Weather("rain")
        obj.ico.map.outp.outp("It started raining!")
        time.sleep(2)


# Register the action instance
AttackActionRegistry.register(RainDanceAction())
