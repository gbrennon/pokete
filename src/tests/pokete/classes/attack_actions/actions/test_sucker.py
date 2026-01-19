"""Tests for SuckerAction class."""

import unittest

from pokete.classes.attack_actions.actions import SuckerAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestSuckerAction(unittest.TestCase):
    """Tests for SuckerAction."""

    def test_name(self):
        action = SuckerAction()
        self.assertEqual(action.name, "sucker")

    def test_drains_1_hp_from_enemy(self):
        action = SuckerAction()
        obj = MockPoke(hp=15, full_hp=20)
        enem = MockPoke(hp=20)

        action.execute(obj, enem, [])

        self.assertEqual(enem.hp, 19)

    def test_heals_self_by_1_if_not_full(self):
        action = SuckerAction()
        obj = MockPoke(hp=15, full_hp=20)
        enem = MockPoke(hp=20)

        action.execute(obj, enem, [])

        self.assertEqual(obj.hp, 16)


if __name__ == "__main__":
    unittest.main()
