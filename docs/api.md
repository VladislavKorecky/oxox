# API

Everything is imported from `oxox`; its submodules are internal and may change in any release. This page first explains the few ideas the library is built on, then walks through typical use, and ends with a reference of every name.

## Ideas

**Positions are values.** A `Position` holds the board size `n`, the cells and the result. It never changes: `play` returns a new position and leaves the old one as it was, so you can keep any position around, compare positions or branch from them freely.

**Cells are numbers.** The library addresses a cell by its **flat index**, `row · n + col`, counting rows from the top and columns from the left, both from 0. On a 3×3 board:

```
0 1 2
3 4 5
6 7 8
```

People and text formats use `row,col` instead. `parse_move("1,2", 3)` gives `5`, and `to_row_col(5, 3)` gives `(1, 2)`. A **move** is the flat index of the cell it fills.

**The board says everything.** Whose turn it is and how the game stands follow from the marks alone (X moves when both have as many marks, O when X has one more), so a position needs no move history.

## Guide

### Play a game

```python
from oxox import Mark, Result, empty_position, legal_moves, parse_move, play, to_move

position = empty_position(12)  # the standard 12×12 board, X to move
assert to_move(position) is Mark.X
assert len(legal_moves(position)) == 144

position = play(position, parse_move("5,5", 12))  # X
position = play(position, parse_move("5,6", 12))  # O, beside it
assert to_move(position) is Mark.X
assert position.result is Result.ONGOING
```

`legal_moves` lists the empty cells in ascending order, and nothing once the game has ended. `to_move` is `None` then.

### Read a board from text

`parse_position` reads the cells in flat-index order: `X` or `x`, `O` or `o`, and `_` for empty. Every other character is ignored, so slashes or line breaks can make a board readable. The size comes from the number of cells.

```python
from oxox import Result, parse_position, ply, to_move

position = parse_position("XOX/O__/___")  # 3×3, X O X in the top row
assert position.n == 3
assert ply(position) == 4  # moves made so far
assert position.result is Result.O_WINS  # O moved last, so the pattern is O's
assert to_move(position) is None
```

It checks only what it needs: a square number of cells, at least 3×3, and X with as many marks as O or one more. Finished boards are accepted, and so are boards that legal play can't produce but that do no harm, such as two patterns in opposite corners, which no single last move could have made. A board with a pattern is won by whoever moved last; a full board without one is a draw.

### Handle mistakes

Four functions check what they are given and raise one of two errors, both `ValueError`s with a message that names the problem: `empty_position` checks the board size, `parse_position` the cell count and the mark counts, `parse_move` the move text and that the cell is on the board, and `play` that the cell is on the board and empty and that the game hasn't ended. Arguments of the wrong type, or a `Position` built by hand rather than with these functions, aren't checked. `from_row_col` and `to_row_col` only convert, and expect on-board input.

```python
from oxox import (
    IllegalMoveError,
    InvalidPositionError,
    empty_position,
    parse_move,
    parse_position,
    play,
)

position = play(empty_position(12), 0)
try:
    play(position, 0)  # cell 0,0 is taken
except IllegalMoveError as error:
    print(error)  # cell 0,0 is occupied

for bad in ["5;5", "12,0", "05,5"]:  # malformed, off the board, not canonical
    try:
        parse_move(bad, 12)
    except IllegalMoveError:
        pass

try:
    parse_position("XX_/___/___")  # two X marks and no O: nobody can be to move
except InvalidPositionError:
    pass
```

### Score a finished game

`SCORE_FOR_X` turns a result into a number from X's point of view: `+1` for an X win, `−1` for an O win and `0` for a draw. Negate it for O.

```python
from oxox import SCORE_FOR_X, Result

assert SCORE_FOR_X[Result.O_WINS] == -1.0
```

## Reference

### Positions

| Name | Returns |
|---|---|
| `empty_position(n)` | The empty `n×n` board, X to move. Raises `InvalidPositionError` for `n < 3`. |
| `parse_position(text)` | The board written in `text`, as in [read a board from text](#read-a-board-from-text). Raises `InvalidPositionError`. |
| `play(position, move)` | The position after the side to move fills cell `move`. Raises `IllegalMoveError` for a cell that is off the board or taken, or a game that has ended. |
| `to_move(position)` | `Mark.X` or `Mark.O`, or `None` once the game has ended. |
| `legal_moves(position)` | The empty cells as a tuple in ascending order; empty once the game has ended. |
| `ply(position)` | The number of moves made so far. |
| `Position` | A frozen dataclass with `n`, `cells` (a tuple of `n²` marks in flat-index order) and `result`. Build it with the functions above, which set the result. |

### Moves

| Name | Returns |
|---|---|
| `parse_move(text, n)` | The flat index of a move written `row,col`. Both are canonical decimal integers: ASCII digits, no leading zeros, optionally negative. Raises `IllegalMoveError` for malformed text and off-board cells. |
| `from_row_col(row, col, n)` | The flat index of an on-board cell. Doesn't check that the cell is on the board. |
| `to_row_col(move, n)` | The `(row, col)` of a flat index. Doesn't check that it is on the board. |

### Marks, results and scores

| Name | What it is |
|---|---|
| `Mark` | An `IntEnum`: `EMPTY = 0`, `X = 1`, `O = -1`. Negating a mark flips its sign: `-Mark.X` equals `Mark.O` as a number, and `Mark(-mark)` turns it back into a `Mark`. |
| `Result` | An `Enum`: `ONGOING`, `X_WINS`, `O_WINS`, `DRAW`, with the values `"ongoing"`, `"x_wins"`, `"o_wins"` and `"draw"`. |
| `SCORE_FOR_X` | A finished game's value for X: `+1`, `−1` or `0` (see [scoring](game-model.md#scoring)). |

### Errors

| Name | Raised when |
|---|---|
| `InvalidPositionError` | The board size or the mark counts leave nobody to move. |
| `IllegalMoveError` | A move is malformed, off the board, on a taken cell, or made after the game has ended. |
