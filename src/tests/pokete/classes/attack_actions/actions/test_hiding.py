"""Tests for HidingAction class."""

import unittest

from pokete.classes.attack_actions.actions import HidingAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestHidingAction(unittest.TestCase):
    """Tests for HidingAction."""

    def test_name(self):
        action = HidingAction()
        self.assertEqual(action.name, "hiding")

    def test_increases_self_defense_by_2(self):
        action = HidingAction()
        obj = MockPoke(defense=10)
        enem = MockPoke()

        action.execute(obj, enem, [])

        self.assertEqual(obj.defense, 12)


if __name__ == "__main__":
    unittest.main()
