from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from .models import Player

MAX_NAME_LENGTH = 10


class PlayerRepository:
    """Create and look up players."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def get_or_create(self, name: str) -> Player:
        """Return the player with this name, creating it if needed."""
        name = self._clean_name(name)
        with self._session_factory.begin() as session:
            player = session.scalar(select(Player).where(Player.name == name))
            if player is None:
                player = Player(name=name)
                session.add(player)
            return player

    def get_all(self) -> list[Player]:
        """Return all players sorted by name."""
        with self._session_factory() as session:
            return list(session.scalars(select(Player).order_by(Player.name)))

    @staticmethod
    def _clean_name(name: str) -> str:
        """Normalize spaces and raise ValueError if the name is invalid."""
        words = name.split()
        name = " ".join(words)
        if not name:
            raise ValueError("Player name must not be empty")
        if len(name) > MAX_NAME_LENGTH:
            raise ValueError(
                f"Name is longer than {MAX_NAME_LENGTH} characters"
            )
        if not all(word.isascii() and word.isalnum() for word in words):
            raise ValueError("Use only English letters, digits and spaces")
        return name
