# oxox-lib
The rules of OXOX as a pure Python library, imported as `oxox`: positions, moves, pattern detection and results. Engines and frontends import it, so every program plays by the same rules.

```
uv add oxox-lib
```

```python
from oxox import Result, empty_position, parse_move, play

position = empty_position(12)
for move in ["5,5", "5,6", "5,7"]:
    position = play(position, parse_move(move, position.n))

assert position.result is Result.X_WINS  # X O X in row 5
```

## Docs
- [Game rules](docs/game-rules.md): the rules of OXOX.
- [Game model](docs/game-model.md): what kind of game OXOX is, how the library represents it (coordinates, win detection, scoring), and what follows from the rules.
- [API](docs/api.md): the library's functions and types.
- [Development](docs/development.md): setting up the repository, running tests and lint, CI and releases.
