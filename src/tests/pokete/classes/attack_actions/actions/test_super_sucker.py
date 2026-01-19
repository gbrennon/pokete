"""Tests for SuperSuckerAction class."""

import unittest

from pokete.classes.attack_actions.actions import SuperSuckerAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestSuperSuckerAction(unittest.TestCase):
    """Tests for SuperSuckerAction."""

    def test_name(self):
        action = SuperSuckerAction()
        self.assertEqual(action.name, "super_sucker")

    def test_drains_2_hp_from_enemy(self):
        action = SuperSuckerAction()
        obj = MockPoke(hp=15, full_hp=20)
        enem = MockPoke(hp=20)

        action.execute(obj, enem, [])

        self.assertEqual(enem.hp, 18)

    def test_heals_self_by_2_if_not_full(self):
        action = SuperSuckerAction()
        obj = MockPoke(hp=15, full_hp=20)
        enem = MockPoke(hp=20)

        action.execute(obj, enem, [])

        self.assertEqual(obj.hp, 17)

    def test_does_not_heal_self_if_near_full(self):
        action = SuperSuckerAction()
        obj = MockPoke(hp=19, full_hp=20)
        enem = MockPoke(hp=20)

        action.execute(obj, enem, [])

        self.assertEqual(obj.hp, 19)


if __name__ == "__main__":
    unittest.main()
