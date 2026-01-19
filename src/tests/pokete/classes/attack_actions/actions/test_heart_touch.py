"""Tests for HeartTouchAction class."""

import unittest

from pokete.classes.attack_actions.actions import HeartTouchAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestHeartTouchAction(unittest.TestCase):
    """Tests for HeartTouchAction."""

    def test_name(self):
        action = HeartTouchAction()
        self.assertEqual(action.name, "heart_touch")

    def test_decreases_enemy_defense_by_4(self):
        action = HeartTouchAction()
        obj = MockPoke()
        enem = MockPoke(defense=10)

        action.execute(obj, enem, [])

        self.assertEqual(enem.defense, 6)

    def test_can_make_defense_negative(self):
        action = HeartTouchAction()
        obj = MockPoke()
        enem = MockPoke(defense=2)

        action.execute(obj, enem, [])

        self.assertEqual(enem.defense, -2)


if __name__ == "__main__":
    unittest.main()
