# oxox-lib
The rules of OXOX as a pure Python library: positions, moves, pattern detection and results. Imported as `oxox`.

## What OXOX is
OXOX is a two-player game on a 12×12 board. X moves first, and the players take turns placing their mark on any empty cell. Marks are never moved or removed.

You win by making a **pattern**: three adjacent cells in a straight line (horizontal, vertical or diagonal) that read `X O X` or `O X O`. Which marks form it doesn't matter, only who completes it. Here X has just played the middle cell and wins with `O X O`, although the pattern is mostly O:

```
. . . . .
. O X O .     ← X's move completes O X O: X wins
. . . . .
```

So every mark you place can help either player, and a mark beside an opponent's is both a threat and a gift. A full board without a pattern is a draw. Check the [rules](https://github.com/VladislavKorecky/oxox-lib/blob/main/docs/game-rules.md) for more information.

## Why a library
Engines, frontends and referees all need the same rules. Writing them into each one invites small disagreements, such as an engine that misses a win a referee sees. `oxox` is the one implementation they share:

- **Pure:** functions take values and return new ones. Positions are immutable, so nothing changes behind your back.
- **No dependencies**, so it is cheap to import anywhere.
- **Any board size** from 3×3 up; 12×12 is the standard.

## Quick start
```
uv add oxox-lib        # or: pip install oxox-lib
```

```python
from oxox import Result, empty_position, legal_moves, parse_move, play, to_move

position = empty_position(12)
for move in ["5,5", "5,6", "5,7"]:  # X, then O beside it, then X beyond the O
    position = play(position, parse_move(move, position.n))

assert position.result is Result.X_WINS  # X O X in row 5
assert to_move(position) is None  # the game is over
assert legal_moves(position) == ()
```

The [API guide](https://github.com/VladislavKorecky/oxox-lib/blob/main/docs/api.md) walks through everything else: reading boards from text, legal moves, errors and scoring.

## Docs
- [Game rules](https://github.com/VladislavKorecky/oxox-lib/blob/main/docs/game-rules.md): the rules of OXOX.
- [Game model](https://github.com/VladislavKorecky/oxox-lib/blob/main/docs/game-model.md): what kind of game OXOX is, how the library represents it (coordinates, win detection, scoring), and what follows from the rules.
- [API](https://github.com/VladislavKorecky/oxox-lib/blob/main/docs/api.md): a guide to the library, then a reference of its functions and types.
- [Development](https://github.com/VladislavKorecky/oxox-lib/blob/main/docs/development.md): setting up the repository, running tests and lint, CI and releases.
