from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from .models import Base
from src.config import DB_PATH


engine = create_engine(f"sqlite:///{DB_PATH}")
SessionLocal = sessionmaker(engine, expire_on_commit=False)


@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record) -> None:
    dbapi_connection.execute("PRAGMA foreign_keys=ON")


def init_db() -> None:
    Base.metadata.create_all(engine)
