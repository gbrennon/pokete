"""Contains the AttackAction interface (ABC)"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..poke import Poke
    from ..fight.providers import Provider


class AttackAction(ABC):
    """Abstract base class for all attack actions.

    All attack actions follow the same signature pattern:
        - obj: The Poke object that is attacking
        - enem: The Poke object that is being attacked
        - providers: List of the current fight providers

    Each concrete implementation should:
        1. Register itself with the AttackActionRegistry
        2. Implement the execute() method with the action logic
        3. Provide a meaningful name property for identification
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the unique identifier for this action.

        This name is used to look up the action in the registry
        and should match the 'action' field in attack definitions.
        """
        pass

    @abstractmethod
    def execute(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Execute the attack action.

        Args:
            obj: The Poke object that is attacking
            enem: The Poke object that is being attacked
            providers: List of the current fight providers
        """
        pass

    def __call__(
        self,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> None:
        """Allow the action to be called directly.

        This provides compatibility with the original static method pattern
        where actions were called as functions.
        """
        return self.execute(obj, enem, providers)
