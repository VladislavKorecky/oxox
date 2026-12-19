"""The rules of OXOX: positions, moves, pattern detection and results.

Pure functions on immutable values, with no dependencies. This module's names are the public
API; the submodules are internal.
"""

from oxox.coordinates import from_row_col, parse_move, to_row_col
from oxox.errors import IllegalMoveError, InvalidPositionError
from oxox.marks import SCORE_FOR_X, Mark, Result
from oxox.position import (
    Position,
    empty_position,
    legal_moves,
    parse_position,
    play,
    ply,
    to_move,
)

__all__ = [
    "SCORE_FOR_X",
    "IllegalMoveError",
    "InvalidPositionError",
    "Mark",
    "Position",
    "Result",
    "empty_position",
    "from_row_col",
    "legal_moves",
    "parse_move",
    "parse_position",
    "play",
    "ply",
    "to_move",
    "to_row_col",
]
