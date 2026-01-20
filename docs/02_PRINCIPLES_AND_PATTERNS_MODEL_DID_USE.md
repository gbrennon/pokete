# Principles and Patterns Applied in the Refactoring

This document describes the software design principles and patterns applied during the refactoring of the `src/pokete/classes/interactions/` package.

## SOLID Principles

### Single Responsibility Principle (SRP)

The original `Interactor` class violated SRP by handling multiple responsibilities:
- Text display
- Walk path checking
- NPC walking
- Exclamation display

**Applied Solution**: Each responsibility was extracted into its own class:
- `TextDisplay`: Handles text display on the movemap
- `WalkChecker`: Validates walk paths
- `Walker`: Handles NPC movement
- `Exclamation`: Shows exclamation marks

### Interface Segregation Principle (ISP)

Each component now has its own focused interface:
- `TextDisplayInterface`: Single method `display_at()`
- `WalkCheckerInterface`: Single method `can_walk_to()`
- `WalkerInterface`: Single method `walk_to()`
- `ExclamationInterface`: Single method `show_at()`

Clients only depend on the interfaces they actually use, not on methods they don't need.

### Dependency Inversion Principle (DIP)

The `Walker` class depends on the `WalkCheckerInterface` abstraction, not on the concrete `WalkChecker` implementation. This allows:
- Easy testing with mock walk checkers
- Swapping implementations without changing the Walker

### Open/Closed Principle (OCP)

The design is open for extension but closed for modification:
- New display behaviors can be added by implementing interfaces
- Existing components don't need to change when new ones are added

## Design Patterns

### Composition Pattern

The `Interactor` class uses composition instead of implementing all logic directly. It delegates to specialized component instances.

### Strategy Pattern

Each component (TextDisplay, WalkChecker, etc.) can be seen as a strategy that can be swapped. The `Walker` can use different `WalkCheckerInterface` implementations.

### Lazy Initialization Pattern

Components in the `Interactor` are lazily initialized through getter methods (`_get_text_display()`, etc.). This avoids creating objects until they're needed.

### Factory Method Pattern

The `_get_*` methods in `Interactor` act as factory methods, creating component instances when needed.

### Configuration Object Pattern

Frozen dataclasses are used for configuration:
- `TextDisplayConfig`
- `WalkCheckerConfig`
- `WalkerConfig`
- `ExclamationConfig`

This provides type safety and immutability.

## Tell, Don't Ask Principle

The original design used getters and setters to access and modify internal state. The refactored design follows Tell, Don't Ask:

**Before (Bad)**:
```python
walker.x = 10
walker.y = 20
walker.walk_point(target_x, target_y)
```

**After (Good)**:
```python
config = WalkerConfig(x=10, y=20, map_obj=map, name="NPC", set_position=fn)
walker.walk_to(config, target_x, target_y)
```

The caller tells the component what to do by passing all required data as parameters.

## Immutability

Configuration objects are frozen dataclasses, ensuring:
- Thread safety
- Predictable behavior
- Clear intent that configs should not be mutated
- Easier debugging

## Dependency Injection

All components accept dependencies through:
1. Constructor parameters (e.g., `Walker(walk_checker)`)
2. Method parameters (e.g., `display_at(config, text)`)

This enables:
- Easy unit testing with mocks
- Loose coupling between components
- Flexibility to swap implementations

## Benefits of the Refactoring

1. **Testability**: Each component can be tested in isolation
2. **Maintainability**: Changes to one component don't affect others
3. **Readability**: Each class has a clear, single purpose
4. **Reusability**: Components can be reused independently
5. **Type Safety**: Frozen dataclasses provide compile-time type checking
6. **Immutability**: Configuration objects cannot be accidentally modified
