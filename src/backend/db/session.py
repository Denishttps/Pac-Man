from pathlib import Path

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from .models import Base


SessionLocal = sessionmaker(expire_on_commit=False)


def enable_foreign_keys(dbapi_connection, connection_record) -> None:
    dbapi_connection.execute("PRAGMA foreign_keys=ON")


def init_db(db_path: str | Path) -> None:
    """Create the engine and tables. Call once at startup."""
    engine = create_engine(f"sqlite:///{db_path}")
    event.listen(engine, "connect", enable_foreign_keys)
    SessionLocal.configure(bind=engine)
    Base.metadata.create_all(engine)