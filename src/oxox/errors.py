"""The errors raised for invalid positions and illegal moves."""


class InvalidPositionError(ValueError):
    """The board size or the mark counts don't describe a position anyone can move from."""


class IllegalMoveError(ValueError):
    """A move is malformed, off the board, on an occupied cell, or made after the game ended."""
