"""Tests for EyePickAction class."""

import unittest

from pokete.classes.attack_actions.actions import EyePickAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestEyePickAction(unittest.TestCase):
    """Tests for EyePickAction."""

    def test_name(self):
        action = EyePickAction()
        self.assertEqual(action.name, "eye_pick")

    def test_increases_enemy_miss_chance_by_2(self):
        action = EyePickAction()
        obj = MockPoke()
        enem = MockPoke(miss_chance=0)

        action.execute(obj, enem, [])

        self.assertEqual(enem.miss_chance, 2)


if __name__ == "__main__":
    unittest.main()
