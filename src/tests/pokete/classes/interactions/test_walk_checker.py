"""Unit tests for WalkChecker class"""

import sys
import unittest
from unittest.mock import Mock, patch, MagicMock

# Mock the problematic modules before import
sys.modules['pokete.base.tss'] = MagicMock()
sys.modules['pokete.base.loops'] = MagicMock()
sys.modules['pokete.base.ui.views.choose_box'] = MagicMock()
sys.modules['pokete.classes.interactions.multi_text_choose_box'] = MagicMock()
sys.modules['pokete.classes.movemap'] = MagicMock()


class TestWalkCheckerConfig(unittest.TestCase):
    """Test WalkCheckerConfig dataclass"""

    def test_config_is_frozen(self):
        """Test that WalkCheckerConfig is immutable"""
        from pokete.classes.interactions.walk_checker import WalkCheckerConfig
        mock_map = Mock()
        config = WalkCheckerConfig(x=5, y=5, map_obj=mock_map, name="TestNPC")

        with self.assertRaises(Exception):  # FrozenInstanceError
            config.x = 10

    def test_config_stores_values(self):
        """Test that WalkCheckerConfig stores values correctly"""
        from pokete.classes.interactions.walk_checker import WalkCheckerConfig
        mock_map = Mock()
        config = WalkCheckerConfig(x=5, y=5, map_obj=mock_map, name="TestNPC")

        self.assertEqual(config.x, 5)
        self.assertEqual(config.y, 5)
        self.assertEqual(config.map_obj, mock_map)
        self.assertEqual(config.name, "TestNPC")

    def test_config_equality(self):
        """Test that configs with same values are equal"""
        from pokete.classes.interactions.walk_checker import WalkCheckerConfig
        mock_map = Mock()
        config1 = WalkCheckerConfig(x=5, y=5, map_obj=mock_map, name="NPC")
        config2 = WalkCheckerConfig(x=5, y=5, map_obj=mock_map, name="NPC")

        self.assertEqual(config1, config2)


class TestCanCheckWalkProtocol(unittest.TestCase):
    """Test CanCheckWalk Protocol"""

    def test_protocol_is_runtime_checkable(self):
        """Test that CanCheckWalk protocol is runtime checkable"""
        from pokete.classes.interactions.walk_checker import CanCheckWalk, WalkChecker

        walk_checker = WalkChecker()
        self.assertIsInstance(walk_checker, CanCheckWalk)

    def test_custom_implementation_satisfies_protocol(self):
        """Test that custom implementation satisfies protocol"""
        from pokete.classes.interactions.walk_checker import CanCheckWalk, WalkCheckerConfig

        class CustomWalkChecker:
            def can_walk_to(self, config: WalkCheckerConfig, target_x: int, target_y: int) -> bool:
                return True

        custom = CustomWalkChecker()
        self.assertIsInstance(custom, CanCheckWalk)


class TestWalkChecker(unittest.TestCase):
    """Test WalkChecker concrete implementation"""

    def test_instantiation(self):
        """Test WalkChecker can be instantiated without arguments"""
        from pokete.classes.interactions.walk_checker import WalkChecker
        walk_checker = WalkChecker()
        self.assertIsNotNone(walk_checker)

    @patch('pokete.classes.interactions.walk_checker.se')
    @patch('pokete.classes.interactions.walk_checker.logging')
    def test_can_walk_to_returns_true_when_path_clear(self, mock_logging, mock_se):
        """Test can_walk_to returns True when path is clear"""
        from pokete.classes.interactions.walk_checker import WalkChecker, WalkCheckerConfig

        # Create mock line with obs
        mock_obs = []
        for i in range(3):
            mock_ob = Mock()
            mock_ob.rx = i
            mock_ob.ry = 0
            mock_obs.append(mock_ob)

        mock_line = Mock()
        mock_line.obs = mock_obs
        mock_se.Line.return_value = mock_line

        # Create map with no solid objects
        map_obj = Mock()
        map_obj.obmap = [[[] for _ in range(10)] for _ in range(10)]

        config = WalkCheckerConfig(x=0, y=0, map_obj=map_obj, name="TestNPC")
        walk_checker = WalkChecker()
        result = walk_checker.can_walk_to(config, 2, 0)

        self.assertTrue(result)

    @patch('pokete.classes.interactions.walk_checker.se')
    @patch('pokete.classes.interactions.walk_checker.logging')
    def test_can_walk_to_returns_false_when_solid_object_in_path(self, mock_logging, mock_se):
        """Test can_walk_to returns False when solid object blocks path"""
        from pokete.classes.interactions.walk_checker import WalkChecker, WalkCheckerConfig

        # Create mock line with obs
        mock_obs = []
        for i in range(3):
            mock_ob = Mock()
            mock_ob.rx = i
            mock_ob.ry = 0
            mock_obs.append(mock_ob)

        mock_line = Mock()
        mock_line.obs = mock_obs
        mock_se.Line.return_value = mock_line

        # Create map with a solid object in the path
        solid_obj = Mock()
        solid_obj.state = "solid"

        map_obj = Mock()
        map_obj.obmap = [[[] for _ in range(10)] for _ in range(10)]
        map_obj.obmap[0][1] = [solid_obj]

        config = WalkCheckerConfig(x=0, y=0, map_obj=map_obj, name="TestNPC")
        walk_checker = WalkChecker()
        result = walk_checker.can_walk_to(config, 2, 0)

        self.assertFalse(result)

    @patch('pokete.classes.interactions.walk_checker.se')
    @patch('pokete.classes.interactions.walk_checker.logging')
    def test_can_walk_to_logs_result(self, mock_logging, mock_se):
        """Test that can_walk_to logs the result"""
        from pokete.classes.interactions.walk_checker import WalkChecker, WalkCheckerConfig

        mock_obs = [Mock(rx=0, ry=0), Mock(rx=1, ry=0)]
        mock_line = Mock()
        mock_line.obs = mock_obs
        mock_se.Line.return_value = mock_line

        map_obj = Mock()
        map_obj.obmap = [[[] for _ in range(10)] for _ in range(10)]

        config = WalkCheckerConfig(x=0, y=0, map_obj=map_obj, name="TestNPC")
        walk_checker = WalkChecker()
        walk_checker.can_walk_to(config, 1, 0)

        mock_logging.info.assert_called()

    @patch('pokete.classes.interactions.walk_checker.se')
    @patch('pokete.classes.interactions.walk_checker.logging')
    def test_can_walk_to_with_different_configs(self, mock_logging, mock_se):
        """Test can_walk_to with different configurations"""
        from pokete.classes.interactions.walk_checker import WalkChecker, WalkCheckerConfig

        mock_obs = [Mock(rx=0, ry=0), Mock(rx=1, ry=0)]
        mock_line = Mock()
        mock_line.obs = mock_obs
        mock_se.Line.return_value = mock_line

        map_obj1 = Mock()
        map_obj1.obmap = [[[] for _ in range(10)] for _ in range(10)]

        map_obj2 = Mock()
        map_obj2.obmap = [[[] for _ in range(10)] for _ in range(10)]

        walk_checker = WalkChecker()

        config1 = WalkCheckerConfig(x=0, y=0, map_obj=map_obj1, name="NPC1")
        result1 = walk_checker.can_walk_to(config1, 1, 0)

        config2 = WalkCheckerConfig(x=5, y=5, map_obj=map_obj2, name="NPC2")
        result2 = walk_checker.can_walk_to(config2, 6, 5)

        self.assertTrue(result1)
        self.assertTrue(result2)

    @patch('pokete.classes.interactions.walk_checker.se')
    @patch('pokete.classes.interactions.walk_checker.logging')
    def test_can_walk_to_logs_success_message(self, mock_logging, mock_se):
        """Test that can_walk_to logs success message when path is clear"""
        from pokete.classes.interactions.walk_checker import WalkChecker, WalkCheckerConfig

        mock_obs = [Mock(rx=0, ry=0)]
        mock_line = Mock()
        mock_line.obs = mock_obs
        mock_se.Line.return_value = mock_line

        map_obj = Mock()
        map_obj.obmap = [[[] for _ in range(10)] for _ in range(10)]

        config = WalkCheckerConfig(x=0, y=0, map_obj=map_obj, name="TestNPC")
        walk_checker = WalkChecker()
        walk_checker.can_walk_to(config, 0, 0)

        mock_logging.info.assert_called_once()
        call_args = mock_logging.info.call_args
        self.assertIn("Succeeded", call_args[0][2])


if __name__ == '__main__':
    unittest.main()
