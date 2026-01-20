# Pokete Project Structure and Approaches

## Overview

Pokete is a terminal-based Pokemon-like game written in Python with a layered, modular architecture. The game uses the `scrap_engine` framework for terminal UI rendering and features both single-player and multiplayer modes.

## Directory Structure

```
src/pokete/
├── __main__.py          # Entry point - main game loop and initialization
├── base/                # Core infrastructure (Foundation Layer)
├── classes/             # Game domain logic (Business Logic Layer)
├── data/                # Game content (Data Layer)
├── util/                # Utilities
├── bs_rpc/              # Custom RPC framework for multiplayer
├── startup/             # Initialization and logging setup
├── playsound/           # Cross-platform audio library
├── assets/              # Game music files
└── figure/              # Player component system
```

## Core Layers

### 1. Foundation Layer (`base/`)

Contains low-level, reusable components:

- **`context.py`**: Generic `Context[T]` class holding game state (PeriodicEventManager, map, overview, figure)
- **`periodic_event_manager.py`**: Abstract `PeriodicEvent[T]` base class and manager for recurring frame-by-frame events
- **`loops.py`**: Standard game loop components (`std()`, `easy_exit()`, `event_wait()`)
- **`tss.py`**: Terminal Screen Size handler - detects terminal resize events
- **`input/`**: Input handling subsystem (Event, Hotkeys, Recogniser, Mouse)
- **`input_loops/`**: Reusable input loops (ask_bool, ask_text, text_input)
- **`ui/`**: UI framework abstractions (Overview, Notifier, Elements like Box, LabelBox, Choose)
- **`exception_propagation/`**: Thread-safe exception propagation from daemon threads

### 2. Business Logic Layer (`classes/`)

**Fight System (`fight/`):**
- `Fight`: Main battle orchestrator
- `FightMap`: Battle UI/visualization
- `FightDecision`: Decision making in battles
- `AttackProcess`: Attack resolution
- `providers.py`: Abstractions for fighters (Provider, ProtoFigure, NatureProvider)

**Pokete Mechanics (`poke/`):**
- `Poke`: Core creature class with XP, HP, levels, moves, effects, evolution
- `Stats`: Battle statistics tracking
- `PokeNature`: Nature system affecting stat modifiers
- `Moves`: Move management

**Asset Service (`asset_service/`):**
- `AssetService`: Singleton service loading game assets from data
- `BaseAssets`: Core game data (pokes, attacks, items, natures, types, weathers)
- `Assets`: Mod/custom assets (trainers, NPCs, maps, decorations, stations)

**Game World:**
- `PlayMap`: Main playable map with trainers, wild Poketes, weather, songs
- `HighGrass`, `Meadow`, `Water`, `Sand`: Terrain types
- `Figure`: Player character

**Multiplayer (`multiplayer/`):**
- `communication.py`: Network communication with RPC server
- `pc_manager/`: Other player management
- `msg/`: Message protocol definitions
- `remote_fight/`: Remote battle handling

### 3. Data Layer (`data/`)

Raw game content:
- `poketes.py` (1525 lines): All Pokete definitions
- `trainers.py` (835 lines): Trainer/NPC team compositions
- `attacks.py` (985 lines): Attack mechanics and balancing
- `map_data.py` (4549 lines): Map layout data
- `maps.py` (602 lines): Map metadata
- `items.py`, `types.py`, `natures.py`, `weather.py`, `achievements.py`

## Design Patterns

### 1. Context/Dependency Injection Pattern
```python
Context[T]  # Contains: PeriodicEventManager, map, overview, figure
```
The Context object is threaded through most function calls, allowing easy testing and decoupling.

### 2. Periodic Event Pattern
```python
class PeriodicEvent(Generic[T]):
    def tick(self, ctx: Context[T], tick_number: int) -> None: ...
```
Used for animations, effects, timers - managed by `PeriodicEventManager`.

### 3. Singleton Pattern
Global instances: `movemap`, `asset_service`, `com_service`, `notifier`, `settings`, `audio`, `timer`, `pc_manager`

### 4. Exception-Based Control Flow
`MapChangeException` signals map transitions, caught in main game loop.

### 5. Strategy Pattern
`Provider` interface for different fighter types (Player vs NPC vs Remote).

### 6. Factory Pattern
`Poke.from_dict()`, `Poke.wild()` for creating game objects.

## Main Flow

```
main()
├── Initialize logging, assets, mods
├── Load save file and settings
├── Create Figure (player character)
├── Start background threads:
│   ├── Input recognizer (terminal input)
│   ├── Time system (in-game clock)
│   └── Autosave (every 5 mins)
├── Show loading screen
├── PreGameMap() - initial setup
└── Game Loop (_game):
    ├── Set up PeriodicEventManager
    └── Input Loop:
        ├── Movement actions → Update figure position
        ├── Menu actions (Deck, Inventory, Map, Pokedex, etc.)
        ├── Interact actions (ContextMenu for NPCs/objects)
        └── Console command input
```

## Class Hierarchy

```
se.Object (from scrap_engine)
├── Figure (player character)
├── HighGrass (battle trigger)
├── Meadow (terrain)
│   ├── Water
│   └── Sand
└── Poketeball (item pickup)

PeriodicEvent (generic base)
├── MovingGrassEvent
├── MovingWaterEvent
├── TreatNPCEvent
├── NotifierEvent
└── SingleEventPeriodicEvent

Overview (abstract interface)
├── FightMap
├── GameMap
└── MovingMap

Provider (fight participant interface)
├── ProtoFigure
└── NatureProvider
```

## Key Technologies

- **scrap_engine**: Terminal UI framework
- **bs_rpc**: Custom RPC for multiplayer
- **Standard Library**: Threading, multiprocessing, socket, logging, json, dataclasses
- **playsound**: Audio playback with native bindings

## Data Flow

```
User Input
    ↓
Input Recognition (terminal)
    ↓
Action/Hotkey Matching
    ↓
Context Updates
    ↓
Game Logic (Fight, Movement, etc.)
    ↓
Periodic Events (animations, effects, timers)
    ↓
UI Rendering (scrap_engine)
    ↓
Terminal Output
```

## Project Statistics

- **Total Python Files**: ~236
- **Total Lines of Code**: ~15,270 (main modules)
- **Core Architecture Files**: ~40 files in base/
- **Game Logic Files**: ~60 files in classes/
- **Data Files**: 13 files in data/
- **Largest Files**: map_data.py (4549 lines), trainers.py (835), attacks.py (985)

## Architectural Strengths

1. **Clear Separation of Concerns**: UI, game logic, data, and networking are well-separated
2. **Generic Context Pattern**: Enables dependency injection and testability
3. **Event-Driven Architecture**: Periodic events allow flexible extensions
4. **Modular Design**: Easy to add new features without modifying core systems
5. **Multiplayer Support**: Clean RPC abstraction for network play
