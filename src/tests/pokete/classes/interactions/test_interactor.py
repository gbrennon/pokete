"""Unit tests for Interactor class"""

import sys
import unittest
from unittest.mock import Mock, patch, MagicMock

# Mock the problematic modules before import
sys.modules['pokete.base.tss'] = MagicMock()
sys.modules['pokete.base.loops'] = MagicMock()
sys.modules['pokete.base.ui.views.choose_box'] = MagicMock()
sys.modules['pokete.classes.interactions.multi_text_choose_box'] = MagicMock()
sys.modules['pokete.classes.movemap'] = MagicMock()


class TestInteractor(unittest.TestCase):
    """Test Interactor class"""

    def setUp(self):
        """Set up test fixtures"""
        from pokete.classes.interactions.interactor import Interactor

        # Create a concrete implementation for testing
        class ConcreteInteractor(Interactor):
            def __init__(self):
                self.x = 10
                self.y = 20
                self.ctx = Mock()
                self.map = Mock()
                self.map.obmap = [[[] for _ in range(30)] for _ in range(30)]
                self.name = "TestEntity"

            def set(self, x, y):
                self.x = x
                self.y = y

        self.ConcreteInteractor = ConcreteInteractor

    def test_cannot_instantiate_abstract_class(self):
        """Test that Interactor cannot be directly instantiated"""
        from pokete.classes.interactions.interactor import Interactor
        with self.assertRaises(TypeError):
            Interactor()

    def test_concrete_implementation_can_be_instantiated(self):
        """Test that concrete implementation can be instantiated"""
        interactor = self.ConcreteInteractor()

        self.assertEqual(interactor.x, 10)
        self.assertEqual(interactor.y, 20)

    def test_get_text_display_creates_instance(self):
        """Test that _get_text_display creates a TextDisplay instance"""
        interactor = self.ConcreteInteractor()

        self.assertIsNone(interactor._text_display)
        text_display = interactor._get_text_display()
        self.assertIsNotNone(text_display)
        self.assertIsNotNone(interactor._text_display)

    def test_get_text_display_reuses_instance(self):
        """Test that _get_text_display reuses the same instance"""
        interactor = self.ConcreteInteractor()

        first = interactor._get_text_display()
        second = interactor._get_text_display()

        self.assertIs(first, second)

    def test_get_walk_checker_creates_instance(self):
        """Test that _get_walk_checker creates a WalkChecker instance"""
        interactor = self.ConcreteInteractor()

        self.assertIsNone(interactor._walk_checker)
        walk_checker = interactor._get_walk_checker()
        self.assertIsNotNone(walk_checker)
        self.assertIsNotNone(interactor._walk_checker)

    def test_get_walk_checker_reuses_instance(self):
        """Test that _get_walk_checker reuses the same instance"""
        interactor = self.ConcreteInteractor()

        first = interactor._get_walk_checker()
        second = interactor._get_walk_checker()

        self.assertIs(first, second)

    def test_get_walker_creates_instance(self):
        """Test that _get_walker creates a Walker instance"""
        interactor = self.ConcreteInteractor()

        self.assertIsNone(interactor._walker)
        walker = interactor._get_walker()
        self.assertIsNotNone(walker)
        self.assertIsNotNone(interactor._walker)

    def test_get_walker_reuses_instance(self):
        """Test that _get_walker reuses the same instance"""
        interactor = self.ConcreteInteractor()

        first = interactor._get_walker()
        second = interactor._get_walker()

        self.assertIs(first, second)

    def test_get_exclamation_creates_instance(self):
        """Test that _get_exclamation creates an Exclamation instance"""
        interactor = self.ConcreteInteractor()

        self.assertIsNone(interactor._exclamation)
        exclamation = interactor._get_exclamation()
        self.assertIsNotNone(exclamation)
        self.assertIsNotNone(interactor._exclamation)

    def test_get_exclamation_reuses_instance(self):
        """Test that _get_exclamation reuses the same instance"""
        interactor = self.ConcreteInteractor()

        first = interactor._get_exclamation()
        second = interactor._get_exclamation()

        self.assertIs(first, second)

    @patch('pokete.classes.interactions.text_display.mvp')
    def test_text_method_creates_config_and_delegates(self, mock_mvp):
        """Test that text method creates config and delegates to TextDisplay"""
        mock_movemap = Mock()
        mock_mvp.movemap = mock_movemap

        interactor = self.ConcreteInteractor()
        test_text = ["Hello", "World"]

        interactor.text(test_text)

        mock_movemap.text.assert_called_once()
        call_args = mock_movemap.text.call_args
        self.assertEqual(call_args[0][1], 10)  # x
        self.assertEqual(call_args[0][2], 20)  # y
        self.assertEqual(call_args[0][3], test_text)

    @patch('pokete.classes.interactions.walk_checker.se')
    @patch('pokete.classes.interactions.walk_checker.logging')
    def test_check_walk_creates_config_and_delegates(self, mock_logging, mock_se):
        """Test that check_walk creates config and delegates to WalkChecker"""
        mock_obs = [Mock(rx=0, ry=0), Mock(rx=1, ry=0)]
        mock_line = Mock()
        mock_line.obs = mock_obs
        mock_se.Line.return_value = mock_line

        interactor = self.ConcreteInteractor()

        result = interactor.check_walk(11, 20)

        self.assertIsInstance(result, bool)

    @patch('pokete.classes.interactions.exclamation.mvp')
    @patch('pokete.classes.interactions.exclamation.time')
    @patch('pokete.classes.interactions.exclamation.se')
    def test_exclamate_creates_config_and_delegates(self, mock_se, mock_time, mock_mvp):
        """Test that exclamate creates config and delegates to Exclamation"""
        mock_exclamation_obj = Mock()
        mock_se.Object.return_value = mock_exclamation_obj
        mock_se.CoordinateError = Exception

        mock_movemap = Mock()
        mock_movemap.x = 0
        mock_movemap.y = 0
        mock_mvp.movemap = mock_movemap

        interactor = self.ConcreteInteractor()

        interactor.exclamate()

        mock_se.Object.assert_called_once_with("!")


class TestInteractorComponentReuse(unittest.TestCase):
    """Test that Interactor reuses component instances"""

    def setUp(self):
        """Set up test fixtures"""
        from pokete.classes.interactions.interactor import Interactor

        class ConcreteInteractor(Interactor):
            def __init__(self):
                self.x = 10
                self.y = 20
                self.ctx = Mock()
                self.map = Mock()
                self.map.obmap = [[[] for _ in range(30)] for _ in range(30)]
                self.name = "TestEntity"

            def set(self, x, y):
                self.x = x
                self.y = y

        self.interactor = ConcreteInteractor()

    def test_all_components_are_lazily_initialized(self):
        """Test that all components start as None"""
        self.assertIsNone(self.interactor._text_display)
        self.assertIsNone(self.interactor._walk_checker)
        self.assertIsNone(self.interactor._walker)
        self.assertIsNone(self.interactor._exclamation)

    def test_components_are_reused_across_getter_calls(self):
        """Test that component instances are reused, not recreated"""
        first_text_display = self.interactor._get_text_display()
        first_walk_checker = self.interactor._get_walk_checker()
        first_walker = self.interactor._get_walker()
        first_exclamation = self.interactor._get_exclamation()

        second_text_display = self.interactor._get_text_display()
        second_walk_checker = self.interactor._get_walk_checker()
        second_walker = self.interactor._get_walker()
        second_exclamation = self.interactor._get_exclamation()

        self.assertIs(first_text_display, second_text_display)
        self.assertIs(first_walk_checker, second_walk_checker)
        self.assertIs(first_walker, second_walker)
        self.assertIs(first_exclamation, second_exclamation)


if __name__ == '__main__':
    unittest.main()
