# Interactions Package

This package provides components for NPC and entity interactions on the game map.

## Architecture

The package follows SOLID principles and Pythonic design patterns:

- **Single Responsibility Principle (SRP)**: Each component handles one responsibility
- **Protocol-based typing**: Using `typing.Protocol` for structural subtyping (duck typing)
- **Dependency Injection (DI)**: Components are injected for testability
- **Tell, Don't Ask**: Pass data to methods instead of using getters/setters
- **Immutable Configuration**: Use frozen dataclasses for configuration objects

## Pythonic Design: Why Protocol Instead of Interface

Python doesn't have interfaces like Java/C#. Instead, Python uses duck typing: "if it walks like a duck and quacks like a duck, it's a duck."

We use `typing.Protocol` (PEP 544) to define structural subtypes that work with static type checkers while maintaining duck typing flexibility:

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class CanWalk(Protocol):
    def walk_to(self, config, x, y) -> bool:
        ...

# Any class with a matching walk_to method satisfies this protocol
# No inheritance required!
```

### Naming Convention

We use `Can*` prefix instead of `*Interface` suffix:

| Not Pythonic | Pythonic |
|--------------|----------|
| `WalkCheckerInterface` | `CanCheckWalk` |
| `TextDisplayInterface` | `CanDisplayText` |

The `Can*` prefix describes capability, which is more intuitive and aligns with Python's duck typing philosophy.

## Protocols

### CanDisplayText
Protocol for objects that can display text on the map.

### CanCheckWalk
Protocol for objects that can check if walking is possible.

### CanWalk
Protocol for objects that can walk to a target position.

### CanShowExclamation
Protocol for objects that can show exclamation marks.

## Components

### TextDisplay
Handles text display on the movemap.

```python
from pokete.classes.interactions import TextDisplay, TextDisplayConfig

text_display = TextDisplay()
config = TextDisplayConfig(x=10, y=20, ctx=game_context)
text_display.display_at(config, ["Hello", "World"])
```

### WalkChecker
Validates whether a walk path is clear of obstacles.

```python
from pokete.classes.interactions import WalkChecker, WalkCheckerConfig

walk_checker = WalkChecker()
config = WalkCheckerConfig(x=0, y=0, map_obj=game_map, name="NPC")
can_walk = walk_checker.can_walk_to(config, target_x=5, target_y=5)
```

### Walker
Handles NPC movement to target points.

```python
from pokete.classes.interactions import Walker, WalkerConfig

walker = Walker()
config = WalkerConfig(x=0, y=0, map_obj=game_map, name="NPC", set_position=set_pos_fn)
success = walker.walk_to(config, target_x=5, target_y=5)
```

### Exclamation
Shows exclamation marks above entities.

```python
from pokete.classes.interactions import Exclamation, ExclamationConfig

exclamation = Exclamation()
config = ExclamationConfig(x=10, y=20)
exclamation.show_at(config)
```

### Interactor
The main abstract class that combines all components through composition.

## Running Tests

### Prerequisites

Install the test dependencies:

```bash
pip install pytest pytest-cov
```

### Run All Tests

```bash
# From the project root directory
python -m pytest src/tests/pokete/classes/interactions/ -v
```

### Run Tests with Coverage

```bash
# Run tests with coverage report
python -m pytest src/tests/pokete/classes/interactions/ --cov=src/pokete/classes/interactions --cov-report=term-missing

# Run tests and fail if coverage is below 90% (required threshold)
python -m pytest src/tests/pokete/classes/interactions/ --cov=src/pokete/classes/interactions --cov-fail-under=90
```

### Run Specific Test File

```bash
# Test TextDisplay
python -m pytest src/tests/pokete/classes/interactions/test_text_display.py -v

# Test WalkChecker
python -m pytest src/tests/pokete/classes/interactions/test_walk_checker.py -v

# Test Walker
python -m pytest src/tests/pokete/classes/interactions/test_walker.py -v

# Test Exclamation
python -m pytest src/tests/pokete/classes/interactions/test_exclamation.py -v

# Test Interactor
python -m pytest src/tests/pokete/classes/interactions/test_interactor.py -v
```

### Coverage Requirements

The package is configured in `pyproject.toml` to require a minimum of 90% code coverage. The current coverage is approximately 98%.

## Design Decisions

### Protocol vs ABC

We chose `typing.Protocol` over `abc.ABC` because:
- Protocol enables structural subtyping (duck typing)
- No explicit inheritance required
- Any class with matching methods automatically satisfies the protocol
- Better aligns with Python's philosophy

### Frozen Dataclasses for Configuration

Configuration objects are immutable (frozen dataclasses). This ensures:
- Clear intent that configurations are immutable
- Thread safety
- Easier debugging and testing

### No Setters

Instead of setters, the design uses behavior methods that accept configuration objects. This follows the Tell, Don't Ask principle and makes the code more maintainable.

### Lazy Initialization

Components in the `Interactor` class are lazily initialized to avoid unnecessary object creation.

### Dependency Injection

Components accept dependencies through constructor parameters, making them easy to test with mocks.
