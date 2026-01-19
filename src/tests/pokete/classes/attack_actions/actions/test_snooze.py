"""Tests for SnoozeAction class."""

import unittest

from pokete.classes.attack_actions.actions import SnoozeAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestSnoozeAction(unittest.TestCase):
    """Tests for SnoozeAction."""

    def test_name(self):
        action = SnoozeAction()
        self.assertEqual(action.name, "snooze")

    def test_debuffs_enemy_stats(self):
        action = SnoozeAction()
        obj = MockPoke()
        enem = MockPoke(miss_chance=0, atc=10, defense=10)

        action.execute(obj, enem, [])

        self.assertEqual(enem.miss_chance, 0.5)
        self.assertEqual(enem.atc, 9)
        self.assertEqual(enem.defense, 9)


if __name__ == "__main__":
    unittest.main()
