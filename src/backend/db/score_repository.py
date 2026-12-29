"""Database access for players and scores."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload, sessionmaker

from .models import Player, Score
from ..utils.validation import clean_name


class ScoreRepository:
    """Store finished games and read the high scores."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def save(self, name: str, points: int) -> None:
        """Save one finished game, creating the player if needed.

        Games without points are ignored.
        """
        name = clean_name(name)
        if points <= 0:
            return
        with self._session_factory.begin() as session:
            player = session.scalar(select(Player).where(Player.name == name))
            if player is None:
                player = Player(name=name)
                session.add(player)
            session.add(Score(player=player, points=points))

    def get_top(self, limit: int = 10) -> list[Score]:
        """Return the best games; a player may appear several times."""
        query = (
            select(Score)
            .options(joinedload(Score.player))
            .order_by(Score.points.desc(), Score.id)
            .limit(limit)
        )
        with self._session_factory() as session:
            return list(session.scalars(query))

    def get_leaderboard(self, limit: int = 10) -> list[tuple[str, int]]:
        """Return (name, best points) with each player listed once."""
        best = func.max(Score.points).label("best")
        query = (
            select(Player.name, best)
            .join(Score, Score.player_id == Player.id)
            .group_by(Player.id)
            .order_by(best.desc(), Player.id)
            .limit(limit)
        )
        with self._session_factory() as session:
            return [(name, points) for name, points in session.execute(query)]