# API

Everything is imported from `oxox`. Its submodules are internal and may change in any release.

All values are immutable and all functions are pure: a move returns a new position and leaves the old one as it was. Cells and moves are flat indices, `row · N + col` (see [coordinates](game-model.md#coordinates)).

## Positions

| Name | What it is |
|---|---|
| `Position` | A frozen dataclass: `n` (board size), `cells` (`N²` marks in flat-index order) and `result`. Build it with the functions below, which set the result. |
| `empty_position(n)` | The empty `N×N` board, X to move. `n ≥ 3`, else `InvalidPositionError`. |
| `parse_position(text)` | A board from its cells in flat-index order: `X`/`x`, `O`/`o` or `_`, every other character ignored. The size comes from the cell count. |
| `play(position, move)` | The position after the side to move fills cell `move`. |
| `to_move(position)` | `Mark.X` or `Mark.O`, or `None` once the game has ended. |
| `legal_moves(position)` | The empty cells in ascending order; none once the game has ended. |
| `ply(position)` | The number of moves made so far. |

`parse_position` accepts any board that someone could move from: a square cell count of at least 9, and X with as many marks as O or one more. Boards that legal play can't produce but that do no harm, such as one with several patterns, are accepted. A board with a pattern is won by the player who moved last, and a full board without one is a draw.

## Moves

| Name | What it is |
|---|---|
| `parse_move(text, n)` | A move written `row,col`, zero-indexed, as a flat index. Coordinates are canonical decimal integers: ASCII digits, no leading zeros, optionally negative. |
| `from_row_col(row, col, n)` | The flat index of an on-board cell. |
| `to_row_col(move, n)` | The `(row, col)` of a flat index. |

## Marks and results

| Name | What it is |
|---|---|
| `Mark` | An `IntEnum`: `EMPTY = 0`, `X = 1`, `O = -1`. Negating a mark flips the perspective. |
| `Result` | An `Enum`: `ONGOING`, `X_WINS`, `O_WINS`, `DRAW`, with the values `"ongoing"`, `"x_wins"`, `"o_wins"` and `"draw"`. |
| `SCORE_FOR_X` | A finished game's value for X: `+1` for `X_WINS`, `−1` for `O_WINS`, `0` for `DRAW` (see [scoring](game-model.md#scoring)). |

## Errors

Both are `ValueError`s, with a message that names the problem.

| Name | Raised when |
|---|---|
| `InvalidPositionError` | The board size or the mark counts leave nobody to move. |
| `IllegalMoveError` | A move is malformed, off the board, on an occupied cell, or made after the game has ended. |
