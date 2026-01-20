"""Unit tests for Exclamation class"""

import sys
import unittest
from unittest.mock import Mock, patch, MagicMock

# Mock the problematic modules before import
sys.modules['pokete.base.tss'] = MagicMock()
sys.modules['pokete.base.loops'] = MagicMock()
sys.modules['pokete.base.ui.views.choose_box'] = MagicMock()
sys.modules['pokete.classes.interactions.multi_text_choose_box'] = MagicMock()
sys.modules['pokete.classes.movemap'] = MagicMock()


class TestExclamationConfig(unittest.TestCase):
    """Test ExclamationConfig dataclass"""

    def test_config_is_frozen(self):
        """Test that ExclamationConfig is immutable"""
        from pokete.classes.interactions.exclamation import ExclamationConfig
        config = ExclamationConfig(x=10, y=20)

        with self.assertRaises(Exception):  # FrozenInstanceError
            config.x = 50

    def test_config_stores_values(self):
        """Test that ExclamationConfig stores values correctly"""
        from pokete.classes.interactions.exclamation import ExclamationConfig
        config = ExclamationConfig(x=10, y=20)

        self.assertEqual(config.x, 10)
        self.assertEqual(config.y, 20)

    def test_config_equality(self):
        """Test that configs with same values are equal"""
        from pokete.classes.interactions.exclamation import ExclamationConfig
        config1 = ExclamationConfig(x=10, y=20)
        config2 = ExclamationConfig(x=10, y=20)

        self.assertEqual(config1, config2)


class TestCanShowExclamationProtocol(unittest.TestCase):
    """Test CanShowExclamation Protocol"""

    def test_protocol_is_runtime_checkable(self):
        """Test that CanShowExclamation protocol is runtime checkable"""
        from pokete.classes.interactions.exclamation import CanShowExclamation, Exclamation

        exclamation = Exclamation()
        self.assertIsInstance(exclamation, CanShowExclamation)

    def test_custom_implementation_satisfies_protocol(self):
        """Test that custom implementation satisfies protocol"""
        from pokete.classes.interactions.exclamation import CanShowExclamation, ExclamationConfig

        class CustomExclamation:
            def show_at(self, config: ExclamationConfig) -> None:
                pass

        custom = CustomExclamation()
        self.assertIsInstance(custom, CanShowExclamation)


class TestExclamation(unittest.TestCase):
    """Test Exclamation concrete implementation"""

    def test_instantiation(self):
        """Test Exclamation can be instantiated without arguments"""
        from pokete.classes.interactions.exclamation import Exclamation
        exclamation = Exclamation()
        self.assertIsNotNone(exclamation)

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_show_at_creates_exclamation_object(self, mock_se, mock_time, mock_mvp):
        """Test show_at creates an exclamation object"""
        from pokete.classes.interactions.exclamation import Exclamation, ExclamationConfig

        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj

        mock_movemap = Mock()
        mock_movemap.x = 0
        mock_movemap.y = 0
        mock_mvp.movemap = mock_movemap

        config = ExclamationConfig(x=10, y=20)
        exclamation = Exclamation()
        exclamation.show_at(config)

        mock_se.Object.assert_called_once_with("!")

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_show_at_adds_object_to_movemap(self, mock_se, mock_time, mock_mvp):
        """Test show_at adds exclamation to movemap"""
        from pokete.classes.interactions.exclamation import Exclamation, ExclamationConfig

        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj

        mock_movemap = Mock()
        mock_movemap.x = 0
        mock_movemap.y = 0
        mock_mvp.movemap = mock_movemap

        config = ExclamationConfig(x=10, y=20)
        exclamation = Exclamation()
        exclamation.show_at(config)

        mock_exclamation_obj.add.assert_called_once_with(
            mock_movemap, 10, 19
        )

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_show_at_shows_movemap(self, mock_se, mock_time, mock_mvp):
        """Test show_at calls movemap.show"""
        from pokete.classes.interactions.exclamation import Exclamation, ExclamationConfig

        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj

        mock_movemap = Mock()
        mock_movemap.x = 0
        mock_movemap.y = 0
        mock_mvp.movemap = mock_movemap

        config = ExclamationConfig(x=10, y=20)
        exclamation = Exclamation()
        exclamation.show_at(config)

        mock_movemap.show.assert_called_once()

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_show_at_sleeps(self, mock_se, mock_time, mock_mvp):
        """Test show_at sleeps for the correct duration"""
        from pokete.classes.interactions.exclamation import Exclamation, ExclamationConfig

        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj

        mock_movemap = Mock()
        mock_movemap.x = 0
        mock_movemap.y = 0
        mock_mvp.movemap = mock_movemap

        config = ExclamationConfig(x=10, y=20)
        exclamation = Exclamation()
        exclamation.show_at(config)

        mock_time.sleep.assert_called_once()

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_show_at_removes_object(self, mock_se, mock_time, mock_mvp):
        """Test show_at removes the exclamation object after display"""
        from pokete.classes.interactions.exclamation import Exclamation, ExclamationConfig

        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj

        mock_movemap = Mock()
        mock_movemap.x = 0
        mock_movemap.y = 0
        mock_mvp.movemap = mock_movemap

        config = ExclamationConfig(x=10, y=20)
        exclamation = Exclamation()
        exclamation.show_at(config)

        mock_exclamation_obj.remove.assert_called_once()

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_show_at_handles_coordinate_error(self, mock_se, mock_time, mock_mvp):
        """Test show_at handles CoordinateError gracefully"""
        from pokete.classes.interactions.exclamation import Exclamation, ExclamationConfig

        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj
        mock_se.CoordinateError = Exception
        mock_exclamation_obj.add.side_effect = Exception("Coordinate error")

        mock_movemap = Mock()
        mock_movemap.x = 0
        mock_movemap.y = 0
        mock_mvp.movemap = mock_movemap

        config = ExclamationConfig(x=10, y=20)
        exclamation = Exclamation()

        # Should not raise an exception
        exclamation.show_at(config)

        # Should still call show
        mock_movemap.show.assert_called_once()

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_show_at_with_different_configs(self, mock_se, mock_time, mock_mvp):
        """Test show_at with different configurations"""
        from pokete.classes.interactions.exclamation import Exclamation, ExclamationConfig

        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj

        mock_movemap = Mock()
        mock_movemap.x = 0
        mock_movemap.y = 0
        mock_mvp.movemap = mock_movemap

        exclamation = Exclamation()

        config1 = ExclamationConfig(x=10, y=20)
        exclamation.show_at(config1)

        config2 = ExclamationConfig(x=50, y=60)
        exclamation.show_at(config2)

        self.assertEqual(mock_se.Object.call_count, 2)
        self.assertEqual(mock_movemap.show.call_count, 2)

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_show_at_calculates_correct_y_position(self, mock_se, mock_time, mock_mvp):
        """Test show_at calculates y-1 for exclamation above entity"""
        from pokete.classes.interactions.exclamation import Exclamation, ExclamationConfig

        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj

        mock_movemap = Mock()
        mock_movemap.x = 5
        mock_movemap.y = 10
        mock_mvp.movemap = mock_movemap

        config = ExclamationConfig(x=20, y=30)
        exclamation = Exclamation()
        exclamation.show_at(config)

        # x should be config.x - movemap.x = 20 - 5 = 15
        # y should be config.y - 1 - movemap.y = 30 - 1 - 10 = 19
        mock_exclamation_obj.add.assert_called_once_with(mock_movemap, 15, 19)


if __name__ == '__main__':
    unittest.main()
