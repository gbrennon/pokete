"""Pytest configuration and fixtures for the test suite.

This file sets up mocks for terminal-dependent modules that fail in
non-TTY environments (like CI/CD pipelines or test runners).
"""

import importlib.util
import os
import sys
from pathlib import Path
from types import ModuleType
from unittest.mock import MagicMock

# Get the src directory path
SRC_DIR = Path(__file__).parent.parent / "src"


def load_module_directly(module_name: str, file_path: Path) -> ModuleType:
    """Load a module directly from its file path, bypassing __init__.py imports."""
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module from {file_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


# Create mock modules for dependencies that have terminal-dependent code
def _create_mock_module(name: str) -> MagicMock:
    """Create a mock module that can have submodules."""
    mock = MagicMock()
    mock.__name__ = name
    mock.__path__ = []
    mock.__package__ = name
    mock.__spec__ = MagicMock()
    mock.__loader__ = MagicMock()
    return mock


# Pre-register these modules as mocks before anyone tries to import them
# This prevents the terminal-dependent initialization code from running

# Mock pokete.base.tss (has terminal-dependent initialization at module level)
mock_tss = _create_mock_module("pokete.base.tss")
mock_tss.tss = MagicMock()
sys.modules["pokete.base.tss"] = mock_tss

# Mock pokete.base.loops
sys.modules["pokete.base.loops"] = _create_mock_module("pokete.base.loops")

# Create mock FightMap for the fightmap dependency
mock_fightmap_fightmap = _create_mock_module("pokete.classes.fight.fightmap.fightmap")
mock_fightmap_fightmap.FightMap = MagicMock()
sys.modules["pokete.classes.fight.fightmap.fightmap"] = mock_fightmap_fightmap

# Mock the fightmap package
mock_fightmap = _create_mock_module("pokete.classes.fight.fightmap")
mock_fightmap.FightMap = MagicMock()
sys.modules["pokete.classes.fight.fightmap"] = mock_fightmap

# Mock providers
mock_providers = _create_mock_module("pokete.classes.fight.providers")
mock_providers.Provider = MagicMock()
sys.modules["pokete.classes.fight.providers"] = mock_providers

# Now load the specific modules we need for testing directly
# First, ensure parent packages exist as proper packages (not mocks)

# Register pokete package
if "pokete" not in sys.modules:
    pokete_init = SRC_DIR / "pokete" / "__init__.py"
    if pokete_init.exists():
        load_module_directly("pokete", pokete_init)

# Register pokete.classes package
if "pokete.classes" not in sys.modules:
    classes_init = SRC_DIR / "pokete" / "classes" / "__init__.py"
    if classes_init.exists():
        load_module_directly("pokete.classes", classes_init)

# Create a minimal fight package that doesn't import the problematic modules
fight_pkg = ModuleType("pokete.classes.fight")
fight_pkg.__path__ = [str(SRC_DIR / "pokete" / "classes" / "fight")]
fight_pkg.__package__ = "pokete.classes.fight"
sys.modules["pokete.classes.fight"] = fight_pkg

# Create items package
items_pkg = ModuleType("pokete.classes.fight.items")
items_pkg.__path__ = [str(SRC_DIR / "pokete" / "classes" / "fight" / "items")]
items_pkg.__package__ = "pokete.classes.fight.items"
sys.modules["pokete.classes.fight.items"] = items_pkg

# Load the item module (defines FightItem and RoundContinuation)
item_file = SRC_DIR / "pokete" / "classes" / "fight" / "items" / "item.py"
load_module_directly("pokete.classes.fight.items.item", item_file)

# Load the healing_potions module
healing_potions_file = SRC_DIR / "pokete" / "classes" / "fight" / "items" / "healing_potions.py"
load_module_directly("pokete.classes.fight.items.healing_potions", healing_potions_file)
