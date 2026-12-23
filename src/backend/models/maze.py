from dataclasses import dataclass
from enum import Enum

Cell = tuple[int, int]  # x, y
BLOCKED = 15  # all four walls: part of the "42"


class Direction(Enum):
    """Step (dx, dy) and wall bit of each direction."""

    UP = (0, -1, 1)
    RIGHT = (1, 0, 2)
    DOWN = (0, 1, 4)
    LEFT = (-1, 0, 8)


@dataclass(frozen=True)
class Maze:
    """Walls of one level. Does not know about ghosts or pacgums."""

    walls: list[list[int]]

    def can_move(self, cell: Cell, direction: Direction) -> bool:
        """Check that there is no wall in this direction."""
        x, y = cell
        return not self.walls[y][x] & direction.value[2]

    def neighbors(self, cell: Cell) -> list[Cell]:
        """Return cells reachable in one step."""
        x, y = cell
        return [
            (x + d.value[0], y + d.value[1])
            for d in Direction
            if self.can_move(cell, d)
        ]

    def free_cells(self) -> list[Cell]:
        """Return all cells except the "42" blocks."""
        return [
            (x, y)
            for y, row in enumerate(self.walls)
            for x, value in enumerate(row)
            if value != BLOCKED
        ]

    def center_cell(self) -> Cell:
        """Return the free cell closest to the center."""
        cx, cy = len(self.walls[0]) // 2, len(self.walls) // 2
        return min(
            self.free_cells(),
            key=lambda c: abs(c[0] - cx) + abs(c[1] - cy),
        )