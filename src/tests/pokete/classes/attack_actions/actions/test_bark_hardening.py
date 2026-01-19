"""Tests for BarkHardeningAction class."""

import unittest

from pokete.classes.attack_actions.actions import BarkHardeningAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke


class TestBarkHardeningAction(unittest.TestCase):
    """Tests for BarkHardeningAction."""

    def test_name(self):
        action = BarkHardeningAction()
        self.assertEqual(action.name, "bark_hardening")

    def test_increases_self_defense_by_1(self):
        action = BarkHardeningAction()
        obj = MockPoke(defense=10)
        enem = MockPoke()

        action.execute(obj, enem, [])

        self.assertEqual(obj.defense, 11)


if __name__ == "__main__":
    unittest.main()
