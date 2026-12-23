from mazegenerator import MazeGenerator as PackageGenerator

from .models.maze import Maze


class MazeError(Exception):
    """The external package failed to build a maze."""


class MazeGeneratorAdapter:
    """The only class that knows the external package."""

    def generate(self, width: int, height: int, seed: int | None) -> Maze:
        """Build a maze. Without a seed the maze is random."""
        try:
            package = PackageGenerator(
                size=(width, height),  # they want a tuple, we pass two ints
                perfect=False,         # required by the subject
                seed=seed or 0,        # 0 means random in their package
            )
            return Maze(package.maze)  # same wall bits, no conversion
        except Exception as error:
            raise MazeError(f"Cannot generate maze: {error}") from error