"""Unit tests for TextDisplay class"""

import sys
import unittest
from unittest.mock import Mock, patch, MagicMock

# Mock the problematic modules before import
sys.modules['pokete.base.tss'] = MagicMock()
sys.modules['pokete.base.loops'] = MagicMock()
sys.modules['pokete.base.ui.views.choose_box'] = MagicMock()
sys.modules['pokete.classes.interactions.multi_text_choose_box'] = MagicMock()
sys.modules['pokete.classes.movemap'] = MagicMock()


class TestTextDisplayConfig(unittest.TestCase):
    """Test TextDisplayConfig dataclass"""

    def test_config_is_frozen(self):
        """Test that TextDisplayConfig is immutable"""
        from pokete.classes.interactions.text_display import TextDisplayConfig
        mock_ctx = Mock()
        config = TextDisplayConfig(x=10, y=20, ctx=mock_ctx)

        with self.assertRaises(Exception):  # FrozenInstanceError
            config.x = 50

    def test_config_stores_values(self):
        """Test that TextDisplayConfig stores values correctly"""
        from pokete.classes.interactions.text_display import TextDisplayConfig
        mock_ctx = Mock()
        config = TextDisplayConfig(x=10, y=20, ctx=mock_ctx)

        self.assertEqual(config.x, 10)
        self.assertEqual(config.y, 20)
        self.assertEqual(config.ctx, mock_ctx)

    def test_config_equality(self):
        """Test that configs with same values are equal"""
        from pokete.classes.interactions.text_display import TextDisplayConfig
        mock_ctx = Mock()
        config1 = TextDisplayConfig(x=10, y=20, ctx=mock_ctx)
        config2 = TextDisplayConfig(x=10, y=20, ctx=mock_ctx)

        self.assertEqual(config1, config2)


class TestCanDisplayTextProtocol(unittest.TestCase):
    """Test CanDisplayText Protocol"""

    def test_protocol_is_runtime_checkable(self):
        """Test that CanDisplayText protocol is runtime checkable"""
        from pokete.classes.interactions.text_display import CanDisplayText, TextDisplay

        text_display = TextDisplay()
        self.assertIsInstance(text_display, CanDisplayText)

    def test_custom_implementation_satisfies_protocol(self):
        """Test that custom implementation satisfies protocol"""
        from pokete.classes.interactions.text_display import CanDisplayText, TextDisplayConfig

        class CustomTextDisplay:
            def display_at(self, config: TextDisplayConfig, text: list[str]) -> None:
                pass

        custom = CustomTextDisplay()
        self.assertIsInstance(custom, CanDisplayText)


class TestTextDisplay(unittest.TestCase):
    """Test TextDisplay concrete implementation"""

    def setUp(self):
        """Set up test fixtures"""
        from pokete.classes.interactions.text_display import TextDisplay
        self.text_display = TextDisplay()

    def test_instantiation(self):
        """Test TextDisplay can be instantiated without arguments"""
        from pokete.classes.interactions.text_display import TextDisplay
        text_display = TextDisplay()
        self.assertIsNotNone(text_display)

    @patch('pokete.classes.interactions.text_display.mvp')
    def test_display_at_calls_movemap(self, mock_mvp):
        """Test that display_at method calls movemap.text correctly"""
        from pokete.classes.interactions.text_display import TextDisplay, TextDisplayConfig

        mock_movemap = Mock()
        mock_mvp.movemap = mock_movemap
        mock_ctx = Mock()

        config = TextDisplayConfig(x=10, y=20, ctx=mock_ctx)
        test_text = ["Hello", "World"]

        text_display = TextDisplay()
        text_display.display_at(config, test_text)

        mock_movemap.text.assert_called_once_with(
            mock_ctx, 10, 20, test_text
        )

    @patch('pokete.classes.interactions.text_display.mvp')
    def test_display_at_with_empty_list(self, mock_mvp):
        """Test display_at method with empty list"""
        from pokete.classes.interactions.text_display import TextDisplay, TextDisplayConfig

        mock_movemap = Mock()
        mock_mvp.movemap = mock_movemap
        mock_ctx = Mock()

        config = TextDisplayConfig(x=10, y=20, ctx=mock_ctx)

        text_display = TextDisplay()
        text_display.display_at(config, [])

        mock_movemap.text.assert_called_once_with(
            mock_ctx, 10, 20, []
        )

    @patch('pokete.classes.interactions.text_display.mvp')
    def test_display_at_with_different_configs(self, mock_mvp):
        """Test display_at method with different configurations"""
        from pokete.classes.interactions.text_display import TextDisplay, TextDisplayConfig

        mock_movemap = Mock()
        mock_mvp.movemap = mock_movemap
        mock_ctx1 = Mock()
        mock_ctx2 = Mock()

        text_display = TextDisplay()

        config1 = TextDisplayConfig(x=10, y=20, ctx=mock_ctx1)
        text_display.display_at(config1, ["Test 1"])

        config2 = TextDisplayConfig(x=100, y=200, ctx=mock_ctx2)
        text_display.display_at(config2, ["Test 2"])

        self.assertEqual(mock_movemap.text.call_count, 2)
        mock_movemap.text.assert_any_call(mock_ctx1, 10, 20, ["Test 1"])
        mock_movemap.text.assert_any_call(mock_ctx2, 100, 200, ["Test 2"])

    @patch('pokete.classes.interactions.text_display.mvp')
    def test_display_at_with_multiline_text(self, mock_mvp):
        """Test display_at method with multiple lines of text"""
        from pokete.classes.interactions.text_display import TextDisplay, TextDisplayConfig

        mock_movemap = Mock()
        mock_mvp.movemap = mock_movemap
        mock_ctx = Mock()

        config = TextDisplayConfig(x=5, y=10, ctx=mock_ctx)
        multiline_text = ["Line 1", "Line 2", "Line 3", "Line 4"]

        text_display = TextDisplay()
        text_display.display_at(config, multiline_text)

        mock_movemap.text.assert_called_once_with(
            mock_ctx, 5, 10, multiline_text
        )


if __name__ == '__main__':
    unittest.main()
