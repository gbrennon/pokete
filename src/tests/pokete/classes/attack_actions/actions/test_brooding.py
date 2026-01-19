"""Tests for BroodingAction class."""

import unittest

from pokete.classes.attack_actions.actions import BroodingAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestBroodingAction(unittest.TestCase):
    """Tests for BroodingAction."""

    def test_name(self):
        action = BroodingAction()
        self.assertEqual(action.name, "brooding")

    def test_heals_self_when_not_full(self):
        action = BroodingAction()
        obj = MockPoke(hp=15, full_hp=20)
        enem = MockPoke()

        action.execute(obj, enem, [])

        self.assertEqual(obj.hp, 17)

    def test_does_not_heal_when_near_full(self):
        action = BroodingAction()
        obj = MockPoke(hp=19, full_hp=20)
        enem = MockPoke()

        action.execute(obj, enem, [])

        self.assertEqual(obj.hp, 19)

    def test_does_not_heal_when_at_full(self):
        action = BroodingAction()
        obj = MockPoke(hp=20, full_hp=20)
        enem = MockPoke()

        action.execute(obj, enem, [])

        self.assertEqual(obj.hp, 20)


if __name__ == "__main__":
    unittest.main()
