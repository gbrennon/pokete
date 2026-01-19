"""Tests for RainDanceAction class."""

import unittest
from unittest.mock import patch

from pokete.classes.attack_actions.actions import RainDanceAction
from tests.pokete.classes.attack_actions.fixtures import MockPoke, MockProvider


class TestRainDanceAction(unittest.TestCase):
    """Tests for RainDanceAction."""

    def test_name(self):
        action = RainDanceAction()
        self.assertEqual(action.name, "rain_dance")

    @patch('pokete.classes.attack_actions.actions.rain_dance.time.sleep')
    def test_sets_weather_to_rain(self, mock_sleep):
        action = RainDanceAction()
        obj = MockPoke()
        enem = MockPoke()
        provider = MockProvider()
        providers = [provider]

        action.execute(obj, enem, providers)

        self.assertIsNotNone(provider.map.weather)
        self.assertEqual(provider.map.weather.info, "It's raining!")

    @patch('pokete.classes.attack_actions.actions.rain_dance.time.sleep')
    def test_outputs_message(self, mock_sleep):
        action = RainDanceAction()
        obj = MockPoke()
        enem = MockPoke()
        provider = MockProvider()
        providers = [provider]

        action.execute(obj, enem, providers)

        obj.ico.map.outp.outp.assert_called_once_with("It started raining!")


if __name__ == "__main__":
    unittest.main()
