"""Tests for DickEnergyAction class."""

import unittest

from pokete.classes.attack_actions.actions import DickEnergyAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestDickEnergyAction(unittest.TestCase):
    """Tests for DickEnergyAction."""

    def test_name(self):
        action = DickEnergyAction()
        self.assertEqual(action.name, "dick_energy")

    def test_increases_self_attack_by_2(self):
        action = DickEnergyAction()
        obj = MockPoke(atc=10)
        enem = MockPoke()

        action.execute(obj, enem, [])

        self.assertEqual(obj.atc, 12)


if __name__ == "__main__":
    unittest.main()
