"""Tests for the AttackActionRegistry."""

import unittest

from pokete.classes.attack_actions import AttackAction, AttackActionRegistry


class MockPoke:
    """Mock Poke object for testing."""
    def __init__(self):
        self.hp = 20
        self.full_hp = 20
        self.atc = 10
        self.defense = 10
        self.miss_chance = 0


class TestAttackActionRegistry(unittest.TestCase):
    """Tests for the AttackActionRegistry class."""

    def test_registry_has_all_actions(self):
        """Registry should have all 14 action types registered."""
        expected_actions = [
            "cry", "eye_pick", "chocer", "snooze", "politure",
            "bark_hardening", "dick_energy", "hiding", "brooding",
            "heart_touch", "super_sucker", "sucker", "rain_dance",
            "encouragement"
        ]
        for action_name in expected_actions:
            self.assertTrue(
                AttackActionRegistry.has(action_name),
                f"Action '{action_name}' should be registered"
            )

    def test_get_returns_action_instance(self):
        """get() should return an AttackAction instance for valid names."""
        action = AttackActionRegistry.get("cry")
        self.assertIsNotNone(action)
        self.assertIsInstance(action, AttackAction)
        self.assertEqual(action.name, "cry")

    def test_get_returns_none_for_unknown_action(self):
        """get() should return None for unknown action names."""
        action = AttackActionRegistry.get("nonexistent_action")
        self.assertIsNone(action)

    def test_has_returns_true_for_registered_actions(self):
        """has() should return True for registered actions."""
        self.assertTrue(AttackActionRegistry.has("cry"))
        self.assertTrue(AttackActionRegistry.has("politure"))

    def test_has_returns_false_for_unknown_actions(self):
        """has() should return False for unknown actions."""
        self.assertFalse(AttackActionRegistry.has("unknown_action"))
        self.assertFalse(AttackActionRegistry.has(""))

    def test_execute_runs_action(self):
        """execute() should run the action and return True."""
        obj = MockPoke()
        enem = MockPoke()
        initial_miss_chance = enem.miss_chance

        result = AttackActionRegistry.execute("cry", obj, enem, [])

        self.assertTrue(result)
        self.assertEqual(enem.miss_chance, initial_miss_chance + 1)

    def test_execute_returns_false_for_unknown_action(self):
        """execute() should return False for unknown actions."""
        obj = MockPoke()
        enem = MockPoke()

        result = AttackActionRegistry.execute("unknown", obj, enem, [])

        self.assertFalse(result)

    def test_all_actions_returns_copy(self):
        """all_actions() should return a copy of the registry."""
        all_actions = AttackActionRegistry.all_actions()
        self.assertIsInstance(all_actions, dict)
        self.assertGreater(len(all_actions), 0)

        # Verify it's a copy by modifying and checking original
        original_count = len(AttackActionRegistry.all_actions())
        all_actions["fake"] = None
        self.assertEqual(len(AttackActionRegistry.all_actions()), original_count)


if __name__ == "__main__":
    unittest.main()
