# Patterns and Principles Applied in Turn 3

This document explains the patterns and principles applied during the third refactoring turn of the `src/pokete/classes/interactions/` package.

## Structural Subtyping with Protocol

### What is Protocol?

Python's `typing.Protocol` (PEP 544) enables structural subtyping, also known as "duck typing with static type checking." Unlike nominal subtyping (ABC/inheritance), structural subtyping considers an object compatible if it has the required methods, regardless of its inheritance hierarchy.

### Why Protocol over ABC?

**ABC (Abstract Base Class):**
```python
from abc import ABC, abstractmethod

class WalkCheckerInterface(ABC):
    @abstractmethod
    def can_walk_to(self, config, x, y) -> bool:
        pass

class WalkChecker(WalkCheckerInterface):  # Must explicitly inherit
    def can_walk_to(self, config, x, y) -> bool:
        return True
```

**Protocol (Structural Subtyping):**
```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class CanCheckWalk(Protocol):
    def can_walk_to(self, config, x, y) -> bool:
        ...

class WalkChecker:  # No inheritance needed!
    def can_walk_to(self, config, x, y) -> bool:
        return True

# Works because WalkChecker has the required method
checker: CanCheckWalk = WalkChecker()
```

### Benefits of Protocol

1. **True Duck Typing**: Objects are compatible based on structure, not inheritance
2. **No Coupling**: Classes don't need to know about the protocol
3. **Easier Testing**: Mock objects work without inheriting from anything
4. **Runtime Checking**: `@runtime_checkable` enables isinstance() checks

## Pythonic Naming Convention

### Why "Can" Prefix Instead of "Interface" Suffix?

The "Interface" suffix comes from Java/C# conventions where interfaces are a language feature. Python doesn't have interfaces - it has duck typing.

**Java-style (Not Pythonic):**
```python
class WalkCheckerInterface:
    pass

class TextDisplayInterface:
    pass
```

**Python-style (Pythonic):**
```python
class CanCheckWalk:
    pass

class CanDisplayText:
    pass
```

The "Can" prefix:
- Describes capability, not structure
- Reads naturally in English: "This object can check walk"
- Follows Python community conventions
- Aligns with duck typing philosophy

## Protocol Design Principles Applied

### 1. Single Method Protocols

Each protocol defines exactly one method, following the Interface Segregation Principle:

```python
class CanDisplayText(Protocol):
    def display_at(self, config, text) -> None: ...

class CanCheckWalk(Protocol):
    def can_walk_to(self, config, x, y) -> bool: ...

class CanWalk(Protocol):
    def walk_to(self, config, x, y) -> bool: ...

class CanShowExclamation(Protocol):
    def show_at(self, config) -> None: ...
```

### 2. Runtime Checkability

Using `@runtime_checkable` allows isinstance() checks for debugging and validation:

```python
@runtime_checkable
class CanWalk(Protocol):
    def walk_to(self, config, x, y) -> bool: ...

# Now this works:
walker = Walker()
assert isinstance(walker, CanWalk)  # True
```

### 3. Implicit Protocol Satisfaction

Any class with matching methods automatically satisfies the protocol:

```python
class CustomWalker:  # No inheritance
    def walk_to(self, config, x, y) -> bool:
        return True

# CustomWalker satisfies CanWalk protocol
walker: CanWalk = CustomWalker()  # Valid!
```

## Comparison with Previous Turns

### Turn 1: Separation of Concerns
- Extracted methods into separate classes
- Used ABC with Interface suffix

### Turn 2: Tell, Don't Ask
- Removed setters
- Introduced immutable config objects
- Still used ABC with Interface suffix

### Turn 3: Pythonic Typing
- Replaced ABC with Protocol
- Changed Interface suffix to Can prefix
- Enabled structural subtyping

## Testing Protocol Behavior

Tests verify protocol functionality:

```python
def test_protocol_is_runtime_checkable(self):
    """Test that CanWalk protocol is runtime checkable"""
    from pokete.classes.interactions.walker import CanWalk, Walker

    walker = Walker()
    self.assertIsInstance(walker, CanWalk)

def test_custom_implementation_satisfies_protocol(self):
    """Test that custom implementation satisfies protocol"""
    from pokete.classes.interactions.walker import CanWalk, WalkerConfig

    class CustomWalker:
        def walk_to(self, config: WalkerConfig, x: int, y: int) -> bool:
            return True

    custom = CustomWalker()
    self.assertIsInstance(custom, CanWalk)
```

## Summary

This turn applied Pythonic patterns by:

1. Using `typing.Protocol` for structural subtyping
2. Using `Can*` prefix for capability-based naming
3. Enabling `@runtime_checkable` for debugging
4. Removing explicit inheritance requirements
5. Testing protocol satisfaction with custom implementations

These changes make the code more Pythonic, flexible, and testable while maintaining type safety.
