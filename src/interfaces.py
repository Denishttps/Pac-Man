from typing import Protocol

from backend.models.maze import Cell, Maze


class MazeGenerator(Protocol):
    """Builds a maze for one level."""

    def generate(self, width: int, height: int, seed: int | None) -> Maze:
        """Return a new maze. Without a seed it is random."""
        ...


class GhostStrategy(Protocol):
    """Decides where a ghost goes next."""

    def next_cell(self, maze: Maze, ghost: Cell, player: Cell) -> Cell:
        """Return the neighbor cell the ghost should enter."""
        ...