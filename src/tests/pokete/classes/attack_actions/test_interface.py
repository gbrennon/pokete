"""Tests for the AttackAction interface."""

import unittest
from abc import ABC

from pokete.classes.attack_actions import AttackAction


class TestAttackActionInterface(unittest.TestCase):
    """Tests for the AttackAction abstract base class."""

    def test_attack_action_is_abstract(self):
        """AttackAction should be an abstract base class."""
        self.assertTrue(issubclass(AttackAction, ABC))

    def test_attack_action_cannot_be_instantiated(self):
        """AttackAction should not be directly instantiable."""
        with self.assertRaises(TypeError):
            AttackAction()

    def test_attack_action_requires_name_property(self):
        """Concrete classes must implement the name property."""
        class IncompleteAction(AttackAction):
            def execute(self, obj, enem, providers):
                pass

        with self.assertRaises(TypeError):
            IncompleteAction()

    def test_attack_action_requires_execute_method(self):
        """Concrete classes must implement the execute method."""
        class IncompleteAction(AttackAction):
            @property
            def name(self):
                return "test"

        with self.assertRaises(TypeError):
            IncompleteAction()

    def test_complete_implementation_can_be_instantiated(self):
        """A complete implementation should be instantiable."""
        class CompleteAction(AttackAction):
            @property
            def name(self):
                return "test_action"

            def execute(self, obj, enem, providers):
                pass

        action = CompleteAction()
        self.assertEqual(action.name, "test_action")

    def test_action_is_callable(self):
        """Actions should be callable via __call__."""
        class CallableAction(AttackAction):
            @property
            def name(self):
                return "callable"

            def execute(self, obj, enem, providers):
                obj.called = True

        class MockPoke:
            called = False

        action = CallableAction()
        mock_obj = MockPoke()
        mock_enem = MockPoke()

        action(mock_obj, mock_enem, [])
        self.assertTrue(mock_obj.called)


if __name__ == "__main__":
    unittest.main()
