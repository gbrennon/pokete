"""Tests for EncouragementAction class."""

import unittest

from pokete.classes.attack_actions.actions import EncouragementAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke, MockProvider


class TestEncouragementAction(unittest.TestCase):
    """Tests for EncouragementAction."""

    def test_name(self):
        action = EncouragementAction()
        self.assertEqual(action.name, "encouragement")

    def test_buffs_all_team_pokes(self):
        action = EncouragementAction()

        poke1 = MockPoke(atc=10)
        poke2 = MockPoke(atc=8)
        poke3 = MockPoke(atc=12)
        obj = poke1

        provider = MockProvider(pokes=[poke1, poke2, poke3], curr=obj)
        enem = MockPoke()
        providers = [provider]

        action.execute(obj, enem, providers)

        self.assertEqual(poke1.atc, 12)
        self.assertEqual(poke2.atc, 10)
        self.assertEqual(poke3.atc, 14)

    def test_only_buffs_first_6_pokes(self):
        action = EncouragementAction()

        pokes = [MockPoke(atc=10) for _ in range(8)]
        obj = pokes[0]
        provider = MockProvider(pokes=pokes, curr=obj)
        providers = [provider]

        action.execute(obj, pokes[7], providers)

        for i in range(6):
            self.assertEqual(pokes[i].atc, 12, f"Poke {i} should be buffed")
        for i in range(6, 8):
            self.assertEqual(pokes[i].atc, 10, f"Poke {i} should not be buffed")


if __name__ == "__main__":
    unittest.main()
