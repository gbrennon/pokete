"""Contains the AttackActionRegistry for looking up attack actions"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .interface import AttackAction
    from ..poke import Poke
    from ..fight.providers import Provider


class AttackActionRegistry:
    """Registry for attack action classes.

    This class provides a centralized way to register and look up
    attack actions by their name. It supports both instance-based
    and class-based registration patterns.
    """

    _actions: dict[str, AttackAction] = {}

    @classmethod
    def register(cls, action: AttackAction) -> AttackAction:
        """Register an attack action instance.

        Args:
            action: The AttackAction instance to register

        Returns:
            The registered action (for chaining)
        """
        cls._actions[action.name] = action
        return action

    @classmethod
    def get(cls, name: str) -> AttackAction | None:
        """Get an attack action by name.

        Args:
            name: The action name to look up

        Returns:
            The AttackAction instance if found, None otherwise
        """
        return cls._actions.get(name)

    @classmethod
    def has(cls, name: str) -> bool:
        """Check if an action is registered.

        Args:
            name: The action name to check

        Returns:
            True if the action is registered, False otherwise
        """
        return name in cls._actions

    @classmethod
    def all_actions(cls) -> dict[str, AttackAction]:
        """Get all registered actions.

        Returns:
            A dictionary of all registered actions
        """
        return cls._actions.copy()

    @classmethod
    def execute(
        cls,
        name: str,
        obj: Poke,
        enem: Poke,
        providers: list[Provider]
    ) -> bool:
        """Execute an action by name.

        Args:
            name: The action name to execute
            obj: The attacking Poke
            enem: The defending Poke
            providers: List of fight providers

        Returns:
            True if the action was found and executed, False otherwise
        """
        action = cls.get(name)
        if action is not None:
            action.execute(obj, enem, providers)
            return True
        return False
