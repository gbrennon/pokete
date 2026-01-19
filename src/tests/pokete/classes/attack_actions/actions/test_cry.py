"""Tests for CryAction class."""

import unittest

from pokete.classes.attack_actions.actions import CryAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestCryAction(unittest.TestCase):
    """Tests for CryAction."""

    def test_name(self):
        action = CryAction()
        self.assertEqual(action.name, "cry")

    def test_increases_enemy_miss_chance_by_1(self):
        action = CryAction()
        obj = MockPoke()
        enem = MockPoke(miss_chance=0)

        action.execute(obj, enem, [])

        self.assertEqual(enem.miss_chance, 1)

    def test_accumulates_miss_chance(self):
        action = CryAction()
        obj = MockPoke()
        enem = MockPoke(miss_chance=2)

        action.execute(obj, enem, [])

        self.assertEqual(enem.miss_chance, 3)


if __name__ == "__main__":
    unittest.main()
