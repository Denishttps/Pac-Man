import sys
from pathlib import Path

from src.backend.adapter import MazeError, MazeGeneratorAdapter
from src.config import Config


def main() -> None:
    """Check the argument, load the config and build the first maze."""
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 pac-man.py config.json")
    config = Config.load_config(Path(sys.argv[1]))
    level = config.levels[0]
    try:
        maze = MazeGeneratorAdapter().generate(
            level.width, level.height, config.seed
        )
    except MazeError as error:
        raise SystemExit(str(error))
    for row in maze.walls:
        print(" ".join(f"{value:2}" for value in row))


if __name__ == "__main__":
    main()
    