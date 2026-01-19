"""Tests for ChocerAction class."""

import unittest

from pokete.classes.attack_actions.actions import ChocerAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestChocerAction(unittest.TestCase):
    """Tests for ChocerAction."""

    def test_name(self):
        action = ChocerAction()
        self.assertEqual(action.name, "chocer")

    def test_decreases_enemy_attack_by_1(self):
        action = ChocerAction()
        obj = MockPoke()
        enem = MockPoke(atc=10)

        action.execute(obj, enem, [])

        self.assertEqual(enem.atc, 9)


if __name__ == "__main__":
    unittest.main()
