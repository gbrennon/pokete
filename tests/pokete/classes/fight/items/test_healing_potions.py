"""Tests for the GenericHealingPotion class and its subclasses."""

from unittest.mock import MagicMock, patch

import pytest

from pokete.classes.fight.items.item import FightItem, RoundContinuation
from pokete.classes.fight.items.healing_potions import (
    GenericeHealingPotion,
    HealingPotion,
    SuperPotion,
)


class ConcreteHealingPotion(GenericeHealingPotion):
    """Concrete implementation of GenericeHealingPotion for testing."""

    def __init__(self, hp: int = 10, name: str = "test_potion"):
        super().__init__(hp, name)


class TestGenericeHealingPotionInit:
    """Tests for GenericeHealingPotion.__init__() method."""

    @pytest.mark.parametrize(
        "hp_value",
        [0, 1, 5, 10, 25, 100, 9999],
        ids=[
            "zero_hp",
            "minimal_hp",
            "small_hp",
            "standard_hp",
            "medium_hp",
            "large_hp",
            "maximum_hp",
        ],
    )
    def test___init___when_hp_provided_then_hp_attribute_equals_provided_value(
        self, hp_value
    ):
        potion = ConcreteHealingPotion(hp=hp_value, name="test")
        assert potion.hp == hp_value

    @pytest.mark.parametrize(
        "name_value",
        ["test_potion", "mega_heal", "super_potion", "healing_potion", "tiny_heal"],
        ids=[
            "test_potion_name",
            "mega_heal_name",
            "super_potion_name",
            "healing_potion_name",
            "tiny_heal_name",
        ],
    )
    def test___init___when_name_provided_then_name_attribute_equals_provided_value(
        self, name_value
    ):
        potion = ConcreteHealingPotion(hp=10, name=name_value)
        assert potion.name == name_value


class TestGenericeHealingPotionUse:
    """Tests for GenericeHealingPotion.use() method."""

    @pytest.fixture
    def mock_fightmap(self):
        return MagicMock()

    @pytest.fixture
    def mock_enemy(self):
        return MagicMock()

    @pytest.fixture
    def mock_provider(self):
        """Create a mock provider with a pokete (curr) that has hp attributes."""
        provider = MagicMock()
        provider.curr = MagicMock()
        provider.curr.hp = 50
        provider.curr.full_hp = 100
        provider.curr.oldhp = 50
        provider.curr.hp_bar = MagicMock()
        return provider

    @pytest.mark.parametrize(
        "potion_name",
        ["test_potion", "mega_heal", "super_potion"],
        ids=["test_potion", "mega_heal", "super_potion"],
    )
    def test_use_when_called_then_remove_item_called_with_potion_name(
        self, mock_fightmap, mock_provider, mock_enemy, potion_name
    ):
        potion = ConcreteHealingPotion(hp=10, name=potion_name)
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_provider.remove_item.assert_called_once_with(potion_name)

    @pytest.mark.parametrize(
        "current_hp",
        [1, 25, 30, 50, 75, 99],
        ids=["hp_1", "hp_25", "hp_30", "hp_50", "hp_75", "hp_99"],
    )
    def test_use_when_called_then_oldhp_set_to_current_hp(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp
    ):
        mock_provider.curr.hp = current_hp
        potion = ConcreteHealingPotion(hp=10, name="test_potion")
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.oldhp == current_hp

    @pytest.mark.parametrize(
        ("current_hp", "potion_hp", "full_hp", "expected_hp"),
        [
            (50, 10, 100, 60),
            (20, 25, 100, 45),
            (70, 50, 100, 100),
            (30, 15, 100, 45),
            (10, 5, 100, 15),
            (80, 10, 100, 90),
        ],
        ids=[
            "hp_50_heal_10_becomes_60",
            "hp_20_heal_25_becomes_45",
            "hp_70_heal_50_capped_at_100",
            "hp_30_heal_15_becomes_45",
            "hp_10_heal_5_becomes_15",
            "hp_80_heal_10_becomes_90",
        ],
    )
    def test_use_when_healing_then_hp_increased_correctly(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp, potion_hp, full_hp, expected_hp
    ):
        mock_provider.curr.hp = current_hp
        mock_provider.curr.full_hp = full_hp
        potion = ConcreteHealingPotion(hp=potion_hp, name="test_potion")
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.hp == expected_hp

    @pytest.mark.parametrize(
        ("current_hp", "potion_hp", "full_hp", "expected_hp"),
        [
            (95, 10, 100, 100),
            (99, 5, 100, 100),
            (1, 150, 100, 100),
            (10, 100, 50, 50),
            (45, 20, 50, 50),
            (90, 15, 100, 100),
        ],
        ids=[
            "hp_95_heal_10_capped_at_100",
            "hp_99_heal_5_capped_at_100",
            "hp_1_heal_150_capped_at_100",
            "hp_10_heal_100_capped_at_full_hp_50",
            "hp_45_heal_20_capped_at_full_hp_50",
            "hp_90_heal_15_capped_at_100",
        ],
    )
    def test_use_when_healing_would_exceed_full_hp_then_hp_capped_at_full_hp(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp, potion_hp, full_hp, expected_hp
    ):
        mock_provider.curr.hp = current_hp
        mock_provider.curr.full_hp = full_hp
        potion = ConcreteHealingPotion(hp=potion_hp, name="test_potion")
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.hp == expected_hp

    @pytest.mark.parametrize(
        "current_hp",
        [25, 50, 75],
        ids=["hp_25", "hp_50", "hp_75"],
    )
    def test_use_when_called_then_hp_bar_update_called_with_current_hp(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp
    ):
        mock_provider.curr.hp = current_hp
        potion = ConcreteHealingPotion(hp=10, name="test_potion")
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_provider.curr.hp_bar.update.assert_called_once_with(current_hp)

    def test_use_when_called_then_returns_round_continuation_enemy_attack(
        self, mock_fightmap, mock_provider, mock_enemy
    ):
        potion = ConcreteHealingPotion(hp=10, name="test_potion")
        result = potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert result == RoundContinuation.ENEMY_ATTACK

    @pytest.mark.parametrize(
        "potion_name",
        ["test_potion", "mega_heal", "super_potion"],
        ids=["test_potion", "mega_heal", "super_potion"],
    )
    @patch("pokete.classes.fight.items.healing_potions.logging")
    def test_use_when_called_then_logs_fighitem_potion_name_used(
        self, mock_logging, mock_fightmap, mock_provider, mock_enemy, potion_name
    ):
        potion = ConcreteHealingPotion(hp=10, name=potion_name)
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_logging.info.assert_called_once_with("[Fighitem][%s] Used", potion_name)

    @pytest.mark.parametrize(
        ("current_hp", "potion_hp", "full_hp"),
        [
            (50, 0, 100),
            (100, 10, 100),
            (100, 50, 100),
            (50, 0, 50),
        ],
        ids=[
            "zero_hp_potion_no_change",
            "already_at_full_hp_no_change",
            "already_at_full_hp_large_potion_no_change",
            "zero_hp_potion_at_different_full_hp",
        ],
    )
    def test_use_when_no_effective_healing_then_hp_unchanged_or_capped(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp, potion_hp, full_hp
    ):
        mock_provider.curr.hp = current_hp
        mock_provider.curr.full_hp = full_hp
        potion = ConcreteHealingPotion(hp=potion_hp, name="test_potion")
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.hp == min(current_hp + potion_hp, full_hp)


class TestHealingPotion:
    """Tests for the HealingPotion subclass."""

    @pytest.fixture
    def mock_fightmap(self):
        return MagicMock()

    @pytest.fixture
    def mock_enemy(self):
        return MagicMock()

    @pytest.fixture
    def mock_provider(self):
        """Create a mock provider with a pokete (curr) that has hp attributes."""
        provider = MagicMock()
        provider.curr = MagicMock()
        provider.curr.hp = 50
        provider.curr.full_hp = 100
        provider.curr.oldhp = 50
        provider.curr.hp_bar = MagicMock()
        return provider

    def test___init___when_instantiated_then_hp_attribute_equals_5(self):
        potion = HealingPotion()
        assert potion.hp == 5

    def test___init___when_instantiated_then_name_attribute_equals_healing_potion(self):
        potion = HealingPotion()
        assert potion.name == "healing_potion"

    def test___init___when_instantiated_then_isinstance_of_generice_healing_potion_is_true(self):
        potion = HealingPotion()
        assert isinstance(potion, GenericeHealingPotion)

    def test___init___when_instantiated_then_isinstance_of_fight_item_is_true(self):
        potion = HealingPotion()
        assert isinstance(potion, FightItem)

    @pytest.mark.parametrize(
        ("current_hp", "full_hp", "expected_hp"),
        [
            (50, 100, 55),
            (20, 100, 25),
            (75, 100, 80),
            (1, 100, 6),
            (5, 100, 10),
            (10, 50, 15),
            (0, 100, 5),
        ],
        ids=[
            "hp_50_becomes_55",
            "hp_20_becomes_25",
            "hp_75_becomes_80",
            "hp_1_becomes_6",
            "hp_5_becomes_10",
            "hp_10_full_50_becomes_15",
            "hp_0_becomes_5",
        ],
    )
    def test_use_when_pokete_has_hp_then_hp_increased_by_5(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp, full_hp, expected_hp
    ):
        mock_provider.curr.hp = current_hp
        mock_provider.curr.full_hp = full_hp
        potion = HealingPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.hp == expected_hp

    def test_use_when_called_then_remove_item_called_with_healing_potion(
        self, mock_fightmap, mock_provider, mock_enemy
    ):
        potion = HealingPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_provider.remove_item.assert_called_once_with("healing_potion")

    @pytest.mark.parametrize(
        "current_hp",
        [45, 60, 30, 10],
        ids=["hp_45", "hp_60", "hp_30", "hp_10"],
    )
    def test_use_when_called_then_oldhp_set_to_current_hp(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp
    ):
        mock_provider.curr.hp = current_hp
        potion = HealingPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.oldhp == current_hp

    @pytest.mark.parametrize(
        "current_hp",
        [45, 60, 30],
        ids=["hp_45", "hp_60", "hp_30"],
    )
    def test_use_when_called_then_hp_bar_update_called_with_current_hp(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp
    ):
        mock_provider.curr.hp = current_hp
        potion = HealingPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_provider.curr.hp_bar.update.assert_called_once_with(current_hp)

    def test_use_when_called_then_returns_round_continuation_enemy_attack(
        self, mock_fightmap, mock_provider, mock_enemy
    ):
        potion = HealingPotion()
        result = potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert result == RoundContinuation.ENEMY_ATTACK

    @pytest.mark.parametrize(
        ("current_hp", "full_hp", "expected_hp"),
        [
            (98, 100, 100),
            (97, 100, 100),
            (96, 100, 100),
            (100, 100, 100),
            (48, 50, 50),
            (46, 50, 50),
        ],
        ids=[
            "hp_98_capped_at_100",
            "hp_97_capped_at_100",
            "hp_96_capped_at_100",
            "hp_100_remains_100",
            "hp_48_full_50_capped_at_50",
            "hp_46_full_50_capped_at_50",
        ],
    )
    def test_use_when_healing_would_exceed_full_hp_then_hp_capped(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp, full_hp, expected_hp
    ):
        mock_provider.curr.hp = current_hp
        mock_provider.curr.full_hp = full_hp
        potion = HealingPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.hp == expected_hp

    @patch("pokete.classes.fight.items.healing_potions.logging")
    def test_use_when_called_then_logs_fighitem_healing_potion_used(
        self, mock_logging, mock_fightmap, mock_provider, mock_enemy
    ):
        potion = HealingPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_logging.info.assert_called_once_with("[Fighitem][%s] Used", "healing_potion")


class TestSuperPotion:
    """Tests for the SuperPotion subclass."""

    @pytest.fixture
    def mock_fightmap(self):
        return MagicMock()

    @pytest.fixture
    def mock_enemy(self):
        return MagicMock()

    @pytest.fixture
    def mock_provider(self):
        """Create a mock provider with a pokete (curr) that has hp attributes."""
        provider = MagicMock()
        provider.curr = MagicMock()
        provider.curr.hp = 50
        provider.curr.full_hp = 100
        provider.curr.oldhp = 50
        provider.curr.hp_bar = MagicMock()
        return provider

    def test___init___when_instantiated_then_hp_attribute_equals_15(self):
        potion = SuperPotion()
        assert potion.hp == 15

    def test___init___when_instantiated_then_name_attribute_equals_super_potion(self):
        potion = SuperPotion()
        assert potion.name == "super_potion"

    def test___init___when_instantiated_then_isinstance_of_generice_healing_potion_is_true(self):
        potion = SuperPotion()
        assert isinstance(potion, GenericeHealingPotion)

    def test___init___when_instantiated_then_isinstance_of_fight_item_is_true(self):
        potion = SuperPotion()
        assert isinstance(potion, FightItem)

    @pytest.mark.parametrize(
        ("current_hp", "full_hp", "expected_hp"),
        [
            (50, 100, 65),
            (20, 100, 35),
            (70, 100, 85),
            (1, 100, 16),
            (5, 100, 20),
            (10, 100, 25),
            (10, 50, 25),
            (0, 100, 15),
        ],
        ids=[
            "hp_50_becomes_65",
            "hp_20_becomes_35",
            "hp_70_becomes_85",
            "hp_1_becomes_16",
            "hp_5_becomes_20",
            "hp_10_becomes_25",
            "hp_10_full_50_becomes_25",
            "hp_0_becomes_15",
        ],
    )
    def test_use_when_pokete_has_hp_then_hp_increased_by_15(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp, full_hp, expected_hp
    ):
        mock_provider.curr.hp = current_hp
        mock_provider.curr.full_hp = full_hp
        potion = SuperPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.hp == expected_hp

    def test_use_when_called_then_remove_item_called_with_super_potion(
        self, mock_fightmap, mock_provider, mock_enemy
    ):
        potion = SuperPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_provider.remove_item.assert_called_once_with("super_potion")

    @pytest.mark.parametrize(
        "current_hp",
        [45, 30, 60, 10],
        ids=["hp_45", "hp_30", "hp_60", "hp_10"],
    )
    def test_use_when_called_then_oldhp_set_to_current_hp(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp
    ):
        mock_provider.curr.hp = current_hp
        potion = SuperPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.oldhp == current_hp

    @pytest.mark.parametrize(
        "current_hp",
        [45, 30, 60],
        ids=["hp_45", "hp_30", "hp_60"],
    )
    def test_use_when_called_then_hp_bar_update_called_with_current_hp(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp
    ):
        mock_provider.curr.hp = current_hp
        potion = SuperPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_provider.curr.hp_bar.update.assert_called_once_with(current_hp)

    def test_use_when_called_then_returns_round_continuation_enemy_attack(
        self, mock_fightmap, mock_provider, mock_enemy
    ):
        potion = SuperPotion()
        result = potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert result == RoundContinuation.ENEMY_ATTACK

    @pytest.mark.parametrize(
        ("current_hp", "full_hp", "expected_hp"),
        [
            (90, 100, 100),
            (86, 100, 100),
            (87, 100, 100),
            (100, 100, 100),
            (40, 50, 50),
            (36, 50, 50),
        ],
        ids=[
            "hp_90_capped_at_100",
            "hp_86_capped_at_100",
            "hp_87_capped_at_100",
            "hp_100_remains_100",
            "hp_40_full_50_capped_at_50",
            "hp_36_full_50_capped_at_50",
        ],
    )
    def test_use_when_healing_would_exceed_full_hp_then_hp_capped(
        self, mock_fightmap, mock_provider, mock_enemy, current_hp, full_hp, expected_hp
    ):
        mock_provider.curr.hp = current_hp
        mock_provider.curr.full_hp = full_hp
        potion = SuperPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        assert mock_provider.curr.hp == expected_hp

    @patch("pokete.classes.fight.items.healing_potions.logging")
    def test_use_when_called_then_logs_fighitem_super_potion_used(
        self, mock_logging, mock_fightmap, mock_provider, mock_enemy
    ):
        potion = SuperPotion()
        potion.use(mock_fightmap, mock_provider, mock_enemy)
        mock_logging.info.assert_called_once_with("[Fighitem][%s] Used", "super_potion")

    def test___init___when_compared_to_healing_potion_then_hp_is_10_more(self):
        healing = HealingPotion()
        super_pot = SuperPotion()
        assert super_pot.hp == healing.hp + 10

    def test___init___when_compared_to_healing_potion_then_hp_is_greater(self):
        healing = HealingPotion()
        super_pot = SuperPotion()
        assert super_pot.hp > healing.hp
