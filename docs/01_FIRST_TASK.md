# First Task: AttackActions Refactoring

## Project Understanding

### What is Pokete?

Pokete is a terminal-based Pokemon-style game written in Python. Players can:
- Traverse maps using WASD controls
- Catch and battle creatures called "Poketes"
- Participate in trainer battles
- Manage a deck of up to 6 Poketes
- Evolve and level up their creatures
- Use items like Poke balls and potions

### Technical Stack
- **Language:** Python 3.12+
- **Version:** 0.10.0-rc4
- **License:** GPL-3.0-only
- **Main Dependency:** `scrap_engine >= 1.5.1` (terminal rendering engine)
- **Testing Framework:** Python's built-in `unittest`

### Project Structure

The project is organized under `src/pokete/` with these key directories:

```
pokete/
├── base/           # Core framework utilities (input, UI, context, loops)
├── classes/        # Game logic and entities
│   ├── poke/       # Pokete class and related components
│   ├── fight/      # Battle system (attack_process, providers, fightmap)
│   ├── attack.py   # Attack class definition
│   └── attack_actions/  # [NEW] Refactored attack actions
├── data/           # Game data (attacks, poketes, trainers, types)
└── tests/          # Test suite
```

## The Attack System Architecture

### Before Refactoring

The original `AttackActions` class (`src/pokete/classes/attack_actions.py`) was a collection of static methods:

```python
class AttackActions:
    @staticmethod
    def cry(_, enem, __):
        enem.miss_chance += 1

    @staticmethod
    def politure(obj, _, __):
        obj.defense += 1
        obj.atc += 1
    # ... 12 more static methods
```

**Problems with the original design:**
1. **Not extensible:** Adding new actions required modifying the class
2. **No interface contract:** No formal definition of what an action should do
3. **Difficult to test:** Static methods are harder to mock and test in isolation
4. **Violates Open/Closed Principle:** The class was not open for extension

### How Actions Are Used

The `AttackProcess` class (`src/pokete/classes/fight/attack_process.py`) dynamically calls actions:

```python
if attack.action is not None and random_factor != 0:
    getattr(AttackActions, attack.action)(attacker, defender, providers)
```

Attack data defines which action to use:
```python
"cry": {
    "name": "Cry",
    "action": "cry",  # Maps to AttackActions.cry()
    # ... other properties
}
```

## The Refactoring

### New Architecture (Strategy Pattern)

The refactoring introduced a Strategy pattern with three core components:

#### 1. AttackAction Interface (`interface.py`)

```python
class AttackAction(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        """Return the unique identifier for this action."""
        pass

    @abstractmethod
    def execute(self, obj: "Poke", enem: "Poke", providers: list["Provider"]) -> None:
        """Execute the attack action."""
        pass
```

#### 2. AttackActionRegistry (`registry.py`)

```python
class AttackActionRegistry:
    _actions: dict[str, "AttackAction"] = {}

    @classmethod
    def register(cls, action: "AttackAction") -> "AttackAction":
        cls._actions[action.name] = action
        return action

    @classmethod
    def execute(cls, name: str, obj, enem, providers) -> bool:
        action = cls.get(name)
        if action is not None:
            action.execute(obj, enem, providers)
            return True
        return False
```

#### 3. Individual Action Classes

Each action is now a separate class:

```python
# actions/cry.py
class CryAction(AttackAction):
    @property
    def name(self) -> str:
        return "cry"

    def execute(self, obj, enem, providers) -> None:
        enem.miss_chance += 1

# Auto-register on module import
AttackActionRegistry.register(CryAction())
```

### New File Structure

```
src/pokete/classes/attack_actions/
├── __init__.py           # Package exports
├── interface.py          # AttackAction ABC
├── registry.py           # AttackActionRegistry
└── actions/
    ├── __init__.py       # Imports all actions
    ├── cry.py            # CryAction
    ├── eye_pick.py       # EyePickAction
    ├── chocer.py         # ChocerAction
    ├── snooze.py         # SnoozeAction
    ├── politure.py       # PolitureAction
    ├── bark_hardening.py # BarkHardeningAction
    ├── dick_energy.py    # DickEnergyAction
    ├── hiding.py         # HidingAction
    ├── brooding.py       # BroodingAction
    ├── heart_touch.py    # HeartTouchAction
    ├── super_sucker.py   # SuperSuckerAction
    ├── sucker.py         # SuckerAction
    ├── rain_dance.py     # RainDanceAction
    └── encouragement.py  # EncouragementAction
```

### Integration Change

Updated `attack_process.py` to use the new registry:

```python
# Before
from ..attack_actions import AttackActions
# ...
getattr(AttackActions, attack.action)(attacker, defender, providers)

# After
from ..attack_actions import AttackActionRegistry
# ...
AttackActionRegistry.execute(attack.action, attacker, defender, providers)
```

## Action Categories

The 14 actions can be categorized by their effects:

### Offensive Debuffs (target enemy)
| Action | Effect |
|--------|--------|
| `cry` | Enemy miss_chance +1 |
| `eye_pick` | Enemy miss_chance +2 |
| `chocer` | Enemy attack -1 |
| `snooze` | Enemy miss_chance +0.5, attack -1, defense -1 |
| `heart_touch` | Enemy defense -4 |

### Defensive Buffs (buff self)
| Action | Effect |
|--------|--------|
| `politure` | Self defense +1, attack +1 |
| `bark_hardening` | Self defense +1 |
| `dick_energy` | Self attack +2 |
| `hiding` | Self defense +2 |

### Healing/Drain
| Action | Effect |
|--------|--------|
| `brooding` | Self heal +2 HP (if not full) |
| `sucker` | Enemy HP -1, self heal +1 (if not full) |
| `super_sucker` | Enemy HP -2, self heal +2 (if not full) |

### Environmental/Team
| Action | Effect |
|--------|--------|
| `rain_dance` | Set weather to rain |
| `encouragement` | All team Poketes attack +2 |

## Testing

### Test Structure

```
src/tests/pokete/classes/attack_actions/
├── __init__.py
├── test_interface.py    # Tests for AttackAction ABC
├── test_registry.py     # Tests for AttackActionRegistry
└── test_actions.py      # Tests for all 14 action classes
```

### Test Coverage

**51 new tests** covering:
- Interface contract validation (6 tests)
- Registry functionality (8 tests)
- All 14 action classes (37 tests)

### Running Tests

```bash
cd src
python -m unittest tests -v
```

**Result:** All 69 tests pass (18 existing + 51 new)

## Assumptions Made

1. **No external callers:** The original `AttackActions` class was only used by `attack_process.py`, allowing a clean replacement without backward compatibility concerns.

2. **Action names are stable:** The action names (e.g., "cry", "politure") are defined in the game data and should not change.

3. **Registry pattern is sufficient:** The registry pattern provides enough flexibility for future extensions without needing dependency injection.

4. **Auto-registration is acceptable:** Actions register themselves on module import, which is simple but means the registry state is global.

5. **Healing logic preserved:** The original "if not full, don't heal" logic was preserved exactly to maintain game balance.

## Benefits of the Refactoring

1. **Extensibility:** New actions can be added by creating a new class without modifying existing code

2. **Testability:** Each action is isolated and can be unit tested independently

3. **Single Responsibility:** Each class has one job - execute one specific action

4. **Open/Closed Principle:** The system is open for extension but closed for modification

5. **Type Safety:** The interface provides clear type hints for implementers

6. **Documentation:** Each action class documents its specific behavior

## Future Improvements

1. **Action parameters:** Some actions could benefit from configurable parameters (e.g., damage amount)

2. **Action composition:** Complex actions could be composed from simpler ones

3. **Async support:** For actions that need to wait (like `rain_dance`), consider async patterns

4. **Action effects system:** Could integrate with the existing effects system more closely

5. **Action validation:** The registry could validate actions before registration
