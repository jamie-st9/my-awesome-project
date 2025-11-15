# My Awesome Project

A Snake game implementation following MoAI-ADK SPEC-First TDD methodology.

## Snake Game (SPEC-SNAKE-001)

A classic Snake game with keyboard controls and score tracking, implemented using TDD (Test-Driven Development) following the MoAI-ADK workflow.

### Features

- **Keyboard Controls**: Use arrow keys (↑ ↓ ← →) or WASD keys to control the snake
- **Configurable Speed**: Adjustable FPS for customizable game difficulty (default: 10 FPS)
- **Score Tracking**: Earn points by eating food, track high score
- **Collision Detection**: Game over on wall or self-collision
- **Game States**: Running, paused, and game over states
- **Restart**: Press 'R' to restart after game over
- **Pause**: Press 'SPACE' to pause/unpause the game
- **Exit**: Press 'ESC' to exit the game

### Installation

1. Install dependencies:
```bash
uv sync
# or
pip install -r requirements.txt
```

2. Run the game:
```bash
python snake_game.py
```

3. (Optional) Run with custom speed:
```python
from src.game.engine import GameEngine

# Create game with custom FPS (e.g., 5 for slower, 15 for faster)
game = GameEngine(fps=5)
game.run()
```

### Project Structure

```
src/game/
├── __init__.py       # Package initialization
├── state.py          # GameState class (score, game over, etc.)
├── snake.py          # Snake class with movement and collision
├── food.py           # Food class with random generation
├── collision.py      # Collision detection system
├── engine.py         # Main game engine with Pygame
└── main.py           # Entry point

tests/game/
├── test_game_state.py    # GameState tests
├── test_snake.py         # Snake tests
├── test_food.py          # Food tests
└── test_collision.py     # Collision detection tests
```

### Testing

Run all tests:
```bash
python -m pytest tests/game/ -v
```

### SPEC Document

See `.moai/specs/SPEC-SNAKE-001/` for detailed requirements:
- `spec.md` - EARS format requirements
- `plan.md` - Implementation plan
- `acceptance.md` - Acceptance criteria

### Implementation Status

✅ **Phase 1**: Game engine and basic structure
✅ **Phase 2**: Snake logic implementation
✅ **Phase 3**: Game mechanics (food, collision, scoring)
✅ **Phase 4**: UI and refinements

**Test Coverage**: 20 tests, all passing

### Requirements Met

- ✅ REQ-SNAKE-001: Game screen always displayed
- ✅ REQ-SNAKE-002: Snake position within board bounds
- ✅ REQ-SNAKE-003: Score is always non-negative integer
- ✅ REQ-SNAKE-004: Exactly one food on board
- ✅ REQ-SNAKE-005: Direction change on keyboard input
- ✅ REQ-SNAKE-006: Score and length increase on food consumption
- ✅ REQ-SNAKE-007: New food generation after consumption
- ✅ REQ-SNAKE-008: Game over on wall collision
- ✅ REQ-SNAKE-009: Game over on self-collision
- ✅ REQ-SNAKE-010: Game reset on restart
- ✅ REQ-SNAKE-011: Continuous snake movement
- ✅ REQ-SNAKE-012: Pause functionality
- ✅ REQ-SNAKE-013: Game over screen display
- ✅ REQ-SNAKE-017: Prevent immediate reverse direction
- ✅ REQ-SNAKE-019: Food not generated on snake body

### Development Methodology

This project follows **MoAI-ADK SPEC-First TDD**:
1. **SPEC Creation**: EARS format requirements (`.moai/specs/SPEC-SNAKE-001/`)
2. **TDD Implementation**: RED → GREEN → REFACTOR cycle
3. **TRUST 5 Validation**: Test-first, Readable, Unified, Secured, Trackable

### License

MIT


