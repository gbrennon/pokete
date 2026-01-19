"""Shared test fixtures for attack_actions tests."""

from unittest.mock import MagicMock


class MockPoke:
    """Mock Poke object for testing."""

    def __init__(self, hp=20, full_hp=20, atc=10, defense=10, miss_chance=0):
        self.hp = hp
        self.full_hp = full_hp
        self.atc = atc
        self.defense = defense
        self.miss_chance = miss_chance
        self.ico = MagicMock()
        self.ico.map.outp.outp = MagicMock()


class MockProvider:
    """Mock Provider for testing."""

    def __init__(self, pokes=None, curr=None):
        self.pokes = pokes or []
        self._curr = curr
        self.map = MagicMock()
        self.map.weather = None

    @property
    def curr(self):
        return self._curr
