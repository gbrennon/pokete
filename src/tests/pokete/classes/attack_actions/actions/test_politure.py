"""Tests for PolitureAction class."""

import unittest

from pokete.classes.attack_actions.actions import PolitureAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestPolitureAction(unittest.TestCase):
    """Tests for PolitureAction."""

    def test_name(self):
        action = PolitureAction()
        self.assertEqual(action.name, "politure")

    def test_increases_self_defense_and_attack(self):
        action = PolitureAction()
        obj = MockPoke(defense=10, atc=10)
        enem = MockPoke()

        action.execute(obj, enem, [])

        self.assertEqual(obj.defense, 11)
        self.assertEqual(obj.atc, 11)


if __name__ == "__main__":
    unittest.main()
