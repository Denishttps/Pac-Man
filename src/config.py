from typing import Self

import logging
import json

from pathlib import Path
from pydantic import BaseModel, Field, ValidationError


class Level(BaseModel):
    width: int = Field(default=15, ge=10, le=50)
    height: int = Field(default=15, ge=10, le=50)


class Config(BaseModel):
    db_name: str = Field(default="pacman.db", min_length=1)
    levels: list[Level] = Field(default=[Level()] * 10, min_length=10)
    lives: int = Field(default=3, ge=1)
    pacgum: int = Field(default=42, ge=1)
    points_per_pacgum: int = Field(default=10, ge=0)
    points_per_super_pacgum: int = Field(default=50, ge=0)
    points_per_ghost: int = Field(default=200, ge=0)
    seed: int = 42
    level_max_time: int = Field(default=90, gt=0)

    @classmethod
    def load_config(cls, path: Path) -> Self:
        """Read JSON with # comments, using defaults for bad values."""
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
            text = "\n".join(
                "" if line.lstrip().startswith("#") else line for line in lines
            )
            data = dict(json.loads(text))
        except (OSError, ValueError, TypeError) as error:
            logging.error("Cannot read config: %s. Using defaults", error)
            return Config()

        for name in Config.model_fields.keys() - data.keys():
            logging.warning("Config: '%s' is missing, using default", name)
        try:
            return Config.model_validate(data)
        except ValidationError as error:
            for item in error.errors():
                name = str(item["loc"][0])
                logging.warning("Config: bad '%s': %s", name, item["msg"])
                data.pop(name, None)
            return Config.model_validate(data)
