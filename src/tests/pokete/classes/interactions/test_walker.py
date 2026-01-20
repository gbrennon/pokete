"""Unit tests for Walker class"""

import sys
import unittest
from unittest.mock import Mock, patch, MagicMock, call

# Mock the problematic modules before import
sys.modules['pokete.base.tss'] = MagicMock()
sys.modules['pokete.base.loops'] = MagicMock()
sys.modules['pokete.base.ui.views.choose_box'] = MagicMock()
sys.modules['pokete.classes.interactions.multi_text_choose_box'] = MagicMock()
sys.modules['pokete.classes.movemap'] = MagicMock()


class TestWalkerConfig(unittest.TestCase):
    """Test WalkerConfig dataclass"""

    def test_config_is_frozen(self):
        """Test that WalkerConfig is immutable"""
        from pokete.classes.interactions.walker import WalkerConfig
        mock_map = Mock()
        mock_set_position = Mock()
        config = WalkerConfig(x=5, y=5, map_obj=mock_map, name="TestNPC", set_position=mock_set_position)

        with self.assertRaises(Exception):  # FrozenInstanceError
            config.x = 10

    def test_config_stores_values(self):
        """Test that WalkerConfig stores values correctly"""
        from pokete.classes.interactions.walker import WalkerConfig
        mock_map = Mock()
        mock_set_position = Mock()
        config = WalkerConfig(x=5, y=5, map_obj=mock_map, name="TestNPC", set_position=mock_set_position)

        self.assertEqual(config.x, 5)
        self.assertEqual(config.y, 5)
        self.assertEqual(config.map_obj, mock_map)
        self.assertEqual(config.name, "TestNPC")
        self.assertEqual(config.set_position, mock_set_position)

    def test_config_equality(self):
        """Test that configs with same values are equal"""
        from pokete.classes.interactions.walker import WalkerConfig
        mock_map = Mock()
        mock_set_position = Mock()
        config1 = WalkerConfig(x=5, y=5, map_obj=mock_map, name="NPC", set_position=mock_set_position)
        config2 = WalkerConfig(x=5, y=5, map_obj=mock_map, name="NPC", set_position=mock_set_position)

        self.assertEqual(config1, config2)


class TestCanWalkProtocol(unittest.TestCase):
    """Test CanWalk Protocol"""

    def test_protocol_is_runtime_checkable(self):
        """Test that CanWalk protocol is runtime checkable"""
        from pokete.classes.interactions.walker import CanWalk, Walker

        walker = Walker()
        self.assertIsInstance(walker, CanWalk)

    def test_custom_implementation_satisfies_protocol(self):
        """Test that custom implementation satisfies protocol"""
        from pokete.classes.interactions.walker import CanWalk, WalkerConfig

        class CustomWalker:
            def walk_to(self, config: WalkerConfig, target_x: int, target_y: int) -> bool:
                return True

        custom = CustomWalker()
        self.assertIsInstance(custom, CanWalk)


class TestWalker(unittest.TestCase):
    """Test Walker concrete implementation"""

    def test_instantiation_without_walk_checker(self):
        """Test Walker creates default WalkChecker when none provided"""
        from pokete.classes.interactions.walker import Walker

        walker = Walker()
        self.assertIsNotNone(walker._walk_checker)

    def test_instantiation_with_walk_checker(self):
        """Test Walker uses provided walk checker"""
        from pokete.classes.interactions.walker import Walker

        mock_walk_checker = Mock()
        walker = Walker(walk_checker=mock_walk_checker)

        self.assertEqual(walker._walk_checker, mock_walk_checker)

    @patch('pokete.classes.interactions.walker.mvp')
    @patch('pokete.classes.interactions.walker.time')
    @patch('pokete.classes.interactions.walker.se')
    def test_walk_to_returns_false_when_walk_check_fails(self, mock_se, mock_time, mock_mvp):
        """Test walk_to returns False when walk check fails"""
        from pokete.classes.interactions.walker import Walker, WalkerConfig

        mock_walk_checker = Mock()
        mock_walk_checker.can_walk_to.return_value = False

        mock_map = Mock()
        mock_set_position = Mock()

        config = WalkerConfig(x=0, y=0, map_obj=mock_map, name="TestNPC", set_position=mock_set_position)
        walker = Walker(walk_checker=mock_walk_checker)

        result = walker.walk_to(config, 5, 5)

        self.assertFalse(result)
        mock_set_position.assert_not_called()

    @patch('pokete.classes.interactions.walker.mvp')
    @patch('pokete.classes.interactions.walker.time')
    @patch('pokete.classes.interactions.walker.se')
    def test_walk_to_returns_true_and_walks_when_successful(self, mock_se, mock_time, mock_mvp):
        """Test walk_to returns True and walks when successful"""
        from pokete.classes.interactions.walker import Walker, WalkerConfig

        mock_walk_checker = Mock()
        mock_walk_checker.can_walk_to.return_value = True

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

        mock_map = Mock()
        mock_set_position = Mock()

        config = WalkerConfig(x=0, y=0, map_obj=mock_map, name="TestNPC", set_position=mock_set_position)
        walker = Walker(walk_checker=mock_walk_checker)

        result = walker.walk_to(config, 2, 0)

        self.assertTrue(result)
        self.assertEqual(mock_set_position.call_count, 3)

    @patch('pokete.classes.interactions.walker.mvp')
    @patch('pokete.classes.interactions.walker.time')
    @patch('pokete.classes.interactions.walker.se')
    def test_walk_to_calls_full_show_for_each_step(self, mock_se, mock_time, mock_mvp):
        """Test walk_to calls movemap.full_show for each step"""
        from pokete.classes.interactions.walker import Walker, WalkerConfig

        mock_walk_checker = Mock()
        mock_walk_checker.can_walk_to.return_value = True

        mock_obs = [Mock(rx=0, ry=0), Mock(rx=1, ry=0)]
        mock_line = Mock()
        mock_line.obs = mock_obs
        mock_se.Line.return_value = mock_line

        mock_movemap = Mock()
        mock_mvp.movemap = mock_movemap

        mock_map = Mock()
        mock_set_position = Mock()

        config = WalkerConfig(x=0, y=0, map_obj=mock_map, name="TestNPC", set_position=mock_set_position)
        walker = Walker(walk_checker=mock_walk_checker)

        walker.walk_to(config, 1, 0)

        self.assertEqual(mock_movemap.full_show.call_count, 2)

    @patch('pokete.classes.interactions.walker.mvp')
    @patch('pokete.classes.interactions.walker.time')
    @patch('pokete.classes.interactions.walker.se')
    def test_walk_to_sleeps_between_steps(self, mock_se, mock_time, mock_mvp):
        """Test walk_to sleeps between steps"""
        from pokete.classes.interactions.walker import Walker, WalkerConfig

        mock_walk_checker = Mock()
        mock_walk_checker.can_walk_to.return_value = True

        mock_obs = [Mock(rx=0, ry=0), Mock(rx=1, ry=0)]
        mock_line = Mock()
        mock_line.obs = mock_obs
        mock_se.Line.return_value = mock_line

        mock_map = Mock()
        mock_set_position = Mock()

        config = WalkerConfig(x=0, y=0, map_obj=mock_map, name="TestNPC", set_position=mock_set_position)
        walker = Walker(walk_checker=mock_walk_checker)

        walker.walk_to(config, 1, 0)

        self.assertEqual(mock_time.sleep.call_count, 2)

    @patch('pokete.classes.interactions.walker.mvp')
    @patch('pokete.classes.interactions.walker.time')
    @patch('pokete.classes.interactions.walker.se')
    def test_walk_to_creates_correct_walk_checker_config(self, mock_se, mock_time, mock_mvp):
        """Test walk_to creates correct WalkCheckerConfig from WalkerConfig"""
        from pokete.classes.interactions.walker import Walker, WalkerConfig

        mock_walk_checker = Mock()
        mock_walk_checker.can_walk_to.return_value = False

        mock_map = Mock()
        mock_set_position = Mock()

        config = WalkerConfig(x=10, y=20, map_obj=mock_map, name="TestNPC", set_position=mock_set_position)
        walker = Walker(walk_checker=mock_walk_checker)

        walker.walk_to(config, 15, 25)

        # Verify the WalkCheckerConfig was created with correct values
        call_args = mock_walk_checker.can_walk_to.call_args
        walk_checker_config = call_args[0][0]

        self.assertEqual(walk_checker_config.x, 10)
        self.assertEqual(walk_checker_config.y, 20)
        self.assertEqual(walk_checker_config.map_obj, mock_map)
        self.assertEqual(walk_checker_config.name, "TestNPC")

    @patch('pokete.classes.interactions.walker.mvp')
    @patch('pokete.classes.interactions.walker.time')
    @patch('pokete.classes.interactions.walker.se')
    def test_walk_to_passes_correct_target_coordinates(self, mock_se, mock_time, mock_mvp):
        """Test walk_to passes correct target coordinates to walk checker"""
        from pokete.classes.interactions.walker import Walker, WalkerConfig

        mock_walk_checker = Mock()
        mock_walk_checker.can_walk_to.return_value = False

        mock_map = Mock()
        mock_set_position = Mock()

        config = WalkerConfig(x=0, y=0, map_obj=mock_map, name="NPC", set_position=mock_set_position)
        walker = Walker(walk_checker=mock_walk_checker)

        walker.walk_to(config, 15, 25)

        call_args = mock_walk_checker.can_walk_to.call_args
        self.assertEqual(call_args[0][1], 15)  # target_x
        self.assertEqual(call_args[0][2], 25)  # target_y


if __name__ == '__main__':
    unittest.main()
