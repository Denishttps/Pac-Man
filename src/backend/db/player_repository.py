from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from .models import Player
from ..utils.validation import clean_name


class PlayerRepository:
    """Create and look up players."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def get_or_create(self, name: str) -> Player:
        """Return the player with this name, creating it if needed."""
        name = clean_name(name)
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
